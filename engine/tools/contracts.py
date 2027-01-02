"""契约 C0–C8 与跨契约不变量。

依据 engine/docs/rebuild-blueprint.md §6（契约链）、§7（阶段门）、§8（信息质量）。
设计要点：
- 信息等级统一为五级 canonical 枚举，旧词经别名归一，未知值拒绝；
- 定级不可自报：``recompute_level(level_basis)`` 是唯一裁决；
- 报告正文逐句带 refs，句子必须能回指 Evidence.claims；
- 呈现层只翻译不创作：Deck 的句子必须逐字命中 Draft 的句子集合；
- 通过验收的契约写入 ``<run>/<attempt>/CN.vK.json``，修订递增版本。
"""
from __future__ import annotations

import re
import unicodedata
from dataclasses import dataclass, field
from typing import Any

# 与设计基线主版本严格同源（rebuild-blueprint.md 标题）；由 blueprint_parity 机器对账
SCHEMA_VERSION = "3.5"

# 秩越大越可信：assumption < inference < single_source < multi_confirmed < official_verified
LEVELS = ("assumption", "inference", "single_source", "multi_confirmed", "official_verified")
RANK = {name: rank for rank, name in enumerate(LEVELS)}

# 跨来源冲突裁决规则版本。规则改动必须递增版本，便于重算与审计。
# .2：比较前对数值写法做确定性归一（全角→半角、千分位、去尾零），只做写法层，不做语义等价。
CONFLICT_RULE_VERSION = "2026-12-30.2"
_CONFLICT_NUM = re.compile(r"-?\d+(?:,\d{3})*(?:\.\d+)?")
CONFLICT_RULES = (
    "同口径同周期：信息等级高者胜",
    "同等级：独立来源数多者胜",
    "同独立性：时效更新者胜（valid_from/valid_to）",
    "主题单一事实源：官方源优先",
    "平级不可分：不强行合成，保留双方并标记未解决",
)

# verified 不直接映射，必须由 level_basis 重算。
ALIASES = {
    "media_unverified": "single_source",
    "unverifiable": "assumption",
    "已核验": "official_verified",
    "部分核验": "multi_confirmed",
    "单源待证": "single_source",
    "推断": "inference",
    "假设": "assumption",
    "未核验": "assumption",
}


def normalize_level(value: str) -> str:
    """把任意旧词归一到 canonical 等级。未知值报错，不做模糊匹配。"""
    if value in LEVELS:
        return value
    if value == "verified":
        raise ValueError("verified 属自报词，必须按 level_basis 重算，不得直接采信")
    mapped = ALIASES.get(value)
    if mapped:
        return mapped
    raise ValueError(f"未知信息等级：{value!r}")


def recompute_level(basis: dict[str, Any]) -> str:
    """按定级依据重算等级。门禁与自报比对都调用本函数。

    独立性不变量：独立来源数不得超过来源总数；多源确认至少两个来源。
    """
    source_count = int(basis.get("source_count", 0) or 0)
    independent_count = int(basis.get("independent_count", 0) or 0)
    has_locator = bool(basis.get("locator"))
    has_snapshot = bool(basis.get("archive_hash"))
    is_official = basis.get("tier") == "official"

    if source_count <= 0:
        return "assumption"
    independent_count = min(independent_count, source_count)
    # §6.1：locator 指向快照内定位；缺失则不可回溯，该 claim 最高 single_source
    if not has_locator:
        return "single_source"
    if is_official and has_snapshot:
        return "official_verified"
    if source_count >= 2 and independent_count >= 2:
        return "multi_confirmed"
    if source_count >= 1:
        return "single_source"
    return "assumption"


# ---------------------------------------------------------------- 契约定义


@dataclass
class Brief:
    """C0。人给出，调度器派生执行单。"""

    scope: str
    period: str
    cycle: str
    theme: str
    allowed_domains: list[str] = field(default_factory=list)
    metric_ids: list[str] = field(default_factory=list)

    def validate(self) -> list[str]:
        problems = []
        for name in ("scope", "period", "cycle", "theme"):
            if not str(getattr(self, name, "")).strip():
                problems.append(f"C0.{name} 不能为空")
        return problems


@dataclass
class RawItem:
    """C1。Collector 产出，一条对应一次抓取。"""

    item_id: str
    url: str
    domain: str
    tier: str
    lang: str
    snapshot_ref: str
    fetched_at: str

    def validate(self) -> list[str]:
        problems = []
        if not self.item_id.strip():
            problems.append("C1.item_id 不能为空")
        if not self.url.startswith(("http://", "https://")):
            problems.append(f"C1.url 非法：{self.url!r}")
        if not self.snapshot_ref.strip():
            problems.append("C1.snapshot_ref 不能为空（无快照不可回溯）")
        return problems


@dataclass
class Candidate:
    """C2。Screener 产出，过滤后待整理的候选。"""

    item_id: str
    dedup_key: str
    relevance_score: float
    info_gain: float
    filter_reason: str = ""

    def validate(self) -> list[str]:
        problems = []
        if not self.item_id.strip() or not self.dedup_key.strip():
            problems.append("C2.item_id 与 dedup_key 均必填")
        return problems


