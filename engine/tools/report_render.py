"""报告渲染与一致性校验：C6 → md/html，双向句子集合核对。

依据 engine/docs/rebuild-blueprint.md §6.1 与 §14。来源引用统一为「编号上标＋参考文献」规范：

- md 证据稿：正文用 ``【clm-XX】`` 标记，文末为纯文本参考文献条目；
- HTML 发布物：正文用数字上标 ``<sup><a href=URL target="_blank" rel="noopener">[n]</a></sup>``，
  文末 ``<details class="refs-fold"><summary>`` 包裹的 ``<section class="refs">`` 文献表
  （默认折叠、点击展开；GB/T 7714—2025 著录：机构·题名[EB/OL]＋真实 URL＋
  访问日期＋权威等级 official/…＋claim_id 供回查）。

真实 URL 取自快照元数据（SHA256=``level_basis.archive_hash`` 反查 ``data/raw/**`` 的
``source_url:``／``抓取来源：``／``# 快照：``）；**无 URL 即拒绝渲染**，不允许静默缺源。

用法：
    python -m engine.tools.report_render --run-id <id> --reports-dir <dir>
"""
from __future__ import annotations

import argparse
import hashlib
import html as H
import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]

MARKER = re.compile(r"【clm-[0-9A-Za-z\-]+】")
REF_ID = re.compile(r"clm-[0-9A-Za-z\-]+")
URL_IN_HREF = re.compile(r'href="(https?://[^"]+)"')
DATE_RE = re.compile(r"\d{4}-\d{2}-\d{2}")


# --------------------------------------------------------------------------- #
# 快照元数据：把 claim.archive_hash 还原成可核验的真实来源
# --------------------------------------------------------------------------- #

_URL_PATTERNS = (
    re.compile(r"source_url:\s*(https?://[^\s]+)"),
    re.compile(r"抓取来源：\s*(https?://[^\s]+)"),
    re.compile(r"#\s*快照：\s*(https?://[^\s｜|，,。]+)"),
)
_URL_FALLBACK = re.compile(r"(https?://[^\s\"'<>）)｜|，,。]+)")


def _first_url(text: str) -> str:
    for pat in _URL_PATTERNS:
        m = pat.search(text)
        if m:
            return m.group(1)
    m = _URL_FALLBACK.search(text)
    return m.group(1) if m else ""


def _fetched_date(text: str) -> str:
    m = (re.search(r"抓取时间：\s*([0-9T:+\-\.Z]+)", text)
         or re.search(r"fetched_at_utc:\s*([0-9T:+\-\.Z]+)", text))
    if not m:
        return ""
    dm = DATE_RE.search(m.group(1))
    return dm.group(0) if dm else ""


def _institution(text: str) -> str:
    m = (re.search(r"来源：([^（(\n]{2,40})", text)
         or re.search(r"发布机构：([^（(\n]{2,60})", text))
    if m:
        return m.group(1).strip()
    m = re.search(r"#\s*摘录：.*?（([^）)]{2,60})）", text)
    return m.group(1).strip() if m else ""


def _title_of(text: str, path: Path) -> str:
    if path.suffix.lower() in (".html", ".htm"):
        m = re.search(r"<title>(.*?)</title>", text, re.S)
        if m:
            return " ".join(H.unescape(m.group(1)).split())
        return ""
    line = text.splitlines()[0].strip() if text.splitlines() else ""
    for pref in ("# 摘录：", "# 快照留档："):
        if line.startswith(pref):
            return line[len(pref):].strip()
    return ""


def snapshot_index(extra_root: Path | None = None) -> dict[str, Path]:
    """SHA256 → 快照路径。默认扫本仓库 data/raw/**；重渲跨工作树时追加其 data/raw。"""
    idx: dict[str, Path] = {}
    roots = [ROOT / "data" / "raw"]
    if extra_root is not None:
        roots.append(Path(extra_root))
    for root in roots:
        if not root.exists():
            continue
        for p in sorted(root.rglob("*")):
            if not p.is_file():
                continue
            try:
                digest = hashlib.sha256(p.read_bytes()).hexdigest()
            except OSError:
                continue
            idx.setdefault(digest, p)
    return idx


def _authority_label(claim: dict) -> str:
    basis = claim.get("level_basis") or {}
    return str(basis.get("tier") or claim.get("self_level") or "reference").strip()


