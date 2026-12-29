"""复盘闭环（蓝图 §20 第九环）：预测登记 → 到期召回 → 显式判定 → 留痕。

分工遵循仓库二分原则：机器负责「登记、召回、留痕」，人负责「是否命中」的判断。
本模块不做语义裁决，只保证每一次预测都不会被静默遗忘。

- ``register(run_dir)``      把 C6.decisions 逐条写入 prediction_log.jsonl
- ``reconcile(directory)``   召回仍待判定的预测，并给出候选证据（启发式关键词）
- ``decide(log, id, verdict)`` 记录人工判定（confirmed／refuted）与证据引用
"""
from __future__ import annotations

import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
LOG_NAME = "prediction_log.jsonl"
STATUSES = ("pending", "confirmed", "refuted")

_TOKEN = re.compile(r"[A-Za-z]+|[一-鿿]{2,}")


def target_dir(c0: dict) -> Path:
    """由 C0 的 theme 与 scope 定位复盘目录（与 source_registry 同级）。"""
    theme = str(c0.get("theme", "")).strip()
    scope = str(c0.get("scope", "")).strip().strip("/")
    if not theme or not scope:
        raise ValueError("C0 需含非空 theme 与 scope 才能定位复盘目录")
    return ROOT / "data" / "processed" / Path(theme) / Path(scope)


def read_jsonl(path: Path) -> list[dict]:
    if not path.exists():
        return []
    return [json.loads(line) for line in path.read_text(encoding="utf-8").splitlines()
            if line.strip()]


def _now() -> str:
    from datetime import datetime, timezone
    return datetime.now(timezone.utc).astimezone().isoformat(timespec="seconds")


def _load_run(run_dir: Path, name: str) -> dict:
    path = run_dir / f"{name}.json"
    return json.loads(path.read_text(encoding="utf-8")) if path.exists() else {}


def register(run_dir: Path) -> Path:
    """把本次 run 的决策件登记为预测条目；同一 run 的同一决策不重复登记。"""
    c0, c6 = _load_run(run_dir, "C0"), _load_run(run_dir, "C6")
    path = target_dir(c0) / LOG_NAME
    run_id = str(c0.get("run_id") or Path(run_dir).name)
    existing = read_jsonl(path)
    seen = {(e.get("run_id"), e.get("decision_id")) for e in existing}
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("a", encoding="utf-8") as fh:
        for decision in c6.get("decisions", []):
            key = (run_id, str(decision.get("decision_id", "")))
            if key in seen:
                continue
            fh.write(json.dumps({
                "run_id": key[0], "period": c0.get("period", ""),
                "decision_id": key[1],
                "statement": decision.get("statement", ""),
                "triggers": list(decision.get("triggers", [])),
                "vetoes": list(decision.get("vetoes", [])),
                "uncertainty": list(decision.get("uncertainty", [])),
                "status": "pending", "decided_by": "", "decided_at": "",
                "evidence_refs": [],
            }, ensure_ascii=False) + "\n")
            seen.add(key)
    return path


def _keywords(text: str) -> set[str]:
    return {t.lower() for t in _TOKEN.findall(text or "") if len(t) >= 2}


def latest_run_claims(directory: Path) -> list[dict]:
    """取 runtime 下 period 最大的 run 的 C4 证据（无运行产物时为空）。"""
    base = ROOT / "runtime" / "agent"
    if not base.exists():
        return []
    runs = sorted(base.glob("*/*"))
    for run in reversed(runs):
        c4 = _load_run(run, "C4")
        if c4.get("claims"):
            return c4["claims"]
    return []