@dataclass
class EvidenceClaim:
    """C4 的单条证据。locator 指向快照内的段落或表格位置。"""

    claim_id: str
    statement: str
    locator: str
    level_basis: dict[str, Any]
    self_level: str
    valid_from: str = ""
    valid_to: str = ""
    metric_id: str = ""
    caliber_key: str = ""
    # v3.3：缺口驱动定向补证的工单 id（可空；非空则受 retrieval.ticket_problems 校验）
    ticket_id: str = ""

    @property
    def level(self) -> str:
        return normalize_level(self.self_level)

    def validate(self) -> list[str]:
        problems = []
        if not self.claim_id.strip() or not self.statement.strip():
            problems.append("C4.claim_id 与 statement 必填")
        try:
            expected = recompute_level(self.level_basis)
        except (TypeError, ValueError) as exc:
            problems.append(f"C4.level_basis 无法解析：{exc}")
            return problems
        if expected != self.level:
            direction = ("低于" if RANK[expected] > RANK[self.level] else "高于")
            problems.append(
                f"C4 定级与依据重算不一致：自报 {self.level}，重算 {expected}"
                f"（自报{direction}依据支撑，二者必须相等）")
        if self.level == "official_verified":
            if not self.locator.strip():
                problems.append("official_verified 必须带 locator")
            if not self.level_basis.get("archive_hash"):
                problems.append("official_verified 必须有 archive_hash")
        return problems


@dataclass
class AnalysisUnit:
    """C5。Analyst 产出，结论与反证并存。"""

    unit_id: str
    statement: str
    confidence: str
    counterevidence: list[str]
    third_party_response: str
    evidence_ids: list[str]

    def validate(self) -> list[str]:
        problems = []
        if not self.unit_id.strip() or not self.statement.strip():
            problems.append("C5.unit_id 与 statement 必填")
        if not self.evidence_ids:
            problems.append("C5 结论必须挂证据（evidence_ids 非空）")
        if self.confidence not in ("high", "medium", "low"):
            problems.append(f"C5.confidence 非法：{self.confidence!r}")
        if not self.counterevidence:
            problems.append("C5 必须列反证（前景对称）")
        if not str(self.third_party_response or "").strip():
            problems.append("C5 必须给出他方反应（前景对称，third_party_response 不可缺）")
        return problems


@dataclass
class Sentence:
    text: str
    refs: list[str]


@dataclass
class Section:
    title: str
    sentences: list[Sentence]


@dataclass
class DecisionItem:
    decision_id: str
    statement: str
    evidence_level: str
    confidence: str
    counterevidence: list[str]
    triggers: list[str]
    vetoes: list[str]
    uncertainty: list[str]
    # 跨期版本链（可选，蓝图 §9）：声明本期决策相对上期对应决策的立场。
    predecessor_decision_id: str = ""
    relation_to_predecessor: str = ""   # confirmed / revised / overturned

    RELATIONS = ("confirmed", "revised", "overturned")

    def validate(self) -> list[str]:
        problems = []
        if not self.decision_id.strip() or not self.statement.strip():
            problems.append("C6.decisions 条目 id 与 statement 必填")
        if not self.counterevidence:
            problems.append("决策件必须列反证（前景对称）")
        if not self.uncertainty:
            problems.append("决策件必须列不确定性")
        try:
            normalize_level(self.evidence_level)
        except ValueError as exc:
            problems.append(f"决策件 evidence_level 非法：{exc}")
        pred = str(self.predecessor_decision_id or "").strip()
        rel = str(self.relation_to_predecessor or "").strip()
        if rel and rel not in self.RELATIONS:
            problems.append(
                f"决策件 relation_to_predecessor 非法：{rel!r}（可选 {list(self.RELATIONS)}）")
        if rel and not pred:
            problems.append(
                f"决策件 {self.decision_id} 声明了跨期立场却未给出 predecessor_decision_id")
        if pred and not rel:
            problems.append(
                f"决策件 {self.decision_id} 给出 predecessor_decision_id 却未声明 relation_to_predecessor")
        return problems


@dataclass
class Draft:
    """C6。Author 产出。"""

    period: str
    declared_level: str
    sections: list[Section]
    decisions: list[DecisionItem]
    charts: list[dict] = field(default_factory=list)
    pending: list[str] = field(default_factory=list)

    @property
    def level(self) -> str:
        if not str(self.declared_level or "").strip():
            raise ValueError("declared_level 缺失：报告必须声明信息等级")
        return normalize_level(self.declared_level)

    CHART_TYPES = {"cards", "timeline", "bar", "table"}
    CHART_KEYS = {"cards": ("value", "label"), "timeline": ("date", "text"),
                 "bar": ("label", "value"), "table": ()}

    def validate(self) -> list[str]:
        problems = []
        if not self.sections:
            problems.append("C6 至少要有一个 section")
        for i, ch in enumerate(self.charts):
            kind = str(ch.get("type", ""))
            if kind not in self.CHART_TYPES:
                problems.append(
                    f"C6.charts[{i}] type 非法：{kind!r}（可选 {sorted(self.CHART_TYPES)}）")
                continue
            data = ch.get("data", [])
            if not isinstance(data, list) or not data:
                problems.append(f"C6.charts[{i}]（{kind}）data 必须为非空数组")
                continue
            if kind == "table":
                # table 的行是数组，列数由 columns 决定
                for j, row in enumerate(data):
                    if not isinstance(row, list) or not row:
                        problems.append(
                            f"C6.charts[{i}].data[{j}]（table）必须为非空数组行")
                continue
            for j, row in enumerate(data):
                if not isinstance(row, dict):
                    problems.append(f"C6.charts[{i}].data[{j}]（{kind}）必须是对象")
                    continue
                miss = [k for k in self.CHART_KEYS[kind] if k not in row]
                if miss:
                    problems.append(
                        f"C6.charts[{i}].data[{j}]（{kind}）缺字段 {miss}")
                if kind == "bar":
                    try:
                        float(row.get("value"))
                    except (TypeError, ValueError):
                        problems.append(
                            f"C6.charts[{i}].data[{j}]（bar）value 非数值：{row.get('value')!r}")
            if kind == "table" and not ch.get("columns"):
                problems.append(f"C6.charts[{i}]（table）缺 columns")
        # 跨期版本链（蓝图 §9）：同一报告内 predecessor 指向必须唯一，避免串线。
        seen_pred: dict[str, str] = {}
        for dec in self.decisions:
            pred = str(getattr(dec, "predecessor_decision_id", "") or "").strip()
            if not pred:
                continue
            if pred in seen_pred:
                problems.append(
                    f"C6.decisions 跨期指向重复：{pred} 同时被 "
                    f"{seen_pred[pred]} 与 {dec.decision_id} 引用")
            seen_pred[pred] = dec.decision_id
        return problems


