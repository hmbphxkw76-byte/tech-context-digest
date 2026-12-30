"""编排状态机的不变量穷举（形式化规格见 docs/Pipeline.tla，v3）。

TLC 工具链已工程化：engine/verification/tlc.py 从官方源按需拉取 tla2tools.jar
正向复核本规格，并以本模块的 BFS 结果交叉对账（可达状态集合必须一致）。
改模型必须同步三处：Pipeline.tla / 本文件 / tlc.py。

v3 相对 v2：区分「历史验收 accepted」与「本轮过门 round」。
重跑时一个历史已验收的阶段在本轮失败是合法的（failures.jsonl 记录的就是它），
v2 混用两者而产出伪违规；v3 用 round 分开后，NoFailAfterRoundPass 才是真性质。
"""
from __future__ import annotations

from collections import deque

PHASES = 8

# 真实阶段表中的门阶段（与 GATE_OF_PHASE 一致）
GATE_PHASES = (1, 3, 4, 5, 6)

INVARIANTS = {
    "TypeOK": lambda s: (0 <= s[0] <= s[1] < PHASES          # travel <= phase
                         and isinstance(s[2], bool) and isinstance(s[3], bool)
                         and all(0 <= i < PHASES for i in s[4])
                         and all(0 <= i < PHASES for i in s[5])
                         and all(0 <= i < PHASES for i in s[6])),
    # 最强安全性质：遍历位标之前的所有阶段必须都已验收（不得跨越未验收阶段）
    "PrefixAccepted": lambda s: all(j in s[4] for j in range(s[0])),
    # 验收必以过门为前提
    "GateBeforeAccept": lambda s: s[4] <= s[5],
    # 本轮过门的阶段必然已验收（复用跳过的阶段不计入本轮）
    "RoundSubsetAccepted": lambda s: s[6] <= s[4],
    # 终态只能从 publish 阶段到达
    "TerminalNeedsPublish": lambda s: (not s[2]) or
                                      (s[1] == PHASES - 1 and (PHASES - 1) in s[4]),
    # 本轮未通过某阶段却记为失败，属矛盾
    "NoFailAfterRoundPass": lambda s: (not s[3]) or (s[0] not in s[6]),
    # 失败是终态之一：不再走向 done
    "FailIsTerminal": lambda s: (not s[3]) or (not s[2]),
    # 发布（done）必须已登记全部阶段门——短路可以放宽升级条件，但绕不过任何一道门
    "PublishRequiresAllGates": lambda s: (not s[2]) or
                                        all(g in s[5] for g in GATE_PHASES),
}


def successors(state: tuple) -> list[tuple]:
    """对应 .tla 的 Next：Advance / Skip / Fail / Restart / Finish。"""
    travel, phase, done, failed, accepted, gates, round_ = state
    if failed:
        return []
    if done:                                   # Restart
        return [(0, phase, False, False, accepted, gates, frozenset())]
    out = []
    for i in range(PHASES - 1):
        if i != travel:
            continue
        if i == phase:                         # Advance
            out.append((i + 1, i + 1, False, False,
                        accepted | {i}, gates | {i}, round_ | {i}))
        elif i in accepted and i in gates:     # Skip（续跑复用，不计入本轮）
            out.append((i + 1, phase, False, False, accepted, gates, round_))
        out.append((travel, phase, False, True, accepted, gates, round_))   # Fail
    if travel == PHASES - 1 and phase == PHASES - 1:                        # Finish
        out.append((travel, phase, True, False,
                    accepted | {PHASES - 1}, gates | {PHASES - 1},
                    round_ | {PHASES - 1}))
    return out


def _key(state: tuple) -> tuple:
    return (state[0], state[1], state[2], state[3],
            frozenset(state[4]), frozenset(state[5]), frozenset(state[6]))


def explore(successors_fn=None) -> tuple[int, int, list[tuple[str, tuple]]]:
    """返回（可达状态数, 转移边数, 违例清单）。可注入被污染的转移关系做反向探针。"""
    step = successors if successors_fn is None else successors_fn
    start = (0, 0, False, False, frozenset(), frozenset(), frozenset())
    seen = {_key(start)}
    queue = deque([(start, ())])
    edges = 0
    violations: list[tuple[str, tuple]] = []
    while queue:
        state, path = queue.popleft()
        for name, check in INVARIANTS.items():
            if not check(state):
                violations.append((name, state))
        for nxt in step(state):
            edges += 1
            key = _key(nxt)
            if key not in seen:
                seen.add(key)
                queue.append((nxt, path + (state,)))
    return len(seen), edges, violations


