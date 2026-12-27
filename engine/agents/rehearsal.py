"""无端点演练（``--rehearsal``）：合成样本走完整契约管线，验证管道本身。

性质：样本数据全部合成并在契约内标注，**不是真实采集产物，也不能替代
CrewAI 驱动真实 LLM 的运行证据**。用途是在没有可用端点时，一键验证
「契约 → 落盘 → reviewer 校验 → 编排状态机」端到端成立。

模型执行优先级（用户约定）：优先走 IDE 内置模型通道；本模块即该通道在
妙手环境下的落地形式（由 IDE 模型产出契约样本）。真实 kickoff 仍需外部
OpenAI 兼容端点（CREWAI_LLM_*）。
"""
from __future__ import annotations

import hashlib
import json
from pathlib import Path
from typing import Any

from engine.agents import store, tools
from engine.agents.orchestrator import ALL_PHASES, PipelineContext, run_pipeline

ANCHOR = "2026-12-27T12:00:00Z"
# 合成演练产物隔离目录（与真实产物 runtime/agent/ 分开）
REHEARSAL_ROOT = store.RUNTIME_ROOT.parent / "rehearsal"

DEFAULT_BRIEF: dict[str, Any] = {
    "theme": "economy",
    "region": "dubai",
    "category": "apartment",
    "period": "2026-12",
    "cycle": "monthly",
}

_BRIEF_KEYS = ("theme", "region", "category", "period", "cycle")


def _sha(text: str) -> str:
    return hashlib.sha256(text.encode("utf-8")).hexdigest()


def _validate_brief(brief: dict[str, Any]) -> None:
    missing = [k for k in _BRIEF_KEYS if not brief.get(k)]
    if missing:
        raise ValueError(f"演练 brief 缺少字段：{missing}")


def build_samples(brief: dict[str, Any], anchor: str = ANCHOR):
    """由 brief 派生 P1–P7 合成样本（不写盘）。"""
    _validate_brief(brief)
    text_a = ("SYNTHETIC rehearsal sample: CBRE UAE market review snippet, Dubai apartment "
              "transactions direction mentioned.")
    text_b = "SYNTHETIC rehearsal sample: DLD official transactions page snapshot for 2026-11."

    p1 = {
        "theme": brief["theme"],
        "dimension_path": [brief["region"], brief["category"]],
        "period": brief["period"],
        "cycle": brief["cycle"],
        "source_whitelist": ["cbre.ae", "jll.com", "knightfrank.ae", "det.gov.ae", "dubailand.gov.ae"],
        "language_rules": {"report_language": "zh", "source_language": "en"},
        "note": "rehearsal synthetic sample, not a real collection run",
    }
    p2 = [
        {"item_id": "raw-1",
         "url": "https://www.cbre.ae/insights/figures/uae-real-estate-market-review-q3-2026",
         "title": "UAE Real Estate Market Review (synthetic)", "snippet": text_a,
         "published_at": "2026-12-05", "fetched_at": anchor, "source_hint": "cbre.ae",
         "content_hash": _sha(text_a)},
        {"item_id": "raw-2",
         "url": "https://dubailand.gov.ae/example/transactions-2026-11",
         "title": "DLD transactions snapshot (synthetic)", "snippet": text_b,
         "published_at": "2026-11-30", "fetched_at": anchor, "source_hint": "dubailand.gov.ae",
         "content_hash": _sha(text_b)},
    ]
    p3 = [
        {"record_id": "rec-1",
         "norm_url": "https://www.cbre.ae/insights/figures/uae-real-estate-market-review-q3-2026",
         "host": "www.cbre.ae", "institution": "CBRE", "tier": "Tier2",
         "dedup_key": "www.cbre.ae|/insights/figures/uae-real-estate-market-review-q3-2026",
         "first_seen_at": anchor, "raw_item_ids": ["raw-1"]},
        {"record_id": "rec-2",
         "norm_url": "https://dubailand.gov.ae/example/transactions-2026-11",
         "host": "dubailand.gov.ae", "institution": "DLD", "tier": "Tier1",
         "dedup_key": "dubailand.gov.ae|/example/transactions-2026-11",
         "first_seen_at": anchor, "raw_item_ids": ["raw-2"]},
    ]
    p4 = [
        {"claim_id": "clm-1", "statement": "迪拜公寓成交方向：上行（合成样本）",
         "evidence_ids": ["rec-1", "rec-2"], "verification_level": "verified",
         "ledger_ref": "ledger:rehearsal-0001"},
        {"claim_id": "clm-2", "statement": "CBRE 报告口径的幅度描述（合成样本）",
         "evidence_ids": ["rec-1"], "verification_level": "media_unverified",
         "ledger_ref": "ledger:rehearsal-0002"},
    ]
    p5 = [
        {"unit_id": "unit-1", "metric": "dubai_apartment_transactions_direction",
         "value": "上行（合成样本）", "basis": "由 clm-1 推导", "fc_refs": [],
         "confidence": "medium"},
    ]
    p6 = {
        "schema_version": "1.0",
        "period": brief["period"],
        "declared_level": "media_unverified",
        "sections": [{"title": "市场概览（演练样本）", "claims": ["clm-1", "clm-2"],
                      "sources": ["rec-1", "rec-2"]}],
    }
    return p1, p2, p3, p4, p5, p6


