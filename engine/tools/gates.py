"""阶段门 G1–G5 与机器强制门禁。

依据 engine/docs/rebuild-blueprint.md §7 与 §12.1。要点：
- G2 为硬通道：official 等级必须有真实快照指纹与 locator，索引为空即拒绝；
- 定级不得超过 level_basis 可支撑的上限；独立数受来源数约束；
- 时效字段参与判定，过期证据降级并阻断；
- 决策件等级必须归一并不超过全文证据上限。
本模块同时接受数据类与 JSON 负载，便于编排器直接消费落盘契约。
"""
from __future__ import annotations

from pathlib import Path
from typing import Any

from engine.tools import contracts as C
from engine.tools import evidence_audit as EA
from engine.tools import policy as P
from engine.tools import retrieval as R
from engine.tools import skeleton as SK
from engine.tools import snapshots as S
from engine.tools import source_match as SM

ROOT = Path(__file__).resolve().parents[2]


def _candidates(values: list[Any]) -> list[C.Candidate]:
    return [v if isinstance(v, C.Candidate) else C.candidate_from_dict(v) for v in values]


def _claims(values: list[Any]) -> list[C.EvidenceClaim]:
    return [v if isinstance(v, C.EvidenceClaim) else C.claim_from_dict(v) for v in values]


def _units(values: list[Any]) -> list[C.AnalysisUnit]:
    return [v if isinstance(v, C.AnalysisUnit) else C.unit_from_dict(v) for v in values]


def _draft(value: Any) -> C.Draft:
    return value if isinstance(value, C.Draft) else C.draft_from_dict(value)


def _deck(value: Any) -> C.Deck:
    return value if isinstance(value, C.Deck) else C.deck_from_dict(value)


def _expired(valid_to: str, period: str) -> bool:
    return bool(valid_to) and bool(period) and valid_to < period


def g1_candidates(candidates: list[Any], policy: dict | None = None) -> list[str]:
    """筛选门：候选非空、去重唯一、有信息增量。"""
    candidates = _candidates(candidates)
    problems = []
    if not candidates:
        return ["G1：候选集为空"]
    seen = set()
    for cand in candidates:
        problems.extend(cand.validate())
        if cand.dedup_key in seen:
            problems.append(f"G1：去重键重复 {cand.dedup_key}")
        seen.add(cand.dedup_key)
    no_gain = C.no_gain_candidates(candidates)
    if no_gain:
        problems.append(f"G1：信息增量为零的候选不得进入整理 {no_gain}")
    return problems


