"""Agent 工具层：底层纯函数 + CrewAI 包装。

每个 agent 至少一个可离线验证的真实工具（见 ``AGENT_TOOLS`` 映射）。
网络工具（``fetch_url``）失败时返回结构化错误，不抛断管线。
"""
from __future__ import annotations

import hashlib
import json
import urllib.request
from datetime import datetime, timezone
from pathlib import Path
from urllib.parse import urlparse
from typing import Any

from engine.tools import feed_fetch as ff
from engine.tools import source_normalize as sn

ROOT = Path(__file__).resolve().parents[2]
LAYOUT_PATH = ROOT / "engine" / "tools" / "layout.json"
FACT_CARDS_DIR = ROOT / "engine" / "fact_cards"
TEMPLATES_DIR = ROOT / "engine" / "templates"


def sha256_hex(text: str) -> str:
    return hashlib.sha256(text.encode("utf-8")).hexdigest()


# --- scope-resolver -------------------------------------------------------
def load_layout() -> dict:
    """读取目录结构单一事实源 layout.json。"""
    return json.loads(LAYOUT_PATH.read_text(encoding="utf-8"))


def resolve_scope(theme: str, category: str, region: str | None = None,
                 subcategory: str | None = None) -> dict:
    """按 layout.json 声明的维度顺序生成 dimension_path；维度序不符即报错。"""
    layout = load_layout()
    spec = layout["themes"].get(theme)
    if spec is None:
        raise ValueError(f"layout.json 未注册主题 {theme!r}")
    provided = {"region": region, "category": category, "subcategory": subcategory}
    missing = [d for d in spec["dimensions"]
               if provided.get(d) is None and d not in spec.get("optional_dimensions", [])]
    if missing:
        raise ValueError(f"主题 {theme!r} 缺少必填维度：{missing}")
    path = [provided[d] for d in spec["dimensions"] if provided.get(d) is not None]
    return {"theme": theme, "dimensions": list(spec["dimensions"]), "dimension_path": path}


# --- collector ------------------------------------------------------------
def _utc_now() -> str:
    """UTC ISO8601（秒级，Z 后缀），供 P2 fetched_at 使用。"""
    return datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")


def fetch_url(url: str, timeout: int = 10, max_bytes: int = 65536) -> dict:
    """抓取 URL 前若干字节并给出 P2 所需字段；失败返回 ok=False，不抛异常。"""
    try:
        request = urllib.request.Request(
            url, headers={"User-Agent": "tech-context-digest-agent/0.1"}
        )
        with urllib.request.urlopen(request, timeout=timeout) as response:
            raw = response.read(max_bytes)
            status = response.status
            final_url = response.geturl()
        text = raw.decode("utf-8", errors="replace")
        return {
            "ok": True,
            "url": url,
            "final_url": final_url,
            "status": status,
            "text_head": text[:4000],
            "content_hash": sha256_hex(text),
            "item_id": sha256_hex(final_url or url)[:16],
            "fetched_at": _utc_now(),
        }
    except Exception as exc:  # noqa: BLE001 - 工具层必须把失败结构化
        return {"ok": False, "url": url, "item_id": sha256_hex(url)[:16],
                "fetched_at": _utc_now(), "error": f"{type(exc).__name__}: {exc}"}


def fetch_feed(url: str, timeout: int = 10) -> dict:
    """抓取 RSS/Atom 并解析为 P2 兼容条目（与采集器同一解析口径）。

    热点监测系统与 agent 采集器共用 ``feed_fetch`` 原语，避免两处平行实现
    导致去重键、日期与 ID 口径分裂。
    """
    payload, status, note = ff.download(url, timeout)
    if payload is None:
        return {"ok": False, "url": url, "status": status, "error": note}
    fetched_at = _utc_now()
    items = [{
        "item_id": row["id"],
        "url": row["url"],
        "title": row["title"],
        "snippet": row["summary"],
        "published_at": row["published_at"] or None,
        "fetched_at": fetched_at,
        "source_hint": row["source_name"],
        "content_hash": sha256_hex(row["summary"]),
    } for row in ff.parse_feed(payload, {"id": "agent-collector",
                                        "name": url, "tier": "media"})]
    return {"ok": True, "url": url, "status": status, "items": items,
            "fetched_at": fetched_at}


