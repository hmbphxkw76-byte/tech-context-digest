"""平台工具函数包装为 CrewAI 工具，供各单元 agent 调用。

入参统一用 JSON 字符串，降低 LLM 传参出错概率；返回值带明确判定词。
"""
from __future__ import annotations

import json
from pathlib import Path

from crewai.tools import tool

from engine.tools import contracts, fingerprint, gates, ledger, policy
from engine.tools.contracts import normalize_level, recompute_level


@tool("check_source")
def check_source(domain: str, theme: str = "") -> str:
    """校验域名是否允许入库。传入域名（可选主题），返回 ALLOWED/BLOCKED 与来源元数据。"""
    outcome = policy.resolve_domain(domain, theme=theme)
    tag = "ALLOWED" if outcome["allowed"] else "BLOCKED"
    meta = (f"{outcome['org_name']}｜{outcome['type']}｜"
            f"priority={outcome['priority']}") if outcome["kind"] == "theme" else ""
    suffix = f"｜{meta}" if meta else ""
    return f"{tag}: {outcome['reason']}{suffix}"


@tool("recompute_level")
def recompute_level_tool(level_basis_json: str) -> str:
    """按定级依据重算信息等级。传入 level_basis 的 JSON，返回 canonical 等级。"""
    try:
        basis = json.loads(level_basis_json)
        return recompute_level(basis)
    except (ValueError, TypeError, json.JSONDecodeError) as exc:
        return f"ERROR: {exc}"


@tool("normalize_level")
def normalize_level_tool(value: str) -> str:
    """把旧词归一到 canonical 等级；未知值返回 ERROR。"""
    try:
        return normalize_level(value)
    except ValueError as exc:
        return f"ERROR: {exc}"


@tool("fingerprint_file")
def fingerprint_file_tool(path: str) -> str:
    """计算产物指纹（CRLF 归一后的 sha256）。"""
    from pathlib import Path
    target = Path(path)
    if not target.exists():
        return "ERROR: 文件不存在"
    return fingerprint.fingerprint_file(target)


@tool("append_ledger_event")
def append_ledger_event(event_json: str) -> str:
    """向核验台账追加一条事件并维护哈希链。"""
    try:
        event = json.loads(event_json)
        record = ledger.append_event(event)
        return f"OK seq={record['seq']} hash={record['hash'][:12]}"
    except (TypeError, ValueError, json.JSONDecodeError) as exc:
        return f"ERROR: {exc}"


@tool("check_deck")
def check_deck_tool(deck_json: str, draft_json: str, claims_json: str) -> str:
    """校验呈现件是否只删不造。传入 C7、C6 与 C4.claims 的 JSON，返回 PASS 或违规清单。"""
    try:
        draft = contracts.draft_from_dict(json.loads(draft_json))
        claims = json.loads(claims_json)
    except (ValueError, TypeError, json.JSONDecodeError) as exc:
        return f"ERROR: {exc}"
    levels: dict[str, str] = {}
    for item in claims:
        try:
            claim = contracts.claim_from_dict(item)
            levels[claim.claim_id] = claim.level
        except (ValueError, KeyError):
            continue
    try:
        problems = gates.g5_deck(json.loads(deck_json), draft, levels, draft.level)
    except (ValueError, TypeError, json.JSONDecodeError, KeyError) as exc:
        return f"ERROR: {exc}"
    return "PASS" if not problems else "FAIL: " + "；".join(problems)


@tool("save_contract")
def save_contract_tool(run_dir: str, code: str, contract_json: str) -> str:
    """写入契约产物 CN.json；旧版自动归档为 CN.vK.json，不得静默覆盖。"""
    from engine.scheduler.store import save_contract
    try:
        data = json.loads(contract_json)
    except json.JSONDecodeError as exc:
        return f"ERROR: {exc}"
    if not isinstance(data, dict):
        return "ERROR: 顶层必须是对象"
    path = save_contract(Path(run_dir), code, data)
    return f"OK {path.name}"
