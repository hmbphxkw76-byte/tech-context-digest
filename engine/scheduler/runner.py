"""编排推进：读取单元产物、跑对应阶段门、更新状态，失败即停。

真实内容生产由 IDE 模型按 skill 执行；本模块不做内容生成，只负责
「产物到位 → 过门 → 放行下一单元」的确定性推进，支持中断续跑。
所有畸形产物一律转为 failed，不抛异常中断，保证状态可信。
"""
from __future__ import annotations

import hashlib
import json
from pathlib import Path

from engine.scheduler import state as S
from engine.scheduler import store as STORE
from engine.scheduler.phases import PHASES
from engine.tools import contracts as C
from engine.tools import fingerprint as FP
from engine.tools import gates as G
from engine.tools import ledger as L
from engine.tools import policy as P
from engine.tools import retrieval as R
from engine.tools import skeleton as SK
from engine.tools import snapshots as SN

ROOT = Path(__file__).resolve().parents[2]
CONTRACT_CODES = ("C1", "C2", "C3", "C4", "C5", "C6", "C7")


def _load(run: Path, name: str) -> dict | None:
    path = run / f"{name}.json"
    if not path.exists():
        return None
    data = json.loads(path.read_text(encoding="utf-8"))
    if not isinstance(data, dict):
        raise ValueError(f"{name} 顶层必须是对象，收到 {type(data).__name__}")
    return data


def _safe_load(run: Path, name: str) -> dict | None:
    """元数据读取用：文件损坏或结构非法一律视为缺失，不抛异常。"""
    try:
        return _load(run, name)
    except (OSError, ValueError):
        return None


def _structure_problems(output: str, run: Path, theme: str = "") -> list[str]:
    """无独立门的阶段也要做结构校验（collect / organize）。"""
    if output == "C1":
        data = _load(run, "C1") or {}
        items = data.get("items")
        if not isinstance(items, list) or not items:
            return ["C1 缺少 items 列表"]
        problems = []
        for item in items:
            if not all(key in item for key in ("item_id", "url", "domain",
                                               "snapshot_ref", "fetched_at")):
                problems.append(f"C1 条目字段不全：{item!r}")
        problems.extend(P.check_items(items, theme=theme))
        return problems
    if output == "C3":
        data = _load(run, "C3") or {}
        problems = []
        if not isinstance(data.get("items"), list):
            problems.append("C3 缺少 items 列表")
        if not isinstance(data.get("caliber_map"), dict):
            problems.append("C3 缺少 caliber_map（口径映射）")
        if not isinstance(data.get("timeline"), list):
            problems.append("C3 缺少 timeline（时间轴）")
        return problems
    return []


def _claim_levels(run: Path) -> dict[str, str]:
    """从 C4 读取各证据的 canonical 等级，供 G4/G5 共用。"""
    evidence = _load(run, "C4") or {}
    levels: dict[str, str] = {}
    for item in evidence.get("claims", []):
        claim = C.claim_from_dict(item)
        try:
            levels[claim.claim_id] = claim.level
        except (ValueError, KeyError):
            levels[claim.claim_id] = "assumption"
    return levels


TICKET_FILE = "retrieval_tickets.json"


def _load_tickets(run: Path) -> list:
    """读取本次 run 的补证工单（无则空表）。"""
    return R.load_tickets(run / TICKET_FILE)


def _covered_domains(run: Path) -> set[str]:
    """本次 run 已采集的来源域，供签发时排除重复补采。"""
    data = _safe_load(run, "C1") or {}
    items = data.get("items", [])
    return {str(i.get("domain", "")) for i in items if isinstance(i, dict)}


