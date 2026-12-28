"""台账并发缝合：多会话各自 append 后，无损合并为一条合法哈希链。

场景：多个 worktree 从同一台账出发各自追加事件，git 合并会冲突。
本模块取「公共前缀 + 各分支增量」重排为单链并重建 seq 与哈希字段，
不改动任何 event 内容。裁决仍由 ledger.verify_chain 负责。

用法：
  python -m engine.tools.ledger_merge --out engine/run_log/ledger.jsonl \
      branch_a.jsonl branch_b.jsonl
"""
from __future__ import annotations

import argparse
import json
import shutil
from pathlib import Path

from engine.tools import ledger


def _event_blob(event: dict) -> str:
    return json.dumps(event, ensure_ascii=False, sort_keys=True,
                      separators=(",", ":"))


def _records(path: Path) -> list[dict]:
    if not path.exists():
        return []
    return [json.loads(line) for line in path.read_text(encoding="utf-8").splitlines()
            if line.strip()]


def _stitch(chain: list[dict], incoming: list[dict]) -> tuple[list[dict], int]:
    """把 incoming 的新事件接到 chain 末尾并重建哈希，重复事件丢弃并计数。"""
    base = [_event_blob(r["event"]) for r in chain]
    other = [_event_blob(r["event"]) for r in incoming]
    common = 0
    for a, b in zip(base, other):
        if a != b:
            break
        common += 1
    result = [dict(r) for r in chain]
    seen = {_event_blob(r["event"]) for r in result}
    prev = result[-1]["hash"] if result else "0" * 64
    dropped = 0
    for record in incoming[common:]:
        blob = _event_blob(record["event"])
        if blob in seen:
            dropped += 1
            continue
        seen.add(blob)
        seq = result[-1]["seq"] + 1 if result else 1
        body = {"seq": seq, "prev_hash": prev, "event": record["event"]}
        prev = ledger._hash(body)
        result.append({"seq": seq, "prev_hash": body["prev_hash"],
                       "event": record["event"], "hash": prev})
    return result, dropped


def merge_files(paths: list[Path], out: Path | None = None) -> dict:
    """按给定顺序把多份台账缝合成一条链，可选落盘。"""
    chains = [_records(Path(p)) for p in paths]
    chains = [c for c in chains if c]
    if not chains:
        return {"base": 0, "merged": 0, "dropped": 0, "total": 0,
                "out": str(out) if out else ""}
    result = chains[0]
    base_len = len(result)
    merged = 0
    dropped = 0
    for other in chains[1:]:
        before = len(result)
        result, dupes = _stitch(result, other)
        merged += len(result) - before
        dropped += dupes
    if out is not None:
        out.parent.mkdir(parents=True, exist_ok=True)
        out.write_text("".join(json.dumps(r, ensure_ascii=False, sort_keys=True) + "\n"
                              for r in result), encoding="utf-8")
    return {"base": base_len, "merged": merged, "dropped": dropped,
            "total": len(result), "out": str(out) if out else ""}


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="缝合并发台账为一条哈希链")
    parser.add_argument("paths", nargs="+", help="参与合并的台账文件，首份为基准")
    parser.add_argument("--out", required=True, help="合并结果输出路径")
    args = parser.parse_args(argv)
    stats = merge_files([Path(p) for p in args.paths], Path(args.out))
    print(f"[OK] base={stats['base']} merged={stats['merged']} "
          f"dropped={stats['dropped']} total={stats['total']} -> {stats['out']}")
    return 0


def self_test() -> int:
    import tempfile
    with tempfile.TemporaryDirectory() as tmp:
        d = Path(tmp)
        base, a, b = d / "base.jsonl", d / "a.jsonl", d / "b.jsonl"
        ledger.append_event({"type": "BASE", "ref": "r0"}, base)
        shutil.copyfile(base, a)
        shutil.copyfile(base, b)
        ledger.append_event({"type": "A1", "ref": "a1"}, a)
        ledger.append_event({"type": "B1", "ref": "b1"}, b)

        out = d / "merged.jsonl"
        stats = merge_files([base, a, b], out)
        assert stats == {"base": 1, "merged": 2, "dropped": 0, "total": 3,
                        "out": str(out)}, stats
        ok, problems = ledger.verify_chain(out)
        assert ok, problems

        first = out.read_text(encoding="utf-8")
        merge_files([base, a, b], out)
        assert out.read_text(encoding="utf-8") == first, "缝合不幂等"

        # 重复事件落在公共前缀之外时必须去重，不得重复入链
        branch_d = d / "d.jsonl"
        for ev in ({"type": "BASE", "ref": "r0"}, {"type": "X1", "ref": "x1"},
                   {"type": "A1", "ref": "a1"}, {"type": "C1", "ref": "c1"}):
            ledger.append_event(ev, branch_d)
        stats = merge_files([base, a, branch_d], out)
        assert stats["total"] == 4 and stats["dropped"] == 1, stats
        assert ledger.verify_chain(out)[0]

        # 无公共前缀时仍可合并，事件不丢失
        solo = d / "solo.jsonl"
        ledger.append_event({"type": "C1", "ref": "c1"}, solo)
        stats = merge_files([base, solo], out)
        assert stats["total"] == 2 and ledger.verify_chain(out)[0], stats
    print("[OK] 台账缝合自检通过")
    return 0


if __name__ == "__main__":
    raise SystemExit(self_test())
