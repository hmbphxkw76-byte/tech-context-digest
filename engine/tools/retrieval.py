"""缺口驱动定向补证：gap -> retrieval ticket -> collector 受控补采 -> G2 复核。

依据 engine/docs/rebuild-blueprint.md §6.3 与 §7（v3.3 增补）。

定位与边界（硬性）：
- 本模块只做「工单」的状态机与一致性判定，**不做来源合规裁决**：域能否入库一律走
  ``policy.check_domain``；采集器抓什么仍由 ``source_match.match`` 决定。
- **不提供自动写白名单的接口**：新增域名仍是人工「申请—裁定—留痕」。本模块最多生成
  待裁定的 ``planned`` 工单，等待人工批准（``approve_ticket``）后才可佐证。
- 幂等：``ticket_id = f"{theme}:{period}:{gap_id}"`` 稳定；同 id 重试复用，
  ``attempts`` 追加，不覆盖已批准工单。

工单状态机：
    planned --人工批准--> approved --采集落快照--> collected --G2 通过--> closed
        \\__拒绝--> rejected
只有 approved / collected / closed 的工单可为其 claim 佐证；planned / rejected 一律拦。
"""
from __future__ import annotations

import json
from dataclasses import asdict, dataclass, field
from pathlib import Path
from typing import Any

from engine.tools import contracts as C
from engine.tools import policy as P

ROOT = Path(__file__).resolve().parents[2]
PROCESSED_ROOT = ROOT / "data" / "processed"

GAP_KINDS = ("缺独立官方源", "缺政策面", "缺量化", "缺时效", "其他", "说明")
GAP_STATUSES = ("open", "ticketed", "closed")
TICKET_STATUSES = ("planned", "approved", "collected", "closed", "rejected")
# 只有这些状态的工单可以支撑 claim
SUPPORTING_STATUSES = ("approved", "collected", "closed")
# 可自动签发的候选来源类型（与 source_match.CEILING 对齐）
CANDIDATE_TYPES = ("official", "organization")

# drive_e2e 合成样本 run 前缀：此类 run 不得写生产登记簿/归档（与 ledger.compact 约定同源）
SYNTHETIC_RUN_PREFIX = "verify-"


def is_synthetic_run(run_id: str) -> bool:
    """是否为验证夹具合成的 run（不入库、不写生产数据层）。"""
    return str(run_id or "").startswith(SYNTHETIC_RUN_PREFIX)


@dataclass
class Gap:
    """登记簿里的一条证据缺口（source_registry.json::gaps）。"""

    gap_id: str
    kind: str = "其他"
    metric_id: str = ""
    needed_tier: str = "official"
    status: str = "open"
    ticket_id: str = ""
    note: str = ""

    def validate(self) -> list[str]:
        problems = []
        if not self.gap_id.strip():
            problems.append("Gap.gap_id 不能为空")
        if self.kind not in GAP_KINDS:
            problems.append(f"Gap.kind 非法：{self.kind!r}（可选 {GAP_KINDS}）")
        if self.status not in GAP_STATUSES:
            problems.append(f"Gap.status 非法：{self.status!r}（可选 {GAP_STATUSES}）")
        return problems


@dataclass
class RetrievalTicket:
    """缺口驱动的定向补证工单：限定域、限定等级、状态机受控。"""

    ticket_id: str
    gap_id: str
    theme: str
    period: str
    target_domains: list[str] = field(default_factory=list)
    needed_tier: str = "official"
    status: str = "planned"
    attempts: list[dict] = field(default_factory=list)
    created_at: str = ""
    updated_at: str = ""

    def validate(self) -> list[str]:
        problems = []
        for name in ("ticket_id", "gap_id", "theme", "period"):
            if not str(getattr(self, name, "")).strip():
                problems.append(f"RetrievalTicket.{name} 不能为空")
        if self.status not in TICKET_STATUSES:
            problems.append(f"RetrievalTicket.status 非法：{self.status!r}"
                            f"（可选 {TICKET_STATUSES}）")
        return problems

    @property
    def supporting(self) -> bool:
        return self.status in SUPPORTING_STATUSES


# ---------------------------------------------------------------- 序列化


def gap_to_dict(gap: Gap) -> dict:
    return {
        "gap_id": gap.gap_id, "kind": gap.kind, "metric_id": gap.metric_id,
        "needed_tier": gap.needed_tier, "status": gap.status,
        "ticket_id": gap.ticket_id, "note": gap.note,
    }


