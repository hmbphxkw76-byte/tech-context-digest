"""报告渲染与一致性校验：C6 → md/html，双向句子集合核对。

依据 engine/docs/rebuild-blueprint.md §6.1 与 §14。md 使用 `【clm-XX】`、HTML 使用紧凑角标 `[clm-XX]` 标注来源；两份产物的句子集合必须与 C6 完全一致，避免手工双写漂移。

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
            refs = " ".join(f"[{H.escape(r)}]" for r in sent["refs"])
            suffix = f" <span class='source'>{refs}</span>" if refs else ""
            out.append(f"<p>{H.escape(sent['text'])}{suffix}</p>")
    return "\n".join(out)


def _charts_html(c6: dict) -> str:
    """C6.charts 的结构化图表（纯 CSS/SVG，自包含）：cards / timeline / bar / table。"""
    out: list[str] = []
    for ch in c6.get("charts", []):
        title = H.escape(str(ch.get("title", "")))
        kind = str(ch.get("type", ""))
        data = ch.get("data", [])
        if kind == "cards":
            items = "".join(
                f'<div class="metric"><div class="metric-v">{H.escape(str(v["value"]))}</div>'
                f'<div class="metric-k">{H.escape(str(v["label"]))}</div></div>'
                for v in data)
            out.append(f"<h2>{title}</h2><div class=\"cards\">{items}</div>")
        elif kind == "timeline":
            items = "".join(
                f'<li><span class="tl-date">{H.escape(str(e["date"]))}</span>'
                f'<span class="tl-text">{H.escape(str(e["text"]))}</span></li>'
                for e in data)
            out.append(f"<h2>{title}</h2><ul class=\"timeline\">{items}</ul>")
        elif kind == "bar":
            vals = [float(b["value"]) for b in data]
            peak = max(vals) or 1.0
            rows = "".join(
                f'<div class="bar-row"><span class="bar-k">{H.escape(str(b["label"]))}</span>'
                f'<span class="bar-track"><span class="bar-fill" style="width:{v / peak * 100:.1f}%"></span></span>'
                f'<span class="bar-v">{H.escape(str(b["value"]))}</span></div>'
                for b, v in zip(data, vals))
            out.append(f"<h2>{title}</h2><div class=\"bars\">{rows}</div>")
        elif kind == "table":
            head = "".join(f"<th>{H.escape(str(h))}</th>" for h in ch.get("columns", []))
            body = "".join(
                "<tr>" + "".join(f"<td>{H.escape(str(c))}</td>" for c in row) + "</tr>"
                for row in data)
            out.append(f"<h2>{title}</h2><table><thead><tr>{head}</tr></thead>"
                        f"<tbody>{body}</tbody></table>")
        else:
            # 未知图表类型不得静默丢弃：契约层会拦，这里兜底报错
            raise ValueError(
                f"未知图表 type={kind!r}（可选 cards/timeline/bar/table），"
                f"标题={title!r}")
    return "\n".join(out)


_NUM = re.compile(r"\d+(?:,\d{3})*(?:\.\d+)?")


_ZENKAKU_DIGITS = str.maketrans("０１２３４５６７８９", "0123456789")


def _num_values(text: str) -> set[float]:
    text = text.translate(_ZENKAKU_DIGITS)
    return {float(m.replace(",", "")) for m in _NUM.findall(text)}


def chart_problems(c6: dict, corpus_text: list[str]) -> list[str]:
    """图表数字必须出现在正文句子或证据陈述中（防虚构数据；按数值比较，容忍写法差异）。"""
    corpus_nums: set[float] = set()
    for t in corpus_text:
        corpus_nums |= _num_values(t)
    problems: list[str] = []
    for ch in c6.get("charts", []):
        blob = json.dumps(ch.get("data", []), ensure_ascii=False) \
            + " " + str(ch.get("title", ""))
        for num in sorted(set(_NUM.findall(blob.translate(_ZENKAKU_DIGITS)))):
            if float(num.replace(",", "")) not in corpus_nums:
                problems.append(f"图表「{ch.get('title')}」的数字 {num} 未在正文/证据中出现")
    return problems


def render_html(c6: dict, title: str, footer: list[str] | None = None,
                template_path: str | None = None) -> str:
    parts = [_sections_html(c6)]
    charts = _charts_html(c6)
    if charts:
        parts.append(charts)
    if c6.get("decisions"):
        parts.append(_decisions_html(c6))
    body = "\n".join(parts)
    # 信息等级声明是产物的一部分（与 md 对齐）；两种版式都必出，防双份漂移
    footer_items = [f"信息等级声明：{c6['declared_level']}"] + list(footer or [])
    if template_path:
        tpl = Path(template_path).read_text(encoding="utf-8")
        footer_html = "<br>\n".join(H.escape(str(item)) for item in footer_items)
        meta = H.escape(f"数据期间：{c6.get('period', '')}")
        return (tpl.replace("{{title}}", H.escape(title))
                   .replace("{{footer_meta}}", meta)
                   .replace("{{body}}", body)
                   .replace("{{footer}}", footer_html))
    out = ["<!DOCTYPE html>", '<html lang="zh-CN">', "<head>",
           '<meta charset="utf-8">',
           f"<title>{H.escape(title)}</title>",
           "<style>body{font-family:-apple-system,'Segoe UI',sans-serif;max-width:820px;"
           "margin:2rem auto;line-height:1.7;padding:0 1rem}"
           "h1{border-bottom:2px solid #333;padding-bottom:.4rem}h2{margin-top:2rem}"
           ".meta{color:#555;font-size:.9rem}"
           ".source{color:#7a8798;font-size:.85rem;white-space:nowrap}</style>",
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
    """内容层双份一致性（不依赖 C6）：md 每句必须出现在 html 文本中，且 html 无全角溯源标记、保留半角角标。

    用于发布后的产物防篡改门禁；结构行与列表符号不参与句子比对。
    """
    html_flat = "".join(_html_text(html_doc).split())
    problems = [f"html 缺失 md 句子：{s[:40]}…"
                for s in _doc_sentences(markdown)
                if "".join(s.split()) not in html_flat]
    extra = MARKER.findall(html_doc)
    if extra:
        problems.append(f"html 不应出现全角溯源标记：{sorted(set(extra))[:3]}")
    ids = sorted({m.strip("【】") for m in MARKER.findall(markdown)})
    missing = [cid for cid in ids if f"[{cid}]" not in html_doc]
    if missing:
        problems.append(f"html 缺失来源角标：{', '.join(missing[:3])}")
    return problems


def source_legend(claims: list[dict]) -> list[str]:
    """来源对照表：claim_id｜来源域名｜定位。角标只有 id 时，读者可在 footer 查来源。"""
    rows: list[str] = []
    seen: set[str] = set()
    for claim in claims or []:
        cid = str(claim.get("claim_id", "")).strip()
        if not cid or cid in seen:
            continue
        seen.add(cid)
        basis = claim.get("level_basis") or {}
        org = str(basis.get("domain", "")).strip() or "（未登记来源）"
        loc = str(claim.get("locator") or basis.get("locator") or "").strip()
        rows.append(f"{cid}｜{org}" + (f"｜{loc}" if loc else ""))
    return ["来源对照（claim_id｜来源域名｜定位）："] + rows if rows else []


def render_run(run_id: str, reports_dir: Path, title: str,
               footer: list[str] | None = None,
               html_template: str | None = None,
               stem: str = "baseline", attempt: int | str = 1) -> dict[str, str]:
    # attempt 必须可指定：多轮重试后 attempt>1 的 C6 才是最新产物
    run_dir = Path("runtime/agent") / run_id / str(attempt)
    c6 = json.loads((run_dir / "C6.json").read_text(encoding="utf-8"))
    claims: list[dict] = []
    c4_path = run_dir / "C4.json"
    if c4_path.exists():
        c4 = json.loads(c4_path.read_text(encoding="utf-8"))
        claims = list(c4.get("claims", []))
    # 来源对照随产物落盘，两种版式都带，避免「角标无出处」
    footer_items = list(footer or []) + source_legend(claims)
    md = render_markdown(c6, title, footer_items)
    html_doc = render_html(c6, title, footer_items, template_path=html_template)
    problems = consistency_problems(md, html_doc, c6)
    corpus = [sent["text"] for s in c6["sections"] for sent in s["sentences"]]
    for c in claims:
        corpus.append(c.get("statement", ""))
        corpus += [str(c.get(k, "")) for k in ("valid_from", "occurred_on")
                   if c.get(k)]

    problems += chart_problems(c6, corpus)
    if problems:
        raise SystemExit("一致性校验失败：" + "；".join(problems))
    # 发布形态：仅 HTML；md 作为 runtime 证据留档（不入库、不进内容层）
    (run_dir / f"rendered-{stem}.md").write_text(md, encoding="utf-8")
    (reports_dir / f"{stem}.html").write_text(html_doc, encoding="utf-8")
    return {"markdown_evidence": str(run_dir / f"rendered-{stem}.md"),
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
        assert "[clm-1]" in tpl_html, "HTML 未保留来源角标"
    # 内容层双份一致性（发布后防篡改门禁）
    pair_md = render_markdown(c6, "样例", ["run_id x"])
    pair_html = render_html(c6, "样例", ["run_id x"])
    assert not doc_pair_problems(pair_md, pair_html)
    tampered = pair_html.replace("指标上升。", "指标下降。")
    assert any("html 缺失 md 句子" in p for p in doc_pair_problems(pair_md, tampered))
    no_marker = pair_html.replace("[clm-1]", "")
    assert any("缺失来源角标" in p for p in doc_pair_problems(pair_md, no_marker))
    marked = pair_html.replace("<body>", "<body>【clm-1】")
    assert any("溯源标记" in p for p in doc_pair_problems(pair_md, marked))
    broken = html_doc.replace("指标上升。", "指标下降。")
    assert consistency_problems(md, broken, c6), "内容漂移未被发现"
    assert "【clm-1】" in md and "【clm-1】" not in html_doc, "标记归属错误"

    # 图表契约：渲染存在 + 数字必须在正文/证据中出现（防虚构）
    mini = {"period": "2026-12", "declared_level": "single_source",
            "sections": [{"title": "读数", "sentences": [
                {"text": "上限为4小时（截至2026-12）。", "refs": ["clm-1"]}]}],
            "decisions": [],
            "charts": [
                {"chart_id": "c-1", "type": "cards", "title": "读数卡",
                 "data": [{"value": "4小时", "label": "连续驾驶上限"}]},
                {"chart_id": "c-2", "type": "timeline", "title": "时间线",
                 "data": [{"date": "2026-12", "text": "上限为4小时。"}]}
            ]}
    mini_md = render_markdown(mini, "样例", ["run_id x"])
    mini_html = render_html(mini, "样例", ["run_id x"])
    assert "metric-v" in mini_html and "timeline" in mini_html
    assert not consistency_problems(mini_md, mini_html, mini)
    assert not doc_pair_problems(mini_md, mini_html)
    assert not chart_problems(mini, ["上限为4小时（截至2026-12）。"])
    bad = json.loads(json.dumps(mini))
    bad["charts"][0]["data"][0]["value"] = "9小时"
    assert any("未在正文/证据" in p for p in chart_problems(bad, ["上限为4小时（截至2026-12）。"])), \
        "虚构图表数字未被拦下"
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
    parser.add_argument("--attempt", default="1", help="run 尝试号（默认 1）")
    args = parser.parse_args()
    result = render_run(args.run_id, Path(args.reports_dir), args.title, args.footer,
                        html_template=args.html_template, stem=args.stem,
                        attempt=args.attempt)
    print(json.dumps(result, ensure_ascii=False, indent=2))