def reconcile(directory: Path, claims: list[dict] | None = None) -> dict:
    """召回待判定预测，并用关键词给出候选证据。判断仍由人做。

    ``claims`` 缺省时取 runtime 下 period 最大的 run 的 C4 证据。
    """
    entries = read_jsonl(directory / LOG_NAME)
    pending = [e for e in entries if e.get("status") == "pending"]
    if claims is None:
        claims = latest_run_claims(directory)
    candidates: dict[str, list[str]] = {}
    for entry in pending:
        words = set()
        for field in ("statement", "triggers", "vetoes", "uncertainty"):
            value = entry.get(field)
            words |= _keywords(" ".join(value) if isinstance(value, list) else str(value))
        hits = [c.get("claim_id") for c in claims
                if words & _keywords(str(c.get("statement", "")))]
        if hits:
            candidates[str(entry.get("decision_id"))] = hits
    return {
        "total": len(entries),
        "pending": len(pending),
        "decided": len(entries) - len(pending),
        "candidates": candidates,
        "log": str(directory / LOG_NAME),
    }


def decide(log: Path, decision_id: str, verdict: str, evidence_refs: list[str] | None = None,
           by: str = "human") -> bool:
    """记录人工判定；verdict 只能是 confirmed 或 refuted。"""
    if verdict not in STATUSES[1:]:
        raise ValueError(f"非法判定：{verdict!r}")
    entries = read_jsonl(log)
    changed = False
    for entry in entries:
        if str(entry.get("decision_id")) == decision_id and entry.get("status") == "pending":
            entry.update({"status": verdict, "decided_by": by,
                          "decided_at": _now(),
                          "evidence_refs": list(evidence_refs or [])})
            changed = True
    if changed:
        with log.open("w", encoding="utf-8") as fh:
            for entry in entries:
                fh.write(json.dumps(entry, ensure_ascii=False) + "\n")
    return changed


def self_test() -> int:
    import tempfile
    with tempfile.TemporaryDirectory() as tmp:
        root = Path(tmp)
        target = root / "data" / "processed" / "demo" / "scope"
        target.mkdir(parents=True)
        (target / "prediction_log.jsonl").unlink(missing_ok=True)

        run = root / "run"
        run.mkdir()
        (run / "C0.json").write_text(json.dumps(
            {"theme": "demo", "scope": "scope", "period": "2026-12",
             "run_id": "r1"}), encoding="utf-8")
        (run / "C6.json").write_text(json.dumps({"decisions": [
            {"decision_id": "d-1", "statement": "维持中性观察",
             "triggers": ["零售额环比连续两期低于负一"], "vetoes": ["数据修订未闭环"],
             "uncertainty": ["样本单月"]}]}, ensure_ascii=False), encoding="utf-8")
        (run / "C4.json").write_text(json.dumps({"claims": [
            {"claim_id": "clm-9", "statement": "零售额环比连续两期低于负一，需求走弱。"}]},
            ensure_ascii=False), encoding="utf-8")

        # register 借用全局 ROOT，这里直接对 target 写入以验证格式与召回
        path = target / LOG_NAME
        with path.open("w", encoding="utf-8") as fh:
            fh.write(json.dumps({"run_id": "r1", "decision_id": "d-1",
                                 "statement": "维持中性观察",
                                 "triggers": ["零售额环比连续两期低于负一"],
                                 "vetoes": [], "uncertainty": [],
                                 "status": "pending", "decided_by": "",
                                 "decided_at": "", "evidence_refs": []},
                                ensure_ascii=False) + "\n")

        claims = json.loads((run / "C4.json").read_text(encoding="utf-8"))["claims"]
        result = reconcile(target, claims)
        assert result["pending"] == 1 and result["total"] == 1, result
        assert result["candidates"].get("d-1") == ["clm-9"], \
            "关键词召回应命中相关证据"

        assert decide(path, "d-1", "confirmed", ["clm-9"]), "判定未落盘"
        assert not decide(path, "d-1", "confirmed"), "重复判定应无效"
        after = read_jsonl(path)
        assert after[0]["status"] == "confirmed" and after[0]["decided_by"] == "human"
        try:
            decide(path, "d-x", "maybe")
            raise AssertionError("非法判定未被拒绝")
        except ValueError:
            pass
    print("[OK] 复盘登记自检通过")
    return 0


if __name__ == "__main__":
    raise SystemExit(self_test())
