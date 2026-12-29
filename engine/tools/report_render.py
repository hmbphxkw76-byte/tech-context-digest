"""报告渲染与一致性校验：C6 → md/html，双向句子集合核对。

依据 engine/docs/rebuild-blueprint.md §6.1 与 §14。md 保留【clm-XX】溯源标记
供人读，html 只出干净正文；两份产物的句子集合必须与 C6 完全一致，避免手工双写漂移。

用法：
    python -m engine.tools.report_render --run-id <id> --reports-dir <dir>
"""
from __future__ import annotations

import argparse
import html as H
import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]

MARKER = re.compile(r"【clm-[0-9A-Za-z\-]+】")


def _refs_markers(refs: list[str]) -> str:
    return "".join(f"【{r}】" for r in refs)


def render_markdown(c6: dict, title: str, footer: list[str] | None = None) -> str:
    lines = [f"# {title}", ""]
    for section in c6["sections"]:
        lines.append(f"## {section['title']}")
        lines.append("")
        for sent in section["sentences"]:
            lines.append(f"{sent['text']}{_refs_markers(sent['refs'])}")
            lines.append("")
    if c6.get("decisions"):
        lines.append("## 决策件")
        lines.append("")
        for d in c6["decisions"]:
            lines.append(
                f"- **{d['statement']}**（证据等级 {d['evidence_level']}，置信 {d['confidence']}）")
            for key, label in (("counterevidence", "反证"), ("triggers", "触发器"),
                               ("vetoes", "否决条件"), ("uncertainty", "不确定性")):
                for item in d.get(key, []):
                    lines.append(f"  - {label}：{item}")
        lines.append("")
    lines.append("---")
    lines.append("")
    lines.append(f"- 信息等级声明：{c6['declared_level']}")
    for item in footer or []:
        lines.append(f"- {item}")
    return "\n".join(lines) + "\n"


def _decisions_html(c6: dict) -> str:
    out = ["<h2>决策件</h2><ul>"]
    for d in c6["decisions"]:
        out.append("<li>")
        out.append(f"<strong>{H.escape(d['statement'])}</strong> "
                   f"（证据等级 {H.escape(d['evidence_level'])}，置信 {H.escape(d['confidence'])}）")
        out.append("<ul>")
        for key, label in (("counterevidence", "反证"), ("triggers", "触发器"),
                           ("vetoes", "否决条件"), ("uncertainty", "不确定性")):
            for item in d.get(key, []):
                out.append(f"<li>{label}：{H.escape(item)}</li>")
        out.append("</ul></li>")
    out.append("</ul>")
    return "\n".join(out)


def _sections_html(c6: dict) -> str:
    """C6 正文的 HTML 片段；默认版式与模板版共用，避免两条渲染路径漂移。"""
    out: list[str] = []
    for section in c6["sections"]:
        out.append(f"<h2>{H.escape(section['title'])}</h2>")
        for sent in section["sentences"]:
            refs = " ".join(sent["refs"])
            out.append(f"<p>{H.escape(sent['text'])} "
                       f"<span class='meta'>[{H.escape(refs)}]</span></p>")
    if c6.get("decisions"):
        out.append(_decisions_html(c6))
    return "\n".join(out)


def render_html(c6: dict, title: str, footer: list[str] | None = None,
                template_path: str | None = None) -> str:
    body = _sections_html(c6)
    # 信息等级声明是产物的一部分（与 md 对齐）；两种版式都必出，防双份漂移
    footer_items = [f"信息等级声明：{c6['declared_level']}"] + list(footer or [])
    if template_path:
        tpl = Path(template_path).read_text(encoding="utf-8")
        footer_html = "<br>\n".join(H.escape(str(item)) for item in footer_items)
        return (tpl.replace("{{title}}", H.escape(title))
                   .replace("{{body}}", body)
                   .replace("{{footer}}", footer_html))
    out = ["<!DOCTYPE html>", '<html lang="zh-CN">', "<head>",
           '<meta charset="utf-8">',
           f"<title>{H.escape(title)}</title>",
           "<style>body{font-family:-apple-system,'Segoe UI',sans-serif;max-width:820px;"
           "margin:2rem auto;line-height:1.7;padding:0 1rem}"
           "h1{border-bottom:2px solid #333;padding-bottom:.4rem}h2{margin-top:2rem}"
           ".meta{color:#555;font-size:.9rem}</style>",
           "</head>", "<body>", f"<h1>{H.escape(title)}</h1>", body, "<hr>",
           f"<p class='meta'>{H.escape(footer_items[0])}"]
    for item in footer_items[1:]:
        out.append(f"<br>{H.escape(item)}")
    out.append("</p>")
    out += ["</body>", "</html>", ""]
    return "\n".join(out)


def _html_text(html_doc: str) -> str:
    body = re.sub(r"<[^>]+>", " ", html_doc)
    return " ".join(H.unescape(body).split())


def consistency_problems(markdown: str, html_doc: str, c6: dict) -> list[str]:
    """核对两份产物的句子集合与 C6 一致。"""
    problems: list[str] = []
    md_text = " ".join(MARKER.sub("", markdown).split())
    html_text = _html_text(html_doc)
    for section in c6["sections"]:
        for sent in section["sentences"]:
            t = " ".join(sent["text"].split())
            if t not in md_text:
                problems.append(f"md 缺失句子：{t[:40]}…")
            if t not in html_text:
                problems.append(f"html 缺失句子：{t[:40]}…")
    extra = MARKER.findall(html_doc)
    if extra:
        problems.append(f"html 不应出现溯源标记：{sorted(set(extra))[:3]}")
    return problems


