"""治理闭环（必治）的状态台账与收敛判定——防无限循环的确定性层。

出处：AGENTS.md「治理评审与闭环」表（必治）、「必治有界收敛」条款，
`.planning/skills/tcd-dispatch/SKILL.md` 闭环模式与收敛保证，
`engine/docs/rebuild-blueprint.md` §12.1/§21。

设计目标（可证明收敛，而非靠规程自觉）：

**预算单位 = 自动推进步数**。每一次真正推进闭环的动作都消耗一步：
  - `record_fix`（一次修复动作）→ +1
  - `record_verify(False)`（一次失败的校验，无论成因）→ +1
达 `ROUND_LIMIT` 后两类动作一律拒绝。审计本身（`begin_round`/`record_audit`）
不消耗预算——它必须发生在每次修复之前，否则无法判定；但「只审计不推进」
不会造成循环（模型中 audit 必有后继 ToFix/AuditCheck，流程不会停在审计）。

五条硬约束：
  1. **轮次预算**：达上限即拒推——**无条件**生效；「没有未闭 gap 但门禁仍红」
     的口径冲突同样消耗预算并最终升级，不允许原地空转。
  2. **重复升级**：同一 ``gap_id`` **累计**出现满 `REPEAT_LIMIT` 次即升级。
  3. **真回归守卫**：只有**机器门禁由绿转红**（上次校验绿、本次出现 FAIL 项）才算回归，
     禁止自动续修；审计**首次发现**的新 gap 是既有欠账而非回归，允许在预算内自动修。
     （旧口径把任何新发现当回归，导致每轮必升级人工、永远无法闭合。）
  4. **终态冻结**：``accepted_boundary`` 与 ``escalated`` 不被自动重开；
     人工如需重开走显式 ``reopen_gap``（留痕），冻结不等于死锁。
  5. **基线终态**：审计面是**闭集**（``engine/run_log/audit_basis.json`` 登记的维度）；
     ``basis_version`` 未变时 ``done`` 即终态，``begin_cycle``/``reset_session`` 拒绝重开——
     想再查更深一层，必须先扩大基线（架构变更，人工裁定并 bump version）。

`reset_session` 只在终态（done/escalated）可用——它是人工续跑入口，
不是绕过预算的后门（防止「重置即无限」）。

gap_id 必须是**稳定标识**（维度:对象:短 slug），不得含行号或措辞原文；
其**维度前缀**必须在审计基线内，否则该发现归入 backlog 而非闭环台账。

形式化：`engine/docs/Governance.tla`（状态 (phase, round, gap, repeat, red)，
每次自动推进 +1）；穷举与反向探针：`engine/verification/governance_model.py`。
"""
from __future__ import annotations

import json
import os
import tempfile
from pathlib import Path

# engine/tools/governance.py → parents[0]=tools, [1]=engine, [2]=仓库根
ROOT = Path(__file__).resolve().parents[2]
STATE_PATH = ROOT / "engine" / "run_log" / "governance_gaps.json"
BASIS_PATH = ROOT / "engine" / "run_log" / "audit_basis.json"
SCHEMA = 3

# 收敛硬约束（确定性常量；改动属架构变更，须三处同步并复验）
# ROUND_LIMIT 是**自动推进步数**上限：一次典型「修复 + 校验」消耗 2 步，
# 故 8 步约等于 4 次完整修复尝试。与 Governance.tla 的 LIM、Governance.cfg 严格同值。
ROUND_LIMIT = 8
REPEAT_LIMIT = 2
# 跨周期总上限：防止「升级→重置」零成本无限套娃（每次 begin_cycle/reset_session +1）
# 2027-01-01 经人工裁定由 3 上调至 6；2027-01-02 经人工裁定由 6 上调至 8；
# 2027-01-02 经人工裁定由 8 上调至 10（为 E/F/G-B 三条专项入账闭环留出跨周期额度）；
# 2027-01-02 经人工裁定（用户选项 A）由 10 上调至 13（「必治循环 3 次」专项：第 10–12 周期）；
# 2027-01-02 经人工裁定（用户选项 A 延续）由 13 上调至 15（R3 双触发多耗 2 格 reset，预留 1 格余量）；
# 2027-01-02 经人工裁定由 15 上调至 20（承载「审计基线下沉到检查项级」专项复核周期，留 4 格余量）。
CYCLE_LIMIT = 20

GAP_STATUSES = ("open", "fixing", "fixed", "verified", "closed",
                "accepted_boundary", "escalated")
PHASES = ("idle", "audit", "fix", "verify", "done", "escalated")
FROZEN_STATUSES = ("accepted_boundary", "escalated")


class BudgetExhausted(RuntimeError):
    """自动推进步数耗尽——必须停止并升级人工。"""


class FrozenGap(RuntimeError):
    """试图自动重开已冻结（接受边界/已升级/已关闭）的 gap。"""


class InconsistentState(RuntimeError):
    """状态自相矛盾（如 verify 通过却仍有未闭 gap、非审计后直接修复）。"""


class EscalationRequired(RuntimeError):
    """存在必须人工处置的升级原因时，禁止继续自动推进。"""


class CycleLimitExhausted(RuntimeError):
    """跨周期次数耗尽——「升级→重置」不能无限套娃。"""


class ScopeUnchanged(RuntimeError):
    """基线未变却要求重开已收敛周期——闭合是终态，扩基线才是唯一出口。"""


class UnknownScope(RuntimeError):
    """gap 维度不在审计基线内——应入 backlog 或先扩大基线。"""


CONVERGED = "converged"
ESCALATE = "escalate"
CONTINUE = "continue"
AUDIT = "audit"


def _basis_version() -> str | None:
    try:
        return load_basis().get("version")
    except Exception:  # 基线尚未建立（骨架期）——台账允许缺省，validate 会要求补上
        return None


def new_state() -> dict:
    return {
        "schema": SCHEMA,
        "round_limit": ROUND_LIMIT,
        "repeat_limit": REPEAT_LIMIT,
        "session": {"phase": "idle", "round": 0, "last_verify": "unknown",
                     "cycles": 0, "last_red_items": [], "done_basis": None,
                     "scope_change": None, "regression_log": []},
        "max_cycles": CYCLE_LIMIT,
        "basis_version": _basis_version(),
        "gaps": [],
        "history": [],
    }


def load(path: Path | None = None) -> dict:
    p = path or STATE_PATH
    if not p.is_file():
        return new_state()
    doc = json.loads(p.read_text(encoding="utf-8"))
    if doc.get("schema") != SCHEMA:
        raise ValueError(f"治理台账 schema 不符：{doc.get('schema')!r} != {SCHEMA}")
    return doc


