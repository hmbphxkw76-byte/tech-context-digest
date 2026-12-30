"""Agent 编排层：以 CrewAI 为框架，承载七能力单元与工具装配。

分工（依据 engine/docs/rebuild-blueprint.md §3、§13）：
- CrewAI 负责 agent 定义、顺序编排、任务装配与回退语义；
- 平台自有层（engine/tools、engine/scheduler）负责契约、阶段门与状态机，
  这些是 CrewAI 不提供的确定性机制，不重复造轮子也不外包出去。
真实内容生产由 IDE 模型按 skill 执行，本层只做装配与自检。
"""