def build_sources(claims: list[dict], index: dict[str, Path] | None = None) -> list[dict]:
    """按首次出现序生成文献条目；URL 缺失不在此处拦截（渲染前统一硬校验）。"""
    index = index if index is not None else snapshot_index()
    sources: list[dict] = []
    seen: set[str] = set()
    for claim in claims or []:
        cid = str(claim.get("claim_id", "")).strip()
        if not cid or cid in seen:
            continue
        seen.add(cid)
        basis = claim.get("level_basis") or {}
        info = {
            "claim_id": cid,
            "domain": str(basis.get("domain", "")).strip(),
            "locator": str(claim.get("locator") or basis.get("locator") or "").strip(),
            "authority": _authority_label(claim),
            "url": "",
            "fetched_at": "",
            "institution": "",
            "title": "",
        }
        snap = index.get(str(basis.get("archive_hash", "")))
        if snap is not None:
            try:
                text = snap.read_text(encoding="utf-8", errors="ignore")
            except OSError:
                text = ""
            info["url"] = _first_url(text)
            info["fetched_at"] = _fetched_date(text)
            info["institution"] = _institution(text)
            info["title"] = _title_of(text, snap)
        # 显式声明优先于快照解析（便于人工补登）
        if str(claim.get("source_url") or "").strip():
            info["url"] = str(claim["source_url"]).strip()
        sources.append(info)
    return sources


def require_urls(sources: list[dict]) -> None:
    missing = [s.get("claim_id", "?") for s in sources
               if not str(s.get("url") or "").startswith(("http://", "https://"))]
    if missing:
        raise SystemExit(
            "来源缺少可核验 URL（快照无 source_url／archive_hash 未命中）："
            + ", ".join(missing))


def _display_title(src: dict) -> str:
    bits: list[str] = []
    if src["institution"]:
        bits.append(src["institution"])
    if src["title"]:
        bits.append(src["title"])
    return "·".join(bits) if bits else (src["locator"] or src["claim_id"])


def references_html(sources: list[dict]) -> str:
    items: list[str] = []
    for n, src in enumerate(sources, 1):
        date = src["fetched_at"] or "—"
        label = _display_title(src)
        loc = f"（{src['locator']}）" if src["locator"] else ""
        href = H.escape(src["url"], quote=True)
        items.append(
            f'<li value="{n}">[{n}] {H.escape(label)}[EB/OL].{H.escape(loc)} '
            f'<a href="{href}" target="_blank" rel="noopener">{href}</a>. '
            f'访问 {date}. <span class="lvl">{H.escape(src["authority"])}</span> '
            f'<span class="cid">{H.escape(src["claim_id"])}</span></li>')
    body = "\n".join(items)
    return ('<details class="refs-fold">'
            f'<summary>参考文献（{len(sources)} 条·点击展开）</summary>'
            '<section class="refs">'
            '<p class="refs-t">参考文献（编号对应正文上标；GB/T 7714—2025 著录）</p>'
            f'<ol>\n{body}\n</ol></section></details>')


def references_markdown(sources: list[dict]) -> list[str]:
    rows = ["参考文献（编号对应正文上标；GB/T 7714—2025 著录）"]
    for n, src in enumerate(sources, 1):
        date = src["fetched_at"] or "—"
        loc = f"（{src['locator']}）" if src["locator"] else ""
        rows.append(f"[{n}] {_display_title(src)}[EB/OL].{loc} {src['url']}. "
                    f"访问 {date}. {src['authority']} {src['claim_id']}")
    return rows


# --------------------------------------------------------------------------- #
# 渲染
# --------------------------------------------------------------------------- #

def _refs_markers(refs: list[str]) -> str:
    return "".join(f"【{r}】" for r in refs)


def render_markdown(c6: dict, title: str, footer: list[str] | None = None,
                    sources: list[dict] | None = None) -> str:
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
    for row in references_markdown(sources or []):
        lines.append(f"- {row}")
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


def _sup_refs(refs: list[str], numbered: dict[str, tuple[int, dict]]) -> str:
    out: list[str] = []
    for r in refs:
        hit = numbered.get(r)
        if hit is None:
            out.append(f"<span class='nolink'>[{H.escape(r)}]</span>")
            continue
        n, src = hit
        href = H.escape(src["url"], quote=True)
        out.append(f'<sup><a href="{href}" target="_blank" rel="noopener">[{n}]</a></sup>')
    return "".join(out)


