"""分阶段执行单：把一次真实运行拆成 IDE 内置模型可照做的步骤。

用途：在「真实执行由 IDE 环境模型承担」的策略下，本模块生成分阶段清单——
每步注明读什么、落哪个契约文件、产出什么契约；全部阶段完成后由 reviewer
与聚合自检把关。产物目录复用 ``runtime/agent/<run_id>/``。
"""
from __future__ import annotations

import hashlib
import json
from pathlib import Path
from typing import Any

from engine.agents import store
from engine.agents.orchestrator import ALL_PHASES
from engine.agents.roles import ROLE_SPECS

_WRITES = {
    "scope_resolver": "P1.json",
    "collector": "P2.json",
    "normalizer": "P3.json",
    "verifier": "P4.json",
    "analyst": "P5.json",
    "writer": "P6.json",
    "publisher": "P7.json",
}
_READS = {
    "collector": ["P1.json"],
    "normalizer": ["P2.json"],
    "verifier": ["P3.json"],
    "analyst": ["P4.json"],
    "writer": ["P5.json"],
    "reviewer": ["P3.json", "P4.json", "P6.json"],
    "publisher": ["P6.json"],
}


def build_plan(brief: dict[str, Any], create: bool = True) -> dict[str, Any]:
    """由 brief 派生 run_id 与 8 阶段执行单；``create=False`` 时不落盘目录。"""
    brief_text = json.dumps(brief, sort_keys=True, ensure_ascii=False)
    scope_text = json.dumps({k: brief.get(k) for k in ("theme", "region", "category")},
                            sort_keys=True, ensure_ascii=False)
    brief_hash = hashlib.sha256(brief_text.encode("utf-8")).hexdigest()[:16]
    scope_hash = hashlib.sha256(scope_text.encode("utf-8")).hexdigest()[:16]
    if create:
        run_id, directory = store.ensure_run(brief_hash, scope_hash)
    else:
        run_id = store.derive_run_id(brief_hash, scope_hash)
        directory = store.run_dir(run_id)

    spec_by_key = {spec.key: spec for spec in ROLE_SPECS}
    stages = []
    for phase in ALL_PHASES:
        spec = spec_by_key[phase]
        stages.append({
            "phase": phase,
            "goal": spec.goal,
            "reads": _READS.get(phase, []),
            "writes": _WRITES.get(phase, "（判定结论，不落盘新契约）"),
            "output_contract": spec.output_contract,
        })
    return {"run_id": run_id, "directory": str(directory), "stages": stages}


def render_markdown(plan: dict[str, Any]) -> str:
    lines = [
        f"# 执行单 · run_id={plan['run_id']}",
        "",
        f"产物目录：`{plan['directory']}`",
        "",
        "| # | 阶段 | 目标 | 读入 | 落盘 | 产出契约 |",
        "|---|---|---|---|---|---|",
    ]
    for index, stage in enumerate(plan["stages"], start=1):
        reads = ", ".join(stage["reads"]) or "—"
        lines.append(
            f"| {index} | {stage['phase']} | {stage['goal']} | {reads} | "
            f"{stage['writes']} | {stage['output_contract']} |"
        )
    lines += [
        "",
        "## 收尾校验",
        "",
        "```bash",
        "python -m engine.agents --verify",
        "python -m engine.agents --verify --with-rehearsal",
        "```",
        "",
    ]
    return "\n".join(lines)


def self_test() -> int:
    plan = build_plan({"theme": "economy", "region": "dubai", "category": "apartment",
                       "period": "2026-12", "cycle": "monthly"}, create=False)
    assert len(plan["stages"]) == 8, plan
    text = render_markdown(plan)
    assert "run_id=" in text and "reviewer" in text and "--verify" in text, text
    print(f"[OK] 执行单自检通过：run_id={plan['run_id']}，8 阶段")
    return 0


if __name__ == "__main__":
    raise SystemExit(self_test())
