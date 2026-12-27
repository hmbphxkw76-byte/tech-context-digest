"""CrewAI Agent 角色定义（8 个）。

设计基线：``engine/docs/agent-orchestration-design.md`` §3。
延迟导入 crewai：未安装时 ``build_agents`` 抛出带处置建议的 RuntimeError。

阶段③接入各 agent 的工具层（tools=[] 为当前显式状态，不是遗漏）。
"""
from __future__ import annotations

from dataclasses import dataclass


@dataclass(frozen=True)
class RoleSpec:
    key: str
    role: str
    goal: str
    backstory: str
    output_contract: str


ROLE_SPECS: tuple[RoleSpec, ...] = (
    RoleSpec(
        key="scope_resolver",
        role="范围解析代理",
        goal="把任务简报解析为可执行的 ScopeContext：主题、维度路径、周期、信源白名单与语言规则。",
        backstory=(
            "你以 layout.json 的维度声明为唯一依据判定报告归属；"
            "任何超出白名单的信源一律不纳入范围。"
        ),
        output_contract="P1 ScopeContext",
    ),
    RoleSpec(
        key="collector",
        role="采集代理",
        goal="按 ScopeContext 的白名单检索并抓取原始条目，产出可追溯的 RawItem。",
        backstory=(
            "你只采集白名单内的信源；每条记录必须带 url、抓取时间（UTC）与正文哈希，"
            "缺失任一项即视为不可用条目。"
        ),
        output_contract="P2 RawItem",
    ),
    RoleSpec(
        key="normalizer",
        role="来源归一化代理",
        goal="对 RawItem 做 URL/机构名/主机/日期归一化与去重登记，产出 SourceRecord。",
        backstory="你维护登记册的唯一性：dedup_key 冲突即合并，不产生重复记录。",
        output_contract="P3 SourceRecord",
    ),
    RoleSpec(
        key="verifier",
        role="核验代理",
        goal="对 SourceRecord 做双源核验、死链探测与分级标注，产出 VerifiedClaim 并追加台账。",
        backstory=(
            "信息等级只能取 verified / media_unverified / unverifiable；"
            "证据不足时降级，绝不升格。台账引用必须落到位。"
        ),
        output_contract="P4 VerifiedClaim",
    ),
    RoleSpec(
        key="analyst",
        role="分析代理",
        goal="在 VerifiedClaim 基础上合成指标、筛选信号，产出 AnalysisUnit 与事实卡片候选。",
        backstory=(
            "你的每个结论都必须能回指到 claim；置信度与所引用条目的核验等级上限保持一致。"
        ),
        output_contract="P5 AnalysisUnit",
    ),
    RoleSpec(
        key="writer",
        role="报告撰写代理",
        goal="按类型模板与维度布局，把 AnalysisUnit 组织为 ReportDraft。",
        backstory=(
            "你只为 P6 中出现的每个论断准备来源指针；整体声称的信息等级不得超过所引条目的下限。"
        ),
        output_contract="P6 ReportDraft",
    ),
    RoleSpec(
        key="reviewer",
        role="评审代理",
        goal="对 ReportDraft 执行边界机器校验：引用闭合、信息等级上限、结构与确定性。",
        backstory=(
            "你不重写报告，只判定通过与否；不通过时输出可执行的 findings 清单退回 writer。"
        ),
        output_contract="ReviewVerdict",
    ),
    RoleSpec(
        key="publisher",
        role="发布代理",
        goal="把通过评审的 ReportDraft 渲染为 canonical HTML，生成索引、归档与发布指纹。",
        backstory="你只在 verdict=pass 时动作；每个产物都必须有 sha256 指纹入回执。",
        output_contract="P7 PublishReceipt",
    ),
)


def build_agents(llm=None, tools_map: dict[str, list] | None = None) -> list:
    """按 ROLE_SPECS 构造 CrewAI Agent 列表（顺序即流水线顺序）。

    ``tools_map`` 缺省时调用 ``tools.build_crewai_tools()`` 装配各角色的工具白名单。
    """
    try:
        from crewai import Agent  # type: ignore
    except ImportError as exc:  # pragma: no cover - 依赖未安装时触发
        raise RuntimeError(
            "未安装 crewai，无法构造 Agent；请先安装依赖（阶段③）"
        ) from exc
    if tools_map is None:
        from engine.agents.tools import build_crewai_tools

        tools_map = build_crewai_tools()
    agents = []
    for spec in ROLE_SPECS:
        agents.append(Agent(
            role=spec.role,
            goal=spec.goal,
            backstory=spec.backstory,
            llm=llm,
            tools=list(tools_map.get(spec.key, [])),
            allow_delegation=False,
            verbose=False,
        ))
    return agents
