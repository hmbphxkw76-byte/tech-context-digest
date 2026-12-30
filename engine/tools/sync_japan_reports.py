"""把上游归档报告同步进本仓库参考区 content/regions/japan/reports/（单份制）。

上游归档须先由维护者放入项目内目录（本工具不访问任何外部 repo；缺目录时以「源目录不存在」报错并停）。
布局兼容 <archive>/<主题slug>/reports/*.{md,html} 与 <archive>/reference/*.{md,html}。

单份制：每主题在目标目录只保留一份，落盘名为 <更新日期>-<slug>.{md,html}；
更新日期默认取同步当日（--date 可覆盖）。同 slug 的旧命名版本在 --apply 时清除，
check 模式只报告。管线：源文件 → 去交叉引用 → 逐份校验哈希 → 幂等；
同名不同源且内容不一致时拒绝搬运并告警（防静默覆盖丢内容）。

用法：
    python -m engine.tools.sync_japan_reports            # check：只报告差异与待清理项
    python -m engine.tools.sync_japan_reports --apply    # 实际同步（自动备份）
"""
from __future__ import annotations

import argparse
import hashlib
import re
import shutil
import tempfile
from datetime import date as _date
from pathlib import Path

from engine.tools.cleanup_xrefs import strip_cross_refs

ROOT = Path(__file__).resolve().parents[2]
DEFAULT_SOURCE = ROOT / "data" / "raw" / "japan" / "archive"
DEFAULT_DEST = ROOT / "content" / "regions" / "japan" / "reports"

DATE_PREFIX_RE = re.compile(r"^\d{4}-\d{2}(?:-\d{2})?-(?P<slug>.+)$")


def _suffixes(include_md: bool) -> tuple[str, ...]:
    """落盘后缀：发布物仅 HTML（README 规范），md 需显式 --include-md。"""
    return (".html", ".md") if include_md else (".html",)


def slug_of(name: str) -> str:
    """剥离日期前缀得到主题主干（无日期前缀则原样返回）。"""
    match = DATE_PREFIX_RE.match(name)
    return match.group("slug") if match else name


def target_name(name: str, day: str) -> str:
    return f"{day}-{slug_of(name)}"


def _expected_digest(src: Path) -> str | None:
    try:
        text, _ = strip_cross_refs(src.read_text(encoding="utf-8"), src.suffix)
    except (UnicodeDecodeError, OSError):
        return None
    return hashlib.sha256(text.encode("utf-8")).hexdigest()


