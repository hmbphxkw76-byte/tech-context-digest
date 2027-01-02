"""治理闭环（必治）收敛性的穷举证明：自动转移无环 ⇒ 任何不升级的自动运行必有界。

规格：engine/docs/Governance.tla；台账实现：engine/tools/governance.py。
改动三者之一必须同步另两者（TLA / 本文件 / 台账常量）。

核心命题（本模块负责机器证明的部分）：
  1. **单周期轮次有界**：每次修复/复验轮次递增，达 ROUND_LIMIT 后不得再自动推进；
     守卫**无条件**生效——「没有未闭 gap 但门禁仍红」也必须消耗预算并最终升级，
     不允许原地空转。
  2. **跨周期复现有界**：同一 gap 复现次数递增，达 REPEAT_LIMIT 后不得再自动重开。
  3. **自动转移无环**：仅由自动转移构成的子图不含环，因此任何「不升级人工」的
     运行必然在有限步内到达 done 或 escalated。
  4. **升级兜底**：任意非终态都可转 escalated，人工出口永远存在。

反向探针对应现实中预算失效的两种典型 bug：
  - ``probe_no_round_guard``：去掉轮次守卫 → RoundBounded/TypeOK 必须被抓；
  - ``probe_counter_reset``：计数器被重置 → 自动子图必须出现环。

台账层另有两条**闭集收敛**约束（不在本穷举的状态向量内，由 governance.py 机器判定）：
  - **R3 真回归**：只有门禁由绿转红才算回归；首次发现的新 gap 是既有欠账，
    允许自动修（旧口径把新发现当回归 ⇒ 每轮必升级，永不能闭合）；
  - **R5 基线终态**：审计面为闭集（audit_basis.json），basis_version 未变的 done
    不得重开——扩基线属架构变更，须人工裁定。
"""
from __future__ import annotations

import re
from collections import deque
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
SPEC = ROOT / "engine" / "docs" / "Governance.tla"
CFG = ROOT / "engine" / "docs" / "Governance.cfg"

# 与 engine/tools/governance.py 及 Governance.cfg 严格同值（架构变更须三处同步）。
# ROUND_LIMIT 是**自动推进步数**上限：每次修复或失败校验消耗 1 步。
ROUND_LIMIT = 8
REPEAT_LIMIT = 2
# 跨周期上限（与台账 max_cycles 严格同源；主 TLA 模型不含该维，另由 cycle_probe 穷举背书）
# 2027-01-01 经人工裁定由 3 上调至 6；2027-01-02 经人工裁定由 6 上调至 8；
# 2027-01-02 经人工裁定由 8 上调至 10（E/F/G-B 专项入账闭环）；
# 2027-01-02 经人工裁定（用户选项 A）由 10 上调至 13（「必治循环 3 次」专项）；
# 2027-01-02 经人工裁定（用户选项 A 延续）由 13 上调至 15（R3 双触发多耗 reset，预留余量）；
# 2027-01-02 经人工裁定由 15 上调至 20（承载「审计基线下沉到检查项级」专项复核周期）。
CYCLE_LIMIT = 20

PHASES = ("audit", "fix", "verify", "done", "escalated")
TERMINAL = ("done", "escalated")


def _bools(flag: bool):
    return (0, 1) if flag else (0,)


def _auto_moves(state: tuple, *, guard_round: bool = True,
                guard_repeat: bool = True, reset_counters: bool = False):
    """自动转移后继，与 Governance.tla 逐条同构。

    状态：(phase, round, gap, repeat, red)
      gap=1  审计发现未闭项；red=1  最近一次机器校验未通过。
    """
    phase, round_, gap, repeat, red = state
    nxt_r = lambda r: 0 if reset_counters else r + 1          # noqa: E731
    out = []
    if phase == "audit":
        if gap == 1:
            out.append(("fix", round_, 1, repeat, red))                    # ToFix
        else:
            for r in (0, 1):                                           # AuditCheck
                out.append(("verify", round_, 0, repeat, r))
    elif phase == "fix":
        if (not guard_round) or round_ < ROUND_LIMIT:                # DoFix
            for g2 in (0, 1):
                for r in (0, 1):
                    out.append(("verify", nxt_r(round_), g2,
                                0 if reset_counters else repeat, r))
        # Reassess：修复前重新评估，同样消耗一步（防审计↔修复无界振荡）
        if (not guard_round) or round_ < ROUND_LIMIT:
            out.append(("audit", nxt_r(round_), gap, repeat, red))
    elif phase == "verify":
        if gap == 0 and red == 0:
            out.append(("done", round_, 0, repeat, 0))                    # VerifyOK
        elif (not guard_round) or round_ < ROUND_LIMIT:
            # VerifyRefail（有未闭项）/ VerifyRed（无未闭项但门禁红）
            # 两者都回审计继续处理，并消耗同一份轮次预算。
            out.append(("audit", nxt_r(round_), 1,
                        0 if reset_counters else repeat, 0))
    elif phase == "done":
        if (not guard_repeat) or repeat < REPEAT_LIMIT:                 # Recur
            out.append(("audit", 0, 1,
                        0 if reset_counters else repeat + 1, 0))
    return out


