"""编排推进：读取单元产物、跑对应阶段门、更新状态，失败即停。

真实内容生产由 IDE 模型按 skill 执行；本模块不做内容生成，只负责
「产物到位 → 过门 → 放行下一单元」的确定性推进，支持中断续跑。
所有畸形产物一律转为 failed，不抛异常中断，保证状态可信。
"""
from __future__ import annotations

import json
from pathlib import Path

from engine.scheduler import state as S
from engine.scheduler.phases import PHASES
from engine.tools import contracts as C
from engine.tools import gates as G
from engine.tools import ledger as L
from engine.tools import policy as P
from engine.tools import snapshots as SN


def _load(run: Path, name: str) -> dict | None:
    path = run / f"{name}.json"
    if not path.exists():
        return None
    data = json.loads(path.read_text(encoding="utf-8"))
    if not isinstance(data, dict):
        raise ValueError(f"{name} 顶层必须是对象，收到 {type(data).__name__}")
    return data


def _structure_problems(output: str, run: Path) -> list[str]:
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
        problems.extend(P.check_items(items))
        return problems
    if output == "C3":
        data = _load(run, "C3") or {}
        if not isinstance(data.get("items"), list):
            return ["C3 缺少 items 列表"]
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


def _gate_problems(name: str, run: Path, period: str) -> list[str]:
    index = SN.snapshot_index()
    if name == "G1":
        payload = _load(run, "C2")
        rows = payload.get("items") if payload else None
        if not isinstance(rows, list):
            return ["G1：C2.items 缺失或类型错误"]
        return G.g1_candidates([C.candidate_from_dict(d) for d in rows])
    if name == "G2":
        payload = _load(run, "C4")
        rows = payload.get("claims") if payload else None
        if not isinstance(rows, list):
            return ["G2：C4.claims 缺失或类型错误"]
        return G.g2_evidence([C.claim_from_dict(d) for d in rows], period=period,
                             snapshot_index=index)
    if name == "G3":
        evidence = _load(run, "C4") or {}
        analysis = _load(run, "C5")
        rows = analysis.get("units") if analysis else None
        units = [C.unit_from_dict(d) for d in rows] if isinstance(rows, list) else []
        return G.g3_analysis(units, {c["claim_id"] for c in evidence.get("claims", [])})
    if name == "G4":
        draft_data = _load(run, "C6")
        return G.g4_draft(C.draft_from_dict(draft_data), _claim_levels(run)) \
            if draft_data else ["G4：缺少 C6 Draft"]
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
    brief = _load(run, "C0") or {}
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
                and ev.get("run_id") == run_id):
            return
        if (event_type == "RECEIPT" and ev.get("type") == event_type
                and ev.get("run_id") == run_id
                and ev.get("receipt_hash") == fields.get("receipt_hash")):
            return
    L.append_event({"type": event_type, "run_id": run_id, **fields})


def _persist_report(run: Path, report: dict) -> Path:
    path = run / "orchestrate.json"
    path.write_text(json.dumps(report, ensure_ascii=False, indent=2), encoding="utf-8")
    return path


def _append_failure(run: Path, phase: str, problems: list[str]) -> None:
    with (run / "failures.jsonl").open("a", encoding="utf-8") as fh:
        fh.write(json.dumps({"phase": phase, "problems": problems},
                            ensure_ascii=False) + "\n")


def orchestrate(run_id: str, attempt: int = 1) -> dict:
    """按阶段顺序推进；任一环节异常或未过门都停在原地并置 failed。

    每次调用都在 run 目录留下 orchestrate.json（判定证据）、failures.jsonl
    （失败留痕），并通过台账写入管线自产的 RUN_ACCEPTED / RECEIPT / GATE_BLOCKED。
    """
    run = S.run_dir(run_id, attempt)
    run.mkdir(parents=True, exist_ok=True)
    state = S.load_state(run_id, attempt) or S.RunState(
        run_id=run_id, attempt=attempt, phase="collect", status="running")
    report = {"run_id": run_id, "attempt": attempt, "phases": [], "stopped_at": None}
    period = _period_of(run)

    def finish() -> dict:
        state.updated_at = _now()
        claims = _load(run, "C4") or {}
        state.evidence_count = len(claims.get("claims", []))
        state.status = "failed" if report["stopped_at"] else "accepted"
        S.save_state(state)
        _persist_report(run, report)
        if report["stopped_at"] is None:
            _emit_ledger("RUN_ACCEPTED", run_id, period=period)
            receipt = _load(run, "C8")
            if receipt:
                _emit_ledger("RECEIPT", run_id,
                             receipt_hash=S.contract_hash(receipt),
                             artifact_count=len(receipt.get("artifact_paths", [])))
        return report

    for phase_id, unit, inputs, output, gate in PHASES:
        try:
            produced = _load(run, output)
            record = {"phase": phase_id, "output": output, "present": produced is not None}
            if produced is None:
                record["status"] = "awaiting_product"
                report["phases"].append(record)
                report["stopped_at"] = phase_id
                return finish()
            problems = _gate_problems(gate, run, period) if gate \
                else _structure_problems(output, run)
            record["problems"] = problems
            record["status"] = "accepted" if not problems else "failed"
            report["phases"].append(record)
            if problems:
                state.phase, state.status = phase_id, "failed"
                report["stopped_at"] = phase_id
                _append_failure(run, phase_id, problems)
                _emit_ledger("GATE_BLOCKED", run_id, gate=gate or "-",
                             phase=phase_id, reason="；".join(problems))
                return finish()
            state.phase = phase_id
            state.contract_hash = S.contract_hash(produced)
            state.status = "accepted"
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
    from engine.tools import fingerprint as FP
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
                  "decisions": [{"decision_id": "d-1", "statement": "观察",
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
    print("[OK] 编排演练自检通过")
    return 0


if __name__ == "__main__":
    raise SystemExit(self_test())