def save(doc: dict, path: Path | None = None) -> Path:
    """原子落盘（临时文件 + os.replace）：并发下也不会留下半截 JSON。"""
    p = path or STATE_PATH
    p.parent.mkdir(parents=True, exist_ok=True)
    fd, tmp_name = tempfile.mkstemp(dir=str(p.parent), prefix=p.name + ".", suffix=".tmp")
    try:
        with os.fdopen(fd, "w", encoding="utf-8") as fh:
            fh.write(json.dumps(doc, ensure_ascii=False, indent=2) + "\n")
        os.replace(tmp_name, p)
    except BaseException:
        if os.path.exists(tmp_name):
            os.unlink(tmp_name)
        raise
    return p


def load_basis(path: Path | None = None) -> dict:
    """读取检查项级闭集审计基线（gap 的 check_id 唯一登记处）。"""
    p = path or BASIS_PATH
    if not p.is_file():
        raise FileNotFoundError(f"审计基线缺失：{p}")
    doc = json.loads(p.read_text(encoding="utf-8"))
    if doc.get("schema") != 2:
        raise ValueError(f"审计基线 schema 不符：{doc.get('schema')!r} != 2")
    return doc


def _iter_checks(doc: dict):
    for d in doc.get("dimensions", []):
        if not isinstance(d, dict):
            continue
        for c in d.get("checks", []):
            yield d, c


def basis_problems(basis: dict | None = None) -> list[str]:
    """基线结构合法性：维度与检查项的 id 齐备、唯一、有判定方式。"""
    doc = basis if basis is not None else load_basis()
    problems: list[str] = []
    dims: list[str] = []
    checks: list[str] = []
    for i, d in enumerate(doc.get("dimensions", [])):
        if not isinstance(d, dict):
            problems.append(f"第 {i} 条维度不是对象：{d!r}")
            continue
        did = d.get("id")
        if not str(did or "").strip():
            problems.append(f"第 {i} 条维度缺 id")
        elif did in dims:
            problems.append(f"维度 id 重复：{did}")
        else:
            dims.append(did)
        for key in ("title", "verifier"):
            if not str(d.get(key, "")).strip():
                problems.append(f"{did or '(无名)'} 缺 {key}")
        dim_checks = d.get("checks", [])
        if not dim_checks:
            problems.append(f"{did or '(无名)'} 未登记任何检查项（无法充当闭集边界）")
        for c in dim_checks:
            if not isinstance(c, dict):
                problems.append(f"{did}: 检查项不是对象：{c!r}")
                continue
            cid = c.get("check_id")
            if not str(cid or "").strip():
                problems.append(f"{did}: 检查项缺 check_id")
            elif cid in checks:
                problems.append(f"check_id 重复：{cid}")
            else:
                checks.append(cid)
                if dimension_of(str(cid)) != did:
                    problems.append(
                        f"{cid} 的前缀维度与所属维度 {did} 不一致")
            for key in ("question", "verifier"):
                if not str(c.get(key, "")).strip():
                    problems.append(f"{cid or '(无名)'} 缺 {key}")
    if not dims:
        problems.append("基线未登记任何维度")
    if not checks:
        problems.append("基线未登记任何检查项")
    return problems


def basis_dimensions(basis: dict | None = None) -> set[str]:
    basis = basis if basis is not None else load_basis()
    return {d["id"] for d in basis.get("dimensions", [])
            if isinstance(d, dict) and d.get("id")}


def check_ids(basis: dict | None = None) -> set[str]:
    """全部已登记检查项 id——record_audit 的白名单。"""
    basis = basis if basis is not None else load_basis()
    return {c["check_id"] for _d, c in _iter_checks(basis)
            if isinstance(c, dict) and c.get("check_id")}


# 历史命名归一：部分早期 gap 用 engine:verify，基线统一登记为 engine:verification。
DIMENSION_ALIASES = {"engine:verify": "engine:verification"}


def dimension_of(gap_id: str) -> str:
    """gap_id 的维度前缀（稳定标识的前两段，经历史别名归一）。"""
    parts = str(gap_id).split(":")
    dim = ":".join(parts[:2]) if len(parts) >= 2 else str(gap_id)
    return DIMENSION_ALIASES.get(dim, dim)


def _is_int(v: object) -> bool:
    return isinstance(v, int) and not isinstance(v, bool)