def successors(state: tuple) -> list[tuple]:
    """完整 Next（自动转移 + 人工升级 + 终态自环）。"""
    phase = state[0]
    out = _auto_moves(state)
    if phase not in TERMINAL:
        out.append(("escalated",) + state[1:])                          # Escalate
    if phase in TERMINAL:
        out.append(state)                                               # Stay
    return out


def auto_successors(state: tuple) -> list[tuple]:
    """仅自动转移子图（用于无环性判定）。"""
    return _auto_moves(state)


def _invariants() -> dict[str, object]:
    return {
        "TypeOK": lambda s: (s[0] in PHASES and 0 <= s[1] <= ROUND_LIMIT
                             and s[2] in (0, 1) and 0 <= s[3] <= REPEAT_LIMIT
                             and s[4] in (0, 1)),
        "RoundBounded": lambda s: s[1] <= ROUND_LIMIT,
        "RepeatBounded": lambda s: s[3] <= REPEAT_LIMIT,
        "DoneClean": lambda s: s[0] != "done" or s[2] == 0,
        "DoneMeansGreen": lambda s: s[0] != "done" or s[4] == 0,
    }


def explore(successors_fn=None, max_round: int | None = None) -> tuple[int, int, list]:
    """BFS 全量穷举；返回（可达状态数, 转移边数, 违例清单）。

    ``max_round`` 仅用于反向探针：越界状态登记后由不变量判定，但不入队扩展，
    保证被污染的转移关系依然可穷举。
    """
    step = successors if successors_fn is None else successors_fn
    start = ("audit", 0, 1, 0, 0)
    seen = {start}
    queue = deque([start])
    edges = 0
    violations: list[tuple[str, tuple]] = []

    def judge(state: tuple) -> None:
        for name, check in _invariants().items():
            if not check(state) and (name, state) not in violations:
                violations.append((name, state))

    while queue:
        state = queue.popleft()
        judge(state)
        for nxt in step(state):
            edges += 1
            judge(nxt)                      # 越界态也要判定（探针依赖这一点）
            if nxt in seen:
                continue
            seen.add(nxt)
            if max_round is not None and nxt[1] > max_round:
                continue                    # 越界态只登记、不扩展
            queue.append(nxt)
    return len(seen), edges, violations


def _reachable_states() -> set[tuple]:
    start = ("audit", 0, 1, 0, 0)
    seen = {start}
    queue = deque([start])
    while queue:
        for nxt in successors(queue.popleft()):
            if nxt not in seen:
                seen.add(nxt)
                queue.append(nxt)
    return seen


def _has_cycle(step_fn) -> list[tuple] | None:
    """DFS 三色检测自动子图是否有环；返回一个环或 None。"""
    start = ("audit", 0, 1, 0, 0)
    colour: dict[tuple, int] = {}
    stack: list[tuple] = []

    def dfs(state: tuple) -> list[tuple] | None:
        colour[state] = 1
        stack.append(state)
        for nxt in step_fn(state):
            c = colour.get(nxt, 0)
            if c == 1:
                return stack[stack.index(nxt):] + [nxt]
            if c == 0:
                found = dfs(nxt)
                if found:
                    return found
        stack.pop()
        colour[state] = 2
        return None

    return dfs(start)


def longest_auto_path() -> int:
    """不升级人工时，自动路径的最长步数（图已证无环 ⇒ 记忆化 DFS 收敛）。"""
    memo: dict[tuple, int] = {}

    def depth(state: tuple) -> int:
        if state in memo:
            return memo[state]
        memo[state] = 0                      # 占位即防环（无环性已由 self_test 证明）
        succ = auto_successors(state)
        memo[state] = (max((depth(n) for n in succ), default=-1)) + 1
        return memo[state]

    return max(depth(s) for s in _reachable_states())


def probe_no_round_guard() -> list[tuple[str, tuple]]:
    """反向探针：去掉轮次守卫（允许越界），必须抓到 RoundBounded/TypeOK。"""
    def bad(state: tuple) -> list[tuple]:
        return _auto_moves(state, guard_round=False)

    _, _, violations = explore(successors_fn=bad, max_round=ROUND_LIMIT)
    return violations