def _issue_tickets(run: Path, run_id: str, theme: str, period: str) -> list[str]:
    """verifier 阻断时，对登记簿 open gap 幂等签发定向工单。

    只在**主题白名单内尚未覆盖的官方/机构源**中选取定向域；白名单内无候选时
    生成 ``planned`` 空域工单，等待人工商定新域（不自动放宽来源）。
    """
    scope = str((_safe_load(run, "C0") or {}).get("scope", ""))
    registry_path, registry = R.find_registry(theme=theme, period=period,
                                              scope=scope)
    if registry_path is None:
        return []
    base_gaps = R.gaps_from_registry(registry)
    known_claims = {str(g.metric_id) for g in base_gaps if g.metric_id}
    new_gaps: list = []
    for weak in R.weakness_gaps(run_id, str(registry.get("business_line", "")),
                                 start_index=len(base_gaps) + 2):
        if weak.metric_id in known_claims:
            continue
        known_claims.add(weak.metric_id)
        new_gaps.append(weak)
    if new_gaps:
        # 单文件幂等回写（非整目录覆写）；仅在 verifier 阻断路径触发，频率低。
        # 合成夹具 run（drive_e2e）不得写生产登记簿：其薄弱项不是真实证据缺口。
        if not R.is_synthetic_run(run_id):
            R.write_gaps(registry_path, registry, base_gaps + new_gaps)
            _emit_ledger("WEAKNESS_GAPS_SYNCED", run_id, phase="verify", gate="G2",
                         reason=f"对抗审计薄弱项派生缺口 {len(new_gaps)} 条已并入登记簿")
    gaps = [g for g in base_gaps if g.status == "open" and g.kind != "说明"] + new_gaps
    if not gaps:
        return []
    candidates = R.candidate_domains(P.load_profile(theme),
                                     exclude=_covered_domains(run))
    path = run / TICKET_FILE
    tickets = R.load_tickets(path)
    by_gap = {t.gap_id: t for t in tickets}
    issued: list[str] = []
    changed = False
    for gap in gaps:
        existing = by_gap.get(gap.gap_id)
        if existing is not None and existing.status != "rejected":
            continue
        ticket = R.issue_ticket(gap, theme, period, candidates, now=_now())
        if existing is None:
            tickets.append(ticket)
        else:
            # 被拒后重签：原地替换，避免同一 ticket_id 出现两条工单。
            ticket.attempts = list(existing.attempts) + [
                {"attempt": len(existing.attempts) + 1, "at": ticket.created_at,
                 "action": "reissue"}]
            tickets[tickets.index(existing)] = ticket
        issued.append(ticket.ticket_id)
        changed = True
    if changed:
        R.save_tickets(path, tickets)
        _emit_ledger("RETRIEVAL_ISSUED", run_id, phase="verify", gate="G2",
                     reason="；".join(issued))
    return issued


def _gate_problems(name: str, run: Path, period: str, theme: str = "") -> list[str]:
    index = SN.snapshot_index()
    if name == "G1":
        payload = _load(run, "C2")
        rows = payload.get("items") if payload else None
        if not isinstance(rows, list):
            return ["G1：C2.items 缺失或类型错误"]
        # G1 唯一入口（g1_gate）：候选集判定 + 禁用域检查，生产/复验同判据。
        raw = _safe_load(run, "C1") or {}
        items = raw.get("items") if isinstance(raw.get("items"), list) else []
        return G.g1_gate([C.candidate_from_dict(d) for d in rows], items, theme)
    if name == "G2":
        payload = _load(run, "C4")
        rows = payload.get("claims") if payload else None
        if not isinstance(rows, list):
            return ["G2：C4.claims 缺失或类型错误"]
        return G.g2_evidence([C.claim_from_dict(d) for d in rows], period=period,
                             snapshot_index=index, theme=theme,
                             conflicts=payload.get("conflicts"),
                             tickets=_load_tickets(run))
    if name == "G3":
        evidence = _load(run, "C4") or {}
        analysis = _load(run, "C5")
        rows = analysis.get("units") if analysis else None
        units = [C.unit_from_dict(d) for d in rows] if isinstance(rows, list) else []
        return G.g3_analysis(units, {c["claim_id"] for c in evidence.get("claims", [])})
    if name == "G4":
        draft_data = _load(run, "C6")
        if not draft_data:
            return ["G4：缺少 C6 Draft"]
        problems = list(G.g4_draft(C.draft_from_dict(draft_data), _claim_levels(run)))
        # 蓝图 §6.1：节序/必选节须与主题注册表逐字一致（P0 缺口落地点）。
        if theme:
            try:
                struct = SK.load_structure(theme)
            except Exception as exc:  # noqa: BLE001 - 注册表缺陷要如实报出
                problems.append(f"G4：骨架注册表不可用：{exc}")
            else:
                titles = [str(s.get("title", "")) for s in draft_data.get("sections", [])]
                problems.extend(SK.problems(titles, struct, run.parent.name))
        return problems
    if name == "G5":
        deck_data = _load(run, "C7")
        draft_data = _load(run, "C6")
        if not deck_data:
            return ["G5：缺少 C7 Deck"]
        if not draft_data:
            return ["G5：缺少源草稿 C6"]
        source = C.draft_from_dict(draft_data)
        return G.g5_deck(C.deck_from_dict(deck_data), source,
                          _claim_levels(run), source.level)
    return [f"未知门：{name}"]


