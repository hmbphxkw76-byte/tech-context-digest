"""执行单生成：由 brief 派生 run_id 与阶段序列（不写 runtime）。

依据 engine/docs/rebuild-blueprint.md §13.1。真实内容生产由 IDE 模型按
skill 执行；本模块只负责编排数据与验收门。
"""
from __future__ import annotations

import hashlib
import json
from pathlib import Path

from engine.scheduler.phases import PHASES

SKILLS_DIR = Path(__file__).resolve().parents[1] / "skills"
ROOT = Path(__file__).resolve().parents[2]

# 七能力单元才有 skill；publish 由调度器自身执行，不挂 skill。
UNIT_SKILLS = ("collector", "screener", "organizer", "verifier",
               "analyst", "author", "presenter")

# 单元预算默认值（蓝图 §13.4）：每阶段重试上限、token 上限与时间上限（分钟）。
# 真实内容生产由 IDE 模型按 skill 执行，此处约束编排、重试与预算声明。
UNIT_BUDGET = {"max_retry": 2, "token_limit": 12000, "time_limit_min": 15}


def build_run_id(brief: dict) -> str:
    blob = json.dumps(brief, ensure_ascii=False, sort_keys=True,
                      separators=(",", ":")).encode("utf-8")
    return hashlib.sha256(blob).hexdigest()[:16]


def build_phases() -> list[dict]:
    phases = []
    for phase_id, unit, inputs, output, gate in PHASES:
        phases.append({
            "phase_id": phase_id,
            "unit": unit,
            "skill_path": (f"engine/skills/{unit}/SKILL.md"
                           if unit in UNIT_SKILLS else ""),
            "input_contracts": list(inputs),
            "output_contract": output,
            "gate": gate,
            "accept": f"产出 {output} 且通过 {gate}" if gate else f"产出 {output}",
            "budget": dict(UNIT_BUDGET),
        })
    return phases


def build_plan(brief: dict) -> dict:
    return {"schema_version": "3.2", "run_id": build_run_id(brief),
            "brief": brief, "phases": build_phases()}


def self_test() -> int:
    plan = build_plan({"theme": "economy", "period": "2026-12", "cycle": "monthly"})
    assert len(plan["phases"]) == 8
    assert [p["output_contract"] for p in plan["phases"]] == [
        "C1", "C2", "C3", "C4", "C5", "C6", "C7", "C8"]
    assert plan["phases"][1]["gate"] == "G1"
    assert plan["phases"][3]["gate"] == "G2"
    assert plan["phases"][6]["unit"] == "presenter"
    assert plan["phases"][6]["gate"] == "G5"
    assert plan["phases"][7]["input_contracts"] == ["C7"]
    assert Path(SKILLS_DIR / plan["phases"][0]["unit"] / "SKILL.md").exists()
    for phase in plan["phases"]:
        path = phase["skill_path"]
        assert not path or (ROOT / path).exists(), \
            f"执行单指向不存在的 skill：{path or '(空)'}"
    assert plan["phases"][-1]["skill_path"] == "", "publish 不应挂 skill"
    for phase in plan["phases"]:
        assert set(phase["budget"]) == {"max_retry", "token_limit", "time_limit_min"}
        assert phase["budget"]["max_retry"] >= 1
    print("[OK] 执行单自检通过")
    return 0


if __name__ == "__main__":
    raise SystemExit(self_test())