def g2_evidence(claims: list[Any], policy: dict | None = None, period: str = "",
                snapshot_index: dict[str, str] | None = None,
                snapshot_root: Path | None = None, theme: str = "",
                conflicts: Any = None, tickets: Any = None) -> list[str]:
    """核验门：字段完整、定级不高于依据、官方等级必须命中真实快照且锚点可回查、时效有效。

    v3.3：``tickets`` 提供缺口驱动定向补证的工单集；凡挂 ``ticket_id`` 的证据
    必须由已获批且同域的工单佐证（判定见 ``retrieval.ticket_problems``）。
    """
    claims = _claims(claims)
    index = S.snapshot_index() if snapshot_index is None else snapshot_index
    root = ROOT if snapshot_root is None else Path(snapshot_root)
    problems: list[str] = []
    seen_ids: set[str] = set()

    if not claims:
        return ["G2：无可用证据，分析与报告被阻断"]

    for claim in claims:
        if claim.claim_id in seen_ids:
            problems.append(f"G2：claim_id 重复 {claim.claim_id}")
        seen_ids.add(claim.claim_id)
        problems.extend(claim.validate())

        basis = claim.level_basis or {}
        ok, why = P.check_domain(basis.get("domain", ""), policy, theme)
        if not ok:
            problems.append(f"G2：{claim.claim_id} 来源不合规：{why}")

        try:
            level = claim.level
        except ValueError:
            level = ""          # 非法自报词已由 validate() 报告
        # 来源类型上限（source_match.CEILING）：自报等级不得超过白名单 type 可支撑档位。
        # 仅当裁决给出明确 type 时才校验；全局/冲突裁定不带 type，不作越权推断。
        dom = str(basis.get("domain", ""))
        if level and dom:
            m = SM.match(dom, theme)
            ceil = SM.CEILING.get(str(m.get("type") or ""), "")
            if m.get("allowed") and ceil and C.RANK[level] > C.RANK[ceil]:
                problems.append(
                    f"G2：{claim.claim_id} 自报 {level} 超过来源类型上限 {ceil}"
                    f"（domain={dom}）：非官方源不得越级定 official_verified")
        if level == "official_verified":
            digest = basis.get("archive_hash", "")
            hit = index.get(digest)
            if not hit:
                problems.append(
                    f"G2：{claim.claim_id} 声称官方核验，但 archive_hash 未命中任何真实快照")
            elif not claim.locator.strip():
                problems.append(f"G2：{claim.claim_id} 官方等级缺少 locator")
            elif not str(basis.get("anchor", "")).strip():
                problems.append(
                    f"G2：{claim.claim_id} 缺 anchor：无法机器校验内容是否出自该快照")
            elif not S.anchor_resolves(hit, str(basis["anchor"]), root):
                problems.append(
                    f"G2：{claim.claim_id} 的 anchor 未在快照正文中命中，内容不可回溯")

        if _expired(claim.valid_to, period):
            problems.append(f"G2：{claim.claim_id} 证据已过有效期（{claim.valid_to} < {period}）")

        # 证据强度（对抗审查前置）：声明里的数字/日期必须在快照正文中有可复核依据，
        # 换算写法（和历↔西历、万/億分组）允许，但须能在快照中找回原值。
        digest = basis.get("archive_hash", "")
        hit = index.get(digest) if digest else None
        if hit:
            body = S.snapshot_text(hit, root)
            anchor_txt = str(basis.get("anchor", ""))
            stmt_chk = EA._strip_annot(claim.statement)
            bad_nums = [n for n in sorted(EA._nums(stmt_chk) - EA._nums(anchor_txt))
                        if EA._notation_class(n, body) == "W7无据"]
            bad_dates = [d for d in sorted(EA._dates(stmt_chk) - EA._dates(anchor_txt))
                         if EA._date_class(d, body) == "W7无据"]
            if bad_nums:
                shown = ",".join(str(int(n)) if float(n).is_integer() else str(n)
                                for n in bad_nums[:4])
                problems.append(
                    f"G2：{claim.claim_id} 数字无快照依据（{shown}），不可回溯则不得入报告")
            if bad_dates:
                problems.append(
                    f"G2：{claim.claim_id} 日期无快照依据（{'/'.join(bad_dates[:3])}）")
    # 跨来源冲突：只拦未解决冲突；C4.conflicts 的持久化声明须与唯一函数实算一致。
    problems.extend(C.conflict_problems(claims, period))
    problems.extend(C.conflict_declaration_problems(claims, conflicts, period))
    # 缺口驱动定向补证：未获批/越域/幽灵工单一律不得佐证。
    problems.extend(R.ticket_problems(claims, tickets, theme=theme))
    return problems


def g3_analysis(units: list[Any], claim_ids: set[str]) -> list[str]:
    """分析门：结论挂证据、引用闭合、反证存在。"""
    units = _units(units)
    problems = []
    for unit in units:
        problems.extend(unit.validate())
        for ref in unit.evidence_ids:
            if ref not in claim_ids:
                problems.append(f"G3：{unit.unit_id} 引用不存在的证据 {ref}")
    if not units:
        problems.append("G3：无分析单元")
    return problems