def validate(doc: dict) -> list[str]:
    """结构合法性：字段齐备、枚举合法、取值类型严格（供 verify 与写入前自检）。"""
    problems: list[str] = []
    if doc.get("schema") != SCHEMA:
        problems.append(f"schema 非法：{doc.get('schema')!r}")
    for key, minimum in (("round_limit", 1), ("repeat_limit", 1)):
        val = doc.get(key)
        if not _is_int(val) or val < minimum:
            problems.append(f"{key} 非法（须为正整数）：{val!r}")
    sess = doc.get("session", {})
    if sess.get("phase") not in PHASES:
        problems.append(f"session.phase 非法：{sess.get('phase')!r}")
    if not _is_int(sess.get("round")) or sess["round"] < 0:
        problems.append(f"session.round 非法：{sess.get('round')!r}")
    if not _is_int(sess.get("cycles")) or sess["cycles"] < 0:
        problems.append(f"session.cycles 非法：{sess.get('cycles')!r}")
    max_cycles = doc.get("max_cycles")
    if not _is_int(max_cycles) or max_cycles < 1:
        problems.append(f"max_cycles 非法（须为正整数）：{max_cycles!r}")
    if not isinstance(sess.get("last_red_items", []), list):
        problems.append("session.last_red_items 须为列表")
    # 闭集审计基线：台账声明必须与基线文件同源，gap 维度须在基线内
    try:
        basis = load_basis()
    except Exception as exc:  # noqa: BLE001 - 基线不可读必须如实报出
        problems.append(f"审计基线不可读：{type(exc).__name__}: {exc}")
    else:
        bv = doc.get("basis_version")
        if bv is None:
            problems.append("台账缺 basis_version（闭集审计基线版本）")
        elif bv != basis.get("version"):
            problems.append(
                f"台账 basis_version={bv!r} 与基线 {basis.get('version')!r} 不一致："
                f"提限/扩基线后未同步")
        known = check_ids(basis)
        for g in doc.get("gaps", []):
            cid = g.get("check_id")
            if not str(cid or "").strip():
                problems.append(f"{g.get('gap_id')} 缺 check_id（未绑定登记检查项）")
            elif cid not in known:
                problems.append(
                    f"{g.get('gap_id')} 的 check_id {cid} 不在审计基线内"
                    f"（应入 backlog 或先扩大基线）")
            elif dimension_of(str(cid)) != dimension_of(g.get("gap_id", "")):
                problems.append(
                    f"{g.get('gap_id')} 与 check_id {cid} 的维度前缀不一致")
    seen: set[str] = set()
    for i, g in enumerate(doc.get("gaps", [])):
        gid = g.get("gap_id", "")
        if not gid:
            problems.append(f"第 {i} 条 gap 缺 gap_id")
        elif gid in seen:
            problems.append(f"gap_id 重复：{gid}")
        else:
            seen.add(gid)
        if g.get("status") not in GAP_STATUSES:
            problems.append(f"{gid} status 非法：{g.get('status')!r}")
        if not str(g.get("evidence", "")).strip():
            problems.append(f"{gid} 缺证据定位（file:line）")
        occ = g.get("occurrences", 0)
        if not _is_int(occ) or occ < 1:
            problems.append(f"{gid} occurrences 非法：{occ!r}")
        for key in ("first_round", "last_round"):
            if not _is_int(g.get(key)) or g.get(key, 0) < 0:
                problems.append(f"{gid} {key} 非法：{g.get(key)!r}")
        for key in ("gap_id", "severity", "evidence"):
            if not isinstance(g.get(key), str):
                problems.append(f"{gid or '(无名)'} {key} 须为字符串：{g.get(key)!r}")
        if not isinstance(g.get("was_frozen"), bool):
            problems.append(f"{gid} was_frozen 须为布尔：{g.get('was_frozen')!r}")
    if not isinstance(doc.get("history", []), list):
        problems.append("history 须为列表")
    # 跨字段一致性（防手改出台「自相矛盾但能骗过单点校验」的台账）
    if sess.get("phase") in ("done", "escalated"):
        if any(g["status"] in ("open", "fixing", "fixed") for g in doc.get("gaps", [])):
            problems.append(f"终态不一致：{sess.get('phase')} 仍有未闭项")
        if sess.get("phase") == "done" and sess.get("last_verify") != "ok":
            problems.append("终态不一致：done 但 last_verify 不是 ok")
        if (sess.get("phase") == "done" and doc.get("basis_version")
                and sess.get("done_basis") != doc.get("basis_version")):
            problems.append(
                "终态不一致：done_basis 与当前 basis_version 不同源——"
                "基线已变则需重开周期，未变则不得重开")
    return problems


def gap_by_id(doc: dict, gap_id: str) -> dict | None:
    return next((g for g in doc["gaps"] if g["gap_id"] == gap_id), None)


def open_gaps(doc: dict) -> list[dict]:
    """仍未终局的 gap：open（未动手）/ fixing / fixed（已改但未验证生效）。"""
    return [g for g in doc["gaps"] if g["status"] in ("open", "fixing", "fixed")]


def frozen_ids(doc: dict) -> set[str]:
    """冻结集合：接受边界与已升级项不得被自动重开（R4）。"""
    return {g["gap_id"] for g in doc["gaps"] if g["status"] in FROZEN_STATUSES}


def escalations(doc: dict) -> list[str]:
    """返回升级原因清单；空 = 无需升级。判定顺序即优先级。"""
    reasons: list[str] = []
    sess = doc["session"]

    # 约束 1：步数预算**无条件**生效——「无未闭 gap 但门禁红」也必须人工。
    if sess["round"] >= doc["round_limit"]:
        reasons.append(
            f"自动推进步数耗尽：round={sess['round']} >= limit={doc['round_limit']}，"
            f"必须升级人工（不论是否还有未闭 gap）")

    # 约束 2：同一 gap 累计出现满上限即升级。
    for g in open_gaps(doc):
        if g["occurrences"] >= doc["repeat_limit"]:
            reasons.append(
                f"重复未闭：{g['gap_id']} 累计出现 {g['occurrences']} 次 "
                f"(>= {doc['repeat_limit']})，转人工裁定")

    # 约束 3：回归守卫。
    if sess.get("regressed"):
        reasons.append(
            "回归守卫触发：上一周期已收敛，本轮审计又发现新 gap，"
            "禁止自动续修，须人工裁定是修复引入还是审计口径变化")

    # 口径冲突：没有未闭项却仍不绿，说明审计或机器有一方是错的。
    if (not open_gaps(doc) and sess.get("last_verify") == "fail"
            and sess["phase"] not in ("done", "escalated")):
        reasons.append(
            "口径冲突：审计未发现未闭 gap，但最近一次 verify 仍为 fail——"
            "须人工裁定是审计遗漏还是修复未生效")

    # 约束 4 兜底。
    for g in open_gaps(doc):
        if g.get("was_frozen"):
            reasons.append(
                f"终态冻结被违反：{g['gap_id']} 曾登记 {g.get('frozen_as')}，"
                f"现又以未闭形态出现，须人工处置")
    return reasons


def _non_budget_reasons(doc: dict) -> list[str]:
    """除「步数耗尽」外的升级原因：这些是必须人工裁定的实质问题。"""
    return [r for r in escalations(doc) if "步数耗尽" not in r]


def next_action(doc: dict, verify_ok: bool) -> str:
    """给定本轮 verify 结果，给出下一步动作（converged/escalate/continue/audit）。

    判 converged 必须同时满足：无未闭项、本次校验为绿、且会话已处于 verify/done
    （刚校验过或已收敛）。idle/fix 等「还没校验」的相位一律不判收敛，避免「零步判完成」。
    """
    if escalations(doc):
        return ESCALATE
    if not open_gaps(doc):
        if verify_ok and doc["session"]["phase"] in ("verify", "done"):
            return CONVERGED
        return ESCALATE if not verify_ok else CONTINUE
    if doc["session"]["phase"] in ("idle", "audit", "fix"):
        return AUDIT
    return CONTINUE


def _spend_cycle(doc: dict) -> None:
    """累加跨周期计数；超限即拒绝（人工介入）。"""
    sess = doc["session"]
    cycles = sess.get("cycles", 0) + 1
    if cycles > doc.get("max_cycles", CYCLE_LIMIT):
        raise CycleLimitExhausted(
            f"跨周期次数耗尽（{cycles} > {doc.get('max_cycles', CYCLE_LIMIT)}）："
            f"「升级→重置」不得无限循环，须人工裁定")
    sess["cycles"] = cycles


