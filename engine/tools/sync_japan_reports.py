"""把上游归档报告同步进本仓库参考区 content/regions/japan/reports/。

上游归档须先由维护者按布局 <data/raw/japan/archive>/<主题slug>/reports/*.{md,html} 放入项目内目录（本工具不访问任何外部 repo；缺目录时以「源目录不存在」报错并停）。
管线：源文件 → 原样复制 → 去交叉引用（与 cleanup_xrefs 同一套规则，保证归档独立）。
逐份校验哈希，幂等；归档新增月份/主题只需重跑本脚本，已一致文件不动。
同名不同源且内容不一致时拒绝搬运并告警（防静默覆盖丢内容）。

用法：
    python -m engine.tools.sync_japan_reports            # check：只报告差异
    python -m engine.tools.sync_japan_reports --apply    # 实际同步（自动备份）
"""
from __future__ import annotations

import argparse
import hashlib
import shutil
import tempfile
from pathlib import Path

from engine.tools.cleanup_xrefs import strip_cross_refs

ROOT = Path(__file__).resolve().parents[2]
DEFAULT_SOURCE = ROOT / "data" / "raw" / "japan" / "archive"
DEFAULT_DEST = ROOT / "content" / "regions" / "japan" / "reports"


def _expected_digest(src: Path) -> str | None:
    try:
        text, _ = strip_cross_refs(src.read_text(encoding="utf-8"), src.suffix)
    except (UnicodeDecodeError, OSError):
        return None
    return hashlib.sha256(text.encode("utf-8")).hexdigest()


def scan(source: Path, dest: Path) -> tuple[list[str], list[str], int, list[str]]:
    """按同步预期产物比对：返回 (待新增, 待更新, 已一致, 冲突拒搬)。"""
    by_name: dict[str, list[Path]] = {}
    if not source.is_dir():
        return [], [], 0, []
    for src in sorted(source.glob("*/reports/*")):
        if src.suffix in (".md", ".html"):
            by_name.setdefault(src.name, []).append(src)
    add, update, same, conflicts = [], [], 0, []
    for name, srcs in sorted(by_name.items()):
        digests = {_expected_digest(s) for s in srcs}
        if len(digests) > 1 or None in digests:
            conflicts.append(name)
            continue
        dst = dest / name
        if not dst.exists():
            add.append(name)
        elif digests.pop() == hashlib.sha256(dst.read_bytes()).hexdigest():
            same += 1
        else:
            update.append(name)
    return add, update, same, conflicts


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--source", default=str(DEFAULT_SOURCE))
    ap.add_argument("--dest", default=str(DEFAULT_DEST))
    ap.add_argument("--apply", action="store_true")
    args = ap.parse_args()
    source, dest = Path(args.source).resolve(), Path(args.dest).resolve()
    if not source.is_dir():
        raise SystemExit(f"源目录不存在：{source}")
    if dest.exists() and not dest.is_dir():
        raise SystemExit(f"目标不是目录：{dest}")
    dest.mkdir(parents=True, exist_ok=True)

    backup = None
    if args.apply and any(dest.iterdir()):
        backup = Path(tempfile.mkdtemp(prefix="japan-sync-backup-")) / "reports"
        shutil.copytree(dest, backup, dirs_exist_ok=True)

    add, update, same, conflicts = scan(source, dest)
    print(f"[scan] 源 {source}")
    print(f"[scan] 待新增 {len(add)}｜待更新 {len(update)}｜已一致 {same}｜冲突拒搬 {len(conflicts)}")
    if conflicts:
        print(f"[warn] 同名不同源，跳过以防覆盖：{conflicts[:5]}"
              + ("…" if len(conflicts) > 5 else ""))
    if backup:
        print(f"[backup] {backup}")
    if not args.apply:
        print("check：未修改。加 --apply 同步。")
        return 0

    changed = 0
    skipped = set(conflicts)
    for src in sorted(source.glob("*/reports/*")):
        if src.suffix not in (".md", ".html") or src.name in skipped:
            continue
        dst = dest / src.name
        if dst.exists() and _expected_digest(src) == hashlib.sha256(dst.read_bytes()).hexdigest():
            continue
        text, _ = strip_cross_refs(src.read_text(encoding="utf-8"), src.suffix)
        with open(dst, "w", encoding="utf-8", newline="\n") as f:
            f.write(text)
        changed += 1
    print(f"[done] 同步 {changed} 份；其余 {same} 份已一致未动。")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
