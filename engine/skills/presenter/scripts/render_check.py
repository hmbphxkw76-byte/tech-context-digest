"""呈现件渲染与校验：把 C7 Deck 落成固定舞台 HTML。

裁决只走 engine.tools.gates.g5_deck，脚本不自造第二套标准。

用法：
  python engine/skills/presenter/scripts/render_check.py \
      --draft runtime/agent/<run>/1/C6.json \
      --claims runtime/agent/<run>/1/C4.json \
      --deck  runtime/agent/<run>/1/C7.json \
      --style themes/economy/profile.json \
      --emit  content/industries/economy/<维度段>/reports/<lang>/<name>.html
"""
from __future__ import annotations

import argparse
import html
import json
import sys
from pathlib import Path

_ROOT = Path(__file__).resolve().parents[4]
if str(_ROOT) not in sys.path:
    sys.path.insert(0, str(_ROOT))

from engine.tools import contracts as C  # noqa: E402
from engine.tools import gates as G  # noqa: E402

TEMPLATE = _ROOT / "engine" / "templates" / "presenter" / "deck.html"


def load_json(path: str) -> dict:
    return json.loads(Path(path).read_text(encoding="utf-8"))


def claim_levels(claims: list[dict]) -> dict[str, str]:
    levels: dict[str, str] = {}
    for item in claims:
        try:
            claim = C.claim_from_dict(item)
            levels[claim.claim_id] = claim.level
        except (ValueError, KeyError):
            continue
    return levels


def slide_html(slide: C.Slide) -> str:
    rows = []
    for sent in slide.sentences:
        refs = " ".join(html.escape(r) for r in sent.refs)
        rows.append(f'      <p class="s">{html.escape(sent.text)}'
                    f'<span class="refs" data-refs="{refs}"></span></p>')
    notes = html.escape(slide.speaker_notes or "")
    decisions = " ".join(html.escape(d) for d in slide.decision_refs)
    return (f'    <section class="slide kind-{html.escape(slide.kind)}" '
            f'data-slide-id="{html.escape(slide.slide_id)}" '
            f'data-decisions="{decisions}" data-notes="{notes}">\n'
            f'      <h2>{html.escape(slide.title)}</h2>\n'
            + "\n".join(rows) + '\n    </section>')


def render(deck: C.Deck, style_tokens: dict) -> str:
    tokens = ";".join(f"{k}:{v}" for k, v in (style_tokens or {}).items())
    slides = "\n".join(slide_html(s) for s in deck.slides)
    return (TEMPLATE.read_text(encoding="utf-8")
            .replace("{{deck_title}}", html.escape(f"{deck.period} 呈现件"))
            .replace("{{style_tokens}}", html.escape(tokens))
            .replace("{{slide_count}}", str(len(deck.slides)))
            .replace("{{slides}}", slides))


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="校验并渲染 C7 Deck")
    parser.add_argument("--draft", required=True, help="C6 Draft JSON")
    parser.add_argument("--claims", required=True, help="C4 Evidence JSON")
    parser.add_argument("--deck", required=True, help="C7 Deck JSON")
    parser.add_argument("--style", default=None, help="profile.json（取 presentation 段）")
    parser.add_argument("--emit", default=None, help="输出 HTML 路径")
    args = parser.parse_args(argv)

    draft = C.draft_from_dict(load_json(args.draft))
    deck = C.deck_from_dict(load_json(args.deck))
    levels = claim_levels(load_json(args.claims).get("claims", []))

    try:
        problems = G.g5_deck(deck, draft, levels, draft.level)
    except ValueError as exc:
        print(f"[ERROR] {exc}")
        return 2
    if problems:
        print("[FAIL] G5 未通过：")
        for item in problems:
            print("  -", item)
        return 1
    print(f"[PASS] G5 通过：{len(deck.slides)} 页")

    if args.emit:
        style = load_json(args.style).get("presentation", {}).get("style_tokens", {}) \
            if args.style else {}
        out = Path(args.emit)
        out.parent.mkdir(parents=True, exist_ok=True)
        out.write_text(render(deck, style), encoding="utf-8")
        print(f"[OK] 已写出 {out}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