def _check_reopen_scope(doc: dict, basis_changed: bool, action: str,
                        human_authorized: bool = False) -> None:
    """基线终态（R5）：基线未变的 done 是终态，重开仅限两种显式出口。

    - `basis_changed`：扩大审计基线（架构变更、人工裁定）；
    - `human_authorized`：人工显式唤醒（如「必治」复核）授权的再审计周期。
    二者皆无则拒绝——防的是**自动续跑**，不是人工下发起的执行。
    """
    sess = doc["session"]
    if sess["phase"] != "done" or basis_changed or human_authorized:
        return
    raise ScopeUnchanged(
        f"{action} 被拒：basis_version={doc.get('basis_version')!r} 自上次收敛未变，"
        f"且未声明人工授权。自动续跑被禁（R5）：扩大基线（编辑 audit_basis.json "
        f"并 bump version）或显式人工唤醒后方可重开")


def begin_cycle(doc: dict, basis_changed: bool = False, reason: str = "",
                human_authorized: bool = False) -> dict:
    """终态（done/escalated）后开启**新的治理周期**：步数归零，gaps 与 history 保留。

    跨周期累计受 `CYCLE_LIMIT` 约束——「升级→重置」不得无限套娃。
    从 `done` 重开须满足 R5 的任一出口：基线已扩大，或人工显式授权（reason 留痕）。
    """
    sess = doc["session"]
    if sess["phase"] not in ("done", "escalated"):
        raise ValueError(f"仅终态可开新周期，当前 {sess['phase']}")
    _check_reopen_scope(doc, basis_changed, "begin_cycle", human_authorized)
    _spend_cycle(doc)
    prev = dict(sess)
    sess["phase"] = "idle"
    sess["round"] = 0
    sess["last_verify"] = "unknown"
    sess["prev_cycle"] = prev.get("phase")
    sess["regressed"] = False
    sess["scope_change"] = (
        {"from": prev.get("done_basis"), "to": doc.get("basis_version"),
         "kind": "basis" if basis_changed else "human_review",
         "reason": reason} if (basis_changed or human_authorized) else None)
    sess["last_red_items"] = []
    doc.setdefault("history", []).append(
        {"round": 0, "phase": "cycle", "new": [], "closed": [],
         "note": f"新开治理周期（上一周期 {prev.get('phase')}，"
                 f"round={prev.get('round')}；{('基线已扩大 ' + str(sess['scope_change'])) if basis_changed else ('人工授权复核 ' + str(sess['scope_change'])) if human_authorized else '基线未变'}"})
    return doc


def begin_round(doc: dict) -> dict:
    """开始一轮审计。不消耗预算（审计是每次推进的前提，不算推进）。"""
    sess = doc["session"]
    if sess["phase"] in ("done", "escalated"):
        raise ValueError(f"终态（{sess['phase']}）不可再开轮；请先 begin_cycle 开新周期")
    if sess["phase"] not in ("idle", "audit", "fix"):
        # 允许「周期起点」「校验失败回审计」「修复前重新评估」三种入口；
        # 唯独 verify 阶段不可插审计（那会跳过修复直接验证）。
        raise InconsistentState(
            f"当前 phase={sess['phase']}，begin_round 不可在 verify/done/escalated 调用")
    if sess["round"] >= doc["round_limit"]:
        # 与 gate 统一用 >=：达上限后不允许再开轮；不静默钳制手改的越界值。
        raise BudgetExhausted(
            f"台账 round={sess['round']} 已达上限（limit={doc['round_limit']}）："
            f"先升级人工核实，不得直接开轮")
    if sess["phase"] in ("audit", "fix"):
        # 「再开一轮审计」也是一次自动推进：无论是修复前重评估还是审计自环，
        # 都必须计费，否则 begin_round 自己就能构成零成本死循环（H1）。
        sess["round"] += 1
    sess["phase"] = "audit"
    doc.setdefault("history", []).append(
        {"round": sess["round"], "phase": "audit", "new": [], "closed": [],
         "note": "轮次开始（审计不消耗预算）"})
    return doc


def record_audit(doc: dict, found: list[dict], round_no: int | None = None) -> dict:
    """登记本轮审计发现的 gap；冻结集合（R4）直接跳过，同 id 累计 occurrences。"""
    sess = doc["session"]
    if sess["phase"] != "audit":
        raise InconsistentState(
            f"当前 phase={sess['phase']}，record_audit 只能在 begin_round 后调用")
    rnd = round_no if round_no is not None else sess["round"]
    # 检查项级闭集：gap 必须引用已登记 check_id，否则该发现不入闭环台账（入 backlog）
    known = check_ids()
    for item in found:
        cid = item.get("check_id")
        if not str(cid or "").strip():
            raise UnknownScope(
                f"{item.get('gap_id')} 未携带 check_id：只能引用审计基线登记的检查项"
                f"（新增检查项＝扩基线，属架构变更、人工裁定）")
        if cid not in known:
            raise UnknownScope(
                f"{item.get('gap_id')} 的 check_id {cid} 不在审计基线内："
                f"请写入 engine/docs/governance-backlog.md，或先扩大基线（人工裁定）")
        if dimension_of(str(cid)) != dimension_of(item.get("gap_id", "")):
            raise UnknownScope(
                f"{item.get('gap_id')} 的维度与 check_id {cid} 不一致")
    frozen = frozen_ids(doc)
    new_ids: list[str] = []
    reported = {item["gap_id"] for item in found if item["gap_id"] not in frozen}
    # 只有上一次机器校验为绿，修复才算已确认落地；校验未过时不得关闭（防假收敛）。
    if sess.get("last_verify") == "ok":
        for g in doc["gaps"]:
            if g["status"] == "fixed" and g["gap_id"] not in reported:
                g["status"] = "closed"
                g["last_round"] = rnd
    closed_ids = [g["gap_id"] for g in doc["gaps"]
                  if g["status"] in ("closed", "accepted_boundary")]
    for item in found:
        gid = item["gap_id"]
        if gid in frozen:
            continue
        existing = gap_by_id(doc, gid)
        if existing:
            existing["occurrences"] = existing.get("occurrences", 1) + 1
            existing["last_round"] = rnd
            existing["evidence"] = item.get("evidence", existing["evidence"])
            existing["check_id"] = item["check_id"]
            existing["status"] = "open"
            existing["note"] = item.get("note", existing.get("note", ""))
        else:
            doc["gaps"].append({
                "gap_id": gid, "check_id": item["check_id"],
                "severity": item.get("severity", "P2"),
                "status": "open", "occurrences": 1,
                "first_round": rnd, "last_round": rnd,
                "evidence": item.get("evidence", ""),
                "note": item.get("note", ""), "was_frozen": False, "frozen_as": None,
            })
            new_ids.append(gid)

    sess = doc["session"]
    # 首次发现的新 gap 是既有欠账，不是回归——回归只由机器门禁绿→红判定（见 record_verify）。
    # 与形式化模型的 ToFix / AuditCheck 一一对应：有未闭项才需修复，否则直接校验。
    sess["phase"] = "fix" if open_gaps(doc) else "verify"
    hist = doc["history"][-1] if doc["history"] else {}
    if hist.get("round") == rnd and hist.get("phase") == "audit":
        hist["new"] = sorted(set(hist.get("new", [])) | set(new_ids))
        hist["closed"] = sorted(set(closed_ids))
    return doc


