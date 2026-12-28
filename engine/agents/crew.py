"""组装 CrewAI Crew 并提供运行入口。

分工：本模块负责 agent/task/crew 装配与 kickoff；流程控制语义（固定顺序、
reviewer 携 findings 回退 writer ≤2 次、前置失败即停）由
``engine.agents.orchestrator.run_pipeline`` 单一承担，二者顺序以
``orchestrator.ALL_PHASES`` 与 ``PIPELINE_ORDER`` 对齐。
"""
from __future__ import annotations

import json
from pathlib import Path
from typing import Callable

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


def with_feedback_description(spec, findings: list[str]) -> str:
    """reviewer 失败清单 -> writer 重跑提示词（纯函数，可离线自测）。

    回退语义要求「携带失败清单重新调度 writer」。把清单注入 prompt 是这一步的核心；
    重跑同一静态 Task 时 findings 不会进入上下文，retry 退化为必然复现的盲跑。
    """
    return (
        _task_description(spec)
        + "\n\n上一轮 reviewer 判定不通过。必须逐条修复以下问题后重新产出契约：\n"
        + "\n".join(f"- {item}" for item in findings)
    )


def _task_with_feedback(spec, agent, findings: list[str]):
    """用 reviewer 的 findings 重建 writer 的重跑 Task。"""
    try:
        from crewai import Task  # type: ignore
    except ImportError as exc:  # pragma: no cover
        raise RuntimeError("未安装 crewai，无法构造重试 Task") from exc
    return Task(description=with_feedback_description(spec, findings), agent=agent,
                expected_output=spec.output_contract)


def select_active_task(phase: str, spec, agent, base_task, feedback: list[str]):
    """按阶段与回退反馈决定实际执行的 Task。

    这是回退语义的**唯一决策点**：writer 且有 findings → 重建带清单的 Task；
    其余情况一律用原 Task。抽为纯逻辑以便离线验证（调用点断开是自测盲区）。
    """
    if phase == "writer" and feedback:
        return _task_with_feedback(spec, agent, feedback)
    return base_task


def execute_phase(phase: str, spec, agent, base_task, ctx: PipelineContext,
                  run_id: str, directory: Path, executor=None) -> dict:
    """执行一个阶段：reviewer 机器判定，其余选任务→运行→落盘→结构化结果。

    ``executor`` 缺省用 ``agent.execute_task``；测试可注入录制器，以便在不触发
    真实 LLM 的前提下验证「哪个 Task 被送达执行」。
    """
    if phase == "reviewer":
        verdict = tools.check_draft(run_id, runtime_root=directory)
        return {"status": "ok", "payload": verdict}
    active_task = select_active_task(phase, spec, agent, base_task,
                                    getattr(ctx, "feedback", None))
    run = executor if executor is not None else agent.execute_task
    try:
        result = run(active_task)
        text = getattr(result, "raw", None) or str(result)
        _write_step_output(run_id, directory, phase, text)
        return {"status": "ok", "payload": {"written": _OUTPUT_FILE[phase]}}
    except Exception as exc:  # noqa: BLE001 - 阶段失败必须结构化留痕
        store.append_failure(run_id, phase, f"{type(exc).__name__}: {exc}")
        return {"status": "failed",
                "problems": [f"{phase} 失败：{type(exc).__name__}: {exc}"]}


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
    try:
        brief_obj = json.loads(brief_file.read_text(encoding="utf-8"))
    except (OSError, ValueError) as exc:
        raise ValueError(f"brief 无法解析为 JSON：{exc}") from exc
    brief_hash, scope_hash = store.derive_hashes(brief_obj)
    run_id, directory = store.ensure_run(brief_hash, scope_hash)

    agents = build_agents(llm)
    tasks = build_tasks(agents)
    tasks_by_key = dict(zip(PIPELINE_ORDER, tasks))

    spec_by_key = {spec.key: spec for spec in ROLE_SPECS}

    def make_step(phase: str, spec) -> Callable[[PipelineContext], dict]:
        index = PIPELINE_ORDER.index(phase)

        def step(ctx: PipelineContext) -> dict:
            return execute_phase(phase, spec, agents[index], tasks_by_key[phase],
                                 ctx, run_id, directory)

        return step

    steps = {phase: make_step(phase, spec_by_key[phase]) for phase in ALL_PHASES}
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


def _recorder():
    class _Result:
        raw = "{}"

    seen = []

    def run(task):
        seen.append(task)
        return _Result()

    return seen, run


def self_test() -> int:
    """验证 reviewer findings 真的会进入 writer 的执行路径。"""
    import shutil
    import tempfile

    from engine.agents.orchestrator import PipelineContext
    from engine.agents.roles import ROLE_SPECS, build_agents

    spec = next(s for s in ROLE_SPECS if s.key == "writer")
    findings = ["P6.section[0]: 引用不存在的 claim: 'clm-missing'", "信息等级越界"]
    text = with_feedback_description(spec, findings)
    assert "reviewer 判定不通过" in text and all(i in text for i in findings), text

    writer_agent = build_agents(llm=None, tools_map={})[ROLE_SPECS.index(spec)]
    tmp = Path(tempfile.mkdtemp(prefix="crew-feedback-test-"))
    try:
        base_task = object()
        seen, run = _recorder()
        out = execute_phase("writer", spec, writer_agent, base_task,
                            PipelineContext(run_id="t", feedback=findings),
                            "t", tmp, executor=run)
        assert out["status"] == "ok", out
        assert seen and findings[0] in seen[0].description, \
            "有 feedback 时未把 findings 注入执行路径"

        seen2, run2 = _recorder()
        execute_phase("writer", spec, writer_agent, base_task,
                      PipelineContext(run_id="t", feedback=[]), "t", tmp, executor=run2)
        assert seen2 and seen2[0] is base_task, "无 feedback 不应重建 Task"
    finally:
        shutil.rmtree(tmp, ignore_errors=True)

    print("[OK] 反馈接线自检通过：findings 注入 writer 执行路径，空反馈不重建")
    return 0


if __name__ == "__main__":
    raise SystemExit(self_test())