def g4_draft(draft: Any, claim_levels: dict[str, str],
             units_count: int = 0) -> list[str]:
    """评审门：逐句有 ref、引用闭合、声明等级必填且不越界、决策件合法。"""
    draft = _draft(draft)
    problems = list(draft.validate())
    try:
        declared = draft.level
    except ValueError as exc:
        return [f"G4：{exc}"]
    claim_ids = set(claim_levels)
    bad = C.unreferenced_sentences(draft)
    if bad:
        problems.append(f"G4：无 ref 句子 {len(bad)} 句，例如 {bad[0]!r}")
    broken = C.broken_refs(draft, claim_ids)
    if broken:
        problems.append(f"G4：断裂引用 {sorted(set(broken))}")
    problems.extend(C.level_ceiling_violations(draft, claim_levels))

    referenced = [claim_levels[r] for s in draft.sections for sent in s.sentences
                  for r in sent.refs if r in claim_levels]
    floor = min((C.RANK[lvl] for lvl in referenced), default=C.RANK["assumption"])
    for decision in draft.decisions:
        problems.extend(decision.validate())
        try:
            rank = C.RANK[C.normalize_level(decision.evidence_level)]
        except ValueError:
            continue
        if rank > C.RANK[declared] or (referenced and rank > floor):
            problems.append(
                f"G4：{decision.decision_id} 决策等级高于全文或所引证据上限")
    if units_count > 0 and not draft.decisions:
        problems.append("G4：存在挂证据的分析单元，却没有任何决策件")
    if draft.pending:
        problems.append(f"G4：待核实清单未清空：{draft.pending}")
    return problems


def g1_gate(candidates: list[Any], c1_items: list | None = None,
            theme: str = "") -> list[str]:
    """G1 唯一聚合入口：候选集判定 + 禁用源命中（与采集/核验共用同一来源政策）。

    此前 runner 自行拼接 `g1_candidates` 与 `policy.check_items`，而
    `run_pipeline_gates` 只跑前者——两套入口靠 verify 补齐才等价，属可漂移点。
    现在生产路径与复验都调本函数。
    """
    problems = g1_candidates(candidates)
    if c1_items is not None:
        if not isinstance(c1_items, list):
            return problems + ["G1：C1.items 类型错误（须为列表）"]
        bad = [i for i in c1_items if not isinstance(i, dict)]
        if bad:
            # 失败要响：畸形条目如实报出，不静默丢弃、也不抛异常拖垮门禁
            problems.append(f"G1：C1.items 含 {len(bad)} 个非对象条目")
        problems.extend(P.check_items([i for i in c1_items if isinstance(i, dict)],
                                      theme=theme))
    return problems


def run_pipeline_gates(payload: dict[str, Any]) -> dict[str, list[str]]:
    """对一份运行产物依次跑四道门，返回每道门的问题清单。"""
    period = payload.get("period", "")
    claims = _claims(payload.get("claims", []))
    result = {
        "G1": g1_gate(payload.get("candidates", []),
                      payload.get("_c1_items"),
                      theme=str(payload.get("theme", ""))),
        "G2": g2_evidence(claims, period=period,
                          snapshot_index=payload.get("_snapshot_index"),
                          snapshot_root=payload.get("_snapshot_root"),
                          theme=str(payload.get("theme", "")),
                          conflicts=payload.get("conflicts"),
                          tickets=payload.get("_tickets")),
        "G3": g3_analysis(payload.get("units", []), {c.claim_id for c in claims}),
    }
    claim_levels = {}
    for claim in claims:
        try:
            claim_levels[claim.claim_id] = claim.level
        except ValueError:
            claim_levels[claim.claim_id] = "assumption"
    draft = payload.get("draft")
    result["G4"] = g4_draft(_draft(draft), claim_levels,
                              units_count=len(payload.get("units") or [])) \
        if draft else ["G4：无草稿"]
    # 蓝图 §6.1：C6.sections 的节序与必选节须与 themes/<theme>/report_structures.yaml 逐字一致。
    # 调用方注入 _structure（注册表解析结果）与 _structure_hint（run 标识）时生效；
    # 未注入（如形式化对账场景）时保持原行为，不误报。
    if draft and payload.get("_structure") is not None:
        titles = [str(s.get("title", "")) for s in draft.get("sections", [])]
        result["G4"].extend(SK.problems(titles, payload["_structure"],
                                         str(payload.get("_structure_hint", ""))))
    if "deck" not in payload:
        result["G5"] = ["G5：未提供 C7 Deck"]
    elif not draft:
        result["G5"] = ["G5：缺少源草稿 C6"]
    else:
        source = _draft(draft)
        result["G5"] = g5_deck(payload["deck"], source, claim_levels, source.level)
    return result


