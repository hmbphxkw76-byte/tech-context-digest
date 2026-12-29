"""行业聚合编排：从多份区域报告 C6  Draft 派生行业聚合 Draft（C9 派生血缘）。

输入为区域报告 Draft 的序列化字典（period / declared_level / sections /
decisions / contract_path）；输出聚合 Draft 字典，可直接交 author/presenter
渲染。规则（见 engine/docs/region-industry-matrix.md）：

- 只做抽取合并，不产生新的待核验 claim；每条 refs/locator 原样保留，
  回指来源区域报告条目；
- declared_level = 各来源的最低信息等级（不得高于所引证据最低秩）；
- derived_from = 来源 contract path 列表（非空字符串数组）；
- sections 按来源顺序合并、同标题归并；decisions 按 decision_id 去重。

用法（示例）：
    python -m engine.tools.aggregate_industry --help
"""
from __future__ import annotations

import argparse
import json
from pathlib import Path

from engine.tools import contracts as C
from engine.tools import gates as G


def aggregate_industry(industry: str, sources: list[dict]) -> dict:
    if not sources:
        raise ValueError(f"「{industry}」聚合至少需要一份区域报告 Draft")
    levels = [C.normalize_level(s.get("declared_level", "")) for s in sources]
    floor = min(levels, key=lambda l: C.RANK[l])

    sections: list[dict] = []
    decisions: list[dict] = []
    seen_decisions: set[str] = set()
    derived_from: list[str] = []
    for idx, src in enumerate(sources):
        path = (src.get("contract_path") or "").strip() or f"source-{idx + 1}"
        derived_from.append(path)
        for sec in src.get("sections", []):
            title = sec.get("title", "")
            target = next((x for x in sections if x.get("title") == title), None)
            if target is None:
                target = {"title": title,
                          "sentences": list(sec.get("sentences", []))}
                sections.append(target)
            else:
                target["sentences"].extend(sec.get("sentences", []))
        for dec in src.get("decisions", []):
            did = dec.get("decision_id", "")
            if did and did in seen_decisions:
                continue
            if did:
                seen_decisions.add(did)
            decisions.append(dec)

    result = {
        "industry": industry,
        "period": sources[0].get("period", ""),
        "declared_level": floor,
        "sections": sections,
        "decisions": decisions,
        "derived_from": derived_from,
    }
    problems = G.matrix_derived_from(result)
    if problems:
        raise ValueError("；".join(problems))
    return result


def main() -> int:
    ap = argparse.ArgumentParser(description="行业聚合编排（区域 Draft → 聚合 Draft）")
    ap.add_argument("--industry", required=True, help="聚合行业 slug，如 economy / logistics")
    ap.add_argument("--source", action="append", default=[],
                    help="区域报告 C6 JSON 路径（可多次指定）")
    args = ap.parse_args()
    sources = [json.loads(Path(p).read_text(encoding="utf-8")) for p in args.source]
    print(json.dumps(aggregate_industry(args.industry, sources),
                     ensure_ascii=False, indent=2))
    return 0


def self_test() -> int:
    a = {"contract_path": "content/regions/japan/reports/2026-11-a.json",
         "period": "2026-11", "declared_level": "single_source",
         "sections": [{"title": "读数", "sentences": [{"text": "指标上升。", "refs": ["clm-1"]}]}],
         "decisions": [{"decision_id": "d-1", "statement": "区间跟踪。"}]}
    b = {"contract_path": "content/regions/usa/reports/2026-11-b.json",
         "period": "2026-11", "declared_level": "official_verified",
         "sections": [{"title": "读数", "sentences": [{"text": "确认上行。", "refs": ["clm-2"]}]},
                      {"title": "风险", "sentences": [{"text": "通胀。", "refs": ["clm-3"]}]}],
         "decisions": [{"decision_id": "d-1", "statement": "区间跟踪。"},
                       {"decision_id": "d-2", "statement": "分批。"}]}
    out = aggregate_industry("economy", [a, b])
    assert out["declared_level"] == "single_source", "取最低等级"
    assert out["derived_from"] == [a["contract_path"], b["contract_path"]]
    assert [s["title"] for s in out["sections"]] == ["读数", "风险"]
    assert len(out["sections"][0]["sentences"]) == 2, "同标题归并"
    assert [d["decision_id"] for d in out["decisions"]] == ["d-1", "d-2"], "decision 去重"
    assert all(s["refs"] for sec in out["sections"] for s in sec["sentences"]), "refs 闭合"
    try:
        aggregate_industry("economy", [])
    except ValueError:
        pass
    else:
        raise AssertionError("空来源必须拒绝")
    print("[OK] 行业聚合编排自检通过")
    return 0


if __name__ == "__main__":
    raise SystemExit(self_test())