SLIDE_KINDS = ("title", "section", "content", "decision", "closing")


@dataclass
class SlideSentence:
    """C7 单句。text 必须逐字来自 C6.sentences。"""

    text: str
    refs: list[str]


@dataclass
class Slide:
    """C7 单页。句子只从 C6 选取，视觉字段不得携带新论断。"""

    slide_id: str
    kind: str
    title: str
    sentences: list[SlideSentence]
    decision_refs: list[str] = field(default_factory=list)
    speaker_notes: str = ""
    visual: dict[str, Any] = field(default_factory=dict)

    def validate(self) -> list[str]:
        problems = []
        if not self.slide_id.strip():
            problems.append("C7.slide_id 不能为空")
        if self.kind not in SLIDE_KINDS:
            problems.append(f"C7.kind 非法：{self.kind!r}")
        if not self.title.strip():
            problems.append("C7.title 不能为空")
        return problems


@dataclass
class Deck:
    """C7。Presenter 产出：把 C6 派生为演示件，只删不造。"""

    period: str
    declared_level: str
    source_draft: str
    slides: list[Slide]
    style: dict[str, Any] = field(default_factory=dict)
    pending: list[str] = field(default_factory=list)

    @property
    def level(self) -> str:
        if not str(self.declared_level or "").strip():
            raise ValueError("declared_level 缺失：呈现件必须声明信息等级")
        return normalize_level(self.declared_level)

    def validate(self) -> list[str]:
        problems = []
        if not self.slides:
            problems.append("C7 至少要有一页")
        if not self.source_draft.strip():
            problems.append("C7.source_draft 必须指回 C6")
        seen: set[str] = set()
        for slide in self.slides:
            problems.extend(slide.validate())
            if slide.slide_id in seen:
                problems.append(f"C7.slide_id 重复 {slide.slide_id}")
            seen.add(slide.slide_id)
        return problems


@dataclass
class Receipt:
    """C8。调度器产出。"""

    run_id: str
    attempt: int
    artifact_paths: list[str]
    fingerprints: dict[str, str]
    manual_checklist_path: str

    def validate(self) -> list[str]:
        problems = []
        if not self.run_id.strip():
            problems.append("C8.run_id 不能为空")
        if self.attempt < 1:
            problems.append("C8.attempt 从 1 起")
        return problems


# ---------------------------------------------------------------- 解码


_FROM_DICT = {}


def _build(code: str, data: dict):
    """把落盘契约还原为数据类；无对应类的契约（C3/C8）返回 None。"""
    if code == "C0":
        return Brief(scope=str(data.get("scope", "")), period=str(data.get("period", "")),
                     cycle=str(data.get("cycle", "")), theme=str(data.get("theme", "")),
                     allowed_domains=list(data.get("allowed_domains") or []),
                     metric_ids=list(data.get("metric_ids") or []))
    if code == "C1":
        return RawItem(item_id=str(data.get("item_id", "")), url=str(data.get("url", "")),
                       domain=str(data.get("domain", "")), tier=str(data.get("tier", "")),
                       lang=str(data.get("lang", "")), snapshot_ref=str(data.get("snapshot_ref", "")),
                       fetched_at=str(data.get("fetched_at", "")))
    fn = _FROM_DICT.get(code)
    return fn(data) if fn else None


def contract_problems(code: str, data: dict) -> list[str]:
    """对落盘契约执行其自身 validate()——唯一入口与复验共用同一判据。"""
    obj = _build(code, data or {})
    if obj is None or not hasattr(obj, "validate"):
        return []
    try:
        return [f"{code}：{p}" for p in obj.validate()]
    except Exception as exc:  # noqa: BLE001 - 结构损坏必须如实报出
        return [f"{code}：反序列化失败 {type(exc).__name__}: {exc}"]


def candidate_from_dict(data: dict) -> Candidate:
    return Candidate(**{k: v for k, v in data.items()
                        if k in {"item_id", "dedup_key", "relevance_score",
                                 "info_gain", "filter_reason"}})


# 注册发生在全部解码函数定义之后，避免前向引用
_FROM_DICT.update({"C2": candidate_from_dict})


def claim_from_dict(data: dict) -> EvidenceClaim:
    return EvidenceClaim(**{k: v for k, v in data.items()
                            if k in {"claim_id", "statement", "locator",
                                     "level_basis", "self_level",
                                     "valid_from", "valid_to",
                                     "metric_id", "caliber_key", "ticket_id"}})