def _period_of(run: Path) -> str:
    brief = _safe_load(run, "C0") or {}
    return brief.get("period", "")


def _now() -> str:
    from datetime import datetime, timezone
    return datetime.now(timezone.utc).astimezone().isoformat(timespec="seconds")


def _emit_ledger(event_type: str, run_id: str, **fields) -> None:
    """管线自产台账事件；同一 run 的同类事件默认只写一次。

    RECEIPT 例外：回执指纹刷新后哈希会变，属新事实，需留痕可叠加。
    """
    for rec in L.read_events():
        ev = rec.get("event", {})
        if (event_type != "RECEIPT" and ev.get("type") == event_type
                and ev.get("run_id") == run_id
                and ev.get("phase") == fields.get("phase")
                and ev.get("gate") == fields.get("gate")):
            return
        if (event_type == "RECEIPT" and ev.get("type") == event_type
                and ev.get("run_id") == run_id
                and ev.get("receipt_hash") == fields.get("receipt_hash")):
            return
    L.append_event({"type": event_type, "run_id": run_id, **fields})


def _write_json(path: Path, data: dict) -> None:
    path.write_text(json.dumps(data, ensure_ascii=False, indent=2), encoding="utf-8")


def _manual_checklist(theme: str) -> str:
    """定位主题的人工清单；缺失留空，不阻断发布。"""
    base = ROOT / "content"
    if not base.exists():
        return ""
    hits = sorted(base.rglob("manual-checklist.md"))
    for hit in hits:
        if theme and theme in hit.as_posix():
            return hit.relative_to(ROOT).as_posix()
    return hits[0].relative_to(ROOT).as_posix() if hits else ""


def _build_receipt(run_id: str, attempt: int, theme: str) -> dict:
    """C8 由调度器合成：只描述本次 run 的事实，不创作内容。"""
    rel = (f"runtime/agent/{run_id}/{attempt}/{code}.json" for code in CONTRACT_CODES)
    paths = [p for p in rel if (ROOT / p).exists()]
    return {
        "run_id": run_id,
        "attempt": attempt,
        "artifact_paths": paths,
        "fingerprints": FP.fingerprint_paths(paths),
        "manual_checklist_path": _manual_checklist(theme),
    }


def _persist_report(run: Path, report: dict) -> Path:
    path = run / "orchestrate.json"
    _write_json(path, report)
    return path


def _append_failure(run: Path, phase: str, problems: list[str]) -> None:
    with (run / "failures.jsonl").open("a", encoding="utf-8") as fh:
        fh.write(json.dumps({"phase": phase, "problems": problems},
                            ensure_ascii=False) + "\n")


def _record_history(history: list[dict], phase: str, digest: str,
                    inputs_hash: str) -> list[dict]:
    """按阶段登记产物哈希与上游输入血缘哈希，供续跑判定是否需要重跑。"""
    order = {entry[0]: index for index, entry in enumerate(PHASES)}
    kept = [item for item in history if item.get("phase") != phase]
    kept.append({"phase": phase, "contract_hash": digest,
                 "inputs_hash": inputs_hash})
    return sorted(kept, key=lambda item: order.get(str(item.get("phase")), 99))


