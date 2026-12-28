"""Agent 间产物契约（P1–P7）与跨契约不变量。

单一事实源：本模块定义 agent 管道中传递的全部数据结构。
零第三方依赖（仅标准库），便于离线自检与门禁复用。

硬约束（跨契约）：上层产物的信息等级不得高于其所引用条目的核验状态上限；
任何引用指针必须闭合（claim 引用的证据、报告引用的 claim 都必须存在）。
"""
from __future__ import annotations

import hashlib
import re
from dataclasses import asdict, dataclass, field
from typing import Any

SCHEMA_VERSION = "1.0"

THEMES = ("economy", "tech", "education", "international", "political", "society")
CYCLES = ("baseline", "weekly", "monthly", "quarterly", "annual")
VERIFICATION_LEVELS = ("verified", "media_unverified", "unverifiable")
# 秩越大越可信：verified > media_unverified > unverifiable
LEVEL_RANK = {name: rank for rank, name in enumerate(reversed(VERIFICATION_LEVELS))}
SOURCE_TIERS = ("Tier1", "Tier2", "Tier3", "Tier4", "Tier5")
CONFIDENCE = ("high", "medium", "low")

_HASH_RE = re.compile(r"^[0-9a-f]{64}$")
_ISO_RE = re.compile(r"^\d{4}-\d{2}-\d{2}T\d{2}:\d{2}:\d{2}(?:\.\d+)?Z$")
_URL_RE = re.compile(r"^https?://")


def sha256_hex(text: str) -> str:
    return hashlib.sha256(text.encode("utf-8")).hexdigest()


def _prefixed(prefix: str, messages: list[str]) -> list[str]:
    return [f"{prefix}: {message}" for message in messages]


# ---------------------------------------------------------------------------
# P1 ScopeContext —— 任务范围与规则（scope-resolver 产出）
# ---------------------------------------------------------------------------
@dataclass
class ScopeContext:
    theme: str
    dimension_path: list[str]
    period: str                       # YYYY-MM（年度为 YYYY）
    cycle: str
    source_whitelist: list[str]
    language_rules: dict[str, Any] = field(default_factory=dict)

    def validate(self) -> list[str]:
        problems: list[str] = []
        if self.theme not in THEMES:
            problems.append(f"theme 必须是 {THEMES} 之一，收到 {self.theme!r}")
        if not self.dimension_path or not all(isinstance(x, str) and x for x in self.dimension_path):
            problems.append("dimension_path 必须是非空字符串序列")
        if self.cycle not in CYCLES:
            problems.append(f"cycle 必须是 {CYCLES} 之一，收到 {self.cycle!r}")
        if not re.fullmatch(r"\d{4}(-\d{2})?", self.period):
            problems.append(f"period 须为 YYYY 或 YYYY-MM，收到 {self.period!r}")
        if not self.source_whitelist:
            problems.append("source_whitelist 不能为空（无白名单则采集无边界）")
        return _prefixed("P1", problems)

    def to_dict(self) -> dict[str, Any]:
        return asdict(self)


# ---------------------------------------------------------------------------
# P2 RawItem —— 原始采集条目（collector 产出）
# ---------------------------------------------------------------------------
@dataclass
class RawItem:
    item_id: str
    url: str
    title: str
    snippet: str
    published_at: str | None
    fetched_at: str
    source_hint: str
    content_hash: str

    def validate(self) -> list[str]:
        problems: list[str] = []
        if not self.item_id:
            problems.append("item_id 不能为空")
        if not _URL_RE.match(self.url):
            problems.append(f"url 必须为 http(s)，收到 {self.url!r}")
        if not _ISO_RE.match(self.fetched_at):
            problems.append(f"fetched_at 须为 UTC ISO8601（...Z），收到 {self.fetched_at!r}")
        if self.published_at is not None and not self.published_at.strip():
            problems.append("published_at 只能是 None 或非空字符串")
        if not _HASH_RE.match(self.content_hash):
            problems.append("content_hash 必须是 sha256 十六进制（64 位）")
        return _prefixed("P2", problems)

    def to_dict(self) -> dict[str, Any]:
        return asdict(self)


