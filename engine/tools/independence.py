"""发布物外部独立性审计：内容层不得残留外部 repo 关联。

依据 engine/docs/rebuild-blueprint.md §1.2「内容独立」：内容层发布物一律本仓库
七单元自产，不依赖、不汇聚任何外部 repo；发布物不得残留外部仓库链接、编号或
内容体系（含历史导入档案）。规则只做可被运行证明的检查：

  F1 禁用特征：GitHub 链接、外部项目名（jp-life-work）、外部审计编号（AUD-YYYYMM-NNN）
  F2 未登记域名：正文出现的 http(s) 主机不在本仓库登记来源域集合内
     （source_policy.allowed_domains ＋ 各主题 profile 白名单 ＋ 已裁定非阻断冲突域）

输出：问题清单（为空即通过）。仅扫描内容层，排除带 EXTERNAL_REFERENCE.md 的参考区。
用法：python -m engine.tools.independence [--json]
"""
from __future__ import annotations

import argparse
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT))

from engine.tools import policy as P  # noqa: E402

CONTENT_DIR = ROOT / "content"
EXTERNAL_MARKER = "EXTERNAL_REFERENCE.md"

URL_RE = re.compile(r"https?://([A-Za-z0-9][A-Za-z0-9.\-]*)")
FORBIDDEN = (
    ("外部代码托管链接", re.compile(r"github\.com", re.I)),
    ("外部项目名", re.compile(r"jp-life-work", re.I)),
    ("外部审计编号", re.compile(r"\bAUD-\d{6}-\d{3}\b")),
)


def _registry_domains() -> set[str]:
    """已登记来源域：data/processed/**/source_registry.json 的 sources[].domain。

    采集登记与独立性白名单共用同一事实源，避免新来源域在引用块触发 F2。
    """
    out: set[str] = set()
    base = ROOT / "data" / "processed"
    if not base.is_dir():
        return out
    for path in base.rglob("source_registry.json"):
        try:
            data = json.loads(path.read_text(encoding="utf-8"))
        except (OSError, ValueError):
            continue
        for src in data.get("sources", []) or []:
            domain = str(src.get("domain", "")).strip().lower()
            if domain:
                out.add(domain)
    return out


def registered_domains(themes_dir: Path | None = None) -> set[str]:
    """本仓库登记的全部来源域（全局允许 ＋ 主题白名单 ＋ 冲突裁定 ＋ 采集登记）。"""
    themes_dir = themes_dir or (ROOT / "themes")
    policy = P.load_policy()
    out: set[str] = {str(d).lower() for d in policy.get("allowed_domains", [])}
    out |= _registry_domains()
    if themes_dir.is_dir():
        for theme in sorted(p.name for p in themes_dir.iterdir() if p.is_dir()):
            for item in P.theme_whitelist(theme, themes_dir=themes_dir):
                domain = str(item.get("domain", "")).lower()
                if domain:
                    out.add(domain)
    for row in policy.get("conflicts_resolved", []):
        verdict = str(row.get("verdict", ""))
        domain = str(row.get("domain", "")).lower()
        if domain and verdict not in ("blocked",):
            out.add(domain)
    return {d for d in out if d}


def _host_known(host: str, known: set[str]) -> bool:
    h = host.lower().split(":", 1)[0]
    return any(h == k or h.endswith("." + k) for k in known)


def scan_text(text: str, known: set[str]) -> list[str]:
    """返回文本中的独立性问题描述（F1／F2）。"""
    problems: list[str] = []
    for label, pattern in FORBIDDEN:
        m = pattern.search(text)
        if m:
            problems.append(f"F1 {label}：{m.group(0)}")
    seen: set[str] = set()
    for m in URL_RE.finditer(text):
        host = m.group(1)
        if host in seen or _host_known(host, known):
            continue
        seen.add(host)
        problems.append(f"F2 未登记域名：{host}")
    return problems


def _external_roots(base: Path) -> set[str]:
    if not base.is_dir():
        return set()
    return {p.parent.relative_to(base).as_posix() for p in base.rglob(EXTERNAL_MARKER)}


def iter_report_files(base: Path | None = None):
    """内容层待扫文件：排除外部参考区。"""
    base = base or CONTENT_DIR
    if not base.is_dir():
        return []
    excluded = _external_roots(base)
    files = []
    for path in sorted(p for p in base.rglob("*") if p.is_file()
                       and p.suffix in (".html", ".md")):
        rel = path.relative_to(base).as_posix()
        if any(rel == r or rel.startswith(r + "/") for r in excluded):
            continue
        files.append(path)
    return files


def report_problems(base: Path | None = None,
                    themes_dir: Path | None = None) -> tuple[list[str], int]:
    """全量扫描，返回 (问题清单, 扫描份数)。"""
    known = registered_domains(themes_dir)
    files = iter_report_files(base)
    problems: list[str] = []
    for path in files:
        try:
            text = path.read_text(encoding="utf-8")
        except (UnicodeDecodeError, OSError):
            continue
        for issue in scan_text(text, known):
            problems.append(f"{path.relative_to(ROOT).as_posix()}：{issue}")
    return problems, len(files)


def self_test() -> int:
    assert "moj.go.jp" in _registry_domains(), "采集登记域应进入独立性白名单"
    known = {"stat.gov.ae", "mlit.go.jp"}
    # github.com 同时命中 F1（托管链接特征）与 F2（未登记域名）；AUD 编号命中 F1
    bad = scan_text("见 https://github.com/x/y 与 AUD-202612-007", known)
    assert len(bad) == 3, bad
    audit_only = scan_text("审计编号 AUD-202612-007", known)
    assert len(audit_only) == 1 and audit_only[0].startswith("F1"), audit_only
    bad_host = scan_text("来源 https://unknown.example.co.jp/a", known)
    assert len(bad_host) == 1 and bad_host[0].startswith("F2"), bad_host
    ok = scan_text("来源 https://www.mlit.go.jp/x 与 https://stat.gov.ae", known)
    assert ok == [], ok
    print("[OK] 独立性审计自检通过")
    return 0


def main(argv: list[str]) -> int:
    parser = argparse.ArgumentParser(prog="independence")
    parser.add_argument("--json", action="store_true")
    args = parser.parse_args(argv)
    problems, scanned = report_problems()
    if args.json:
        print(json.dumps({"scanned": scanned, "problems": problems},
                         ensure_ascii=False, indent=2))
    else:
        for line in problems:
            print(line)
        print(f"扫描 {scanned} 份；问题 {len(problems)} 条")
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
