"""七能力单元的角色定义。每个 agent 绑定对应 skill 与工具子集。

skill 是 IDE 模型执行时的方法包；CrewAI agent 只承载角色、目标与工具。
注：CrewAI Agent 默认绑定的外部 provider LiteLLM 通道在本平台禁用
（blueprint §13.5）；七单元执行一律走 IDE 模型子代理，端点缺失即停。
"""
from __future__ import annotations

from crewai import Agent

from engine.agents import tools as T

UNIT_SPECS: dict[str, dict] = {
    "collector": {
        "role": "采集员",
        "goal": "按简报与来源政策采集官方一手信息，保存快照并落 C1 RawItems。",
        "backstory": "方法见 engine/skills/collector/SKILL.md。只采白名单来源，缺快照不产出。",
        "tools": ["check_source", "fingerprint_file"],
    },
    "screener": {
        "role": "筛选员",
        "goal": "去重、按相关度与信息增量筛选，产出 C2 Candidates。",
        "backstory": "方法见 engine/skills/screener/SKILL.md。零增量候选不得进入整理。",
        "tools": [],
    },
    "organizer": {
        "role": "整理员",
        "goal": "归一化字段、对齐口径与时间轴，产出 C3 Intake。",
        "backstory": "方法见 engine/skills/organizer/SKILL.md。口径冲突保留双方并标注。",
        "tools": [],
    },
    "verifier": {
        "role": "核验员",
        "goal": "官方源校验、交叉核对、定级，产出 C4 Evidence。",
        "backstory": "方法见 engine/skills/verifier/SKILL.md。定级必须可被 recompute_level 复算。",
        "tools": ["check_source", "recompute_level", "normalize_level"],
    },
    "analyst": {
        "role": "分析师",
        "goal": "以结构化框架形成结论，产出 C5 Analysis。",
        "backstory": "方法见 engine/skills/analyst/SKILL.md 与主题 methods.yaml。反证必填。",
        "tools": ["recompute_level"],
    },
    "author": {
        "role": "撰稿人",
        "goal": "逐句绑定证据撰写报告与决策件，产出 C6 Draft。",
        "backstory": "方法见 engine/skills/author/SKILL.md。无 ref 句子进 pending。",
        "tools": ["fingerprint_file"],
    },
    "presenter": {
        "role": "呈现师",
        "goal": "把 C6 草稿派生为可追溯演示件，产出 C7 Deck。",
        "backstory": "方法见 engine/skills/presenter/SKILL.md。句子只取自 C6，视觉字段禁带新论断。",
        "tools": ["check_deck"],
    },
}

TOOL_REGISTRY = {
    "check_source": T.check_source,
    "recompute_level": T.recompute_level_tool,
    "normalize_level": T.normalize_level_tool,
    "fingerprint_file": T.fingerprint_file_tool,
    "check_deck": T.check_deck_tool,
    "save_contract": T.save_contract_tool,
}


def build_agents() -> list[Agent]:
    agents = []
    for unit, spec in UNIT_SPECS.items():
        agents.append(Agent(
            role=spec["role"], goal=spec["goal"], backstory=spec["backstory"],
            tools=[TOOL_REGISTRY[name] for name in (*spec["tools"], "save_contract")],
            verbose=False, allow_delegation=False))
    return agents


def self_test() -> int:
    agents = build_agents()
    assert [a.role for a in agents] == [s["role"] for s in UNIT_SPECS.values()]
    assert all(a.goal and a.backstory for a in agents)
    verifier = agents[3]
    assert any("recompute" in t.name for t in verifier.tools)
    assert any("save_contract" in t.name for a in agents for t in a.tools), \
        "各单元应持有契约写入入口，旧版才能归档"
    print("[OK] CrewAI agent 装配自检通过")
    return 0


if __name__ == "__main__":
    raise SystemExit(self_test())
