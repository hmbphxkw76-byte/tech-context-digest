"""组装 CrewAI Crew 并提供运行入口。

分工：本模块负责 agent/task/crew 装配与 kickoff；流程控制语义（固定顺序、
reviewer 携 findings 回退 writer ≤2 次、前置失败即停）由
``engine.agents.orchestrator.run_pipeline`` 单一承担，二者顺序以
``orchestrator.ALL_PHASES`` 与 ``PIPELINE_ORDER`` 对齐。
"""
from __future__ import annotations

import json
from pathlib import Path

from engine.agents.llm import build_crewai_llm, load_llm_config
from engine.agents.roles import ROLE_SPECS, build_agents

# 阶段③接入任务级工具与产物落盘；此处先固化编排顺序。
PIPELINE_ORDER: tuple[str, ...] = tuple(spec.key for spec in ROLE_SPECS)

MAX_REVIEW_RETRIES = 2


def _task_description(spec) -> str:
    return (
        f"你是 {spec.role}。目标：{spec.goal}\n"
        f"必须产出的契约：{spec.output_contract}。"
        "产物需满足 engine/agents/contracts.py 中该契约的全部不变量；"
        "无法闭合引用指针时停下并报告，不得编造。"
    )


def build_tasks(agents: list) -> list:
    """为每个 agent 构造一个 Task（描述中绑定其输出契约）。"""
    try:
        from crewai import Task  # type: ignore
    except ImportError as exc:  # pragma: no cover
        raise RuntimeError("未安装 crewai，无法构造 Task；请先安装依赖（阶段③）") from exc
    return [
        Task(description=_task_description(spec), agent=agent, expected_output=spec.output_contract)
        for spec, agent in zip(ROLE_SPECS, agents)
    ]


def build_crew(agents: list | None = None, tasks: list | None = None):
    """构造 CrewAI Crew（sequential 流程）。"""
    try:
        from crewai import Crew, Process  # type: ignore
    except ImportError as exc:  # pragma: no cover
        raise RuntimeError("未安装 crewai，无法构造 Crew；请先安装依赖（阶段③）") from exc
    if agents is None:
        agents = build_agents()
    if tasks is None:
        tasks = build_tasks(agents)
    return Crew(agents=agents, tasks=tasks, process=Process.sequential, verbose=True)


def run_brief(brief_path: str) -> int:
    """执行一次完整流程（阶段③启用落盘/工具层后闭环）。"""
    cfg = load_llm_config()
    llm = build_crewai_llm(cfg)
    agents = build_agents(llm)
    tasks = build_tasks(agents)
    crew = build_crew(agents, tasks)
    result = crew.kickoff(inputs={"brief_path": str(Path(brief_path))})
    print(json.dumps({"status": "finished", "result": str(result)[:2000]}, ensure_ascii=False))
    return 0
