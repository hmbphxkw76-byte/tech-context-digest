"""人工清单的机器可判部分：逐项勾选状态必须完整，语义判断仍留给人。

清单位于 ``content/{regions|industries}/<slug>/<维度段>/reports/manual-checklist.md``，条目以
复选框开头；一旦存在已发布产物，未勾选项数必须为 0。这与蓝图 §12.2 的二分
一致——机器只管「有没有留痕」，不管「写得好不好」。
"""
from __future__ import annotations

import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
_ITEM = re.compile(r"^\s*[-*]\s+\[(?P<mark>[ xX])\]\s*(?P<text>.*)$")


def unchecked_items(path: Path) -> list[str]:
    """返回清单中未勾选条目的正文。"""
    out = []
    for line in path.read_text(encoding="utf-8").splitlines():
        match = _ITEM.match(line)
        if match and match.group("mark") == " ":
            out.append(match.group("text").strip())
    return out


def check_manual_checklists() -> tuple[str, str]:
    paths = sorted((ROOT / "content").rglob("manual-checklist.md"))
    if not paths:
        return "SKIP", "尚无人工清单"
    problems = []
    for path in paths:
        missing = unchecked_items(path)
        if missing:
            problems.append(
                f"{path.relative_to(ROOT).as_posix()} 未勾选 {len(missing)} 项，"
                f"例如 {missing[0]!r}")
    detail = f"清单 {len(paths)} 份"
    return ("FAIL" if problems else "OK"), detail + ("；" + "；".join(problems[:3])
                                                     if problems else "")


def self_test() -> int:
    import tempfile
    with tempfile.TemporaryDirectory() as tmp:
        path = Path(tmp) / "manual-checklist.md"
        path.write_text("# 清单\n\n- [x] 结构规范。\n- [ ] 文风终审。\n",
                        encoding="utf-8")
        assert unchecked_items(path) == ["文风终审。"], unchecked_items(path)
    print("[OK] 人工清单检查自检通过")
    return 0


if __name__ == "__main__":
    raise SystemExit(self_test())