def ticket_to_dict(ticket: RetrievalTicket) -> dict:
    return {
        "ticket_id": ticket.ticket_id, "gap_id": ticket.gap_id,
        "theme": ticket.theme, "period": ticket.period,
        "target_domains": list(ticket.target_domains),
        "needed_tier": ticket.needed_tier, "status": ticket.status,
        "attempts": [dict(a) for a in ticket.attempts],
        "created_at": ticket.created_at, "updated_at": ticket.updated_at,
    }


def ticket_from_dict(data: dict) -> RetrievalTicket:
    keys = {"ticket_id", "gap_id", "theme", "period", "target_domains",
            "needed_tier", "status", "attempts", "created_at", "updated_at"}
    return RetrievalTicket(**{k: v for k, v in data.items() if k in keys})


def gaps_from_registry(data: dict) -> list[Gap]:
    """从登记簿读取 gaps，兼容旧格式（字符串数组）与新格式（对象数组）。"""
    raw = (data or {}).get("gaps", []) or []
    business_line = str((data or {}).get("business_line", ""))
    out: list[Gap] = []
    for index, item in enumerate(raw, start=1):
        fallback_id = gap_id_for(business_line, index)
        if isinstance(item, str):
            out.append(Gap(gap_id=fallback_id, kind="其他", note=item))
            continue
        if not isinstance(item, dict):
            continue
        out.append(Gap(
            gap_id=str(item.get("gap_id") or fallback_id),
            kind=str(item.get("kind") or "其他"),
            metric_id=str(item.get("metric_id") or ""),
            needed_tier=str(item.get("needed_tier") or "official"),
            status=str(item.get("status") or "open"),
            ticket_id=str(item.get("ticket_id") or ""),
            note=str(item.get("note") or ""),
        ))
    return out


def write_gaps(path: Path, base: dict, gaps: list[Gap]) -> None:
    """把结构化 gaps 写回登记簿（保留其余字段）。"""
    data = dict(base or {})
    data["gaps"] = [gap_to_dict(g) for g in gaps]
    path.write_text(json.dumps(data, ensure_ascii=False, indent=2) + "\n",
                    encoding="utf-8")


def load_tickets(path: Path) -> list[RetrievalTicket]:
    if not path.exists():
        return []
    data = json.loads(path.read_text(encoding="utf-8"))
    rows = data.get("tickets", []) if isinstance(data, dict) else data
    return [ticket_from_dict(r) for r in rows if isinstance(r, dict)]