def _inputs_hash(run: Path, codes: tuple[str, ...]) -> str:
    """上游输入契约的联合指纹；任一输入内容变化即变，从而触发下游重跑。"""
    digest = hashlib.sha256()
    for code in codes:
        data = _safe_load(run, code)
        digest.update(code.encode("utf-8"))
        digest.update(b"\0")
        digest.update(S.contract_hash(data).encode("utf-8") if data is not None
                      else b"<missing>")
    return digest.hexdigest()


def orchestrate(run_id: str, attempt: int | None = None) -> dict:
    """跑一个 run。``attempt=None``（默认）时自动取下一个 attempt——
    重试写新 attempt、不覆盖已验收契约（蓝图 §6 不变量），由机器保证而非调用方纪律。
    续跑复用历史验收时显式传入原 attempt。

    按阶段顺序推进；任一环节异常或未过门都停在原地并置 failed。

    每次调用都在 run 目录留下 orchestrate.json（判定证据）、failures.jsonl
    （失败留痕），并通过台账写入管线自产的 RUN_ACCEPTED / RECEIPT / GATE_BLOCKED。
    """
    if attempt is None:
        attempt = STORE.next_attempt(run_id)
    run = S.run_dir(run_id, attempt)
    run.mkdir(parents=True, exist_ok=True)
    state = S.load_state(run_id, attempt) or S.RunState(
        run_id=run_id, attempt=attempt, phase="collect", status="running")
    report = {"run_id": run_id, "attempt": attempt, "phases": [], "stopped_at": None}
    period = _period_of(run)
    theme = str((_safe_load(run, "C0") or {}).get("theme", ""))

    def finish() -> dict:
        state.updated_at = _now()
        claims = _safe_load(run, "C4") or {}
        state.evidence_count = len(claims.get("claims", []))
        state.status = "failed" if report["stopped_at"] else "accepted"
        S.save_state(state)
        _persist_report(run, report)
        if report["stopped_at"] is None:
            _emit_ledger("RUN_ACCEPTED", run_id, period=period)
            receipt = _safe_load(run, "C8")
            if receipt:
                _emit_ledger("RECEIPT", run_id,
                             receipt_hash=S.contract_hash(receipt),
                             artifact_count=len(receipt.get("artifact_paths", [])))
        return report

    for phase_id, unit, inputs, output, gate in PHASES:
        try:
            inputs_hash = _inputs_hash(run, inputs)
            produced = _load(run, output)
            synthesized = False
            if phase_id == "publish":
                # 回执只描述当前事实：产物一变就必须刷新，否则指纹失真。
                expected = _build_receipt(run_id, attempt, theme)
                if produced is None or S.contract_hash(produced) != S.contract_hash(expected):
                    produced = expected
                    # 回执也走唯一契约入口：内容变化时旧回执归档为 C8.vK.json
                    STORE.save_contract(run, output, produced)
                    synthesized = True
            record = {"phase": phase_id, "output": output,
                      "present": produced is not None, "synthesized": synthesized}
            if produced is None:
                record["status"] = "awaiting_product"
                report["phases"].append(record)
                report["stopped_at"] = phase_id
                return finish()
            digest = S.contract_hash(produced)
            if S.resumed(state, digest, phase_id, inputs_hash):
                record["status"] = "skipped"
                report["phases"].append(record)
                continue
            problems = _gate_problems(gate, run, period, theme) if gate \
                else _structure_problems(output, run, theme)
            record["problems"] = problems
            record["status"] = "accepted" if not problems else "failed"
            report["phases"].append(record)
            if problems:
                state.phase, state.status = phase_id, "failed"
                report["stopped_at"] = phase_id
                _append_failure(run, phase_id, problems)
                _emit_ledger("GATE_BLOCKED", run_id, gate=gate or "-",
                             phase=phase_id, reason="；".join(problems))
                if phase_id == "verify":
                    # 缺口驱动定向补证：核验被拦且有未闭合缺口时，签发受控工单。
                    issued = _issue_tickets(run, run_id, theme, period)
                    if issued:
                        report["issued_tickets"] = issued
                return finish()
            state.phase = phase_id
            state.contract_hash = digest
            state.status = "accepted"
            state.history = _record_history(state.history, phase_id, digest,
                                             inputs_hash)
        except Exception as exc:  # noqa: BLE001 - 畸形产物必须落成 failed
            state.phase, state.status = phase_id, "failed"
            report["phases"].append({"phase": phase_id, "status": "failed",
                                     "problems": [f"产物结构非法：{type(exc).__name__}: {exc}"]})
            report["stopped_at"] = phase_id
            _append_failure(run, phase_id, report["phases"][-1]["problems"])
            return finish()
    return finish()


