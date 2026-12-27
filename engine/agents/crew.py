"""组装 CrewAI Crew 并提供运行入口。

分工：本模块负责 agent/task/crew 装配与 kickoff；流程控制语义（固定顺序、
reviewer 携 findings 回退 writer ≤2 次、前置失败即停）由
``engine.agents.orchestrator.run_pipeline`` 单一承担，二者顺序以
``orchestrator.ALL_PHASES`` 与 ``PIPELINE_ORDER`` 对齐。
"""
from __future__ import annotations

import hashlib
import json
from pathlib import Path

from engine.agents import store, tools
from engine.agents.llm import build_crewai_llm, load_llm_config
from engine.agents.orchestrator import ALL_PHASES, PipelineContext, run_pipeline
from engine.agents.roles import ROLE_SPECS, build_agents

# 编排顺序与各阶段产物文件名在此固化。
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


_OUTPUT_FILE = {
    "scope_resolver": "P1.json",
    "collector": "P2.json",
    "normalizer": "P3.json",
    "verifier": "P4.json",
    "analyst": "P5.json",
    "writer": "P6.json",
    "publisher": "P7.json",
}


def _write_step_output(run_id: str, directory: Path, phase: str, result_text: str) -> None:
    """把 agent 输出解析为 JSON 并落盘；解析失败即视为阶段失败。"""
    try:
        payload = json.loads(result_text)
    except (TypeError, ValueError) as exc:
        raise ValueError(f"阶段 {phase} 输出不是合法 JSON：{exc}") from exc
    store.write_json(directory / _OUTPUT_FILE[phase], payload)


def run_brief(brief_path: str) -> int:
    """真实 kickoff：建 run → 经编排状态机执行各阶段 → 结论与留痕落盘。

    缺 LLM 配置时在 load_llm_config 处明确报错（不静默降级）；任一阶段异常写入
    failures.jsonl 并终止于该阶段；reviewer 一律由机器校验器 check_draft 判定。
    """
    cfg = load_llm_config()
    llm = build_crewai_llm(cfg)

    brief_file = Path(brief_path)
    brief_hash = hashlib.sha256(brief_file.read_bytes()).hexdigest()[:16]
    scope_hash = hashlib.sha256(brief_file.read_bytes() + b"|scope-v1").hexdigest()[:16]
    run_id, directory = store.ensure_run(brief_hash, scope_hash)

    agents = build_agents(llm)
    tasks = build_tasks(agents)
    tasks_by_key = dict(zip(PIPELINE_ORDER, tasks))

    def make_step(phase: str):
        index = PIPELINE_ORDER.index(phase)
        agent = agents[index]
        task = tasks_by_key[phase]

        def step(_ctx: PipelineContext) -> dict:
            if phase == "reviewer":
                verdict = tools.check_draft(run_id, runtime_root=directory)
                return {"status": "ok", "payload": verdict}
            try:
                result = agent.execute_task(task)
                text = getattr(result, "raw", None) or str(result)
                _write_step_output(run_id, directory, phase, text)
                return {"status": "ok", "payload": {"written": _OUTPUT_FILE[phase]}}
            except Exception as exc:  # noqa: BLE001 - 阶段失败必须结构化留痕
                store.append_failure(run_id, phase, f"{type(exc).__name__}: {exc}")
                return {"status": "failed",
                        "problems": [f"{phase} 失败：{type(exc).__name__}: {exc}"]}

        return step

    steps = {phase: make_step(phase) for phase in ALL_PHASES}
    outcome = run_pipeline(steps, PipelineContext(run_id=run_id))
    if outcome["verdict"] != "pass":
        store.append_failure(run_id, outcome["failed_at"] or "unknown",
                             "; ".join(outcome["problems"]))
        print(json.dumps({"run_id": run_id, **outcome}, ensure_ascii=False))
        return 1
    receipt = {"run_id": run_id, "verdict": "pass",
               "artifacts": sorted(p.name for p in directory.glob("*.json"))}
    store.write_json(directory / "run-result.json", receipt)
    print(json.dumps(receipt, ensure_ascii=False))
    return 0
