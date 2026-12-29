"""契约产物落盘：写入新版前归档旧版，兑现「通过后版本化不可变」。

依据 engine/docs/rebuild-blueprint.md §6 不变量与 §14 存储布局。
内容生产者（IDE 模型 / CrewAI 单元）一律经 ``save_contract`` 写契约：
已存在且内容不同时，旧版另存为 ``<run>/<attempt>/CN.vK.json``（K 递增）。
归档只读不改，主契约路径 ``CN.json`` 始终指向最新版。
"""
from __future__ import annotations

import json
import re
from pathlib import Path

ARCHIVE_RE = re.compile(r"^(?P<code>C\d+)\.v(?P<k>\d+)\.json$")


def versions(run: Path, code: str) -> list[int]:
    """已有的归档版本号（升序）。"""
    out = []
    for path in run.glob("*.json"):
        match = ARCHIVE_RE.match(path.name)
        if match and match.group("code") == code:
            out.append(int(match.group("k")))
    return sorted(out)


def _dump(data: dict) -> str:
    return json.dumps(data, ensure_ascii=False, indent=2)


def save_contract(run: Path, code: str, data: dict) -> Path:
    """写入 ``CN.json``；若磁盘上的旧版内容不同，先归档为 ``CN.vK.json``。

    内容相同则不产生新归档（幂等重写不制造噪音）。
    """
    run.mkdir(parents=True, exist_ok=True)
    target = run / f"{code}.json"
    payload = _dump(data)
    if target.exists() and target.read_text(encoding="utf-8") != payload:
        nxt = (versions(run, code) or [0])[-1] + 1
        (run / f"{code}.v{nxt}.json").write_text(
            target.read_text(encoding="utf-8"), encoding="utf-8")
    target.write_text(payload, encoding="utf-8")
    return target


def self_test() -> int:
    import tempfile
    with tempfile.TemporaryDirectory() as tmp:
        run = Path(tmp)
        first = {"items": [{"item_id": "i-1"}]}
        second = {"items": [{"item_id": "i-2"}]}
        save_contract(run, "C1", first)
        assert (run / "C1.json").read_text(encoding="utf-8") == _dump(first)
        assert versions(run, "C1") == [], "首次写入不应产生归档"

        save_contract(run, "C1", first)
        assert versions(run, "C1") == [], "内容相同的重写不应产生归档"

        save_contract(run, "C1", second)
        assert versions(run, "C1") == [1], versions(run, "C1")
        archived = run / "C1.v1.json"
        assert archived.read_text(encoding="utf-8") == _dump(first), "旧版未原样归档"
        assert json.loads((run / "C1.json").read_text(encoding="utf-8")) == second

        save_contract(run, "C1", first)
        assert versions(run, "C1") == [1, 2], versions(run, "C1")
    print("[OK] 契约归档自检通过")
    return 0


if __name__ == "__main__":
    raise SystemExit(self_test())
