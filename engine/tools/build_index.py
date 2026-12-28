"""全局报告索引（CI: scheduled-maintenance 的 build_index 步骤）。

汇总全部业务线 reports/ 下的报告，生成仓库根 INDEX.md
（content-update 工作流提交该文件，其「最近生成」时间戳用作活跃度心跳）。

退出码：0 = 成功；1 = 写入失败。
"""
from __future__ import annotations

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

from _common import ROOT, SITE_BRAND, iter_business_dirs, iter_business_reports, report_title  # noqa: E402

CYCLE_LABEL = {"monthly": "月度", "quarterly": "季度", "annual": "年度", "baseline": "基线"}


def collect_entries():
    """-> [(business_rel, cycle, period, relpath, title)]，按 (业务线, period) 降序。

    只取数据派生字段：文件 mtime 与墙钟会让「内容不变的重建」产出不同字节，
    破坏产物确定性约束（旧实现同时写入 st_mtime 与 now()）。
    """
    entries = []
    for b in iter_business_dirs():
        for ref in iter_business_reports(b):
            f = ROOT / ref.rel
            text = f.read_text(encoding="utf-8", errors="replace")
            entries.append((b.rel, ref.cycle, ref.period, ref.rel, report_title(text)))
    entries.sort(key=lambda e: (e[0], e[2]), reverse=True)
    return entries


def coverage_label(entries) -> str:
    """报告覆盖的周期区间（数据派生，确定性）。"""
    periods = sorted({e[2] for e in entries})
    if not periods:
        return "—"
    return f"{periods[0]} ~ {periods[-1]}" if len(periods) > 1 else periods[0]


def render_index(entries) -> str:
    lines = [
        f"# {SITE_BRAND} 报告索引",
        "",
        f"> 覆盖周期：{coverage_label(entries)}（由 engine/tools/build_index.py 自动维护）",
    ]
    if not entries:
        lines += ["", "暂无已产出报告。"]
        return "\n".join(lines) + "\n"
    current = None
    for rel, cycle, period, path, title in entries:
        if rel != current:
            current = rel
            lines += ["", f"## {rel}", "", "| 类型 | 周期 | 报告 | 标题 |", "|---|---|---|---|"]
        label = CYCLE_LABEL.get(cycle, cycle)
        name = Path(path).name
        lines.append(f"| {label} | {period} | [{name}]({path}) | {title or '—'} |")
    return "\n".join(lines) + "\n"


def main() -> int:
    entries = collect_entries()
    text = render_index(entries)
    try:
        (ROOT / "INDEX.md").write_text(text, encoding="utf-8")
    except OSError as e:
        print(f"[ERROR] 写入 INDEX.md 失败: {e}")
        return 1
    print(f"索引已生成：INDEX.md（{sum(1 for _ in entries)} 份报告，{len({e[0] for e in entries})} 条业务线）")
    return 0


if __name__ == "__main__":
    sys.exit(main())