# --- normalizer -----------------------------------------------------------
def normalize_source(url: str, institution: str = "", tier: str = "") -> dict:
    """归一化 URL / 主机 / 去重键。

    单一事实源为 ``engine/tools/source_normalize.py``（NFKC、去跟踪参数、
    注册域主机键）；本函数只补登记口径的 path/dedup_key，不再平行实现清洗。
    """
    norm_url = sn.normalize_url(url)
    host = sn.host_key(url)
    parsed = urlparse(norm_url) if norm_url else None
    if parsed is not None and norm_url.endswith("/") and parsed.path != "/":
        norm_url = norm_url.rstrip("/")
        parsed = urlparse(norm_url)
    path = parsed.path.rstrip("/") if parsed is not None else ""
    return {
        "norm_url": norm_url,
        "host": host,
        "institution": sn.normalize_publisher(institution),
        "tier": tier,
        "dedup_key": f"{host}|{path}",
    }


# --- verifier -------------------------------------------------------------
def classify_verification(evidence_count: int, has_primary: bool, cross_confirmed: bool) -> str:
    """双源且含一手且交叉一致才 verified；有证据为 media_unverified；否则 unverifiable。"""
    if evidence_count >= 2 and has_primary and cross_confirmed:
        return "verified"
    if evidence_count >= 1:
        return "media_unverified"
    return "unverifiable"


LEDGER_GENESIS = "0" * 64


def ledger_digest(prev_digest: str | None, payload: dict) -> str:
    """台账哈希链下一环。

    口径与 ``engine/tools/verification_ledger.compute_hash`` 完全一致：
    ``sha256((prev or GENESIS) + canonical_json(payload))``，使 agent 产出的
    ``ledger_ref`` 能与审计台账互验。两套算法并存时台账无法对账。
    """
    body = json.dumps(payload, ensure_ascii=False, sort_keys=True,
                      separators=(",", ":"), default=str)
    return sha256_hex(f"{prev_digest or LEDGER_GENESIS}{body}")


# --- analyst --------------------------------------------------------------
def load_fact_cards() -> list:
    """加载全部事实卡片 JSON（保留原结构，标注来源文件名）。"""
    cards = []
    for path in sorted(FACT_CARDS_DIR.glob("*.json")):
        cards.append({"source": path.name, "data": json.loads(path.read_text(encoding="utf-8"))})
    return cards


def fact_card_ids() -> set[str]:
    """全部事实卡片的 ``card_id`` 集合（供 fc_refs 闭合校验）。"""
    ids: set[str] = set()
    for card in load_fact_cards():
        data = card.get("data") or {}
        for item in data.get("cards", []) or []:
            cid = item.get("card_id")
            if isinstance(cid, str):
                ids.add(cid)
    return ids


# --- writer ---------------------------------------------------------------
def load_template(report_type: str, cycle: str) -> str | None:
    """读取 engine/templates/<type>/prompt-<cycle>-template.md，不存在返回 None。"""
    path = TEMPLATES_DIR / report_type / f"prompt-{cycle}-template.md"
    return path.read_text(encoding="utf-8") if path.exists() else None