def unit_from_dict(data: dict) -> AnalysisUnit:
    return AnalysisUnit(**{k: v for k, v in data.items()
                           if k in {"unit_id", "statement", "confidence",
                                    "counterevidence", "third_party_response",
                                    "evidence_ids"}})


def draft_from_dict(data: dict) -> Draft:
    sections = [Section(title=s["title"],
                        sentences=[Sentence(text=x["text"], refs=list(x.get("refs", [])))
                                   for x in s.get("sentences", [])])
                for s in data.get("sections", [])]
    decisions = [DecisionItem(**{k: v for k, v in d.items()
                                 if k in {"decision_id", "statement", "evidence_level",
                                          "confidence", "counterevidence", "triggers",
                                          "vetoes", "uncertainty",
                                          "predecessor_decision_id",
                                          "relation_to_predecessor"}})
                 for d in data.get("decisions", [])]
    return Draft(period=data.get("period", ""),
                 declared_level=data.get("declared_level", ""),
                 sections=sections, decisions=decisions,
                 charts=[dict(c) for c in data.get("charts", [])],
                 pending=list(data.get("pending", [])))


def deck_from_dict(data: dict) -> Deck:
    slides = [Slide(
        slide_id=s["slide_id"], kind=s["kind"], title=s["title"],
        sentences=[SlideSentence(text=x["text"], refs=list(x.get("refs", [])))
                   for x in s.get("sentences", [])],
        decision_refs=list(s.get("decision_refs", [])),
        speaker_notes=s.get("speaker_notes", ""),
        visual=dict(s.get("visual", {})))
        for s in data.get("slides", [])]
    return Deck(period=data.get("period", ""),
                declared_level=data.get("declared_level", ""),
                source_draft=data.get("source_draft", ""),
                slides=slides, style=dict(data.get("style", {})),
                pending=list(data.get("pending", [])))


_FROM_DICT.update({"C4": claim_from_dict, "C5": unit_from_dict,
                   "C6": draft_from_dict, "C7": deck_from_dict})


# ---------------------------------------------------------------- 跨来源冲突裁决


def _norm_num(match: re.Match) -> str:
    number = float(match.group(0).replace(",", ""))
    return str(int(number)) if number.is_integer() else repr(number)


def _conflict_text(value: str) -> str:
    """归一化用于比较：全角转半角、数值写法统一（千分位/尾零）。不做语义等价。"""
    text = unicodedata.normalize("NFKC", value or "")
    return " ".join(_CONFLICT_NUM.sub(_norm_num, text).split())


def _freshness(claim: EvidenceClaim) -> str:
    """时效键：优先 valid_from，缺失时退回 valid_to；空值排最后。"""
    return str(claim.valid_from or claim.valid_to or "").strip()


def _conflict_score(claim: EvidenceClaim) -> tuple[int, int, str, bool]:
    """裁决分数：等级、独立性、时效、官方单一事实源。"""
    try:
        level = RANK[normalize_level(claim.self_level)]
    except ValueError:
        level = RANK["assumption"]
    basis = claim.level_basis or {}
    independent = int(basis.get("independent_count", 0) or 0)
    return (level, independent, _freshness(claim),
            str(basis.get("tier", "")) == "official")


def resolve_conflicts(claims: list[EvidenceClaim], period: str = "") -> list[dict[str, Any]]:
    """按唯一规则裁决同指标、同口径、同周期的冲突陈述。

    返回记录含 winner_claim_id / loser_claim_ids / unresolved / reason /
    rule_version。平级不可分时不选赢家，保留双方并标记未解决。
    """
    groups: dict[tuple[str, str, str], list[EvidenceClaim]] = {}
    for claim in claims:
        # 必须同时声明同指标与同口径才做冲突比较；历史裸 metric_id 不追溯强判。
        if not (str(claim.metric_id or "").strip()
                and str(claim.caliber_key or "").strip()):
            continue
        key = (str(claim.metric_id or "").strip(),
               str(claim.caliber_key or "").strip(), period)
        groups.setdefault(key, []).append(claim)

    records: list[dict[str, Any]] = []
    for (metric_id, caliber_key, group_period), items in sorted(groups.items()):
        distinct = {_conflict_text(item.statement) for item in items}
        base = {"rule_version": CONFLICT_RULE_VERSION,
                 "metric_id": metric_id, "caliber_key": caliber_key,
                 "period": group_period, "claim_ids": [i.claim_id for i in items],
                 "compared_fields": ["statement"]}
        if len(distinct) <= 1:
            records.append({**base, "resolved": True, "unresolved": False,
                            "winner_claim_id": items[0].claim_id,
                            "loser_claim_ids": [],
                            "reason": "同组陈述一致，无冲突"})
            continue

        ranked = sorted(items, key=_conflict_score, reverse=True)
        winner = ranked[0]
        winner_score = _conflict_score(winner)
        tied = [c for c in ranked[1:] if _conflict_score(c) == winner_score]
        if tied:
            records.append({**base, "resolved": False, "unresolved": True,
                            "winner_claim_id": None,
                            "loser_claim_ids": [c.claim_id for c in tied],
                            "reason": CONFLICT_RULES[-1]
                                       + "：保留双方，封顶等级并转人工"})
            continue

        labels = list(CONFLICT_RULES[:4])
        loser_scores = [_conflict_score(c) for c in ranked[1:]]
        applied = [label for idx, label in enumerate(labels)
                   if any(winner_score[idx] > score[idx] for score in loser_scores)]
        records.append({**base, "resolved": True, "unresolved": False,
                        "winner_claim_id": winner.claim_id,
                        "loser_claim_ids": [c.claim_id for c in ranked[1:]],
                        "reason": "；".join(applied) if applied else "排序键唯一可分"})
    return records