def _sections_html(c6: dict, sources: list[dict]) -> str:
    """C6 正文的 HTML 片段；默认版式与模板版共用，避免两条渲染路径漂移。"""
    numbered = {s["claim_id"]: (i, s) for i, s in enumerate(sources, 1)}
    out: list[str] = []
    for section in c6["sections"]:
        out.append(f"<h2>{H.escape(section['title'])}</h2>")
        for sent in section["sentences"]:
            refs = _sup_refs(sent["refs"], numbered)
            suffix = f" {refs}" if refs else ""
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
                template_path: str | None = None,
                sources: list[dict] | None = None) -> str:
    sources = sources or []
    parts = [_sections_html(c6, sources)]
    charts = _charts_html(c6)
    if charts:
        parts.append(charts)
    if c6.get("decisions"):
        parts.append(_decisions_html(c6))
    body = "\n".join(parts)
    refs = references_html(sources)
    # 信息等级声明是产物的一部分（与 md 对齐）；两种版式都必出，防双份漂移
    footer_items = [f"信息等级声明：{c6['declared_level']}"] + list(footer or [])
    if template_path:
        tpl = Path(template_path).read_text(encoding="utf-8")
        footer_html = "<br>\n".join(H.escape(str(item)) for item in footer_items)
        meta = H.escape(f"数据期间：{c6.get('period', '')}")
        return (tpl.replace("{{title}}", H.escape(title))
                   .replace("{{footer_meta}}", meta)
                   .replace("{{references}}", refs)
                   .replace("{{body}}", body)
                   .replace("{{footer}}", footer_html))
    out = ["<!DOCTYPE html>", '<html lang="zh-CN">', "<head>",
           '<meta charset="utf-8">',
           '<meta name="engine-render" content="report-render/1">',
           f"<title>{H.escape(title)}</title>",
           "<style>body{font-family:-apple-system,'Segoe UI',sans-serif;max-width:820px;"
           "margin:2rem auto;line-height:1.7;padding:0 1rem}"
           "h1{border-bottom:2px solid #333;padding-bottom:.4rem}h2{margin-top:2rem}"
           ".meta{color:#555;font-size:.9rem}"
           "sup a{font-size:.72em;text-decoration:none}"
           ".refs ol{font-size:.85rem;color:#555;line-height:1.9}"
           ".refs .lvl{color:#1c7444;font-weight:600}"
           ".refs .cid{color:#8a94a6;font-size:.85em}</style>",
           "</head>", "<body>", f"<h1>{H.escape(title)}</h1>", body, refs, "<hr>",
           f"<p class='meta'>{H.escape(footer_items[0])}"]
    for item in footer_items[1:]:
        out.append(f"<br>{H.escape(item)}")
    out.append("</p>")
    out += ["</body>", "</html>", ""]
    return "\n".join(out)


# --------------------------------------------------------------------------- #
# 一致性 / 门禁
# --------------------------------------------------------------------------- #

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
        s = s.replace("**", "").replace("*", "")
        if s:
            out.append(" ".join(s.split()))
    return out


def doc_pair_problems(markdown: str, html_doc: str, require_refs: bool = True) -> list[str]:
    """内容层双份一致性（不依赖 C6）＋来源引用完整性。

    用于发布后的产物防篡改门禁；结构行与列表符号不参与句子比对。
    require_refs=False 仅用于未经 report_render 产出的历史遗留件（无 engine-render 标记），
    此时只做句子一致性，不追可核验链接（无源数据，不臆造）。
    """
    html_flat = "".join(_html_text(html_doc).split())
    problems = [f"html 缺失 md 句子：{s[:40]}…"
                for s in _doc_sentences(markdown)
                if "".join(s.split()) not in html_flat]
    extra = MARKER.findall(html_doc)
    if extra:
        problems.append(f"html 不应出现全角溯源标记：{sorted(set(extra))[:3]}")
    if not require_refs:
        return problems
    ids = sorted({m.strip("【】") for m in MARKER.findall(markdown)})
    missing = [cid for cid in ids if f'>{cid}<' not in html_doc]
    if missing:
        problems.append(f"html 文献表缺失来源条目：{', '.join(missing[:3])}")
    return problems