def _doc_sentences(markdown: str) -> list[str]:
    """md 正文行（去溯源标记与结构行），供内容层双份比对。"""
    out: list[str] = []
    for line in markdown.splitlines():
        s = MARKER.sub("", line).strip()
        if not s or s.startswith(("#", ">", "|", "`")) \
                or set(s) <= {"-", "*", "_", " "}:
            continue
        if s.startswith("- "):
            s = s[2:].strip()
        # md 的强调标记（**）在 html 中是纯文本，比对前剥掉
        s = s.replace("**", "").replace("*", "")
        if s:
            out.append(" ".join(s.split()))
    return out


def doc_pair_problems(markdown: str, html_doc: str) -> list[str]:
    """内容层双份一致性（不依赖 C6）：md 每句必须出现在 html 文本中，且 html 无溯源标记。

    用于发布后的产物防篡改门禁；结构行与列表符号不参与句子比对。
    """
    html_flat = "".join(_html_text(html_doc).split())
    problems = [f"html 缺失 md 句子：{s[:40]}…"
                for s in _doc_sentences(markdown)
                if "".join(s.split()) not in html_flat]
    extra = MARKER.findall(html_doc)
    if extra:
        problems.append(f"html 不应出现溯源标记：{sorted(set(extra))[:3]}")
    return problems


def render_run(run_id: str, reports_dir: Path, title: str,
               footer: list[str] | None = None,
               html_template: str | None = None,
               stem: str = "baseline") -> dict[str, str]:
    c6 = json.loads((Path("runtime/agent") / run_id / "1" / "C6.json")
                    .read_text(encoding="utf-8"))
    md = render_markdown(c6, title, footer)
    html_doc = render_html(c6, title, footer, template_path=html_template)
    problems = consistency_problems(md, html_doc, c6)
    if problems:
        raise SystemExit("一致性校验失败：" + "；".join(problems))
    (reports_dir / f"{stem}.md").write_text(md, encoding="utf-8")
    (reports_dir / f"{stem}.html").write_text(html_doc, encoding="utf-8")
    return {"markdown": str(reports_dir / f"{stem}.md"),
            "html": str(reports_dir / f"{stem}.html"),
            "sentences": sum(len(s["sentences"]) for s in c6["sections"])}


def self_test() -> int:
    c6 = {
        "period": "2026-12", "declared_level": "single_source",
        "sections": [{"title": "读数", "sentences": [
            {"text": "指标上升。", "refs": ["clm-1"]}]}],
        "decisions": [{"decision_id": "d-1", "statement": "观察",
                       "evidence_level": "single_source", "confidence": "low",
                       "counterevidence": ["样本单月"], "triggers": ["下行"],
                       "vetoes": ["口径未核"], "uncertainty": ["季节因素"]}],
    }
    md = render_markdown(c6, "样例", ["run_id x"])
    html_doc = render_html(c6, "样例", ["run_id x"])
    assert not consistency_problems(md, html_doc, c6)
    # 模板注入路径：阅读型版式（themes/japan/profile.json#presentation.template_ref）
    import tempfile
    with tempfile.TemporaryDirectory() as tmp:
        tpl = Path(tmp) / "t.html"
        tpl.write_text("<html><body><h1>{{title}}</h1>{{body}}<footer>{{footer}}</footer></body></html>",
                       encoding="utf-8")
        tpl_md = render_markdown(c6, "样例", ["run_id x"])
        tpl_html = render_html(c6, "样例", ["run_id x"], template_path=str(tpl))
        assert not consistency_problems(tpl_md, tpl_html, c6)
        assert "【clm-1】" in tpl_md and "【clm-1】" not in tpl_html
    # 内容层双份一致性（发布后防篡改门禁）
    pair_md = render_markdown(c6, "样例", ["run_id x"])
    pair_html = render_html(c6, "样例", ["run_id x"])
    assert not doc_pair_problems(pair_md, pair_html)
    tampered = pair_html.replace("指标上升。", "指标下降。")
    assert any("html 缺失 md 句子" in p for p in doc_pair_problems(pair_md, tampered))
    marked = pair_html.replace("<body>", "<body>【clm-1】")
    assert any("溯源标记" in p for p in doc_pair_problems(pair_md, marked))
    broken = html_doc.replace("指标上升。", "指标下降。")
    assert consistency_problems(md, broken, c6), "内容漂移未被发现"
    assert "【clm-1】" in md and "【clm-1】" not in html_doc, "标记归属错误"
    print("[OK] 报告渲染自检通过")
    return 0


if __name__ == "__main__":
    parser = argparse.ArgumentParser(prog="report_render")
    parser.add_argument("--run-id", required=True)
    parser.add_argument("--reports-dir", required=True)
    parser.add_argument("--title", default="全球经济基线（2026-12）")
    parser.add_argument("--footer", action="append", default=[])
    parser.add_argument("--html-template", default=None,
                        help="可选阅读型 HTML 模板（如 engine/templates/report.html）")
    parser.add_argument("--stem", default="baseline", help="产物文件主名（默认 baseline）")
    args = parser.parse_args()
    result = render_run(args.run_id, Path(args.reports_dir), args.title, args.footer,
                        html_template=args.html_template, stem=args.stem)
    print(json.dumps(result, ensure_ascii=False, indent=2))
