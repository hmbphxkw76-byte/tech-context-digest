"""核验台账：append-only 事件流，哈希链防篡改。

事件落 ``engine/run_log/ledger.jsonl``（入库）。每条含 seq、prev_hash、hash。
空台账由聚合门禁判为「无可审计数据」，不在此处静默通过。
"""
from __future__ import annotations

import hashlib
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
LOG_DIR = ROOT / "engine" / "run_log"
LEDGER_PATH = LOG_DIR / "ledger.jsonl"


def _hash(payload: dict) -> str:
    blob = json.dumps(payload, ensure_ascii=False, sort_keys=True,
                      separators=(",", ":")).encode("utf-8")
    return hashlib.sha256(blob).hexdigest()


def read_events(path: Path = LEDGER_PATH) -> list[dict]:
    if not path.exists():
        return []
    events = []
    for line in path.read_text(encoding="utf-8").splitlines():
        line = line.strip()
        if line:
            events.append(json.loads(line))
    return events


def append_event(event: dict, path: Path = LEDGER_PATH) -> dict:
    """追加一条事件并维护哈希链。同一进程内幂等由调用方保证。"""
    path.parent.mkdir(parents=True, exist_ok=True)
    events = read_events(path)
    prev_hash = events[-1]["hash"] if events else "0" * 64
    record = {"seq": len(events) + 1, "prev_hash": prev_hash, "event": event}
    record["hash"] = _hash(record)
    with path.open("a", encoding="utf-8") as fh:
        fh.write(json.dumps(record, ensure_ascii=False, sort_keys=True) + "\n")
    return record


def verify_chain(path: Path = LEDGER_PATH) -> tuple[bool, list[str]]:
    """校验哈希链与序号连续。返回 (是否完整, 问题清单)。"""
    events = read_events(path)
    if not events:
        return False, ["台账为空：无可审计数据"]
    problems = []
    prev = "0" * 64
    for index, record in enumerate(events, start=1):
        if record.get("seq") != index:
            problems.append(f"seq 不连续：第 {index} 条为 {record.get('seq')}")
        if record.get("prev_hash") != prev:
            problems.append(f"第 {index} 条 prev_hash 断裂")
        body = {"seq": record.get("seq"), "prev_hash": record.get("prev_hash"),
                "event": record.get("event")}
        if _hash(body) != record.get("hash"):
            problems.append(f"第 {index} 条 hash 不一致")
        prev = record.get("hash", prev)
    return not problems, problems


def self_test() -> int:
    import tempfile
    with tempfile.TemporaryDirectory() as tmp:
        path = Path(tmp) / "ledger.jsonl"
        append_event({"type": "SOURCE_STATUS_CHANGED", "ref": "src-1"}, path)
        append_event({"type": "RECEIPT", "ref": "run-1"}, path)
        ok, problems = verify_chain(path)
        assert ok and not problems, problems
        path.write_text(path.read_text(encoding="utf-8").replace("src-1", "src-2"),
                        encoding="utf-8")
        ok, problems = verify_chain(path)
        assert not ok, "篡改未被发现"
    missing = Path(tmp) / "absent.jsonl"
    empty_ok, empty_problems = verify_chain(missing)
    assert not empty_ok and empty_problems, "缺失台账必须判为无可审计数据"
    # 骨架期台账为空；一旦有真实 run 落账，链必须完整
    if LEDGER_PATH.exists():
        chain_ok, problems = verify_chain(LEDGER_PATH)
        assert chain_ok, f"台账链不完整：{problems}"
    else:
        assert not verify_chain(LEDGER_PATH)[0]
    print("[OK] 台账自检通过")
    return 0


if __name__ == "__main__":
    raise SystemExit(self_test())