# ---------------------------------------------------------------------------
# P3 SourceRecord —— 归一化登记记录（normalizer 产出）
# ---------------------------------------------------------------------------
@dataclass
class SourceRecord:
    record_id: str
    norm_url: str
    host: str
    institution: str
    tier: str
    dedup_key: str
    first_seen_at: str
    raw_item_ids: list[str] = field(default_factory=list)

    def validate(self) -> list[str]:
        problems: list[str] = []
        if not self.record_id:
            problems.append("record_id 不能为空")
        if not _URL_RE.match(self.norm_url):
            problems.append(f"norm_url 必须为 http(s)，收到 {self.norm_url!r}")
        if not self.host:
            problems.append("host 不能为空")
        if self.tier not in SOURCE_TIERS:
            problems.append(f"tier 必须是 {SOURCE_TIERS} 之一，收到 {self.tier!r}")
        if not self.dedup_key:
            problems.append("dedup_key 不能为空（去重键）")
        if not _ISO_RE.match(self.first_seen_at):
            problems.append(f"first_seen_at 须为 UTC ISO8601（...Z），收到 {self.first_seen_at!r}")
        return _prefixed("P3", problems)

    def to_dict(self) -> dict[str, Any]:
        return asdict(self)


# ---------------------------------------------------------------------------
# P4 VerifiedClaim —— 核验后的论断（verifier 产出）
# ---------------------------------------------------------------------------
@dataclass
class VerifiedClaim:
    claim_id: str
    statement: str
    evidence_ids: list[str]
    verification_level: str
    ledger_ref: str

    def validate(self) -> list[str]:
        problems: list[str] = []
        if not self.claim_id:
            problems.append("claim_id 不能为空")
        if not self.statement.strip():
            problems.append("statement 不能为空")
        if not self.evidence_ids:
            problems.append("evidence_ids 不能为空（论断必须有证据指针）")
        if self.verification_level not in VERIFICATION_LEVELS:
            problems.append(
                f"verification_level 必须是 {VERIFICATION_LEVELS} 之一，"
                f"收到 {self.verification_level!r}"
            )
        if not self.ledger_ref:
            problems.append("ledger_ref 不能为空（台账条目引用）")
        return _prefixed("P4", problems)

    def to_dict(self) -> dict[str, Any]:
        return asdict(self)


# ---------------------------------------------------------------------------
# P5 AnalysisUnit —— 分析单元（analyst 产出）
# ---------------------------------------------------------------------------
@dataclass
class AnalysisUnit:
    unit_id: str
    metric: str
    value: str
    basis: str
    fc_refs: list[str] = field(default_factory=list)
    confidence: str = "low"

    def validate(self) -> list[str]:
        problems: list[str] = []
        if not self.unit_id:
            problems.append("unit_id 不能为空")
        if not self.metric.strip():
            problems.append("metric 不能为空")
        if self.value.strip() == "":
            problems.append("value 不能为空")
        if not self.basis.strip():
            problems.append("basis 不能为空（取值依据）")
        if self.confidence not in CONFIDENCE:
            problems.append(f"confidence 必须是 {CONFIDENCE} 之一，收到 {self.confidence!r}")
        return _prefixed("P5", problems)

    def to_dict(self) -> dict[str, Any]:
        return asdict(self)


# ---------------------------------------------------------------------------
# P6 ReportDraft —— 报告草稿（writer 产出，reviewer 校验）
# ---------------------------------------------------------------------------
@dataclass
class ReportSection:
    title: str
    claims: list[str]
    sources: list[str]

    def validate(self, prefix: str = "P6.section") -> list[str]:
        problems: list[str] = []
        if not self.title.strip():
            problems.append("title 不能为空")
        if not isinstance(self.claims, list) or not all(isinstance(c, str) for c in self.claims):
            problems.append("claims 必须是字符串序列")
        if not isinstance(self.sources, list) or not all(isinstance(s, str) for s in self.sources):
            problems.append("sources 必须是字符串序列")
        return _prefixed(prefix, problems)


@dataclass
class ReportDraft:
    schema_version: str
    period: str
    declared_level: str                 # 报告整体声称的信息等级（不得高于引用条目下限）
    sections: list[ReportSection]

    def validate(self) -> list[str]:
        problems: list[str] = []
        if self.schema_version != SCHEMA_VERSION:
            problems.append(f"schema_version 须为 {SCHEMA_VERSION}，收到 {self.schema_version!r}")
        if self.declared_level not in VERIFICATION_LEVELS:
            problems.append(
                f"declared_level 必须是 {VERIFICATION_LEVELS} 之一，收到 {self.declared_level!r}"
            )
        if not self.sections:
            problems.append("sections 不能为空")
        for index, section in enumerate(self.sections):
            problems.extend(section.validate(prefix=f"P6.section[{index}]"))
        return _prefixed("P6", problems)

    def to_dict(self) -> dict[str, Any]:
        return {
            "schema_version": self.schema_version,
            "period": self.period,
            "declared_level": self.declared_level,
            "sections": [asdict(s) for s in self.sections],
        }