def reference_problems(html_doc: str) -> list[str]:
    """单产物自洽门禁：文献块、真实链接、访问日期、权威等级、上标可回指。"""
    problems: list[str] = []
    if 'class="refs"' not in html_doc:
        return ["缺少参考文献块 <section class=\"refs\">"]
    fold = re.search(
        r'<details[^>]*>\s*<summary[^>]*>.*?</summary>\s*<section class="refs"',
        html_doc, re.S)
    if fold is None:
        problems.append("文献表未默认折叠：须由 <details><summary>…</summary> 包裹")
    elif re.search(r"\sopen(?=[\s=>])", fold.group(0)):
        problems.append("文献表不得默认展开：<details> 不应带 open")
    block = html_doc.split('class="refs"', 1)[1]
    hrefs = URL_IN_HREF.findall(block)
    if not hrefs:
        problems.append("参考文献块无任何 http(s) 链接")
    if not DATE_RE.search(block):
        problems.append("参考文献块缺少访问日期（YYYY-MM-DD）")
    if 'class="lvl"' not in block:
        problems.append("参考文献块缺少权威等级标注")
    bad = [u for u in hrefs if not u.startswith(("http://", "https://"))]
    if bad:
        problems.append(f"文献链接非 http(s)：{bad[:2]}")
    body_hrefs = set(URL_IN_HREF.findall(html_doc.split('class="refs"', 1)[0]))
    dangling = sorted(h for h in body_hrefs if h not in set(hrefs))
    if dangling:
        problems.append(f"正文上标链接未收入文献表：{dangling[:2]}")
    return problems


# --------------------------------------------------------------------------- #
# 运行入口
# --------------------------------------------------------------------------- #