def record_fix(doc: dict, gap_id: str, note: str = "") -> dict:
    """登记一次修复动作：消耗 1 步预算（对齐形式化模型的 DoFix）。"""
    sess = doc["session"]
    g = gap_by_id(doc, gap_id)
    if g is None:
        raise KeyError(f"未知 gap_id：{gap_id}")
    # 先看对象状态再看会话相位：报错要指向真正的成因（冻结/已关闭优先）。
    if g["status"] in FROZEN_STATUSES:
        raise FrozenGap(f"{gap_id} 已冻结为 {g['status']}，只能经 reopen_gap 重开")
    if g["status"] in ("closed", "verified"):
        raise FrozenGap(f"{gap_id} 处于 {g['status']}，不可自动重开")
    if sess["phase"] != "fix":
        raise InconsistentState(f"当前 phase={sess['phase']}，须先 record_audit 进入 fix")
    # 先硬预算（可预期的停点），再人工升级原因（重复/回归/冲突）
    if sess["round"] >= doc["round_limit"]:
        raise BudgetExhausted(
            f"自动推进步数耗尽（round={sess['round']} >= {doc['round_limit']}）")
    extra = _non_budget_reasons(doc)
    if extra:
        raise EscalationRequired(f"存在必须人工处置的升级原因，禁止自动推进：{extra[0]}")
    sess["round"] += 1
    g["status"] = "fixed"
    g["note"] = note or g.get("note", "")
    sess["phase"] = "verify"
    return doc


def record_fix_many(doc: dict, items: list[tuple[str, str]]) -> dict:
    """批量登记同一批修复：语义等价于逐项 ``record_fix``，**每项各计 1 步**。

    只为减少「审计-修复-校验」的机械往返，不改变预算口径与判定标准；
    批量结束后相位停在 ``fix``，等待一次 ``record_verify``。
    """
    for i, (gap_id, note) in enumerate(items):
        doc = record_fix(doc, gap_id, note)
        if i < len(items) - 1:
            # 后续还要修别的 gap：回到 fix 相位；最后一项保持「待校验」
            doc["session"]["phase"] = "fix"
    return doc


def record_verify(doc: dict, ok: bool, items: dict[str, bool] | None = None) -> dict:
    """登记一次校验：绿且无未闭项 → 收敛；否则消耗 1 步并回审计（对齐 VerifyBack）。

    ``items`` 为本次门禁逐项结果（项名 → 是否通过）。给出时按**项**判定真回归：
    凡「上次为绿、本次转红」的项即回归（R3 新口径）；不给出时退回保守口径
    （无法归因的「红」在由绿转红时同样记回归）。
    """
    sess = doc["session"]
    if sess["phase"] != "verify":
        raise InconsistentState(f"当前 phase={sess['phase']}，须先 record_fix 进入 verify")
    if ok and any(g["status"] != "fixed" for g in open_gaps(doc)):
        # 只有「刚修完待验」的 fixed 项是合法的；未动手的 open 项若被标绿即矛盾。
        raise InconsistentState("verify 通过却仍有未动手修复的未闭 gap：状态矛盾，禁止放行")
    # 校验转绿且已无未闭项时，只有「步数耗尽」可以容忍（预算恰好花在最后一次成功上）；
    # 其他原因（重复/回归/口径冲突）仍必阻涩。
    extra = _non_budget_reasons(doc)
    if extra:
        raise EscalationRequired(f"存在必须人工处置的升级原因，禁止登记校验结果："
                                 f"{extra[0]}")
    prev_red = list(sess.get("last_red_items") or [])
    cur_red = [] if ok else sorted(items or [])
    if items is None:
        newly = (["<unnamed>"] if not ok and sess.get("last_verify") == "ok" else [])
    else:
        newly = [name for name in cur_red if name not in prev_red]
    if newly:
        sess["regressed"] = True
        sess.setdefault("regression_log", []).append(
            {"round": sess["round"], "items": newly})
    sess["last_red_items"] = cur_red
    sess["last_verify"] = "ok" if ok else "fail"
    if not open_gaps(doc):
        sess.pop("prev_cycle", None)
    for g in doc["gaps"]:
        if g["status"] == "fixed" and ok:
            g["status"] = "verified"
    if ok and not open_gaps(doc):
        for g in doc["gaps"]:
            if g["status"] == "verified":
                g["status"] = "closed"
        sess["phase"] = "done"
        sess["regressed"] = False
        sess["done_basis"] = doc.get("basis_version")
        return doc
    # 校验未过（或仍有未闭项）：消耗 1 步预算后回到审计，达上限即停。
    if sess["round"] >= doc["round_limit"]:
        raise BudgetExhausted(
            f"自动推进步数耗尽（round={sess['round']} >= {doc['round_limit']}）："
            f"校验仍未通过，必须升级人工")
    sess["round"] += 1
    sess["phase"] = "audit"
    return doc


def mark_accepted_boundary(doc: dict, gap_id: str, reason: str) -> dict:
    """人工裁定接受边界（冻结，R4）。不清回归信号——边界裁定不能洗掉 R3。"""
    g = gap_by_id(doc, gap_id)
    if g is None:
        raise KeyError(f"未知 gap_id：{gap_id}")
    g["status"] = "accepted_boundary"
    g["was_frozen"] = True
    g["frozen_as"] = "accepted_boundary"
    g["note"] = reason
    return doc


def mark_escalated(doc: dict, gap_id: str, reason: str) -> dict:
    """登记升级人工：gap 转终态，**会话同时转 escalated**（升级即停止自动流程）。"""
    g = gap_by_id(doc, gap_id)
    if g is None:
        raise KeyError(f"未知 gap_id：{gap_id}")
    if g["status"] == "escalated" and doc["session"]["phase"] == "escalated":
        raise FrozenGap("已处于升级终态：重复升级无效；如需重开请先 reset_session"
                        "（受跨周期上限约束）")
    g["status"] = "escalated"
    g["was_frozen"] = True
    g["frozen_as"] = "escalated"
    g["note"] = reason
    doc["session"]["phase"] = "escalated"
    doc.setdefault("history", []).append(
        {"round": doc["session"]["round"], "phase": "escalate", "new": [], "closed": [],
         "note": f"升级人工：{gap_id}（{reason}）"})
    return doc


