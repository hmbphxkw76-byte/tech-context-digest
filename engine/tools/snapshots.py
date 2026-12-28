"""快照登记与核验：把 archive_hash 绑定到真实快照文件。

依据 engine/docs/rebuild-blueprint.md §8.2。快照存 data/raw/，索引由文件系统
实时构建，门禁据此判定 archive_hash 是否为真实快照的指纹。
"""
from __future__ import annotations

from pathlib import Path

from engine.tools import fingerprint

ROOT = Path(__file__).resolve().parents[2]
SNAPSHOT_SUFFIXES = {".md", ".html", ".json", ".txt", ".csv", ".pdf"}

# 官方核验的必要条件：快照必须落在 raw 目录，避免用任意产物冒充。


def snapshot_index(root: Path = ROOT) -> dict[str, str]:
    """返回 {sha256: 相对路径}，覆盖 data/raw/ 下的全部快照。"""
    base = root / "data" / "raw"
    index: dict[str, str] = {}
    if not base.exists():
        return index
    for path in sorted(base.rglob("*")):
        if path.is_file() and path.suffix.lower() in SNAPSHOT_SUFFIXES:
            digest = fingerprint.fingerprint_file(path)
            index[digest] = path.relative_to(root).as_posix()
    return index


def resolve_archive(archive_hash: str, root: Path = ROOT) -> tuple[bool, str]:
    """archive_hash 必须命中真实快照。"""
    index = snapshot_index(root)
    hit = index.get(archive_hash)
    return (True, hit) if hit else (False, "未命中任何快照指纹")


def self_test() -> int:
    import tempfile
    with tempfile.TemporaryDirectory() as tmp:
        root = Path(tmp)
        raw = root / "data" / "raw" / "demo"
        raw.mkdir(parents=True)
        snap = raw / "s.md"
        snap.write_text("official figure\r\n", encoding="utf-8")
        digest = fingerprint.fingerprint_file(snap)
        ok, rel = resolve_archive(digest, root)
        assert ok and rel.endswith("s.md")
        assert not resolve_archive("deadbeef", root)[0]
    print("[OK] 快照核验自检通过")
    return 0


if __name__ == "__main__":
    raise SystemExit(self_test())
