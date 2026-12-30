"""CrewAI 装配：七单元顺序 crew 与机器评审边界。

顺序固定（collector → screener → organizer → verifier → analyst → author → presenter）。
阶段门由 engine/scheduler/runner 在单元之间推进；本模块不做门禁，
避免把确定性判定塞进 LLM 编排。
"""
from __future__ import annotations

from crewai import Crew, Process, Task

from engine.agents.llm_gate import require_llm
from engine.agents.roles import UNIT_SPECS, build_agents

OUTPUTS = {"collector": "C1", "screener": "C2", "organizer": "C3",
           "verifier": "C4", "analyst": "C5", "author": "C6",
           "presenter": "C7"}


def build_tasks(run_id: str) -> list[Task]:
    tasks = []
    previous = None
    for unit in UNIT_SPECS:
        task = Task(
            description=f"按 engine/skills/{unit}/SKILL.md 产出 {OUTPUTS[unit]}，"
                        f"并用 save_contract 工具写入 runtime/agent/{run_id}/<attempt>/"
                        f"{OUTPUTS[unit]}.json（旧版自动归档，不得直接覆写）。",
            expected_output=f"{OUTPUTS[unit]} 契约文件",
            agent=None,
        )
        if previous is not None:
            task.context = [previous]
        tasks.append(task)
        previous = task
    for task, agent in zip(tasks, build_agents()):
        task.agent = agent
    return tasks


def build_crew(run_id: str) -> Crew:
    # 唯一会调用 IDE 模型的装配入口：通道不可用即停（不降级、不注入外部提供器）
    require_llm()
    return Crew(agents=build_agents(), tasks=build_tasks(run_id),
                process=Process.sequential, verbose=False)


def self_test() -> int:
    import os
    probe = "CATPAW_CONVERSATION_ID"
    saved = os.environ.get(probe)
    os.environ.setdefault(probe, "selftest")
    try:
        crew = build_crew("selftest-run")
    finally:
        if saved is None:
            os.environ.pop(probe, None)
        else:
            os.environ[probe] = saved
    assert len(crew.agents) == 7
    assert len(crew.tasks) == 7
    assert [t.expected_output or "" for t in crew.tasks] == [
        f"{code} 契约文件" for code in ("C1", "C2", "C3", "C4", "C5", "C6", "C7")]
    assert all(task.agent is not None for task in crew.tasks)
    print("[OK] CrewAI crew 装配自检通过")
    return 0


if __name__ == "__main__":
    raise SystemExit(self_test())