# --- reviewer -------------------------------------------------------------
def check_draft(run_id: str, runtime_root: Path | None = None) -> dict:
    """对落盘产物执行契约校验：条目级字段 + 引用闭合 + 信息等级上限。

    容错约定：任何畸形条目（字段缺失 / 类型错误 / 枚举非法）一律转为 problems，
    校验器自身不得因坏数据崩溃。
    """
    from engine.agents import store
    from engine.agents.contracts import (
        AnalysisUnit, ReportDraft, ReportSection, SourceRecord, VerifiedClaim,
        validate_evidence_closure, validate_records, validate_report_references,
    )

    root = Path(runtime_root) if runtime_root else store.run_dir(run_id)
    problems: list[str] = []

    def _load(name: str):
        try:
            return store.read_json(root / name)
        except FileNotFoundError:
            return None

    records_raw = _load("P3.json")
    claims_raw = _load("P4.json")
    draft_raw = _load("P6.json")
    raw_items = _load("P2.json") or []
    scope_raw = _load("P1.json")
    missing = [name for name, value in (("P3", records_raw), ("P4", claims_raw),
                                        ("P6", draft_raw)) if value is None]
    if missing:
        return {"run_id": run_id, "passed": False,
                "problems": [f"缺少必需产物：{', '.join(missing)}"]}

    def _build(cls, item, label: str):
        nonlocal problems
        if not isinstance(item, dict):
            problems.append(f"{label}: 必须是对象，收到 {type(item).__name__}")
            return None
        try:
            obj = cls(**item)
        except TypeError as exc:
            problems.append(f"{label}: 字段结构非法（{exc}）")
            return None
        errs = obj.validate()
        if errs:
            problems.extend(f"{label}: {err}" for err in errs)
            return None
        return obj

    records = {}
    for index, item in enumerate(records_raw):
        obj = _build(SourceRecord, item, f"P3[{index}]")
        if obj is not None:
            records[obj.record_id] = obj

    claims = {}
    for index, item in enumerate(claims_raw):
        obj = _build(VerifiedClaim, item, f"P4[{index}]")
        if obj is not None:
            claims[obj.claim_id] = obj

    units: list[AnalysisUnit] = []
    for index, item in enumerate(_load("P5.json") or []):
        unit = _build(AnalysisUnit, item, f"P5[{index}]")
        if unit is not None:
            units.append(unit)

    try:
        draft = ReportDraft(
            schema_version=draft_raw["schema_version"],
            period=draft_raw["period"],
            declared_level=draft_raw["declared_level"],
            sections=[ReportSection(**section) for section in draft_raw["sections"]],
        )
    except (TypeError, KeyError) as exc:
        problems.append(f"P6: 字段结构非法（{exc}）")
        draft = None

    if draft is not None:
        problems.extend(draft.validate())
        problems.extend(validate_report_references(draft, claims, records))
        if isinstance(scope_raw, dict):
            scope_period = scope_raw.get("period")
            if scope_period and scope_period != draft.period:
                problems.append(
                    f"P6.period={draft.period!r} 与 P1.period={scope_period!r} 不一致")

    # 登记唯一性 + 全量证据闭合（不限于被 P6 引用的 claim）
    problems.extend(validate_records(records_raw))
    problems.extend(validate_evidence_closure(claims, records))

    # P5 的事实卡片指针必须存在
    if units:
        card_ids = fact_card_ids()
        for unit in units:
            for ref in unit.fc_refs:
                if ref not in card_ids:
                    problems.append(
                        f"{unit.unit_id}: fc_refs 引用不存在的事实卡片 {ref!r}"
                    )

    item_ids = {item.get("item_id") for item in raw_items if isinstance(item, dict)}
    if item_ids:
        for entry in records_raw:
            if not isinstance(entry, dict):
                continue
            label = entry.get("record_id", "<无 record_id>")
            raw_ids = entry.get("raw_item_ids") or []
            if not isinstance(raw_ids, list):
                problems.append(f"{label}: raw_item_ids 必须为字符串序列")
                continue
            for raw_id in raw_ids:
                if raw_id not in item_ids:
                    problems.append(
                        f"{label} 的 raw_item_ids 引用不存在的采集条目: {raw_id!r}"
                    )

    return {"run_id": run_id, "passed": not problems, "problems": problems}


# --- publisher ------------------------------------------------------------
def fingerprint(path: Path) -> str:
    """文件 sha256（十六进制）。

    先 CRLF→LF 归一再哈希，与 ``engine/tools/publish_fingerprint.fingerprint_file``
    同口径；否则 Windows 检出（CRLF）与 CI（LF）对同一文件产出不同指纹。
    """
    data = Path(path).read_bytes().replace(b"\r\n", b"\n")
    return hashlib.sha256(data).hexdigest()


# --- CrewAI 包装 ----------------------------------------------------------
AGENT_TOOLS: dict[str, tuple[str, ...]] = {
    "scope_resolver": ("load_layout", "resolve_scope"),
    "collector": ("fetch_url", "fetch_feed"),
    "normalizer": ("normalize_source",),
    "verifier": ("classify_verification", "ledger_digest"),
    "analyst": ("load_fact_cards",),
    "writer": ("load_template",),
    "reviewer": ("check_draft",),
    "publisher": ("fingerprint",),
}

def tool_load_layout() -> str:
    """读取目录结构单一事实源 layout.json，返回 JSON。"""
    return json.dumps(load_layout(), ensure_ascii=False)


def tool_resolve_scope(theme: str, category: str, region: str | None = None,
                      subcategory: str | None = None) -> str:
    """按主题声明的维度顺序解析 dimension_path；非法主题抛错。"""
    return json.dumps(resolve_scope(theme, category, region, subcategory), ensure_ascii=False)


def tool_fetch_url(url: str, timeout: int = 10) -> str:
    """抓取 URL，返回状态、正文摘要与内容哈希；失败时 ok=false。"""
    return json.dumps(fetch_url(url, timeout), ensure_ascii=False)