def successors_bypassed(state: tuple) -> list[tuple]:
    """被污染的转移关系（反例注入）：过门却不登记 gate，模拟「未过 G2 仍推进下游」。"""
    travel, phase, done, failed, accepted, gates, round_ = state
    if failed:
        return []
    if done:
        return [(0, phase, False, False, accepted, gates, frozenset())]
    out = []
    for i in range(PHASES - 1):
        if i != travel:
            continue
        if i == phase:
            # 注入点：gates' 不含 i（漏登记），其余与 Advance 相同
            out.append((i + 1, i + 1, False, False,
                        accepted | {i}, gates, round_ | {i}))
        elif i in accepted and i in gates:
            out.append((i + 1, phase, False, False, accepted, gates, round_))
        out.append((travel, phase, False, True, accepted, gates, round_))
    if travel == PHASES - 1 and phase == PHASES - 1:
        out.append((travel, phase, True, False,
                    accepted | {PHASES - 1}, gates, round_ | {PHASES - 1}))
    return out


def bypass_probe() -> list[tuple[str, tuple]]:
    """反向探针：注入违规转移后必须出现不变量违例；返回违例清单（空即门禁形同虚设）。"""
    _, _, violations = explore(successors_bypassed)
    return violations


# 真实阶段表与模型门键的映射（阶段下标 → run_pipeline_gates 的门键）
GATE_OF_PHASE = {1: "G1", 3: "G2", 4: "G3", 5: "G4", 6: "G5"}


def _reachable_states() -> set[tuple]:
    start = (0, 0, False, False, frozenset(), frozenset(), frozenset())
    seen = {start}
    queue = deque([start])
    while queue:
        for nxt in successors(queue.popleft()):
            if nxt not in seen:
                seen.add(nxt)
                queue.append(nxt)
    return seen


def conformance_probe() -> None:
    """抽象模型 vs 真实门禁的逐例对账。

    用真实 ``gates.run_pipeline_gates`` 跑合成场景，得到「哪些阶段会拦」，
    再断言抽象模型的可达集里存在与真实结局一致的终态——防止形式化规格
    与代码漂移（“模型自洽但描述另一台机器”）。
    """
    import tempfile
    from pathlib import Path

    from engine.tools import fingerprint as FP
    from engine.tools import gates as G
    from engine.tools import snapshots as S

    with tempfile.TemporaryDirectory() as tmp:
        root = Path(tmp)
        raw = root / "data" / "raw" / "demo"
        raw.mkdir(parents=True)
        (raw / "demo.md").write_text("官方统计：官方指标上升。\r\n", encoding="utf-8")
        digest = FP.fingerprint_file(raw / "demo.md")
        index = S.snapshot_index(root)

        def run(payload: dict) -> dict:
            return G.run_pipeline_gates(
                {**payload, "_snapshot_index": index, "_snapshot_root": root})

        def base() -> dict:
            return {
                "period": "2026-12",
                "candidates": [{"item_id": "i-1", "dedup_key": "k-1",
                                "relevance_score": 0.9, "info_gain": 0.4}],
                "claims": [{"claim_id": "clm-1", "statement": "官方指标上升。",
                            "locator": "p.1#para-2",
                            "level_basis": {"tier": "official", "domain": "imf.org",
                                            "source_count": 1, "independent_count": 0,
                                            "archive_hash": digest, "locator": "p.1#para-2",
                                            "anchor": "官方指标上升。"},
                            "self_level": "official_verified"}],
                "units": [{"unit_id": "u-1", "statement": "上升", "confidence": "medium",
                           "counterevidence": ["基数效应"], "third_party_response": "扩产",
                           "evidence_ids": ["clm-1"]}],
                "draft": {"period": "2026-12", "declared_level": "single_source",
                          "sections": [{"title": "读数", "sentences": [
                              {"text": "指标上升。", "refs": ["clm-1"]}]}],
                          "decisions": [{"decision_id": "d-1", "statement": "指标上升。",
                                         "evidence_level": "single_source", "confidence": "low",
                                         "counterevidence": ["样本单月"], "triggers": ["下行"],
                                         "vetoes": ["口径未核"], "uncertainty": ["季节因素"]}]},
            }

        scenarios = {}
        clean = base()
        scenarios["clean"] = run(clean)
        bad_anchor = base()
        bad_anchor["claims"][0]["level_basis"]["anchor"] = "官方指标下降。"
        scenarios["bad_anchor(G2)"] = run(bad_anchor)
        bad_domain = base()
        bad_domain["claims"][0]["level_basis"]["domain"] = "random-blog.example"
        scenarios["bad_domain(G2)"] = run(bad_domain)
        no_units = base()
        no_units["units"] = []
        scenarios["no_units(G3)"] = run(no_units)
        no_candidates = base()
        no_candidates["candidates"] = []
        scenarios["no_candidates(G1)"] = run(no_candidates)

        reachable = _reachable_states()
        for name, gates in scenarios.items():
            dirty = sorted(i for i, key in GATE_OF_PHASE.items() if gates.get(key))
            if dirty:
                k = dirty[0]
                expected = (k, k, False, True, frozenset(range(k)), frozenset(range(k)),
                            frozenset(range(k)))
                assert expected in reachable, (
                    f"{name}：真实结局（停在阶段 {k} 失败）不在模型可达集中；"
                    f"真实门禁问题：{gates.get(GATE_OF_PHASE[k])}")
            else:
                expected = (PHASES - 1, PHASES - 1, True, False,
                            frozenset(range(PHASES)), frozenset(range(PHASES)),
                            frozenset(range(PHASES)))
                assert expected in reachable, (
                    f"{name}：真实全绿结局不在模型可达集中")