# ---------------------------------------------------------------------------
# P7 PublishReceipt —— 发布回执（publisher 产出）
# ---------------------------------------------------------------------------
@dataclass
class PublishReceipt:
    run_id: str
    verdict: str                       # pass | blocked
    artifacts: list[str] = field(default_factory=list)
    fingerprints: dict[str, str] = field(default_factory=dict)

    def validate(self) -> list[str]:
        problems: list[str] = []
        if not self.run_id:
            problems.append("run_id 不能为空")
        if self.verdict not in ("pass", "blocked"):
            problems.append(f"verdict 必须是 pass|blocked，收到 {self.verdict!r}")
        if self.verdict == "pass":
            if not self.artifacts:
                problems.append("verdict=pass 时 artifacts 不能为空（无产物不得发布）")
            missing = [a for a in self.artifacts if a not in self.fingerprints]
            if missing:
                problems.append(f"以下产物缺指纹：{missing}")
            bad = [fp for fp in self.fingerprints.values() if not _HASH_RE.match(fp)]
            if bad:
                problems.append(f"指纹必须是 sha256 十六进制（64 位），收到 {bad}")
        return _prefixed("P7", problems)

    def to_dict(self) -> dict[str, Any]:
        return asdict(self)


# ---------------------------------------------------------------------------
# 跨契约校验
# ---------------------------------------------------------------------------
def validate_report_references(
    draft: ReportDraft,
    claims: dict[str, VerifiedClaim],
    records: dict[str, SourceRecord],
) -> list[str]:
    """引用闭合 + 信息等级上限检查。"""
    problems: list[str] = []
    referenced: list[str] = []
    for section in draft.sections:
        for source_id in section.sources:
            if source_id not in records:
                problems.append(f"P6 引用不存在的来源记录: {source_id!r}")
        for claim_id in section.claims:
            claim = claims.get(claim_id)
            if claim is None:
                problems.append(f"P6 引用不存在的 claim: {claim_id!r}")
                continue
            if claim_id not in referenced:
                referenced.append(claim_id)
            for evidence_id in claim.evidence_ids:
                if evidence_id not in records:
                    problems.append(
                        f"claim {claim_id!r} 引用不存在的证据记录: {evidence_id!r}"
                    )
    if referenced:
        floor = min(LEVEL_RANK[claims[c].verification_level] for c in referenced)
        if floor < LEVEL_RANK[draft.declared_level]:
            problems.append(
                f"信息等级越界：报告声明 {draft.declared_level}，"
                f"但引用条目最低核验等级低于该上限"
            )
    return problems


def validate_records(records) -> list[str]:
    """登记唯一性：dedup_key 不得重复。

    接受 ``SourceRecord`` 或其原始 dict（含字段非法者）：唯一性是登记层不变量，
    不能因单条字段校验失败而被过滤掉，否则重复键会静默漏检。
    normalizer 的语义是「冲突即合并」，重复键属必须拦截的结构错误。
    """
    def _field(item, name):
        if isinstance(item, dict):
            return item.get(name)
        return getattr(item, name, None)

    problems: list[str] = []
    seen: dict[str, str] = {}
    for item in records:
        key = _field(item, "dedup_key")
        rid = _field(item, "record_id")
        owner = seen.get(key)
        if owner is None:
            seen[key] = rid
        else:
            problems.append(f"dedup_key 重复：{key!r}（{owner} 与 {rid}）")
    return problems


def validate_evidence_closure(claims: dict[str, "VerifiedClaim"],
                             records: dict[str, "SourceRecord"]) -> list[str]:
    """全部 claim 的证据指针必须落在登记记录上。

    仅限被 P6 引用的 claim 会让「未被报告采用但已断裂」的 claim 长期潜伏；
    证据闭合是结构不变量，与是否被引用无关。
    """
    record_ids = set(records)
    problems: list[str] = []
    for claim in claims.values():
        for evidence_id in claim.evidence_ids:
            if evidence_id not in record_ids:
                problems.append(
                    f"claim {claim.claim_id!r} 引用不存在的证据记录: {evidence_id!r}"
                )
    return problems