def g5_deck(deck: Any, draft: Any, claim_levels: dict[str, str],
            draft_level: str | None = None) -> list[str]:
    """呈现门：句子逐字来自 C6、引用闭合、等级不越界、决策件全部上屏。"""
    problems = list(_deck(deck).validate())
    problems.extend(C.slide_prose_violations(_deck(deck)))
    source = _draft(draft)
    bad = C.slide_subset_violations(_deck(deck), source)
    if bad:
        problems.append(f"G5：呈现句不在 C6 语料内 {len(bad)} 句，例如 {bad[0]!r}")
    broken = C.deck_broken_refs(_deck(deck), set(claim_levels))
    if broken:
        problems.append(f"G5：断裂引用 {sorted(set(broken))}")
    try:
        problems.extend(
            C.deck_level_ceiling_violations(_deck(deck), claim_levels, draft_level))
    except ValueError as exc:
        return [f"G5：{exc}"]
    fake = C.broken_decision_refs(_deck(deck), source)
    if fake:
        problems.append(f"G5：decision_refs 指向不存在的决策件 {sorted(set(fake))}")
    gaps = C.deck_decision_gaps(_deck(deck), source)
    if gaps:
        problems.append(f"G5：决策件未上屏 {gaps}")
    silent = C.deck_decision_text_gaps(_deck(deck), source)
    if silent:
        problems.append(f"G5：决策件正文未出现在任何页面 {silent}")
    if _deck(deck).pending:
        problems.append(f"G5：呈现件待处理清单未清空：{_deck(deck).pending}")
    return problems


# ---- 区域 × 行业矩阵（region × industry）检查 ----

def matrix_dimension_segments(content_dirs: list[str], registered: set[str],
                              external: set[str]) -> list[str]:
    """content/ 一级维度段须为已注册的区域/行业；外部参考区（EXTERNAL_REFERENCE.md）豁免。"""
    problems = []
    for d in sorted(set(content_dirs)):
        if d in external:
            continue
        if d not in registered:
            problems.append(f"维度段未注册为区域/行业：{d}")
    return problems


def matrix_derived_from(draft: Any) -> list[str]:
    """聚合 Draft 的 derived_from 须为非空字符串数组（派生血缘）；缺省表示非聚合件。"""
    if not isinstance(draft, dict) or "derived_from" not in draft:
        return []
    df = draft["derived_from"]
    if not isinstance(df, list) or not df or \
            not all(isinstance(x, str) and x.strip() for x in df):
        return ["derived_from 须为非空字符串数组（聚合件的派生血缘）"]
    return []


def is_clean(result: dict[str, list[str]]) -> bool:
    return all(not problems for problems in result.values())


def sample_deck_payload() -> dict[str, Any]:
    """合法 C7 样本，供聚合函数与演练复用。"""
    return {"period": "2026-12", "declared_level": "single_source",
            "source_draft": "C6.v1.json",
            "slides": [{"slide_id": "s-1", "kind": "content", "title": "读数",
                        "sentences": [{"text": "指标上升。", "refs": ["clm-1"]}],
                        "decision_refs": ["d-1"]}]}