def tool_fetch_feed(url: str, timeout: int = 10) -> str:
    """抓取 RSS/Atom 并解析为 P2 兼容条目；与采集器共用解析口径。"""
    return json.dumps(fetch_feed(url, timeout), ensure_ascii=False)


def tool_normalize_source(url: str, institution: str = "", tier: str = "") -> str:
    """归一化 URL 与主机名，给出去重键 dedup_key。"""
    return json.dumps(normalize_source(url, institution, tier), ensure_ascii=False)


def tool_classify_verification(evidence_count: int, has_primary: bool,
                               cross_confirmed: bool) -> str:
    """按证据数、一手性与交叉一致性给出核验等级。"""
    return classify_verification(evidence_count, has_primary, cross_confirmed)


def tool_ledger_digest(prev_digest: str | None, payload: dict) -> str:
    """计算台账哈希链的下一环（sha256 十六进制）。"""
    return ledger_digest(prev_digest, payload)


def tool_load_fact_cards() -> str:
    """加载全部事实卡片 JSON（保留原结构）。"""
    return json.dumps(load_fact_cards(), ensure_ascii=False)


def tool_load_template(report_type: str, cycle: str) -> str:
    """读取 engine/templates/<type>/prompt-<cycle>-template.md，不存在返回空串。"""
    return load_template(report_type, cycle) or ""


def tool_check_draft(run_id: str) -> str:
    """对落盘的 P3/P4/P6 执行契约校验，返回 passed 与问题清单。"""
    return json.dumps(check_draft(run_id), ensure_ascii=False)


def tool_fingerprint(path: str) -> str:
    """计算文件的 sha256 指纹（十六进制）。"""
    return fingerprint(Path(path))


_TOOL_REGISTRY = {
    "load_layout": tool_load_layout,
    "resolve_scope": tool_resolve_scope,
    "fetch_url": tool_fetch_url,
    "fetch_feed": tool_fetch_feed,
    "normalize_source": tool_normalize_source,
    "classify_verification": tool_classify_verification,
    "ledger_digest": tool_ledger_digest,
    "load_fact_cards": tool_load_fact_cards,
    "load_template": tool_load_template,
    "check_draft": tool_check_draft,
    "fingerprint": tool_fingerprint,
}


def build_crewai_tools() -> dict[str, list]:
    """构造 CrewAI Tool 对象，按 agent key 分组；延迟导入 crewai。"""
    try:
        from crewai.tools import tool  # type: ignore
    except ImportError as exc:  # pragma: no cover
        raise RuntimeError("未安装 crewai，无法构造工具对象；请先安装依赖") from exc

    tools: dict[str, list] = {}
    for agent_key, names in AGENT_TOOLS.items():
        wrapped = []
        for name in names:
            fn = _TOOL_REGISTRY[name]
            wrapped.append(tool(name)(fn))
        tools[agent_key] = wrapped
    return tools


