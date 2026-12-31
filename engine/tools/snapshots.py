"""快照登记与核验：把 archive_hash 绑定到真实快照文件。

依据 engine/docs/rebuild-blueprint.md §8.2。快照存 data/raw/，索引由文件系统
实时构建，门禁据此判定 archive_hash 是否为真实快照的指纹。

性能：索引与正文按签名缓存，避免逐 claim 重复全量哈希。索引签名取
`(相对路径, mtime_ns, size)` 元组（仅 stat，不读内容），新增／修改／删除均可
感知；正文缓存按同一口径校验。缓存为进程内状态，返回值按只读对待。
"""
from __future__ import annotations

import os
from pathlib import Path

from engine.tools import fingerprint

ROOT = Path(__file__).resolve().parents[2]
SNAPSHOT_SUFFIXES = {".md", ".html", ".json", ".txt", ".csv", ".pdf"}

# 官方核验的必要条件：快照必须落在 raw 目录，避免用任意产物冒充。

_INDEX_CACHE: dict[str, tuple[tuple, dict[str, str]]] = {}
_TEXT_CACHE: dict[str, tuple[tuple, str]] = {}


def _tree_signature(base: Path) -> tuple:
    """raw 树的严格签名：(相对路径, mtime_ns, size)，只 stat 不读内容。

    用 os.scandir 而非 Path.rglob：后者在 Windows 上逐条目走 pathlib 内部
    转换，单次签名可达数十毫秒；scandir 直取目录项元数据，快约一个数量级。
    """
    items: list[tuple] = []
    if not base.is_dir():
        return ()
    stack: list[tuple[str, str]] = [("", str(base))]
    while stack:
        rel, dirpath = stack.pop()
        with os.scandir(dirpath) as entries:
            for ent in entries:
                name = f"{rel}/{ent.name}" if rel else ent.name
                if ent.is_dir(follow_symlinks=False):
                    stack.append((name, ent.path))
                elif (ent.is_file(follow_symlinks=False)
                      and Path(ent.name).suffix.lower() in SNAPSHOT_SUFFIXES):
                    st = ent.stat(follow_symlinks=False)
                    items.append((name, st.st_mtime_ns, st.st_size))
    items.sort()
    return tuple(items)


def _build_index(base: Path, root: Path) -> dict[str, str]:
    index: dict[str, str] = {}
    if not base.exists():
        return index
    for path in sorted(base.rglob("*")):
        if path.is_file() and path.suffix.lower() in SNAPSHOT_SUFFIXES:
            digest = fingerprint.fingerprint_file(path)
            index[digest] = path.relative_to(root).as_posix()
    return index


def snapshot_index(root: Path = ROOT) -> dict[str, str]:
    """返回 {sha256: 相对路径}，覆盖 data/raw/ 下的全部快照（签名命中即复用）。"""
    base = root / "data" / "raw"
    key = base.resolve().as_posix()
    sig = _tree_signature(base)
    hit = _INDEX_CACHE.get(key)
    if hit is not None and hit[0] == sig:
        return hit[1]
    index = _build_index(base, root)
    _INDEX_CACHE[key] = (sig, index)
    return index


def resolve_archive(archive_hash: str, root: Path = ROOT) -> tuple[bool, str]:
    """archive_hash 必须命中真实快照。"""
    index = snapshot_index(root)
    hit = index.get(archive_hash)
    return (True, hit) if hit else (False, "未命中任何快照指纹")


def snapshot_text(rel_path: str, root: Path = ROOT) -> str:
    """读取快照正文，供定位锚点做机器校验；缺文件返回空串（签名命中即复用）。"""
    path = root / rel_path
    if not path.is_file():
        return ""
    key = path.resolve().as_posix()
    st = path.stat()
    sig = (st.st_mtime_ns, st.st_size)
    hit = _TEXT_CACHE.get(key)
    if hit is not None and hit[0] == sig:
        return hit[1]
    text = path.read_text(encoding="utf-8", errors="replace")
    _TEXT_CACHE[key] = (sig, text)
    return text


def clear_cache() -> None:
    """清空索引与正文缓存，供测试在复用同一 root 时强制重建。"""
    _INDEX_CACHE.clear()
    _TEXT_CACHE.clear()


def normalize_text(text: str) -> str:
    return " ".join((text or "").split())


def anchor_resolves(snapshot_ref: str, anchor: str, root: Path = ROOT) -> bool:
    """anchor 必须是快照正文中可检索到的原文字样（空白归一后包含）。

    仅有哈希与自由文本 locator 不足以证明「内容确出自该快照」，
    因此官方核验要求附一段可在快照中逐字命中的锚点。
    """
    body = normalize_text(snapshot_text(snapshot_ref, root))
    return bool(anchor) and normalize_text(anchor) in body


def self_test() -> int:
    import tempfile
    with tempfile.TemporaryDirectory() as tmp:
        root = Path(tmp)
        raw = root / "data" / "raw" / "demo"
        raw.mkdir(parents=True)
        snap = raw / "s.md"
        snap.write_text("official figure: index up 1.2%.\r\n", encoding="utf-8")
        digest = fingerprint.fingerprint_file(snap)
        ok, rel = resolve_archive(digest, root)
        assert ok and rel.endswith("s.md")
        assert not resolve_archive("deadbeef", root)[0]
        assert anchor_resolves(rel, "index up 1.2%", root)
        assert not anchor_resolves(rel, "index up 9.9%", root)
    print("[OK] 快照核验自检通过")
    return 0


if __name__ == "__main__":
    raise SystemExit(self_test())