def render_run(run_id: str, reports_dir: Path, title: str,
               footer: list[str] | None = None,
               html_template: str | None = None,
               stem: str = "baseline", attempt: int | str = 1,
               run_dir: str | Path | None = None,
               extra_raw_root: str | Path | None = None) -> dict[str, str]:
    # attempt 必须可指定：多轮重试后 attempt>1 的 C6 才是最新产物
    base = Path(run_dir) if run_dir else Path("runtime/agent") / run_id / str(attempt)
    c6 = json.loads((base / "C6.json").read_text(encoding="utf-8"))
    claims: list[dict] = []
    c4_path = base / "C4.json"
    if c4_path.exists():
        c4 = json.loads(c4_path.read_text(encoding="utf-8"))
        claims = list(c4.get("claims", []))
    sources = build_sources(claims, snapshot_index(extra_raw_root))
    require_urls(sources)
    footer_items = list(footer or [])
    md = render_markdown(c6, title, footer_items, sources)
    html_doc = render_html(c6, title, footer_items, template_path=html_template,
                           sources=sources)
    problems = consistency_problems(md, html_doc, c6) + doc_pair_problems(md, html_doc) \
        + reference_problems(html_doc)
    corpus = [sent["text"] for s in c6["sections"] for sent in s["sentences"]]
    for c in claims:
        corpus.append(c.get("statement", ""))
        corpus += [str(c.get(k, "")) for k in ("valid_from", "occurred_on")
                   if c.get(k)]

    problems += chart_problems(c6, corpus)
    if problems:
        raise SystemExit("一致性校验失败：" + "；".join(problems))
    # 发布形态：仅 HTML；md 作为 runtime 证据留档（不入库、不进内容层）
    (base / f"rendered-{stem}.md").write_text(md, encoding="utf-8")
    (reports_dir / f"{stem}.html").write_text(html_doc, encoding="utf-8")
    return {"markdown_evidence": str(base / f"rendered-{stem}.md"),
            "html": str(reports_dir / f"{stem}.html"),
            "sources": len(sources),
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
    claim = {"claim_id": "clm-1", "statement": "官方统计显示指标上升。", "locator": "p.1#para-2",
             "level_basis": {"tier": "official", "domain": "moj.go.jp",
                             "source_count": 1, "independent_count": 0,
                             "archive_hash": "a" * 64, "locator": "p.1#para-2"},
             "self_level": "official_verified"}
    real_index = snapshot_index()
    assert real_index, "自检需要 data/raw 快照"
    some = next(iter(real_index.values()))
    fake_index = {"a" * 64: some}
    sources = build_sources([claim], fake_index)
    assert sources and sources[0]["url"].startswith("http"), "快照元数据应解出真实 URL"
    md = render_markdown(c6, "样例", ["run_id x"], sources)
    html_doc = render_html(c6, "样例", ["run_id x"], sources=sources)
    assert not consistency_problems(md, html_doc, c6)
    assert not doc_pair_problems(md, html_doc)
    assert not reference_problems(html_doc)
    assert '<details class="refs-fold"><summary>' in html_doc, "文献表应默认折叠"
    assert not re.search(r"<details[^>]*\sopen(?=[\s=>])", html_doc), "文献表不应默认展开"
    assert "【clm-1】" in md and "【clm-1】" not in html_doc
    assert '<sup><a href="http' in html_doc and ">clm-1<" in html_doc
    # 模板注入路径：阅读型版式（themes/japan/profile.json#presentation.template_ref）
    import tempfile
    with tempfile.TemporaryDirectory() as tmp:
        tpl = Path(tmp) / "t.html"
        tpl.write_text("<html><body><h1>{{title}}</h1>{{body}}{{references}}"
                       "<footer>{{footer}}</footer></body></html>", encoding="utf-8")
        tpl_md = render_markdown(c6, "样例", ["run_id x"], sources)
        tpl_html = render_html(c6, "样例", ["run_id x"], template_path=str(tpl),
                               sources=sources)
        assert not consistency_problems(tpl_md, tpl_html, c6)
        assert not doc_pair_problems(tpl_md, tpl_html)
        assert "{{references}}" not in tpl_html and 'class="refs"' in tpl_html
    # 内容层双份一致性（发布后防篡改门禁）
    pair_md = render_markdown(c6, "样例", ["run_id x"], sources)
    pair_html = render_html(c6, "样例", ["run_id x"], sources=sources)
    assert not doc_pair_problems(pair_md, pair_html)
    tampered = pair_html.replace("指标上升。", "指标下降。")
    assert any("html 缺失 md 句子" in p for p in doc_pair_problems(pair_md, tampered))
    no_marker = pair_html.replace(">clm-1<", "")
    assert any("文献表缺失来源条目" in p for p in doc_pair_problems(pair_md, no_marker))
    marked = pair_html.replace("<body>", "<body>【clm-1】")
    assert any("溯源标记" in p for p in doc_pair_problems(pair_md, marked))
    broken = html_doc.replace("指标上升。", "指标下降。")
    assert consistency_problems(md, broken, c6), "内容漂移未被发现"

    # 来源引用反例：缺链接、伪日期缺失、上标断链均须被拦
    no_refs = pair_html.replace('class="refs"', 'class="xrefs"')
    assert any("缺少参考文献块" in p for p in reference_problems(no_refs))
    unfolded = (pair_html.replace('<details class="refs-fold">', '<div class="refs-fold">', 1)
                .replace('</details>', '</div>', 1))
    assert any("未默认折叠" in p for p in reference_problems(unfolded)), "未折叠未被拦"
    expanded = pair_html.replace('<details class="refs-fold">', '<details class="refs-fold" open>', 1)
    assert any("不得默认展开" in p for p in reference_problems(expanded)), "默认展开未被拦"
    no_date = re.sub(r"访问 \d{4}-\d{2}-\d{2}\.", "访问。", pair_html)
    assert any("访问日期" in p for p in reference_problems(no_date))
    no_lvl = pair_html.replace('<span class="lvl">', '<span class="tag">')
    assert any("权威等级" in p for p in reference_problems(no_lvl))
    orphan = pair_html.replace("<body>", "<body><sup><a href=\"https://example.invalid/x\">[9]</a></sup>")
    assert any("未收入文献表" in p for p in reference_problems(orphan))
    # 缺 URL 必须拒绝渲染（不允许静默缺源）
    try:
        require_urls([{"claim_id": "clm-x", "url": ""}])
    except SystemExit:
        pass
    else:
        raise AssertionError("缺 URL 未被拒绝")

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
    mini_claim = dict(claim)
    mini_md = render_markdown(mini, "样例", ["run_id x"], sources)
    mini_html = render_html(mini, "样例", ["run_id x"], sources=sources)
    assert "metric-v" in mini_html and "timeline" in mini_html
    assert not consistency_problems(mini_md, mini_html, mini)
    assert not doc_pair_problems(mini_md, mini_html)
    assert not reference_problems(mini_html)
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
    parser.add_argument("--run-dir", default=None,
                        help="覆盖 run 目录绝对路径（跨工作树重渲用）")
    parser.add_argument("--extra-raw-root", default=None,
                        help="附加快照根（跨工作树重渲时给 worktree 的 data/raw）")
    args = parser.parse_args()
    result = render_run(args.run_id, Path(args.reports_dir), args.title, args.footer,
                        html_template=args.html_template, stem=args.stem,
                        attempt=args.attempt, run_dir=args.run_dir,
                        extra_raw_root=args.extra_raw_root)
    print(json.dumps(result, ensure_ascii=False, indent=2))