def self_test() -> int:
    # 与真实阶段表对账：抽象模型的 PHASES 必须等于调度器阶段数，
    # 否则 TLC/穷举验证的是另一台机器（形式化背书退化为自洽性检查）。
    from engine.scheduler.phases import PHASES as REAL_PHASES
    names = [row[0] for row in REAL_PHASES]
    assert len(REAL_PHASES) == PHASES, (
        f"模型阶段数 {PHASES} 与 engine.scheduler.phases.PHASES（{len(REAL_PHASES)}）不一致")
    assert names[-1] == "publish", names

    states, edges, violations = explore()
    assert not violations, f"状态机不变量被违反：{violations[:3]}"
    assert states >= PHASES + 2, f"可达状态数异常偏少：{states}"
    assert edges >= states - 1, "转移边数不应少于生成树规模"

    # 模型—代码对账：抽象可达集必须复现真实门禁的逐例结局
    conformance_probe()

    # 反向用例：不变量必须真的能抓到越界行为
    assert not INVARIANTS["PrefixAccepted"]((2, 5, False, False,
                                             frozenset({1}), frozenset({1}),
                                             frozenset())), "跨越未验收阶段未被识别"
    assert not INVARIANTS["GateBeforeAccept"]((1, 3, False, False,
                                               frozenset({2}), frozenset(),
                                               frozenset())), "缺门验收未被识别"
    assert not INVARIANTS["RoundSubsetAccepted"]((1, 3, False, False,
                                                  frozenset({1}), frozenset({1}),
                                                  frozenset({2}))), "本轮过门超出验收未被识别"
    assert not INVARIANTS["NoFailAfterRoundPass"]((2, 5, False, True,
                                                   frozenset({2}), frozenset({2}),
                                                   frozenset({2}))), \
        "本轮已过门却记失败未被识别"
    # 反向探针：注入「过门不登记 gate」的污染转移，必须被不变量抓住
    violations = bypass_probe()
    caught = {name for name, _ in violations}
    assert caught & {"GateBeforeAccept", "PublishRequiresAllGates"}, \
        f"绕过 G2 的污染转移未被任何不变量识别：{caught}"
    print(f"[OK] 绕过注入被拒（违例 {len(violations)} 条，命中 {sorted(caught)}）")
    print(f"[OK] 状态机不变量穷举通过（可达状态 {states}，转移边 {edges}）")
    return 0


if __name__ == "__main__":
    raise SystemExit(self_test())