def rehearsal(snapshot_root: Path | None = None) -> dict:
    """合成样本演练：用真实快照索引验证放行与拦截。"""
    import tempfile

    root = Path(snapshot_root) if snapshot_root else Path(tempfile.mkdtemp())
    raw = root / "data" / "raw" / "demo"
    raw.mkdir(parents=True, exist_ok=True)
    snap = raw / "official.md"
    snap.write_text("官方统计：指标上升 1.2%。\r\n", encoding="utf-8")
    digest = FP.fingerprint_file(snap)
    index = SN.snapshot_index(root)

    good = {
        "period": "2026-12",
        "candidates": [{"item_id": "i-1", "dedup_key": "k-1",
                        "relevance_score": 0.9, "info_gain": 0.4}],
        "claims": [{"claim_id": "clm-1", "statement": "官方指标上升。",
                    "locator": "p.1#para-2",
                    "level_basis": {"tier": "official", "domain": "imf.org",
                                    "source_count": 1, "independent_count": 0,
                                    "archive_hash": digest, "locator": "p.1#para-2",
                                    "anchor": "官方统计：指标上升 1.2%。"},
                    "self_level": "official_verified"}],
        "units": [{"unit_id": "u-1", "statement": "上升", "confidence": "medium",
                   "counterevidence": ["基数效应"],
                   "third_party_response": "竞争者扩产", "evidence_ids": ["clm-1"]}],
        "draft": {"period": "2026-12", "declared_level": "single_source",
                  "sections": [{"title": "读数", "sentences": [
                      {"text": "指标上升。", "refs": ["clm-1"]}]}],
                  "decisions": [{"decision_id": "d-1", "statement": "指标上升。",
                                 "evidence_level": "single_source", "confidence": "low",
                                 "counterevidence": ["样本单月"], "triggers": ["下行"],
                                 "vetoes": ["口径未核"], "uncertainty": ["季节因素"]}]},
        "deck": G.sample_deck_payload(),
        "_snapshot_index": index,
        "_snapshot_root": str(root),
    }
    leaked = json.loads(json.dumps(good))
    leaked["claims"][0]["level_basis"]["domain"] = "example-gossip.com"
    leaked["claims"][0]["level_basis"]["archive_hash"] = "deadbeef"
    leaked["claims"][0]["locator"] = ""
    leaked["claims"][0]["self_level"] = "single_source"

    return {
        "clean": G.is_clean(G.run_pipeline_gates(good)),
        "blocked_at_G2": bool(G.run_pipeline_gates(leaked)["G2"]),
    }