def probe_counter_reset() -> list[tuple]:
    """反向探针：计数器被重置（预算永久失效），自动子图必须出现环。"""
    def bad(state: tuple) -> list[tuple]:
        return _auto_moves(state, reset_counters=True)

    return _has_cycle(bad) or []


def cycle_probe(guard: bool = True) -> dict:
    """跨周期计数器的独立穷举：证明「升级→重置」不能无限套娃（H3）。

    抽象状态 (cycles, terminal)：
      run      非终态（可推进/修复）
      terminal done/escalated（唯一能开新周期的相位）
    转移：run→terminal（任意次）、terminal→run（cycles+1，受上限约束）。
    上限缺省为 CYCLE_LIMIT；传入 None 即「守卫被移除」的反例注入。
    """
    limit = CYCLE_LIMIT if guard else None
    cap = CYCLE_LIMIT + 2          # 反例版的截断：越过即登记违例、不再扩展
    start = (0, False)
    seen = {start}
    queue = deque([start])
    violations: list[tuple] = []
    max_cycles = 0
    while queue:
        cycles, terminal = queue.popleft()
        max_cycles = max(max_cycles, cycles)
        if cycles > cap:
            violations.append(("CycleBounded", (cycles, terminal)))
            continue
        # run → terminal（升级/收敛）
        for nxt in [(cycles, True)]:
            if nxt not in seen:
                seen.add(nxt); queue.append(nxt)
        # terminal → run（开新周期/重置）
        if terminal:
            nxt = (cycles + 1, False)
            if limit is not None and nxt[0] > limit:
                continue                # 守卫：超限拒绝
            if nxt not in seen:
                seen.add(nxt); queue.append(nxt)
    return {"states": len(seen), "max_cycles": max_cycles,
            "violations": violations}


def conformance_probe() -> None:
    """规格一致性：TLA/cfg 的守卫常量与本模块、台账三方同源。"""
    from engine.tools import governance as G
    assert (G.ROUND_LIMIT, G.REPEAT_LIMIT) == (ROUND_LIMIT, REPEAT_LIMIT), (
        f"常量漂移：台账 {(G.ROUND_LIMIT, G.REPEAT_LIMIT)} vs "
        f"模型 {(ROUND_LIMIT, REPEAT_LIMIT)}")
    tla = SPEC.read_text(encoding="utf-8")
    assert "round < LIM" in tla, "TLA 缺少轮次守卫 round < LIM"
    assert "repeat < RELIM" in tla, "TLA 缺少重复守卫 repeat < RELIM"
    assert G.CYCLE_LIMIT == CYCLE_LIMIT, (
        f"常量漂移：台账 CYCLE_LIMIT={G.CYCLE_LIMIT} vs 模型 {CYCLE_LIMIT}")
    cfg = CFG.read_text(encoding="utf-8")
    lim = re.search(r"LIM\s*=\s*(\d+)", cfg)
    relim = re.search(r"RELIM\s*=\s*(\d+)", cfg)
    assert lim and relim, "cfg 缺少 LIM/RELIM 赋值"
    assert (int(lim.group(1)), int(relim.group(1))) == (ROUND_LIMIT, REPEAT_LIMIT), (
        f"cfg 常量漂移：LIM={lim.group(1)} RELIM={relim.group(1)} "
        f"!= {(ROUND_LIMIT, REPEAT_LIMIT)}")
    # 台账数据的 max_cycles 必须与常量同源（防手改放大）
    ledger_doc = G.load()
    assert ledger_doc.get("max_cycles") == CYCLE_LIMIT, (
        f"台账 max_cycles={ledger_doc.get('max_cycles')!r} 与常量 {CYCLE_LIMIT} 不一致")
    # 闭集审计基线：结构合法、与台账 basis_version 同源（R5 的机器背书）
    basis = G.load_basis()
    assert not G.basis_problems(basis), G.basis_problems(basis)
    assert ledger_doc.get("basis_version") == basis.get("version"), (
        f"台账 basis_version={ledger_doc.get('basis_version')!r} 与基线 "
        f"{basis.get('version')!r} 不同源")