def run_rehearsal(brief: dict[str, Any] | None = None,
                  anchor: str = ANCHOR,
                  root: Path | None = None) -> dict[str, Any]:
    """执行一次演练：落盘 P1–P7，reviewer 校验，编排状态机判定。

    合成产物隔离在 ``runtime/rehearsal/``（默认），与真实产物 ``runtime/agent/``
    分开；anchor 计入 scope_hash，避免不同时间锚点静默复用同一 run。
    """
    brief = dict(DEFAULT_BRIEF if brief is None else brief)
    brief_text = json.dumps(brief, sort_keys=True, ensure_ascii=False)
    scope_text = json.dumps(
        {k: brief[k] for k in ("theme", "region", "category")} | {"anchor": anchor},
        sort_keys=True, ensure_ascii=False,
    )
    run_id, directory = store.ensure_run(
        _sha(brief_text)[:16], _sha(scope_text)[:16], root=root or REHEARSAL_ROOT,
    )

    samples = build_samples(brief, anchor=anchor)
    for name, payload in zip(("P1", "P2", "P3", "P4", "P5", "P6"), samples):
        store.write_json(directory / f"{name}.json", payload)

    sample_html = ("<!doctype html><html lang=\"zh\"><head><meta charset=\"utf-8\">"
                   "<title>rehearsal sample</title></head><body><h1>演练样本（合成）</h1>"
                   "</body></html>\n")
    (directory / "sample_report.html").write_text(sample_html, encoding="utf-8")
    artifact = f"runtime/rehearsal/{run_id}/sample_report.html"
    store.write_json(directory / "P7.json", {
        "run_id": run_id,
        "verdict": "pass",
        "artifacts": [artifact],
        "fingerprints": {artifact: tools.fingerprint(directory / "sample_report.html")},
    })
    (directory / "REHEARSAL.md").write_text(
        "# 演练说明（非真实生产产物）\n\n本目录由 `engine/agents/rehearsal.py` 生成的合成样本，"
        "用于验证契约闭合、落盘与编排状态机。数据不来自真实采集，不得作为报告内容使用。\n",
        encoding="utf-8",
    )

    review = tools.check_draft(run_id, runtime_root=directory)
    steps = {phase: (lambda ctx, _p=phase: {"status": "ok", "payload": {}})
             for phase in ALL_PHASES}
    steps["reviewer"] = lambda ctx: {
        "status": "ok", "payload": tools.check_draft(run_id, runtime_root=directory),
    }
    verdict = run_pipeline(steps, PipelineContext(run_id=run_id))
    return {
        "run_id": run_id,
        "directory": str(directory),
        "reviewer": review,
        "pipeline": verdict,
        "synthetic": True,
    }


def self_test() -> int:
    """幂等、anchor 敏感与目录隔离自检。"""
    first = run_rehearsal()
    second = run_rehearsal()
    assert first["run_id"] == second["run_id"], "演练幂等失败"
    assert first["reviewer"]["passed"] and first["pipeline"]["verdict"] == "pass", first
    assert "runtime\\rehearsal" in first["directory"] or "runtime/rehearsal" in first["directory"], \
        f"演练未隔离到 runtime/rehearsal：{first['directory']}"
    other = run_rehearsal(anchor="2026-12-28T12:00:00Z")
    assert other["run_id"] != first["run_id"], "anchor 变化未反映进 run_id"
    print(f"[OK] 演练自检通过：run_id={first['run_id']} reviewer=pass pipeline=pass "
          f"（合成数据，目录隔离于 runtime/rehearsal）")
    return 0


if __name__ == "__main__":
    raise SystemExit(self_test())