def _good_payload(archive_hash: str, anchor: str = "官方指标上升。") -> dict[str, Any]:    return {
        "period": "2026-12",
        "candidates": [{"item_id": "i-1", "dedup_key": "k-1",
                        "relevance_score": 0.9, "info_gain": 0.4}],
        "claims": [{"claim_id": "clm-1", "statement": "官方指标上升。",
                    "locator": "p.1#para-2",
                    "level_basis": {"tier": "official", "domain": "imf.org",
                                    "source_count": 1, "independent_count": 0,
                                    "archive_hash": archive_hash,
                                    "locator": "p.1#para-2",
                                    "anchor": anchor},
                    "self_level": "official_verified"}],
        "units": [{"unit_id": "u-1", "statement": "上升", "confidence": "medium",
                   "counterevidence": ["基数效应"], "third_party_response": "竞争者扩产",
                   "evidence_ids": ["clm-1"]}],
        "draft": {"period": "2026-12", "declared_level": "single_source",
                  "sections": [{"title": "读数", "sentences": [
                      {"text": "指标上升。", "refs": ["clm-1"]}]}],
                  "decisions": [{"decision_id": "d-1", "statement": "指标上升。",
                                 "evidence_level": "single_source", "confidence": "low",
                                 "counterevidence": ["样本单月"], "triggers": ["下行"],
                                 "vetoes": ["口径未核"], "uncertainty": ["季节因素"]}]},
    }


