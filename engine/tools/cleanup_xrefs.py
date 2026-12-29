"""清理汇聚件中的跨项目交叉引用，使各项目相互独立。

背景：外部项目（jp-life-work）的报告被原样汇聚进本仓库参考区后，文内残留
指向源项目仓库/兄弟主题的相对链接与绝对 URL，在本仓库解析全部失效。
本脚本把这类链接降级为纯文字（保留锚文字，去除链接目标），并保持其余
来源注记（https 官方来源 URL 等）不动。

用法：
    python -m engine.tools.cleanup_xrefs            # dry-run，只统计不修改
    python -m engine.tools.cleanup_xrefs --apply    # 实际修改（自动先备份）

幂等：重复执行计数为 0。备份目录在临时目录，路径随输出打印。

适用范围：仅限外部汇聚参考区（content 下带 EXTERNAL_REFERENCE.md 的目录或其
  指定子树）。不要对自有内容仓库全量运行——合法的 ../ 相对链接会被误降级。
"""
from __future__ import annotations

import argparse
import re
import shutil
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]

# 相对链接（任意 ../../ 路径）与指向上游仓库的绝对 URL
MD_LINK = re.compile(r"\[([^\]\n]+)\]\((?:\.\./[^)]+|https?://github\.com/[^\s)]+)\)")
HTML_HREF = re.compile(
    r'<a href="(?:\.\./[^"]*|https?://github\.com/[^"]*)"[^>]*>((?:(?!</?a[\s>]).)*?)</a>',
    re.DOTALL,
)
# 裸文本相对路径（无链接语法）：../NN-slug/reports/YYYY-MM-slug.md → 文件名主干
BARE_MD = re.compile(r"(?:\.\./)+(?:[^/\s]+/)*([^/\s]+)\.md")


def strip_cross_refs(text: str, suffix: str) -> tuple[str, int]:
    """把失效跨项目链接降级为纯文字，返回 (新文本, 替换处数)。"""
    if suffix == ".md":
        text, n = MD_LINK.subn(r"\1", text)
        text, nb = BARE_MD.subn(r"\1", text)
        return text, n + nb
    text, n = HTML_HREF.subn(r"\1", text)
    text, nb = BARE_MD.subn(r"\1", text)
    return text, n + nb


def scan(root: Path) -> tuple[int, int, int]:
    """返回 (处理文件数, md 替换处数, html 替换处数)。"""
    files = sorted(p for p in root.rglob("*") if p.suffix in (".md", ".html"))
    n_md = n_html = 0
    for p in files:
        text, n = strip_cross_refs(p.read_text(encoding="utf-8"), p.suffix)
        if p.suffix == ".md":
            n_md += n
        else:
            n_html += n
    return len(files), n_md, n_html


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--root", default=str(ROOT / "content" / "regions" / "japan"),
                    help="汇聚根目录（默认 content/regions/japan）")
    ap.add_argument("--apply", action="store_true", help="实际写盘（默认 dry-run）")
    args = ap.parse_args()
    root = Path(args.root).resolve()
    if not root.is_dir():
        raise SystemExit(f"目录不存在：{root}")

    backup = None
    if args.apply:
        backup = Path(tempfile.mkdtemp(prefix="japan-xref-backup-")) / "reports"
        shutil.copytree(root, backup, dirs_exist_ok=True)

    files, n_md, n_html = scan(root)
    print(f"[scan] 文件 {files}｜md 待处理 {n_md}｜html 待处理 {n_html}")
    if backup:
        print(f"[backup] {backup}")

    if not args.apply:
        print("dry-run：未修改。加 --apply 落盘。")
        return 0

    changed = 0
    for p in sorted(x for x in root.rglob("*") if x.suffix in (".md", ".html")):
        text, n = strip_cross_refs(p.read_text(encoding="utf-8"), p.suffix)
        if n:
            with open(p, "w", encoding="utf-8", newline="\n") as f:
                f.write(text)
            changed += 1
    print(f"[done] 修改 {changed} 份文件；链接降级为纯文字，锚文字保留。")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
