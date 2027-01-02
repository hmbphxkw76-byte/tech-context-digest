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


def compact(path: Path = LEDGER_PATH, drop=None) -> dict:
    """一次性裁剪：按 `drop(event)` 过滤事件，重算 seq/prev_hash/hash 后原子替换。

    仅用于**无并发会话**的受控维护（共享热点，AGENTS.md 禁整文件覆写与静默丢失）。
    保留事件原文，只重建链；返回 {before, after, dropped}。drop 为空或无命中时
    不动文件。调用方须自行保证此时无其他进程在读写台账。
    """
    events = read_events(path)
    kept = [rec["event"] for rec in events if not (drop and drop(rec.get("event", {})))]
    dropped = len(events) - len(kept)
    result = {"before": len(events), "after": len(kept), "dropped": dropped}
    if dropped == 0 or not kept:
        # 空台账属「无可审计数据」，不得制造；无命中则不动文件
        return result
    tmp = path.with_name(path.name + ".tmp")
    prev = "0" * 64
    with tmp.open("w", encoding="utf-8") as fh:
        for index, event in enumerate(kept, start=1):
            body = {"seq": index, "prev_hash": prev, "event": event}
            digest = _hash(body)
            fh.write(json.dumps({"seq": index, "prev_hash": prev,
                                 "hash": digest, "event": event},
                                ensure_ascii=False, sort_keys=True) + "\n")
            prev = digest
    ok, problems = verify_chain(tmp)
    assert ok, f"裁剪后台账链不完整，已放弃替换：{problems}"
    tmp.replace(path)
    return result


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
    # compact：裁剪往返、链完整、篡改仍可检出、空结果不制造空台账
    path = Path(tmp) / "ledger.jsonl"
    append_event({"type": "RECEIPT", "ref": "r-1"}, path)
    append_event({"type": "SYNTHETIC", "ref": "verify-e2e"}, path)
    append_event({"type": "RECEIPT", "ref": "r-2"}, path)
    res = compact(path, drop=lambda e: e.get("type") == "SYNTHETIC")
    assert res == {"before": 3, "after": 2, "dropped": 1}, res
    ok, problems = verify_chain(path)
    assert ok and not problems, problems
    types = [e["event"]["type"] for e in read_events(path)]
    assert types == ["RECEIPT", "RECEIPT"], types
    assert compact(path, drop=lambda e: True)["after"] == 0, "全滤除不应真写空台账"
    assert len(read_events(path)) == 2, "全滤除后原文件应保持不变"
    path.write_text(path.read_text(encoding="utf-8").replace("r-1", "r-9"),
                    encoding="utf-8")
    assert not verify_chain(path)[0], "裁剪后篡改仍须可检出"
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