def save_tickets(path: Path, tickets: list[RetrievalTicket]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(
        json.dumps({"tickets": [ticket_to_dict(t) for t in tickets]},
                   ensure_ascii=False, indent=2) + "\n",
        encoding="utf-8")


# ---------------------------------------------------------------- ID 与签发


def gap_id_for(business_line: str, index: int) -> str:
    base = str(business_line or "").strip()
    return f"{base}#{index}" if base else f"gap-{index}"


def ticket_id_for(theme: str, period: str, gap_id: str) -> str:
    return f"{theme}:{period}:{gap_id}"


def _weak_gap_row(finding: dict, business_line: str, index: int) -> Gap | None:
    """单条审计发现 → 登记簿缺口；不可行动（如 W2 锚点过短）返回 None。"""
    whys = [str(w) for w in (finding or {}).get("why", [])]
    if not any(w.startswith(("W3", "W4")) for w in whys):
        return None
    claim_id = str((finding or {}).get("claim_id", ""))
    return Gap(
        gap_id=gap_id_for(business_line, index),
        kind="缺独立官方源", metric_id=claim_id, needed_tier="official",
        status="open", ticket_id="",
        note=f"对抗审计：{'；'.join(whys)}（claim {claim_id}）")


def weakness_gaps(run_id: str, business_line: str, start_index: int = 2) -> list[Gap]:
    """把对抗审计的薄弱项映射为登记簿缺口（蓝图 §6.3 的受控补证入口）。

    只映射**可行动**的两类：W3 单源官方（需第二独立来源）、W4 非官方类型（需更高等级来源）。
    W2（锚点过短）属表述质量，不进缺口登记册——避免工单泛化稀释真正缺口。
    用 ``metric_id`` 承载 claim_id 以便溯源与幂等去重。
    """
    from engine.tools import evidence_audit as EA

    report = EA.audit_run(run_id)
    gaps: list[Gap] = []
    index = int(start_index)
    for finding in report.get("findings", []):
        row = _weak_gap_row(finding, business_line, index)
        if row is None:
            continue
        gaps.append(row)
        index += 1
    return gaps


def issue_ticket(gap: Gap, theme: str, period: str,
                 target_domains: list[str] | None = None,
                 now: str = "") -> RetrievalTicket:
    """为缺口签发定向工单（初始 planned，未获批不可佐证）。"""
    domains = sorted({str(d).strip() for d in (target_domains or [])
                      if str(d).strip()})
    return RetrievalTicket(
        ticket_id=ticket_id_for(theme, period, gap.gap_id),
        gap_id=gap.gap_id, theme=theme, period=period,
        target_domains=domains, needed_tier=gap.needed_tier or "official",
        status="planned", created_at=now, updated_at=now)


def approve_ticket(ticket: RetrievalTicket, *, domain: str, allowed: bool,
                   now: str = "") -> None:
    """人工裁定：拒绝即 rejected；批准时把实际采用域纳入定向范围。

    调用方须先自行用 ``policy.check_domain`` 判定 ``allowed``，本函数不复制裁决。
    """
    if not allowed:
        ticket.status = "rejected"
    else:
        domain = str(domain or "").strip()
        if domain and domain not in ticket.target_domains:
            ticket.target_domains = sorted(set(ticket.target_domains) | {domain})
        ticket.status = "approved"
    ticket.updated_at = now


def close_gap(gap: Gap, ticket: RetrievalTicket, now: str = "") -> None:
    gap.status = "closed"
    gap.ticket_id = ticket.ticket_id
    ticket.status = "closed"
    ticket.updated_at = now


# ---------------------------------------------------------------- 候选与检索


def candidate_domains(profile: dict, *, exclude: Any = (),
                      types: tuple[str, ...] = CANDIDATE_TYPES) -> list[str]:
    """从主题白名单挑未覆盖的候选官方域，按 priority 升序——供签发定向工单。

    只在**已登记白名单内**挑选，绝不引入未裁定域名。
    """
    covered = {_norm_host(str(d)) for d in (exclude or ())}
    entries = (profile or {}).get("sources", {}).get("whitelist", []) or []
    picked = [e for e in entries
              if str(e.get("type", "")) in types
              and _norm_host(str(e.get("domain", ""))) not in covered]
    picked.sort(key=lambda e: (int(e.get("priority", 999)),
                               _norm_host(str(e.get("domain", "")))))
    return [str(e.get("domain", "")) for e in picked]


def _norm_host(value: str) -> str:
    return (value or "").strip().lower().removeprefix("www.")


def find_registry(*, theme: str = "", period: str = "",
                  scope: str = "") -> tuple[Path | None, dict]:
    """定位本期登记簿：优先 business_line == scope，其次 business_line 含 theme。"""
    best: tuple[Path | None, dict] = (None, {})
    if not PROCESSED_ROOT.exists():
        return best
    for path in sorted(PROCESSED_ROOT.rglob("source_registry.json")):
        try:
            data = json.loads(path.read_text(encoding="utf-8"))
        except (OSError, ValueError):
            continue
        if not isinstance(data, dict):
            continue
        if period and str(data.get("period", "")) != period:
            continue
        line = str(data.get("business_line", ""))
        if scope and line == scope:
            return path, data
        if theme and theme in line and best[0] is None:
            best = (path, data)
    return best


# ---------------------------------------------------------------- 门禁校验


def ticket_problems(claims: Any, tickets: Any, *, theme: str = "",
                    policy_data: dict | None = None,
                    known_gap_ids: Any = ()) -> list[str]:
    """G2 的一致性校验：挂工单的证据必须由已获批、同域的工单佐证。

    - claim.ticket_id 非空 -> 工单必须存在且状态可佐证；
    - claim 的来源域不得超出工单定向范围；
    - 工单自身的每个定向域都必须通过 ``policy.check_domain``（含主题白名单）。
    """
    problems: list[str] = []
    rows = list(tickets or [])
    by_id = {t.ticket_id: t for t in rows if isinstance(t, RetrievalTicket)}
    claim_rows = [c if isinstance(c, C.EvidenceClaim) else C.claim_from_dict(c)
                  for c in (claims or [])]
    known = set(known_gap_ids or ())

    for claim in claim_rows:
        ticket_id = str(getattr(claim, "ticket_id", "") or "")
        if not ticket_id:
            continue
        ticket = by_id.get(ticket_id)
        if ticket is None:
            problems.append(f"G2：{claim.claim_id} 引用不存在的补证工单 {ticket_id}")
            continue
        if not ticket.supporting:
            problems.append(
                f"G2：{claim.claim_id} 的工单 {ticket_id} 状态为 {ticket.status}，"
                f"未获批工单不得佐证")
        domain = str((claim.level_basis or {}).get("domain", "") or "")
        if ticket.target_domains and domain and domain not in ticket.target_domains:
            problems.append(
                f"G2：{claim.claim_id} 的来源域 {domain} 超出工单 {ticket_id} "
                f"的定向范围 {ticket.target_domains}")

    for ticket in rows:
        for domain in ticket.target_domains:
            ok, why = P.check_domain(domain, policy_data, theme)
            if not ok:
                problems.append(
                    f"G2：工单 {ticket.ticket_id} 的定向域 {domain} 不合规：{why}")
        if known and ticket.gap_id not in known:
            problems.append(
                f"G2：工单 {ticket.ticket_id} 的 gap_id 未登记：{ticket.gap_id}")
    return problems


# ---------------------------------------------------------------- 自检


def self_test() -> int:
    ok = "ok"
    assert is_synthetic_run("verify-e2e") and is_synthetic_run("verify-japan")
    assert not is_synthetic_run("f9b850017687801b") and not is_synthetic_run("")
    # 字符串 gaps 兼容
    legacy = gaps_from_registry({"business_line": "x/y", "gaps": ["旧缺口"]})
    assert len(legacy) == 1 and legacy[0].gap_id == "x/y#1" \
        and legacy[0].note == "旧缺口" and legacy[0].kind == "其他"
    structured = gaps_from_registry(
        {"business_line": "x/y", "gaps": [{"gap_id": "x/y#1",
                                          "kind": "缺政策面", "status": "open"}]})
    assert structured[0].kind == "缺政策面"

    # 工单签发与幂等 id（同 gap 复用同 id）
    gap_a = Gap(gap_id="x/y#1", kind="缺独立官方源")
    t1 = issue_ticket(gap_a, "economy", "2026-12", ["imf.org"], now=ok)
    t2 = issue_ticket(gap_a, "economy", "2026-12", ["imf.org"], now=ok)
    assert t1.ticket_id == t2.ticket_id == "economy:2026-12:x/y#1"
    assert t1.status == "planned" and not t1.supporting

    approve_ticket(t1, domain="imf.org", allowed=True, now=ok)
    assert t1.status == "approved" and t1.supporting
    approved = t1

    # 未获批 / 跨域 / 不存在（不同 gap，避免同 id 相互覆盖）
    gap_b = Gap(gap_id="x/y#2", kind="缺政策面")
    planned = issue_ticket(gap_b, "economy", "2026-12", ["imf.org"])
    assert planned.status == "planned"

    def claim(tid: str, domain: str = "imf.org") -> dict:
        return {"claim_id": f"clm-{tid}-{domain}", "statement": "x。",
                "locator": "p.1", "level_basis": {"domain": domain},
                "self_level": "single_source", "ticket_id": tid}

    problems = ticket_problems(
        [claim(planned.ticket_id), claim(approved.ticket_id, "worldbank.org"),
         claim("ghost")],
        [planned, approved], theme="economy")
    joined = "；".join(problems)
    assert "未获批工单不得佐证" in joined, joined
    assert "超出工单" in joined, joined
    assert "不存在的补证工单 ghost" in joined, joined
    assert not any("imf.org 超出" in p for p in problems), joined

    # 干净用例不报
    clean = ticket_problems([claim(approved.ticket_id)], [approved],
                            theme="economy")
    assert not clean, clean

    # 候选域只在白名单内、排除已覆盖
    profile = {"sources": {"whitelist": [
        {"domain": "imf.org", "type": "official", "priority": 1},
        {"domain": "bis.org", "type": "official", "priority": 2},
        {"domain": "reuters.com", "type": "media", "priority": 3},
    ]}}
    assert candidate_domains(profile) == ["imf.org", "bis.org"]
    assert candidate_domains(profile, exclude=["imf.org"]) == ["bis.org"]

    # 状态机闭拢
    closed = issue_ticket(gap_a, "economy", "2026-12", ["imf.org"])
    approve_ticket(closed, domain="imf.org", allowed=True)
    close_gap(gap_a, closed)
    assert gap_a.status == "closed" and closed.status == "closed"

    # 薄弱项派生：W3/W4 可转缺口；W2（表述质量）不转，避免工单泛化
    actionable = _weak_gap_row({"claim_id": "clm-09",
                                "why": ["W3单源官方"]}, "japan/2026-12", 2)
    assert actionable is not None and actionable.metric_id == "clm-09"
    assert actionable.gap_id == "japan/2026-12#2"
    assert _weak_gap_row({"claim_id": "clm-10", "why": ["W2锚点过短(22字)"]},
                         "japan/2026-12", 3) is None
    mixed = _weak_gap_row({"claim_id": "clm-06",
                           "why": ["W2锚点过短(22字)", "W4非官方类型(organization)"]},
                          "japan/2026-12", 4)
    assert mixed is not None and mixed.kind == "缺独立官方源"
    print("[retrieval] self_test OK")
    return 0


if __name__ == "__main__":
    raise SystemExit(self_test())