def conflict_problems(claims: list[EvidenceClaim], period: str = "") -> list[str]:
    """G2 用：存在未解决冲突即拦下；已裁决冲突不重复报问题。"""
    return [f"{r['metric_id'] or '(未命名指标)'}[{r['caliber_key'] or '默认口径'}] "
            f"平级不可分：{', '.join(r['claim_ids'])} 保留双方，转人工"
            for r in resolve_conflicts(claims, period) if r["unresolved"]]


def conflict_declaration_problems(claims: list[EvidenceClaim], declared: Any,
                                  period: str = "") -> list[str]:
    """校验 C4.conflicts 声明与唯一函数实算一致——冲突记录的机器持久化入口。

    只校验已声明的条目；未声明的条目不在此报错，G2 一律以实算结果为准，
    避免「未持久化」被放大成整链路阻断。
    """
    if declared is None:
        return []
    if not isinstance(declared, list):
        return ["C4.conflicts 必须是列表"]
    actual = {(r["metric_id"], r["caliber_key"], r["period"]): r
              for r in resolve_conflicts(claims, period)}
    problems: list[str] = []
    seen: set[tuple[str, str, str]] = set()
    for item in declared:
        if not isinstance(item, dict):
            problems.append("C4.conflicts 条目必须是对象")
            continue
        key = (str(item.get("metric_id", "")), str(item.get("caliber_key", "")),
               str(item.get("period", "")))
        if key in seen:
            problems.append(f"C4.conflicts 重复声明：{key[0]}[{key[1]}]")
        seen.add(key)
        if key not in actual:
            problems.append(f"C4.conflicts 声明了实算不存在的分组：{key[0]}[{key[1]}]")
            continue
        ref = actual[key]
        if str(item.get("rule_version", "")) != CONFLICT_RULE_VERSION:
            problems.append(
                f"C4.conflicts 规则版本过期：{key[0]}[{key[1]}] 声明 "
                f"{item.get('rule_version')!r}，当前 {CONFLICT_RULE_VERSION}")
        if bool(item.get("unresolved")) != bool(ref["unresolved"]):
            problems.append(f"C4.conflicts 未解决标记与实算不符：{key[0]}[{key[1]}]")
        if str(item.get("winner_claim_id") or "") != str(ref["winner_claim_id"] or ""):
            problems.append(f"C4.conflicts 赢家与实算不符：{key[0]}[{key[1]}]")
        if {str(c) for c in item.get("loser_claim_ids", [])} != set(ref["loser_claim_ids"]):
            problems.append(f"C4.conflicts 输家集合与实算不符：{key[0]}[{key[1]}]")
    return problems


# ---------------------------------------------------------------- 跨契约检查


def unreferenced_sentences(draft: Draft) -> list[str]:
    """返回没有 ref 的句子文本。门禁要求为 0。"""
    bad = []
    for section in draft.sections:
        for sentence in section.sentences:
            if not sentence.refs:
                bad.append(sentence.text)
    return bad


def broken_refs(draft: Draft, claim_ids: set[str]) -> list[str]:
    """返回无法在 C4 中解析的 ref。"""
    broken = []
    for section in draft.sections:
        for sentence in section.sentences:
            for ref in sentence.refs:
                if ref not in claim_ids:
                    broken.append(ref)
    return broken


def level_ceiling_violations(draft: Draft, levels: dict[str, str]) -> list[str]:
    """报告声称等级不得高于所引证据的最低秩。"""
    referenced = [levels[r] for s in draft.sections for sent in s.sentences
                  for r in sent.refs if r in levels]
    if not referenced:
        return ["报告未引用任何证据，却声明了等级"]
    floor = min(RANK[lvl] for lvl in referenced)
    if floor < RANK[draft.level]:
        return [f"报告声明 {draft.level}，但引用证据最低为 {floor}"]
    return []


def draft_sentences(draft: Draft) -> set[tuple[str, tuple[str, ...]]]:
    """C6 全部 (文本, refs) 二元组，是呈现层唯一的可引用语料。"""
    return {(sent.text, tuple(sent.refs))
            for section in draft.sections for sent in section.sentences}


def slide_subset_violations(deck: Deck, draft: Draft) -> list[str]:
    """呈现句必须逐字来自 C6，且 refs 与该句在草稿中的绑定一致。"""
    allowed = draft_sentences(draft)
    bad = []
    for slide in deck.slides:
        for sent in slide.sentences:
            if (sent.text, tuple(sent.refs)) not in allowed:
                bad.append(f"{slide.slide_id}: {sent.text}")
    return bad


def broken_decision_refs(deck: Deck, draft: Draft) -> list[str]:
    """decision_refs 必须回指本草稿的决策件，不能写假名。"""
    known = {d.decision_id for d in draft.decisions}
    return [ref for slide in deck.slides for ref in slide.decision_refs
            if ref not in known]


def deck_broken_refs(deck: Deck, claim_ids: set[str]) -> list[str]:
    """呈现句的 ref 必须能在 C4 解析。"""
    broken = []
    for slide in deck.slides:
        for sent in slide.sentences:
            for ref in sent.refs:
                if ref not in claim_ids:
                    broken.append(ref)
    return broken