def self_test() -> int:
    import tempfile
    from engine.tools.fingerprint import fingerprint_file
    with tempfile.TemporaryDirectory() as tmp:
        root = Path(tmp)
        raw = root / "data" / "raw" / "demo"
        raw.mkdir(parents=True)
        (raw / "demo.md").write_text("官方统计：官方指标上升。\r\n", encoding="utf-8")
        digest = fingerprint_file(raw / "demo.md")
        index = S.snapshot_index(root)

        def run(payload: dict[str, Any]) -> dict[str, list[str]]:
            return run_pipeline_gates({**payload, "_snapshot_index": index,
                                       "_snapshot_root": root})

        good = _good_payload(digest)
        good["deck"] = sample_deck_payload()
        assert is_clean(run(good)), run(good)
        assert "G5" in run(good)
        no_deck = _good_payload(digest)
        no_deck.pop("deck", None)
        assert run(no_deck)["G5"], "未提供 C7 时不得静默跳过呈现门"

        # 伪造 archive_hash 必须被 G2 拦下
        assert run(_good_payload("deadbeef"))["G2"], "伪造快照哈希未被拦截"

        # 来源类型上限：非官方源自报 official_verified 必须被拦（source_match.CEILING）
        over_ind = _good_payload(digest)
        over_ind["theme"] = "japan"
        over_ind["claims"][0]["level_basis"]["domain"] = "unkan.or.jp"
        over_ind["claims"][0]["level_basis"]["tier"] = "official"
        assert run(over_ind)["G2"], "industry 域越级 official_verified 未被拦"

        over_media = _good_payload(digest)
        over_media["theme"] = "economy"
        over_media["claims"][0]["level_basis"]["domain"] = "reuters.com"
        over_media["claims"][0]["level_basis"]["tier"] = "official"
        assert run(over_media)["G2"], "media 域越级 official_verified 未被拦"

        # 锚点未在快照正文命中，说明内容不可回溯，必须拦下
        assert run(_good_payload(digest, anchor="官方指标下降。"))["G2"], \
            "锚点未命中未被拦截"
        missing_anchor = _good_payload(digest)
        del missing_anchor["claims"][0]["level_basis"]["anchor"]
        assert run(missing_anchor)["G2"], "缺 anchor 未被拦截"

        # 证据强度：声明含快照中找不到的数字 → 拦下（对抗审查前置）
        unsupported = _good_payload(digest)
        unsupported["claims"][0]["statement"] = "官方指标上升，增幅 12%。"
        assert run(unsupported)["G2"], "无据数字未被 G2 拦下"
        converted = _good_payload(digest, anchor="令和９年４月１日")
        converted["claims"][0]["statement"] = "自令和 9 年 4 月 1 日（2027-04-01）起施行。"
        assert not [p for p in run(converted)["G2"] if "无快照依据" in p], \
            "显式括注换算不应被判为无据"

        # 单一来源伪报独立确认无效
        inflated = _good_payload(digest)
        inflated["claims"][0]["level_basis"] = {
            "tier": "media", "domain": "imf.org", "source_count": 1,
            "independent_count": 9}
        inflated["claims"][0]["self_level"] = "multi_confirmed"
        assert run(inflated)["G2"], "独立性自报未被约束"

        leaked = _good_payload(digest)
        leaked["claims"] = [{
            "claim_id": "clm-x", "statement": "网传消息。", "locator": "",
            "level_basis": {"tier": "media", "domain": "example-gossip.com",
                            "source_count": 1, "independent_count": 0},
            "self_level": "single_source"}]
        assert run(leaked)["G2"], "未过官方校验的信息未被 G2 拦下"

        # 主题白名单交叉：白名单内媒体源在自身上限（multi_confirmed）内放行，白名单外域名仍拦
        themed = {**_good_payload(digest), "theme": "economy"}
        themed["claims"][0]["level_basis"]["domain"] = "reuters.com"
        themed["claims"][0]["level_basis"]["tier"] = "media"
        themed["claims"][0]["level_basis"]["source_count"] = 2
        themed["claims"][0]["level_basis"]["independent_count"] = 2
        themed["claims"][0]["self_level"] = "multi_confirmed"
        assert not run(themed)["G2"], "主题白名单内的媒体源应放行"
        out_of_theme = {**_good_payload(digest), "theme": "economy"}
        out_of_theme["claims"][0]["level_basis"]["domain"] = "random-blog.example"
        assert run(out_of_theme)["G2"], "主题白名单外的域名未被拦下"

        # 缺口驱动定向补证：获批且同域的工单放行；未获批/越域/幽灵一律拦
        gap_p = R.Gap(gap_id="economy/global/macro-outlook#p", kind="缺独立官方源")
        gap_a = R.Gap(gap_id="economy/global/macro-outlook#a", kind="缺政策面")
        planned = R.issue_ticket(gap_p, "economy", "2026-12", ["imf.org"])
        approved = R.issue_ticket(gap_a, "economy", "2026-12", ["imf.org"])
        R.approve_ticket(approved, domain="imf.org", allowed=True)
        tickets = [planned, approved]

        clean = {**_good_payload(digest), "theme": "economy"}
        clean["claims"][0]["ticket_id"] = approved.ticket_id
        clean["_tickets"] = tickets
        assert not [p for p in run(clean)["G2"] if "补证工单" in p], run(clean)

        not_approved = {**_good_payload(digest), "theme": "economy"}
        not_approved["claims"][0]["ticket_id"] = planned.ticket_id
        not_approved["_tickets"] = tickets
        assert any("未获批工单不得佐证" in p for p in run(not_approved)["G2"]), \
            "未获批工单未被拦"

        ghost = {**_good_payload(digest), "theme": "economy"}
        ghost["claims"][0]["ticket_id"] = "ghost"
        ghost["_tickets"] = tickets
        assert any("不存在的补证工单" in p for p in run(ghost)["G2"]), \
            "幽灵工单未被拦"

        cross = {**_good_payload(digest), "theme": "economy"}
        cross["claims"][0]["level_basis"]["domain"] = "worldbank.org"
        cross["claims"][0]["ticket_id"] = approved.ticket_id
        cross["_tickets"] = tickets
        assert any("超出工单" in p for p in run(cross)["G2"]), "跨域工单未被拦"

        expired = _good_payload(digest)
        expired["claims"][0]["valid_to"] = "2020-12"
        assert run(expired)["G2"], "过期证据未被降级拦截"

        no_ref = _good_payload(digest)
        no_ref["draft"] = {
            "period": "2026-12", "declared_level": "single_source",
            "sections": [{"title": "读数",
                         "sentences": [{"text": "未核实传言。", "refs": []}]}],
            "decisions": []}
        assert run(no_ref)["G4"], "无 ref 句子未被 G4 拦下"

        no_level = _good_payload(digest)
        del no_level["draft"]["declared_level"]
        assert run(no_level)["G4"], "缺失 declared_level 未被拦截"

        # G5 呈现门：越界句子与假名 decision_refs 被拦
        forged = {"period": "2026-12", "declared_level": "single_source",
                  "source_draft": "C6.v1.json",
                  "slides": [{"slide_id": "s-1", "kind": "content", "title": "读数",
                              "sentences": [{"text": "编造的结论。", "refs": ["clm-1"]}]}]}
        assert run({**_good_payload(digest), "deck": forged})["G5"],             "呈现层越界句子未被拦截"
        # 别名映射到 official_verified 时，必须与 canonical 词走同一官方核验分支
        aliased = _good_payload(digest)
        aliased["claims"][0]["self_level"] = "已核验"
        aliased["claims"][0]["level_basis"]["archive_hash"] = "deadbeef"
        assert run(aliased)["G2"], "别名已核验跳过快照核验，伪造哈希未被拦"

        # 呈现层自由文本夹带来源/数字/判断必须拦下
        leaky_notes = {"period": "2026-12", "declared_level": "single_source",
                       "source_draft": "C6.v1.json",
                       "slides": [{"slide_id": "s-1", "kind": "content",
                                   "title": "读数",
                                   "sentences": [{"text": "指标上升。",
                                                "refs": ["clm-1"]}],
                                   "speaker_notes": "内部群消息：降息 50bp。"}]}
        assert run({**_good_payload(digest), "deck": leaky_notes})["G5"], \
            "speaker_notes 夹带数字未被拦截"

        # 决策件正文未出现在任何页面：挂了 id 不等于显示了内容
        hidden = _good_payload(digest)
        hidden["draft"]["decisions"][0]["statement"] = "维持中性观察"
        hidden["deck"] = sample_deck_payload()
        assert run(hidden)["G5"], "决策句未上屏未被拦截"

        # 有挂证据的分析单元却无任何决策件
        no_decision = _good_payload(digest)
        no_decision["draft"]["decisions"] = []
        assert run(no_decision)["G4"], "有结论无决策件未被拦截"

        # 矩阵维度合法性：外部参考区豁免；未注册段拦下
        assert not matrix_dimension_segments(["japan", "economy"], {"economy"}, {"japan"})
        assert matrix_dimension_segments(["nowhere"], {"economy"}, set()), \
            "未注册维度段未被拦"
        # 聚合血缘：缺省放行；字符串与空数组拒；合法数组放行
        assert not matrix_derived_from(_good_payload(digest)["draft"])
        bad_df = _good_payload(digest)
        bad_df["draft"]["derived_from"] = "content/regions/japan/reports/x.md"
        assert matrix_derived_from(bad_df["draft"]), "derived_from 字符串未被拦"
        empty_df = _good_payload(digest)
        empty_df["draft"]["derived_from"] = []
        assert matrix_derived_from(empty_df["draft"]), "空 derived_from 未被拦"
        ok_df = _good_payload(digest)
        ok_df["draft"]["derived_from"] = ["content/regions/japan/reports/x.md"]
        assert not matrix_derived_from(ok_df["draft"])
    print("[OK] 阶段门自检通过")
    return 0


if __name__ == "__main__":
    raise SystemExit(self_test())
