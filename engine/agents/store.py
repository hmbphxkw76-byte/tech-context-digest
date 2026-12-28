"""产物落盘与幂等。

- ``run_id`` 由 ``brief_hash`` 与 ``scope_hash`` 派生（确定性，可重放）。
- 相同输入复用同一 ``runtime/agent/<run_id>/`` 目录，manifest 只写一次。
- 契约为 JSON：键排序、UTF-8、LF、临时文件原子替换；同输入产出字节一致。
- 失败留痕 append-only：``failures.jsonl``。

时间说明：manifest 不含墙钟时间，保证重放确定性；业务时间锚（如 fetched_at）
是数据来源属性，写在契约内部，不属于运行期噪音。
"""
from __future__ import annotations

import hashlib
import json
import os
import tempfile
from pathlib import Path
from typing import Any

RUNTIME_ROOT = Path(__file__).resolve().parents[2] / "runtime" / "agent"

# 参与 scope_hash 的 brief 键：必须覆盖会改变产物内容的所有字段，
# 否则同维度不同周期会撞进同一 run_id 并静默复用上一期契约。
SCOPE_KEYS = ("theme", "region", "category", "subcategory", "period", "cycle")


def canonical_json(payload: Any) -> str:
    """紧凑确定性 JSON（哈希输入的唯一口径，跨模块共用）。"""
    return json.dumps(payload, ensure_ascii=False, sort_keys=True,
                      separators=(",", ":"), default=str)


def derive_hashes(brief: dict[str, Any]) -> tuple[str, str]:
    """由 brief 对象派生 ``(brief_hash, scope_hash)``——plan 与 kickoff 的唯一口径。

    任何入口都不得自行拼接哈希输入；口径分裂会让同一任务落到两个 run 目录，
    幂等承诺随之失效（历史事故：plan 用 canonical JSON、crew 用文件原始字节）。
    """
    brief_hash = hashlib.sha256(canonical_json(brief).encode("utf-8")).hexdigest()[:16]
    scope_text = canonical_json({k: brief.get(k) for k in SCOPE_KEYS})
    scope_hash = hashlib.sha256(scope_text.encode("utf-8")).hexdigest()[:16]
    return brief_hash, scope_hash


def derive_run_id(brief_hash: str, scope_hash: str) -> str:
    """由简报哈希与范围哈希派生 12 位 run_id。

    输入采用长度前缀编码，避免 ``"a:b","c"`` 与 ``"a","b:c"`` 这类歧义拼接碰撞。
    """
    if not brief_hash or not scope_hash:
        raise ValueError("brief_hash 与 scope_hash 均不能为空")
    payload = f"{len(brief_hash)}:{brief_hash}|{len(scope_hash)}:{scope_hash}"
    return hashlib.sha256(payload.encode("utf-8")).hexdigest()[:12]


def run_dir(run_id: str, root: Path | None = None) -> Path:
    return (root or RUNTIME_ROOT) / run_id


def ensure_run(brief_hash: str, scope_hash: str, root: Path | None = None) -> tuple[str, Path]:
    """幂等建 run 目录；重复调用返回同一目录且不覆写已有 manifest。"""
    run_id = derive_run_id(brief_hash, scope_hash)
    base = root or RUNTIME_ROOT
    directory = base / run_id
    directory.mkdir(parents=True, exist_ok=True)
    manifest = directory / "manifest.json"
    if not manifest.exists():
        write_json(manifest, {
            "run_id": run_id,
            "brief_hash": brief_hash,
            "scope_hash": scope_hash,
        })
    return run_id, directory


def write_json(path: Path, payload: Any) -> None:
    """确定性 JSON 落盘：排序键、UTF-8、LF、原子替换。"""
    path = Path(path)
    path.parent.mkdir(parents=True, exist_ok=True)
    text = json.dumps(payload, ensure_ascii=False, sort_keys=True, indent=2) + "\n"
    fd, tmp_name = tempfile.mkstemp(dir=str(path.parent), prefix=".tmp-", suffix=".json")
    try:
        with os.fdopen(fd, "w", encoding="utf-8", newline="\n") as handle:
            handle.write(text)
        os.replace(tmp_name, path)
    except BaseException:
        if os.path.exists(tmp_name):
            os.unlink(tmp_name)
        raise


def read_json(path: Path) -> Any:
    return json.loads(Path(path).read_text(encoding="utf-8"))


def append_failure(run_id: str, stage: str, error: str, root: Path | None = None) -> None:
    """追加一条失败留痕；append-only，不覆盖历史。"""
    line = json.dumps({"stage": stage, "error": error}, ensure_ascii=False, sort_keys=True) + "\n"
    path = run_dir(run_id, root) / "failures.jsonl"
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("a", encoding="utf-8", newline="\n") as handle:
        handle.write(line)


def self_test() -> int:
    """离线自检：幂等命中、字节确定性、留痕追加、无临时残留。"""
    import shutil
    import tempfile as _tempfile

    global RUNTIME_ROOT
    original_root = RUNTIME_ROOT
    temp_root = Path(_tempfile.mkdtemp(prefix="agent-store-test-"))
    RUNTIME_ROOT = temp_root
    try:
        run_id, directory = ensure_run("b" * 8, "s" * 8)
        assert run_id == derive_run_id("b" * 8, "s" * 8)
        assert derive_run_id("a:b", "c") != derive_run_id("a", "b:c"), "run_id 派生歧义碰撞"
        again_id, again_dir = ensure_run("b" * 8, "s" * 8)
        assert (run_id, directory) == (again_id, again_dir), "幂等失败：同输入产生不同 run"
        manifest_before = (directory / "manifest.json").read_bytes()
        ensure_run("b" * 8, "s" * 8)
        assert (directory / "manifest.json").read_bytes() == manifest_before, "manifest 被覆写"

        write_json(directory / "P1.json", {"z": 1, "a": 2})
        first = (directory / "P1.json").read_bytes()
        write_json(directory / "P1.json", {"a": 2, "z": 1})
        assert (directory / "P1.json").read_bytes() == first, "确定性写失败：字节不一致"
        assert read_json(directory / "P1.json") == {"a": 2, "z": 1}

        append_failure(run_id, "collector", "boom")
        append_failure(run_id, "verifier", "bad")
        lines = (directory / "failures.jsonl").read_text(encoding="utf-8").strip().splitlines()
        assert len(lines) == 2 and '"stage": "collector"' in lines[0], "失败留痕未按预期追加"

        assert not list(directory.glob(".tmp-*")), "残留临时文件"

        brief_a = {"theme": "economy", "region": "dubai", "category": "apartment",
                   "period": "2026-12", "cycle": "monthly"}
        brief_b = {**brief_a, "period": "2026-11"}
        assert derive_hashes(brief_a) == derive_hashes(dict(brief_a)), "哈希输入顺序敏感"
        assert derive_hashes(brief_a)[1] != derive_hashes(brief_b)[1], "不同周期撞 scope_hash"
        assert len(derive_hashes(brief_a)[0]) == 16, "brief_hash 长度异常"
        print("[OK] 存储自检通过：幂等命中、确定性字节一致、失败留痕追加、无临时残留、哈希口径唯一")
        return 0
    finally:
        RUNTIME_ROOT = original_root
        shutil.rmtree(temp_root, ignore_errors=True)


if __name__ == "__main__":
    raise SystemExit(self_test())