def self_test() -> int:
    """离线自检：真实数据工具 + 纯函数工具 + 错误路径。"""
    layout = load_layout()
    assert set(layout["themes"]) >= {"economy", "tech"}, "layout.json 主题缺失"
    scope = resolve_scope("economy", "apartment", region="dubai")
    assert scope["dimension_path"] == ["dubai", "apartment"], scope
    assert resolve_scope("tech", "ai-security", region="dubai",
                         subcategory="competitive-intelligence")["dimension_path"] == [
        "ai-security", "competitive-intelligence", "dubai"]

    raised = False
    try:
        resolve_scope("nope", "x")
    except ValueError:
        raised = True
    assert raised, "非法主题未被拦截"

    failed_fetch = fetch_url("http://127.0.0.1:1/unreachable", timeout=2)
    assert failed_fetch["ok"] is False and "error" in failed_fetch, "抓取失败未结构化"

    # 采集语义单一事实源：feed 解析的 id / 日期口径与 hot-news-monitor 一致
    sample = (b"<rss><channel>"
              b"<item><title>Fed shifts</title><link>https://e.com/a</link>"
              b"<pubDate>Mon, 27 Dec 2026 00:00:00 GMT</pubDate><description>d</description></item>"
              b"</channel></rss>")
    rows = ff.parse_feed(sample, {"id": "s", "name": "S", "tier": "Tier2"})
    assert rows and rows[0]["id"] == ff.feed_item_id("https://e.com/a", "Fed shifts"), rows
    assert rows[0]["published_at"].endswith("Z") and "T00:00:00Z" in rows[0]["published_at"], rows

    norm = normalize_source("https://Example.com/a/#frag", institution="  Wire  Desk ", tier="Tier2")
    assert norm["norm_url"] == "https://example.com/a" and norm["host"] == "example.com", norm
    assert norm["dedup_key"] == "example.com|/a", norm

    assert classify_verification(2, True, True) == "verified"
    assert classify_verification(1, False, False) == "media_unverified"
    assert classify_verification(0, False, False) == "unverifiable"

    chain_a = ledger_digest(None, {"x": 1})
    chain_b = ledger_digest(chain_a, {"x": 2})
    assert chain_a != chain_b and len(chain_b) == 64, "台账哈希链异常"

    cards = load_fact_cards()
    assert cards and all("source" in c for c in cards), "事实卡片加载失败"
    assert load_template("nonexistent-type", "monthly") is None, "模板缺失应返回 None"

    digest = fingerprint(Path(__file__))
    assert len(digest) == 64, "指纹长度异常"

    # reviewer 校验器容错：畸形条目不得崩溃，且必须判不通过
    import shutil
    import tempfile

    from engine.agents import store as _store

    tmp_root = Path(tempfile.mkdtemp(prefix="agent-tools-invalid-"))
    bad_id, bad_dir = _store.ensure_run("bad", "case", root=tmp_root)
    _store.write_json(bad_dir / "P2.json", [])
    _store.write_json(bad_dir / "P3.json", [
        {"record_id": "r1", "norm_url": "https://e.com/a", "host": "e.com",
         "institution": "E", "tier": "Tier9", "dedup_key": "k",
         "first_seen_at": "2026-12-27T00:00:00Z", "raw_item_ids": ["ghost"]},
        {"record_id": "r2", "norm_url": "https://e.com/b", "host": "e.com",
         "institution": "E", "tier": "Tier2", "dedup_key": "k",
         "first_seen_at": "2026-12-27T00:00:00Z"},
    ])
    _store.write_json(bad_dir / "P1.json", {
        "theme": "economy", "dimension_path": ["insight"], "period": "2026-11",
        "cycle": "monthly", "source_whitelist": ["e.com"]})
    _store.write_json(bad_dir / "P5.json", [
        {"unit_id": "u1", "metric": "m", "value": "1", "basis": "b",
         "fc_refs": ["FC-GHOST-999"], "confidence": "low"}])
    _store.write_json(bad_dir / "P4.json", [
        {"claim_id": "c1", "statement": "", "evidence_ids": [],
         "verification_level": "VERIFIED", "ledger_ref": ""},
    ])
    _store.write_json(bad_dir / "P6.json", {
        "schema_version": "1.0", "period": "2026-12", "declared_level": "verified",
        "sections": [{"title": "t", "claims": ["c1"], "sources": ["r1"]}],
    })
    bad_out = check_draft(bad_id, runtime_root=bad_dir)
    bad_text = "\n".join(bad_out["problems"])
    assert bad_out["passed"] is False and len(bad_out["problems"]) >= 3, bad_out
    assert "dedup_key 重复" in bad_text, bad_text
    assert "FC-GHOST-999" in bad_text, bad_text
    assert "P1.period" in bad_text, bad_text
    shutil.rmtree(tmp_root, ignore_errors=True)

    # 指纹口径：必须先 CRLF→LF 归一（Windows 检出 vs CI 同文件不同指纹）
    import tempfile as _tf
    with _tf.TemporaryDirectory() as _td:
        _p = Path(_td) / "crlf.txt"
        _p.write_bytes(b"line1\r\nline2\r\n")
        assert fingerprint(_p) == hashlib.sha256(b"line1\nline2\n").hexdigest(), \
            "指纹未做 CRLF 归一"

    # 台账口径：与 engine/tools/verification_ledger.compute_hash 完全一致
    from engine.tools.verification_ledger import GENESIS_HASH as _GEN, compute_hash as _vh
    _payload = {"b": 1, "a": "中文"}
    assert ledger_digest(None, _payload) == _vh(_GEN, _payload), "台账哈希口径分叉"

    # 归一化：host 必须走注册域（去 www），与 source_normalize 同源
    assert normalize_source("https://www.Example.com/p/?utm_source=x")["host"] == "example.com"

    print("[OK] 工具自检通过：layout 解析、抓取错误路径、归一化、等级分类、台账链、"
          "卡片加载、指纹（CRLF 归一）、reviewer 容错、台账与归一化口径一致")
    return 0


if __name__ == "__main__":
    raise SystemExit(self_test())