def self_test() -> int:
    conformance_probe()

    states, edges, violations = explore()
    assert not violations, f"不变量被违反：{violations[:3]}"
    assert states >= 24, f"可达状态数异常偏少：{states}"
    assert edges >= states, "转移边数不应少于状态数"

    seen_states = _reachable_states()
    assert any(s[0] == "done" and s[4] == 0 for s in seen_states), "模型无法到达绿色收敛终态"
    assert any(s[0] == "escalated" for s in seen_states), "人工升级出口不可达"

    cycle = _has_cycle(auto_successors)
    assert cycle is None, f"自动转移子图存在环（可无限循环）：{cycle}"

    depth = longest_auto_path()
    # 结构性上界：每周期至多 (LIM+1) 次带预算的自动推进，跨 (RELIM+1) 个周期。
    bound = ((ROUND_LIMIT + 1) * 2 + 1) * (REPEAT_LIMIT + 1)
    assert depth <= bound, f"自动路径长度 {depth} 超出预算上界 {bound}，防循环失效"

    # 反向探针 1：去掉轮次守卫 → 必须被抓
    v1 = probe_no_round_guard()
    caught1 = {name for name, _ in v1}
    assert caught1 & {"RoundBounded", "TypeOK"}, (
        f"去掉轮次守卫后未被识别：{caught1}")

    # 反向探针 2：计数器被重置 → 自动子图必须出现环
    cyc = probe_counter_reset()
    assert cyc, "计数器归零注入后未检出环，无环性判据形同虚设"

    print(f"[OK] 治理闭环收敛穷举通过（可达状态 {states}，转移边 {edges}，"
          f"自动路径上界 {depth}，无环）")
    print(f"[OK] 反向探针：去步数守卫命中 {sorted(caught1)}；"
          f"计数器归零检出环长度 {len(cyc)}")

    # 跨周期计数器穷举（H3）：安全版有界；去掉上限的反例版必须越界
    good = cycle_probe()
    assert not good["violations"], good
    assert good["max_cycles"] == CYCLE_LIMIT, good
    bad = cycle_probe(guard=False)
    assert any(name == "CycleBounded" for name, _ in bad["violations"]), (
        "去掉跨周期上限后未检出越界，cycle_probe 形同虚设")
    print(f"[OK] 跨周期穷举通过（状态 {good['states']}，上限 "
          f"{good['max_cycles']}；去上限探针检出违例）")
    return 0


def tlc_check(jar: Path) -> dict:
    """TLC 正向复核并与 BFS 穷举交叉对账（规格漂移即失败）。"""
    from engine.verification import tlc
    res = tlc.run_tlc(jar, SPEC, CFG, ROOT / "runtime" / "scratch_tlc" / "gov_positive")
    assert res["ok"], f"TLC 未通过治理闭环规格：\n{res['out'][-800:]}"
    states, _edges, violations = explore()
    assert not violations, f"BFS 穷举发现违例：{violations[:3]}"
    assert res["distinct"] == states, (
        f"TLC 可达状态 {res['distinct']} 与 BFS 穷举 {states} 不一致（规格漂移）")
    res["bfs_states"] = states
    return res


def tlc_negative_probe(jar: Path) -> None:
    """反向用例：注入恒假不变量（done 却仍有未闭 gap），TLC 必须拦截。"""
    import shutil
    from engine.verification import tlc

    scratch = ROOT / "runtime" / "scratch_tlc" / "gov_negative"
    if scratch.exists():
        shutil.rmtree(scratch)
    scratch.mkdir(parents=True)
    anchor = r'DoneClean == phase # "done" \/ gap = 0'
    tla = SPEC.read_text(encoding="utf-8")
    assert anchor in tla
    (scratch / SPEC.name).write_text(tla.replace(
        anchor, anchor + '\n\nBogus == phase = "done" /\\ gap = 1'),
        encoding="utf-8")
    cfg = CFG.read_text(encoding="utf-8")
    assert "    DoneClean" in cfg
    (scratch / CFG.name).write_text(cfg.replace(
        "    DoneClean", "    DoneClean\n    Bogus"), encoding="utf-8")
    res = tlc.run_tlc(jar, scratch / SPEC.name, scratch / CFG.name, scratch)
    assert res["code"] != 0 and "violated" in res["out"].lower(), (
        f"注入恒假不变量后 TLC 未拦截，反向用例失效：\n{res['out'][-800:]}")


def formal_self_test() -> int:
    """TLC 正反两例（需 tla2tools.jar，与 formal_tlc 同口径）。"""
    from engine.verification import tlc

    jar = tlc.find_jar()
    assert jar, "缺少 tla2tools.jar：设置 TLA2TOOLS_JAR 或运行 " \
                "`python -m engine.verification.tlc fetch`"
    res = tlc_check(jar)
    print(f"[OK] 治理闭环 TLC 正向通过：distinct={res['distinct']} "
          f"== BFS states={res['bfs_states']}（generated={res['generated']}）")
    tlc_negative_probe(jar)
    print("[OK] 治理闭环 TLC 反向拦截：注入恒假不变量被拒（门禁非橡皮章）")
    return 0


if __name__ == "__main__":
    import sys

    raise SystemExit(formal_self_test() if len(sys.argv) > 1
                     and sys.argv[1] == "formal" else self_test())