def deck_level_ceiling_violations(deck: Deck, levels: dict[str, str],
                                  draft_level: str | None = None) -> list[str]:
    """呈现件等级不高于所引证据最低秩，也不得高于源草稿。"""
    referenced = [levels[r] for slide in deck.slides for sent in slide.sentences
                  for r in sent.refs if r in levels]
    if not referenced:
        return ["呈现件未引用任何证据，却声明了等级"]
    floor = min(RANK[lvl] for lvl in referenced)
    problems = []
    if floor < RANK[deck.level]:
        problems.append(f"呈现件声明 {deck.level}，但引用证据最低为 {floor}")
    if draft_level and RANK[deck.level] > RANK[draft_level]:
        problems.append(f"呈现件声明 {deck.level}，高于源草稿 {draft_level}")
    return problems


def deck_decision_gaps(deck: Deck, draft: Draft) -> list[str]:
    """每条决策件都必须上屏，避免呈现丢结论。"""
    covered = {ref for slide in deck.slides for ref in slide.decision_refs}
    return [d.decision_id for d in draft.decisions if d.decision_id not in covered]


def _normalize_words(text: str) -> str:
    return " ".join((text or "").split())


def deck_decision_text_gaps(deck: Deck, draft: Draft) -> list[str]:
    """决策件正文必须真的出现在页面上，而不只是挂个 id。

    仅凭 ``decision_refs`` 命中只能证明「提到了它」，证明不了「显示了它的内容」。
    """
    corpus = " ".join([_normalize_words(slide.title) for slide in deck.slides]
                       + [_normalize_words(sent.text) for slide in deck.slides
                          for sent in slide.sentences])
    return [d.decision_id for d in draft.decisions
            if _normalize_words(d.statement) not in corpus]


def no_gain_candidates(candidates: list[Candidate], threshold: float = 0.0) -> list[str]:
    """信息增量为 0 的候选不得进入整理（信息论落点）。"""
    return [c.item_id for c in candidates if c.info_gain <= threshold]


_PROSE_DIGITS = re.compile(r"\d")
_PROSE_LINK = re.compile(
    r"https?://|www\.|[\w-]+\.(?:com|org|net|gov|edu|io|cn|ai|dev)\b",
    re.IGNORECASE)


def _nested_texts(value) -> list[str]:
    """把 visual 这类嵌套结构摊平成字符串列表。"""
    if isinstance(value, str):
        return [value]
    if isinstance(value, dict):
        return [t for v in value.values() for t in _nested_texts(v)]
    if isinstance(value, (list, tuple)):
        return [t for v in value for t in _nested_texts(v)]
    return []


def slide_prose_violations(deck: Deck) -> list[str]:
    """呈现层自由文本字段不得夹带来源、数字或判断（蓝图 §6.2）。

    机器可判的部分：``speaker_notes`` 与 ``visual`` 不得含数字、链接或域名；
    标题含数字时须由同页句子承载。语义化判断留给人工清单。
    """
    problems = []
    for slide in deck.slides:
        notes = slide.speaker_notes or ""
        if _PROSE_DIGITS.search(notes):
            problems.append(f"C7.{slide.slide_id} speaker_notes 含数字，事实须由正文句子承载")
        if _PROSE_LINK.search(notes):
            problems.append(f"C7.{slide.slide_id} speaker_notes 含链接或域名，只描述讲述提示")
        for text in _nested_texts(slide.visual):
            if _PROSE_DIGITS.search(text):
                problems.append(f"C7.{slide.slide_id} visual 含数字，只描述版式")
            if _PROSE_LINK.search(text):
                problems.append(f"C7.{slide.slide_id} visual 含链接或域名，只描述版式")
        if _PROSE_DIGITS.search(slide.title or ""):
            body = "".join(sent.text for sent in slide.sentences)
            missing = sorted({n for n in _PROSE_DIGITS.findall(slide.title)} - set(body))
            if missing:
                problems.append(f"C7.{slide.slide_id} 标题含数字 {missing}，同页句子未承载")
    return problems


# ---------------------------------------------------------------- 自检

def _sample() -> tuple[Draft, dict[str, str]]:
    claim = EvidenceClaim(
        claim_id="clm-1", statement="官方统计显示指标上升。", locator="p.1#para-2",
        level_basis={"tier": "official", "source_count": 1, "independent_count": 0,
                     "archive_hash": "a" * 64, "locator": "p.1#para-2"},
        self_level="official_verified")
    draft = Draft(period="2026-12", declared_level="single_source",
                  sections=[Section(title="读数", sentences=[
                      Sentence(text="指标上升。", refs=["clm-1"])])],
                  decisions=[DecisionItem(decision_id="d-1", statement="指标上升。",
                                          evidence_level="single_source",
                                          confidence="low", counterevidence=["样本单月"],
                                          triggers=["连续两期下行"], vetoes=["口径未核"],
                                          uncertainty=["季节调整待核"])])
    return draft, {"clm-1": claim.level}