def reopen_gap(doc: dict, gap_id: str, reason: str) -> dict:
    """人工重开冻结项（唯一的冻结出口）：留痕；不清回归信号。"""
    g = gap_by_id(doc, gap_id)
    if g is None:
        raise KeyError(f"未知 gap_id：{gap_id}")
    if g["status"] not in FROZEN_STATUSES:
        raise ValueError(f"{gap_id} 非冻结态（{g['status']}），无需重开")
    if doc["session"]["phase"] in ("done", "escalated"):
        # 冻结/重开不得成为「升级↔重开」的零成本振荡（H2）：
        # 会话为终态时唯一的续跑入口是受跨周期上限约束的人工重置。
        raise EscalationRequired(
            f"会话处于 {doc['session']['phase']}：重开需先 reset_session/begin_cycle"
            f"（受 CYCLE_LIMIT 约束）")
    g["status"] = "open"
    g["was_frozen"] = False
    g["frozen_as"] = None
    g["note"] = f"人工重开：{reason}"
    if doc["session"]["phase"] in ("escalated",):
        doc["session"]["phase"] = "audit"
    doc.setdefault("history", []).append(
        {"round": doc["session"]["round"], "phase": "reopen", "new": [gap_id],
         "closed": [], "note": f"人工重开冻结项 {gap_id}：{reason}"})
    return doc


def reset_session(doc: dict, reason: str, basis_changed: bool = False,
                  human_authorized: bool = False) -> dict:
    """人工重置（升级后的续跑）。**仅终态可用**——防止「重置即无限」绕过预算。

    从 `done` 重置同样受 R5 约束：须满足「扩基线」或「人工显式授权」任一出口。
    """
    sess = doc["session"]
    if sess["phase"] not in ("done", "escalated"):
        raise ValueError(
            f"仅终态（done/escalated）可重置，当前 {sess['phase']}；"
            f"重置是人工续跑入口，不是绕过预算的后门")
    _check_reopen_scope(doc, basis_changed, "reset_session", human_authorized)
    _spend_cycle(doc)            # 「升级→重置」也计入跨周期总次数，杜绝零成本套娃
    doc["session"] = {"phase": "idle", "round": 0, "last_verify": "unknown",
                      "cycles": sess.get("cycles", 0),
                      "last_red_items": [], "done_basis": None,
                      "scope_change": ({"from": sess.get("done_basis"),
                                        "to": doc.get("basis_version"),
                                        "kind": "basis" if basis_changed else "human_review",
                                        "reason": reason}
                                       if (basis_changed or human_authorized) else None),
                      "regression_log": list(sess.get("regression_log", []))}
    doc.setdefault("history", []).append(
        {"round": 0, "phase": "reset", "new": [], "closed": [],
         "note": f"人工重置：{reason}"})
    return doc