def scan(source: Path, dest: Path, day: str, suffixes: tuple[str, ...]) -> tuple[list[str], list[str], int, list[str], list[str]]:
    """比对同步预期产物：返回 (待新增, 待更新, 已一致, 冲突拒搬, 待清理旧版)。"""
    groups: dict[str, list[Path]] = {}
    if source.is_dir():
        for src in sorted(p for p in source.rglob("*") if p.is_file()):
            if src.suffix in suffixes:
                groups.setdefault(target_name(src.name, day), []).append(src)
    add, update, same, conflicts, stale = [], [], 0, [], []
    valid_targets: list[str] = []
    for tname, srcs in sorted(groups.items()):
        digests = {_expected_digest(s) for s in srcs}
        if len(digests) > 1 or None in digests:
            conflicts.append(tname)
            continue
        valid_targets.append(tname)
        dst = dest / tname
        if not dst.exists():
            add.append(tname)
        elif digests.pop() == hashlib.sha256(dst.read_bytes()).hexdigest():
            same += 1
        else:
            update.append(tname)
    if dest.is_dir():
        valid_slugs = {slug_of(t) for t in valid_targets}
        for path in sorted(dest.iterdir()):
            if (path.is_file() and path.suffix in suffixes
                    and path.name not in valid_targets
                    and slug_of(path.name) in valid_slugs):
                stale.append(path.name)
    return add, update, same, conflicts, stale


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--source", default=str(DEFAULT_SOURCE))
    ap.add_argument("--dest", default=str(DEFAULT_DEST))
    ap.add_argument("--date", default=_date.today().isoformat(),
                    help="落盘更新日期 YYYY-MM-DD（默认同步当日）")
    ap.add_argument("--include-md", action="store_true", help="一并落 md（默认仅 HTML）")
    ap.add_argument("--apply", action="store_true")
    args = ap.parse_args()

    source, dest, day = Path(args.source).resolve(), Path(args.dest).resolve(), args.date
    suffixes = _suffixes(args.include_md)
    if not re.fullmatch(r"\d{4}-\d{2}-\d{2}", day):
        raise SystemExit(f"--date 须为 YYYY-MM-DD：{day}")
    if not source.is_dir():
        raise SystemExit(f"源目录不存在：{source}")
    if dest.exists() and not dest.is_dir():
        raise SystemExit(f"目标不是目录：{dest}")
    dest.mkdir(parents=True, exist_ok=True)

    backup = None
    if args.apply and any(dest.iterdir()):
        backup = Path(tempfile.mkdtemp(prefix="japan-sync-backup-")) / "reports"
        shutil.copytree(dest, backup, dirs_exist_ok=True)

    add, update, same, conflicts, stale = scan(source, dest, day, suffixes)
    print(f"[scan] 源 {source}｜落盘日期 {day}")
    print(f"[scan] 待新增 {len(add)}｜待更新 {len(update)}｜已一致 {same}"
          f"｜冲突拒搬 {len(conflicts)}｜待清理旧版 {len(stale)}")
    if conflicts:
        print(f"[warn] 同名不同源，跳过以防覆盖：{conflicts[:5]}"
              + ("…" if len(conflicts) > 5 else ""))
    if stale:
        print(f"[scan] 旧命名版本待清理：{stale[:5]}"
              + ("…" if len(stale) > 5 else ""))
    if backup:
        print(f"[backup] {backup}")
    if not args.apply:
        print("check：未修改。加 --apply 同步。")
        return 0

    changed = 0
    skipped = set(conflicts)
    for src in sorted(p for p in source.rglob("*") if p.is_file()):
        if src.suffix not in suffixes:
            continue
        tname = target_name(src.name, day)
        if tname in skipped:
            continue
        dst = dest / tname
        if dst.exists() and _expected_digest(src) == hashlib.sha256(dst.read_bytes()).hexdigest():
            continue
        text, _ = strip_cross_refs(src.read_text(encoding="utf-8"), src.suffix)
        with open(dst, "w", encoding="utf-8", newline="\n") as f:
            f.write(text)
        changed += 1

    removed = 0
    for name in stale:
        (dest / name).unlink()
        removed += 1
    print(f"[done] 同步 {changed} 份；清理旧版 {removed} 份；其余 {same} 份已一致未动。")
    return 0


def self_test() -> int:
    import tempfile
    with tempfile.TemporaryDirectory() as tmp:
        root = Path(tmp)
        source, dest = root / "src" / "reference", root / "dest"
        source.mkdir(parents=True)
        dest.mkdir()
        body = "<html><body>report</body></html>"
        (source / "2026-12-career-driver.html").write_text(body, encoding="utf-8")
        (source / "2026-12-career-driver.md").write_text("md", encoding="utf-8")
        add, update, same, conflicts, stale = scan(source, dest, "2026-12-30", (".html",))
        assert add == ["2026-12-30-career-driver.html"], add
        assert not any((update, same, conflicts, stale))
        (dest / "2026-11-career-driver.html").write_text("old", encoding="utf-8")
        add, update, same, conflicts, stale = scan(source, dest, "2026-12-30", (".html",))
        assert stale == ["2026-11-career-driver.html"], stale
        assert slug_of("2026-12-career-driver.html") == "career-driver.html"
        assert slug_of("manual-checklist.md") == "manual-checklist.md"
        assert target_name("2026-12-career-driver.html", "2026-12-31") == "2026-12-31-career-driver.html"
    print("[OK] 单份同步自检通过")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