def self_test() -> int:
    draft, levels = _sample()
    assert not draft.validate()
    assert not unreferenced_sentences(draft)
    assert not broken_refs(draft, set(levels))
    assert not level_ceiling_violations(draft, levels)

    # 跨期版本链（蓝图 §9）：合法声明通过；四类畸形各被拦下
    base_kw = dict(statement="指标上升。", evidence_level="single_source",
                   confidence="low", counterevidence=["样本单月"],
                   triggers=["连续两期下行"], vetoes=["口径未核"],
                   uncertainty=["季节调整待核"])
    chained = Draft(period=draft.period, declared_level=draft.declared_level,
                    sections=draft.sections,
                    decisions=[DecisionItem(decision_id="d-1", **base_kw,
                                            predecessor_decision_id="d-prev",
                                            relation_to_predecessor="revised")])
    assert not chained.validate(), "合法跨期声明被误报"
    bad_rel = DecisionItem(decision_id="d-1", **base_kw,
                           predecessor_decision_id="d-prev",
                           relation_to_predecessor="maybe")
    assert any("relation_to_predecessor" in p for p in bad_rel.validate())
    no_pred = DecisionItem(decision_id="d-1", **base_kw,
                           relation_to_predecessor="confirmed")
    assert any("predecessor_decision_id" in p for p in no_pred.validate())
    no_rel = DecisionItem(decision_id="d-1", **base_kw,
                          predecessor_decision_id="d-prev")
    assert any("relation_to_predecessor" in p for p in no_rel.validate())
    dup = Draft(period=draft.period, declared_level=draft.declared_level,
                sections=draft.sections,
                decisions=[DecisionItem(decision_id="d-1", **base_kw,
                                        predecessor_decision_id="d-prev",
                                        relation_to_predecessor="confirmed"),
                           DecisionItem(decision_id="d-2", **base_kw,
                                        predecessor_decision_id="d-prev",
                                        relation_to_predecessor="overturned")])
    assert any("跨期指向重复" in p for p in dup.validate()), "重复跨期指向未被拦下"
    bare = AnalysisUnit(unit_id="u-0", statement="结论", confidence="medium",
                        counterevidence=[], third_party_response="",
                        evidence_ids=["clm-1"])
    assert any("反证" in p for p in bare.validate()), "空反证未被拦下"
    assert recompute_level({"tier": "official", "source_count": 1,
                            "independent_count": 0, "archive_hash": "x",
                            "locator": "p"}) == "official_verified"
    # locator 封顶（§6.1）：有 locator 才允许多源确认；缺失即使双源独立也最高 single_source
    assert recompute_level({"tier": "media", "source_count": 2,
                            "independent_count": 2,
                            "locator": "p"}) == "multi_confirmed"
    assert recompute_level({"tier": "media", "source_count": 2,
                            "independent_count": 2}) == "single_source"
    assert recompute_level({"tier": "official", "source_count": 1,
                            "independent_count": 0,
                            "archive_hash": "x"}) == "single_source"
    assert recompute_level({"tier": "media", "source_count": 1,
                            "independent_count": 9}) == "single_source"
    assert normalize_level("已核验") == "official_verified"

    # 冲突裁决：同口径平级不可分；等级更高者胜出
    tie = [EvidenceClaim(claim_id="c-low-a", statement="上升 1%。", locator="p1",
                         level_basis={"source_count": 1, "independent_count": 1},
                         self_level="single_source", metric_id="m-1",
                         caliber_key="headline"),
           EvidenceClaim(claim_id="c-low-b", statement="下降 1%。", locator="p2",
                         level_basis={"source_count": 1, "independent_count": 1},
                         self_level="single_source", metric_id="m-1",
                         caliber_key="headline")]
    record = resolve_conflicts(tie)[0]
    assert record["unresolved"] and record["winner_claim_id"] is None, record
    assert conflict_problems(tie), "平级冲突未被 G2 拦下"
    ranked = [EvidenceClaim(claim_id="c-off", statement="上升 1%。", locator="p1",
                            level_basis={"tier": "official", "source_count": 1,
                                            "independent_count": 0,
                                            "archive_hash": "x", "anchor": "a"},
                            self_level="official_verified", metric_id="m-1",
                            caliber_key="headline"),
              tie[1]]
    record = resolve_conflicts(ranked)[0]
    assert record["resolved"] and record["winner_claim_id"] == "c-off", record
    assert record["loser_claim_ids"] == ["c-low-b"], record
    assert not conflict_problems(ranked), "已裁决冲突不应被当成未解决"

    # 同级同独立性时，时效更新者胜
    stale = [EvidenceClaim(claim_id="c-old", statement="上升 1%。", locator="p1",
                           level_basis={"source_count": 1, "independent_count": 1},
                           self_level="single_source", metric_id="m-1",
                           caliber_key="headline", valid_from="2020-01"),
             EvidenceClaim(claim_id="c-new", statement="下降 1%。", locator="p2",
                           level_basis={"source_count": 1, "independent_count": 1},
                           self_level="single_source", metric_id="m-1",
                           caliber_key="headline", valid_from="2026-01")]
    record = resolve_conflicts(stale)[0]
    assert record["resolved"] and record["winner_claim_id"] == "c-new", record
    assert "时效" in record["reason"], record

    # 数值写法归一：1% / 1.0% / １％ 视为同一陈述，不误判为冲突
    wrote_same = [EvidenceClaim(claim_id="c-w-a", statement="增长 1%。", locator="p1",
                                level_basis={"source_count": 1, "independent_count": 1},
                                self_level="single_source", metric_id="m-2",
                                caliber_key="headline"),
                  EvidenceClaim(claim_id="c-w-b", statement="增长 １．０％。", locator="p2",
                                level_basis={"source_count": 1, "independent_count": 1},
                                self_level="single_source", metric_id="m-2",
                                caliber_key="headline")]
    rec = resolve_conflicts(wrote_same)[0]
    assert rec["resolved"] and not rec["unresolved"], rec
    assert not conflict_problems(wrote_same), "等价数值被误判为冲突"
    assert not conflict_declaration_problems(wrote_same, [dict(rec)])

    # C4.conflicts 持久化声明：与实算一致则不报，篡改或过期即报；未声明不拦
    declared = [dict(resolve_conflicts(tie)[0])]
    assert not conflict_declaration_problems(tie, declared), "正确声明被误报"
    assert conflict_declaration_problems(tie, None) == [], "未持久化不应被放大成阻断"
    assert any("版本" in p for p in conflict_declaration_problems(
        tie, [{**declared[0], "rule_version": "2000-01-01.1"}]))
    assert any("赢家" in p for p in conflict_declaration_problems(
        tie, [{**declared[0], "winner_claim_id": "c-low-a"}]))
    assert any("实算不存在" in p for p in conflict_declaration_problems(
        tie, [{"metric_id": "m-x", "caliber_key": "y"}]))
    assert conflict_declaration_problems(tie, {"metric_id": "m-1"})
    try:
        normalize_level("verified")
        raise AssertionError("verified 未被拒绝")
    except ValueError:
        pass

    # C7 呈现层：正常样本全过，四类违规各被拦下
    deck = Deck(period="2026-12", declared_level="single_source",
                source_draft="C6.v1.json",
                slides=[Slide(slide_id="s-1", kind="content", title="读数",
                              sentences=[SlideSentence(text="指标上升。", refs=["clm-1"])],
                              decision_refs=["d-1"])])
    assert not deck.validate()
    assert not slide_subset_violations(deck, draft)
    assert not deck_broken_refs(deck, set(levels))
    assert not deck_level_ceiling_violations(deck, levels, "single_source")
    assert not deck_decision_gaps(deck, draft)
    assert not deck_decision_text_gaps(deck, draft)

    # 决策句未上屏：挂了 id 不等于显示了内容
    silent = Deck(period="2026-12", declared_level="single_source",
                  source_draft="C6.v1.json",
                  slides=[Slide(slide_id="s-1", kind="content", title="读数",
                                sentences=[SlideSentence(text="读数。", refs=[])],
                                decision_refs=["d-1"])])
    assert deck_decision_gaps(silent, draft) == []
    assert deck_decision_text_gaps(silent, draft) == ["d-1"], "决策句未上屏未被拦截"

    forged = Deck(period="2026-12", declared_level="single_source",
                  source_draft="C6.v1.json",
                  slides=[Slide(slide_id="s-1", kind="content", title="读数",
                                sentences=[SlideSentence(text="编造的结论。", refs=["clm-x"])])])
    assert slide_subset_violations(forged, draft), "越界句子未被拦截"
    assert deck_broken_refs(forged, set(levels)), "断裂引用未被拦截"
    assert deck_decision_gaps(forged, draft) == ["d-1"], "决策件未上屏未被拦截"
    assert not broken_decision_refs(deck, draft)

    mismatched = Deck(period="2026-12", declared_level="single_source",
                      source_draft="C6.v1.json",
                      slides=[Slide(slide_id="s-1", kind="content", title="读数",
                                    sentences=[SlideSentence(text="指标上升。",
                                                             refs=["clm-002"])],
                                    decision_refs=["d-1"])])
    assert slide_subset_violations(mismatched, draft), "refs 张冠李戴未被拦截"

    fake_ref = Deck(period="2026-12", declared_level="single_source",
                    source_draft="C6.v1.json",
                    slides=[Slide(slide_id="s-1", kind="content", title="读数",
                                  sentences=[SlideSentence(text="指标上升。",
                                                           refs=["clm-01"])],
                                  decision_refs=["d-99"])])
    assert broken_decision_refs(fake_ref, draft) == ["d-99"], "假名 decision_refs 未被拦截"

    inflated = Deck(period="2026-12", declared_level="multi_confirmed",
                    source_draft="C6.v1.json",
                    slides=[Slide(slide_id="s-1", kind="content", title="读数",
                                  sentences=[SlideSentence(text="指标上升。", refs=["clm-1"])],
                                  decision_refs=["d-1"])])
    assert deck_level_ceiling_violations(inflated, levels, "single_source"), \
        "高于源草稿未被拦截"

    # 呈现层自由文本夹带：注入来源/数字/判断必须拦下
    clean_deck = Deck(period="2026-12", declared_level="single_source",
                     source_draft="C6.v1.json",
                     slides=[Slide(slide_id="s-1", kind="content", title="读数",
                                   sentences=[SlideSentence(text="指标上升。", refs=["clm-1"])],
                                   decision_refs=["d-1"],
                                   speaker_notes="朗读原文", visual={"palette": "dark"})])
    assert not slide_prose_violations(clean_deck)
    injected = Deck(period="2026-12", declared_level="single_source",
                    source_draft="C6.v1.json",
                    slides=[Slide(slide_id="s-1", kind="content", title="结论：硬着陆 2027",
                                  sentences=[SlideSentence(text="指标上升。", refs=["clm-1"])],
                                  decision_refs=["d-1"],
                                  speaker_notes="内部群消息：降息 50bp。",
                                  visual={"source": "匿名群聊", "url": "https://x.com/a"})])
    prose = slide_prose_violations(injected)
    assert any("speaker_notes" in p for p in prose), prose
    assert any("visual" in p for p in prose), prose
    assert any("标题含数字" in p for p in prose), prose
    print("[OK] 契约自检通过")
    return 0


if __name__ == "__main__":
    raise SystemExit(self_test())