def self_test() -> int:
    import tempfile

    STOP = (BudgetExhausted, EscalationRequired, CycleLimitExhausted)

    def until_budget(doc, action):
        """反复执行 action 直到任何一类停点（预算耗尽/需人工升级/跨周期耗尽）。"""
        n = 0
        while True:
            try:
                action(doc)
                n += 1
            except STOP:
                return n

    # --- 反例 1：正常收敛路径 ---
    with tempfile.TemporaryDirectory() as tmp:
        doc = new_state()
        doc = begin_round(doc)
        doc = record_audit(doc, [{"gap_id": "engine:gates:G1-single-entry",
                                  "check_id": "engine:gates:single-entry",
                                  "severity": "P1", "evidence": "engine/tools/gates.py:196"}])
        assert len(open_gaps(doc)) == 1
        doc = record_fix(doc, "engine:gates:G1-single-entry")
        assert doc["session"]["round"] == 1
        doc = record_verify(doc, ok=True)           # 修复生效：一步到位收敛
        assert doc["session"]["phase"] == "done", doc["session"]
        assert next_action(doc, verify_ok=True) == CONVERGED
        save(doc, Path(tmp) / "g.json")

    # --- 反例 2：反复修复同一 gap 必然撞预算（fix 与 verify 都计费）---
    with tempfile.TemporaryDirectory() as tmp:
        doc = new_state()
        doc = begin_round(doc)
        doc = record_audit(doc, [{"gap_id": "engine:verification:blueprint-parity",
                                  "check_id": "engine:verification:parity-two-way",
                                  "severity": "P1", "evidence": "x:1"}])

        # 同一 id 反复修：R2（累计复现）先于预算触发，不得无限重试同处
        gid = "engine:verification:blueprint-parity"
        chk = "engine:verification:parity-two-way"
        assert next_action(doc, verify_ok=False) != ESCALATE   # 首次未触发
        doc = record_fix(doc, gid)
        doc = record_verify(doc, ok=False)
        doc = begin_round(doc)
        doc = record_audit(doc, [{"gap_id": gid, "check_id": chk,
                                  "severity": "P1", "evidence": "x:1"}])
        assert gap_by_id(doc, gid)["occurrences"] == REPEAT_LIMIT
        assert next_action(doc, verify_ok=False) == ESCALATE
        save(doc, Path(tmp) / "g.json")

    # --- 反例 2b：即使每轮换一个新 gap，也会撞步数上限 ---
    with tempfile.TemporaryDirectory() as tmp:
        doc = new_state()

        counter = {"i": 0}

        def attempt(d):
            i = counter["i"]
            counter["i"] += 1
            d = begin_round(d)
            d = record_audit(d, [{"gap_id": f"engine:governance:g{i}",
                                  "check_id": "engine:governance:budget-guard-unconditional",
                                  "severity": "P2", "evidence": "x:1"}])
            d = record_fix(d, f"engine:governance:g{i}")
            return record_verify(d, ok=False)

        n = until_budget(doc, attempt)
        # 每次尝试消耗 3 步（开审计 + 修复 + 校验），达上限即停
        assert 1 <= n <= doc["round_limit"], (n, doc["round_limit"])
        assert doc["session"]["round"] >= doc["round_limit"] or n >= 1
        assert any("步数耗尽" in r for r in escalations(doc))
        save(doc, Path(tmp) / "g.json")

    # --- 反例 3：无未闭 gap 但校验一直红 → 同样撞预算（R1 无空子）---
    with tempfile.TemporaryDirectory() as tmp:
        doc = new_state()
        doc = begin_round(doc)
        doc = record_audit(doc, [])
        doc = record_verify(doc, ok=False)           # 首次：把「红」记入状态
        assert doc["session"]["last_verify"] == "fail"
        # 口径冲突一出现就应立即停（比预算更敏感，属实质问题）
        n = until_budget(doc, lambda d: (begin_round(d),
                                         record_audit(d, []),
                                         record_verify(d, ok=False)))
        # 状态里已有「红」时，下一次校验立即被口径冲突拦停（比预算更敏感）
        assert n == 0, f"口径冲突未在下次校验时拦停（n={n}）"
        assert any("口径冲突" in r for r in escalations(doc))
        save(doc, Path(tmp) / "g.json")

    # --- 反例 4：同一 gap 累计复现满上限即升级 ---
    with tempfile.TemporaryDirectory() as tmp:
        doc = new_state()
        for _ in range(doc["repeat_limit"]):
            doc = begin_round(doc)
            doc = record_audit(doc, [{"gap_id": "docs:blueprint:version-drift",
                                      "check_id": "docs:blueprint:version-label-parity",
                                      "severity": "P2", "evidence": "y:1"}])
        g = gap_by_id(doc, "docs:blueprint:version-drift")
        assert g["occurrences"] == REPEAT_LIMIT
        assert next_action(doc, verify_ok=False) == ESCALATE
        assert any("重复未闭" in r for r in escalations(doc))

    # --- 反例 5【R3 新口径】：首次发现不算回归；门禁绿→红才算；边界裁定不得洗掉信号 ---
    with tempfile.TemporaryDirectory() as tmp:
        doc = new_state()
        doc = begin_round(doc)
        doc = record_audit(doc, [])
        doc = record_verify(doc, ok=True)
        assert doc["session"]["phase"] == "done"
        # R5：基线未变的重开被拒（闭合即终态）
        try:
            begin_cycle(doc)
        except ScopeUnchanged:
            pass
        else:
            raise AssertionError("基线未变仍可重开已收敛周期")
        doc = begin_cycle(doc, basis_changed=True, reason="扩大审计基线")
        doc = begin_round(doc)
        doc = record_audit(doc, [{"gap_id": "engine:governance:new-debt",
                                  "check_id": "engine:governance:true-regression-detection",
                                  "severity": "P2", "evidence": "z:1"}])
        assert not doc["session"].get("regressed"), "首次发现被误判为回归"
        doc = record_fix(doc, "engine:governance:new-debt")
        doc = record_verify(doc, ok=False, items={"gates": False})
        assert doc["session"].get("regressed") is True, "门禁由绿转红未被判回归"
        assert next_action(doc, verify_ok=False) == ESCALATE
        # 边界裁定不清回归信号
        doc["gaps"].append({"gap_id": "engine:governance:frozen-debt",
                            "check_id": "engine:governance:frozen-state-integrity",
                            "severity": "P3", "status": "open",
                            "occurrences": 1, "first_round": 1, "last_round": 1,
                            "evidence": "z:2", "note": "", "was_frozen": False,
                            "frozen_as": None})
        doc = mark_accepted_boundary(doc, "engine:governance:frozen-debt", "试验")
        assert doc["session"].get("regressed") is True

    # --- 反例 5b【R5 人工授权出口】：显式唤醒可重开复核周期（防自动续跑，不防人工执行）---
    doc = new_state()
    doc = begin_round(doc)
    doc = record_audit(doc, [])
    doc = record_verify(doc, ok=True)
    assert doc["session"]["phase"] == "done"
    doc = begin_cycle(doc, human_authorized=True, reason="必治复跑复核")
    assert doc["session"]["scope_change"]["kind"] == "human_review"
    assert doc["session"]["cycles"] == 1
    doc = new_state()
    doc["gaps"].append({"gap_id": "engine:governance:g-auth",
                        "severity": "P2", "status": "open", "occurrences": 1,
                        "first_round": 1, "last_round": 1, "evidence": "a:1",
                        "note": "", "was_frozen": False, "frozen_as": None})
    doc = mark_escalated(doc, "engine:governance:g-auth", "试验")
    doc = reset_session(doc, "升级后人工续跑", human_authorized=True)
    assert doc["session"]["scope_change"]["kind"] == "human_review"

    # --- 反例 6：终态冻结与人工重开 ---
    with tempfile.TemporaryDirectory() as tmp:
        doc = new_state()
        doc["gaps"].append({"gap_id": "engine:snapshots:cache-freshness",
                            "check_id": "engine:snapshots:cache-freshness",
                            "severity": "P3", "status": "open",
                            "occurrences": 1, "first_round": 1, "last_round": 1,
                            "evidence": "engine/tools/snapshots.py:22", "note": ""})
        doc = mark_accepted_boundary(doc, "engine:snapshots:cache-freshness",
                                     "一次性 CLI 进程，无长驻陈旧实例")
        doc = begin_round(doc)
        doc = record_audit(doc, [{"gap_id": "engine:snapshots:cache-freshness",
                                  "check_id": "engine:snapshots:cache-freshness",
                                  "severity": "P3", "evidence": "engine/tools/snapshots.py:22"}])
        assert len(open_gaps(doc)) == 0, "接受边界被自动重开"
        for op in (lambda d: record_fix(d, "engine:snapshots:cache-freshness"),):
            try:
                op(doc)
            except FrozenGap:
                pass
            else:
                raise AssertionError("冻结项可被 record_fix 重开")
        doc = reopen_gap(doc, "engine:snapshots:cache-freshness", "改为长驻服务，需复核")
        assert gap_by_id(doc, "engine:snapshots:cache-freshness")["status"] == "open"
        assert doc["history"][-1]["phase"] == "reopen"

    # --- 反例 7：状态矛盾必须报错（不得自行放行）---
    with tempfile.TemporaryDirectory() as tmp:
        doc = new_state()
        doc = begin_round(doc)
        try:
            record_fix(doc, "ghost")                 # 未审计即修复未知项
        except KeyError:
            pass
        else:
            raise AssertionError("未知 gap 也能修复")
        doc = record_audit(doc, [{"gap_id": "engine:contracts:x",
                                  "check_id": "engine:contracts:c0-c8-schema-enforced",
                                  "severity": "P2", "evidence": "f:1"}])
        doc = record_fix(doc, "engine:contracts:x")
        doc["gaps"].append({"gap_id": "engine:contracts:y",
                            "check_id": "engine:contracts:level-recompute-caps",
                            "severity": "P2", "status": "open",
                            "occurrences": 1, "first_round": 1, "last_round": 1,
                            "evidence": "f:2", "note": "", "was_frozen": False,
                            "frozen_as": None})
        try:
            record_verify(doc, ok=True)              # 绿却仍有未闭 y
        except InconsistentState:
            pass
        else:
            raise AssertionError("verify 绿却仍有未闭项被放行")

    # --- 反例 7.2【假收敛防线】：校验未过时，审计不得关闭在修项 ---
    doc = new_state()
    doc = begin_round(doc)
    doc = record_audit(doc, [{"gap_id": "engine:contracts:g-p1",
                             "check_id": "engine:contracts:level-recompute-caps",
                             "severity": "P1", "evidence": "p:1"}])
    doc = record_fix(doc, "engine:contracts:g-p1")
    doc = record_verify(doc, ok=False)               # 修复未生效
    doc = begin_round(doc)
    doc = record_audit(doc, [])                      # 审计没再报到它
    assert gap_by_id(doc, "engine:contracts:g-p1")["status"] == "fixed", "未校验通过的修复被审计关掉了"
    assert len(open_gaps(doc)) == 1
    # 必须再修一次才能验证，不得直接 verify 放行
    try:
        record_verify(doc, ok=True)
    except InconsistentState:
        pass
    else:
        raise AssertionError("审计后未修即可验证放行")
    doc = record_fix(doc, "engine:contracts:g-p1")
    doc = record_verify(doc, ok=True)
    assert doc["session"]["phase"] == "done"

    # --- 反例 7.2b【振荡防线】：审计↔修复来回重估也必须计费 ---
    doc = new_state()
    doc = begin_round(doc)
    n = until_budget(doc, lambda d: (record_audit(d, [{"gap_id": "engine:governance:g-osc",
                                                       "check_id": "engine:governance:budget-guard-unconditional",
                                                       "severity": "P2",
                                                       "evidence": "o:1"}]),
                                   begin_round(d)))
    assert n == doc["round_limit"], n   # 首次审计不计费，其后每次重估耗尽全部步数

    # --- 反例 7.3【零成本套娃防线】：升级→重置受跨周期上限约束 ---
    doc = new_state()
    doc["gaps"].append({"gap_id": "engine:contracts:g-p2",
                        "severity": "P1", "status": "open",
                        "occurrences": 1, "first_round": 1, "last_round": 1,
                        "evidence": "q:1", "note": "", "was_frozen": False,
                        "frozen_as": None})
    for _ in range(CYCLE_LIMIT):
        doc = mark_escalated(doc, "engine:contracts:g-p2", "超范围")
        doc = reset_session(doc, "再试一次")
    assert doc["session"]["cycles"] == CYCLE_LIMIT
    try:
        mark_escalated(doc, "engine:contracts:g-p2", "再来")
    except Exception:
        pass
    try:
        reset_session(doc, "第三次重置")
    except CycleLimitExhausted:
        pass
    else:
        raise AssertionError("升级→重置可无限套娃")

    # --- 反例 8：reset_session 仅终态可用（防「重置即无限」）---
    doc = new_state()
    try:
        reset_session(doc, "想省钱")
    except ValueError:
        pass
    else:
        raise AssertionError("非终态可重置，预算可被绕过")
    doc["session"]["phase"] = "escalated"
    doc = reset_session(doc, "人工裁定后续跑")
    assert doc["session"]["round"] == 0

    # --- 反例 9：升级使会话进入终态 ---
    doc = new_state()
    doc["gaps"].append({"gap_id": "engine:contracts:g1",
                        "severity": "P1", "status": "open",
                        "occurrences": 1, "first_round": 1, "last_round": 1,
                        "evidence": "e:1", "note": "", "was_frozen": False,
                        "frozen_as": None})
    doc = mark_escalated(doc, "engine:contracts:g1", "超出自动修复范围")
    assert doc["session"]["phase"] == "escalated"
    try:
        begin_round(doc)
    except ValueError:
        pass
    else:
        raise AssertionError("升级后仍可继续开轮")
    doc = begin_cycle(doc)
    assert doc["session"]["phase"] == "idle"

    # --- 反例 10：结构非法必须被 validate 抓到 ---
    bad = {"schema": 1, "round_limit": True, "repeat_limit": 0,
           "session": {"phase": "nonsense", "round": -1},
           "gaps": [{"gap_id": "a", "status": "open", "evidence": "",
                     "occurrences": True},
                    {"gap_id": "a", "status": "open", "evidence": "f:1",
                     "occurrences": 1}], "history": []}
    probs = validate(bad)
    for frag in ("round_limit", "repeat_limit", "session.phase", "重复", "证据定位",
                 "occurrences"):
        assert any(frag in p for p in probs), (frag, probs)

    # --- 反例 11【检查项级闭集】：缺 check_id／未登记检查项一律拒收 ---
    doc = new_state()
    doc["gaps"].append({"gap_id": "docs:blueprint:no-check", "severity": "P2",
                        "status": "open", "occurrences": 1, "first_round": 1,
                        "last_round": 1, "evidence": "u:1", "note": "",
                        "was_frozen": False, "frozen_as": None})
    probs = validate(doc)
    assert any("缺 check_id" in p for p in probs), probs

    doc = new_state()
    doc["gaps"].append({"gap_id": "docs:blueprint:invented", "severity": "P2",
                        "check_id": "docs:blueprint:not-registered",
                        "status": "open", "occurrences": 1, "first_round": 1,
                        "last_round": 1, "evidence": "u:1", "note": "",
                        "was_frozen": False, "frozen_as": None})
    probs = validate(doc)
    assert any("不在审计基线内" in p for p in probs), probs

    doc = begin_round(new_state())
    for item in (
            {"gap_id": "docs:blueprint:missing", "severity": "P2", "evidence": "u:2"},
            {"gap_id": "docs:blueprint:invented", "severity": "P2",
             "check_id": "docs:blueprint:not-registered", "evidence": "u:3"},
            {"gap_id": "engine:gates:mismatch", "severity": "P2",
             "check_id": "docs:blueprint:version-label-parity", "evidence": "u:4"}):
        try:
            record_audit(doc, [item])
        except UnknownScope:
            pass
        else:
            raise AssertionError(f"未登记/缺证 check_id 竟能入账：{item}")
    assert not doc["gaps"], doc["gaps"]
    assert not basis_problems(), basis_problems()
    assert len(check_ids()) > 20

    print("[OK] 治理台账自检通过（收敛/预算/换id/空转/重复/真回归/基线终态/人工授权/冻结/假收敛/套娃/矛盾/重置/升级/结构/检查项级闭集 15 组反例）")
    return 0


if __name__ == "__main__":
    raise SystemExit(self_test())