def self_test() -> int:
    result = rehearsal()
    assert result == {"clean": True, "blocked_at_G2": True}, result

    import tempfile
    with tempfile.TemporaryDirectory() as tmp:
        run = Path(tmp)
        _write_json(run / "C4.json", {"claims": [{
            "claim_id": "clm-r", "statement": "Reuters 报道。", "locator": "p.1#para-1",
            "level_basis": {"tier": "media", "domain": "reuters.com",
                            "source_count": 1, "independent_count": 0},
            "self_level": "single_source"}]})

        # D1：主题必须参与 G2 判定，否则白名单内来源被误拦
        blocked = _gate_problems("G2", run, "2026-12", "")
        allowed = _gate_problems("G2", run, "2026-12", "economy")
        assert blocked and "未登记域名" in blocked[0], blocked
        assert allowed == [], allowed

        # D5：C3 的口径映射与时间轴缺失必须拦下
        _write_json(run / "C3.json", {"items": []})
        problems = _structure_problems("C3", run, "economy")
        assert any("caliber_map" in p for p in problems), problems
        assert any("timeline" in p for p in problems), problems

        # D6：G1 命中禁用域即拦下（蓝图 §7）
        _write_json(run / "C1.json", {"items": [
            {"item_id": "i-bad", "url": "https://example-gossip.com/a",
             "domain": "example-gossip.com", "tier": "media", "lang": "en",
             "snapshot_ref": "s", "fetched_at": "2026-12-31T00:00:00+08:00"}]})
        _write_json(run / "C2.json", {"items": [
            {"item_id": "i-bad", "dedup_key": "d1", "relevance_score": 0.9,
             "info_gain": 0.5}]})
        g1 = _gate_problems("G1", run, "2026-12", "economy")
        assert any("命中禁用名单" in p for p in g1), g1

        # D7：C4.conflicts 声明与唯一函数实算不一致即拦下（蓝图 §7 G2）
        _write_json(run / "C4.json", {"claims": [
            {"claim_id": "clm-a", "statement": "GDP 增长 3.0%。", "locator": "p.1",
             "level_basis": {"tier": "official", "domain": "imf.org",
                             "source_count": 1, "independent_count": 0},
             "self_level": "single_source", "metric_id": "gdp",
             "caliber_key": "yoy"},
            {"claim_id": "clm-b", "statement": "GDP 增长 5.0%。", "locator": "p.1",
             "level_basis": {"tier": "official", "domain": "imf.org",
                             "source_count": 1, "independent_count": 0},
             "self_level": "single_source", "metric_id": "gdp",
             "caliber_key": "yoy"}],
            "conflicts": [{"metric_id": "gdp", "caliber_key": "yoy",
                           "period": "2026-12", "rule_version": "bogus",
                           "unresolved": False, "winner_claim_id": "clm-a",
                           "loser_claim_ids": ["clm-b"]}]})
        g2 = _gate_problems("G2", run, "2026-12", "")
        assert any("规则版本过期" in p for p in g2), g2

        # D2：C8 回执字段齐全，人工清单按主题定位
        receipt = _build_receipt("r-demo", 1, "economy")
        assert receipt["run_id"] == "r-demo" and receipt["attempt"] == 1
        assert receipt["manual_checklist_path"], "应定位到 economy 的人工清单"
        assert set(receipt["fingerprints"]) <= set(receipt["artifact_paths"])

        # D4/C4：续跑需产物哈希与上游血缘哈希同时未变
        st = S.RunState(run_id="r-demo", attempt=1, phase="publish",
                        status="accepted",
                        history=[{"phase": "screen", "contract_hash": "h1",
                                  "inputs_hash": "in1"}])
        assert S.resumed(st, "h1", "screen", "in1")
        assert not S.resumed(st, "h1", "screen"), "缺血缘哈希不得跳过"
        assert not S.resumed(st, "h1", "screen", "in2"), "上游变更不得复用验收"
        stale = S.RunState(run_id="r-demo", attempt=1, phase="publish",
                           status="failed",
                           history=[{"phase": "screen", "contract_hash": "h1",
                                     "inputs_hash": "in1"}])
        assert not S.resumed(stale, "h1", "screen", "in1"), "非 accepted 不得跳过"

        # C1：元数据读取遇损坏文件不抛异常，归为缺失
        (run / "C0.json").write_text("{not json", encoding="utf-8")
        assert _safe_load(run, "C0") is None
        assert _period_of(run) == ""

        # C4：输入指纹随上游内容变化
        _write_json(run / "C2.json", {"items": [{"item_id": "i-1"}]})
        before = _inputs_hash(run, ("C2",))
        _write_json(run / "C2.json", {"items": [{"item_id": "i-2"}]})
        assert before != _inputs_hash(run, ("C2",)), "上游变化未反映到指纹"

        # C3：历史登记含血缘指纹
        hist = _record_history([], "organize", "d1", "in-hash")
        assert hist[0]["inputs_hash"] == "in-hash"
    print("[OK] 编排演练自检通过")
    return 0


if __name__ == "__main__":
    raise SystemExit(self_test())