# ---------------------------------------------------------------------------
# 离线自检
# ---------------------------------------------------------------------------
def self_test() -> int:
    """构造合法样本与三类违规样本，验证校验器行为；返回退出码。"""
    scope = ScopeContext(
        theme="economy",
        dimension_path=["dubai", "apartment"],
        period="2026-12",
        cycle="monthly",
        source_whitelist=["reuters.com", "sec.gov"],
    )
    assert scope.validate() == [], scope.validate()

    record = SourceRecord(
        record_id="rec-1",
        norm_url="https://example.com/a",
        host="example.com",
        institution="Example Wire",
        tier="Tier2",
        dedup_key="example.com|a",
        first_seen_at="2026-12-27T00:00:00Z",
    )
    assert record.validate() == [], record.validate()

    claim = VerifiedClaim(
        claim_id="clm-1",
        statement="某指标环比上升",
        evidence_ids=["rec-1"],
        verification_level="verified",
        ledger_ref="ledger:0001",
    )
    assert claim.validate() == [], claim.validate()

    draft = ReportDraft(
        schema_version=SCHEMA_VERSION,
        period="2026-12",
        declared_level="verified",
        sections=[ReportSection(title="概览", claims=["clm-1"], sources=["rec-1"])],
    )
    assert draft.validate() == [], draft.validate()
    assert validate_report_references(draft, {"clm-1": claim}, {"rec-1": record}) == []

    bad_scope = ScopeContext(theme="nope", dimension_path=[], period="12/2026",
                             cycle="daily", source_whitelist=[])
    assert bad_scope.validate(), "非法 P1 未被拦截"

    broken = ReportDraft(
        schema_version=SCHEMA_VERSION,
        period="2026-12",
        declared_level="verified",
        sections=[ReportSection(title="坏引用", claims=["clm-missing"], sources=["rec-missing"])],
    )
    broken_problems = validate_report_references(broken, {}, {})
    assert any("clm-missing" in p for p in broken_problems), "断裂 claim 引用未被拦截"
    assert any("rec-missing" in p for p in broken_problems), "断裂来源引用未被拦截"

    weak_claim = VerifiedClaim(
        claim_id="clm-weak",
        statement="未核验说法",
        evidence_ids=["rec-1"],
        verification_level="unverifiable",
        ledger_ref="ledger:0002",
    )
    weak = ReportDraft(
        schema_version=SCHEMA_VERSION,
        period="2026-12",
        declared_level="verified",
        sections=[ReportSection(title="越界", claims=["clm-weak"], sources=["rec-1"])],
    )
    assert validate_report_references(weak, {"clm-weak": weak_claim}, {"rec-1": record}), (
        "信息等级越界未被拦截"
    )

    # 登记唯一性与全量证据闭合
    dup_records = [
        SourceRecord(record_id="r-dup", norm_url="https://e.com/a", host="e.com",
                    institution="E", tier="Tier2", dedup_key="k",
                    first_seen_at="2026-12-27T00:00:00Z"),
        SourceRecord(record_id="r-dup2", norm_url="https://e.com/b", host="e.com",
                    institution="E", tier="Tier2", dedup_key="k",
                    first_seen_at="2026-12-27T00:00:00Z"),
    ]
    dup_problems = validate_records(dup_records)
    assert any("dedup_key 重复" in p for p in dup_problems), dup_problems
    orphan = {"clm-orphan": VerifiedClaim(
        claim_id="clm-orphan", statement="未被报告引用的断裂论断",
        evidence_ids=["rec-ghost"], verification_level="media_unverified",
        ledger_ref="ledger:9") }
    orphan_problems = validate_evidence_closure(orphan, {"rec-1": record})
    assert any("rec-ghost" in p for p in orphan_problems), orphan_problems
    assert validate_records([record]) == [] and validate_evidence_closure(
        {"clm-1": claim}, {"rec-1": record}) == []

    print("[OK] 契约自检通过：合法样本放行；非法 P1、断裂 claim/来源引用、等级越界、"
          "dedup_key 重复、未引用 claim 的证据断裂均被拦截")
    return 0


if __name__ == "__main__":
    raise SystemExit(self_test())
