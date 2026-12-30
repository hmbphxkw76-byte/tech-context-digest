# .planning

项目级、IDE 无关的技能与规划资产唯一存放处。

本目录**入库**，随仓库分发，不依赖任何客户端（妙手 / Cursor / Claude Code）的专属机制。
IDE 专属目录（`.claude/`、`.cursor/`、`.meituan-catpaw/`）不建、不维护副本。

## 技能索引

| 技能 | 作用 | 入口 |
|---|---|---|
| `skills/tcd-dispatch/` | 任务总路由：自动装配单元技能、脚本与阶段门 | 任意任务型请求 |
| `skills/platform-governance/` | 平台治理评审（唤醒词：平台治理评审 等） | 读 `engine/docs/agent-skills/platform-governance-review.md` |
| `skills/verify-tech-context-digest/` | 驱动平台真实流程并举证 | 读 `engine/verification/SKILL.md` |
| `skills/tcd-engineering/` | 工程治理装配：架构→实施→评审→验证 | 架构/改码/评审类请求 |
| `skills/git-closeout/` | 必清：提交/合并/推送 + 会话关闭判定 | 同步/收口类请求 |

## 使用

技能是**提示词包**：由 agent 按需读取并遵循，不是常驻服务。
接到任务时先读 `skills/tcd-dispatch/SKILL.md`，由它决定装配哪条链路。

## 两个并列唤醒词

- **必治**（同义：平台治理闭环／治理闭环／审计优化闭环／架构治理闭环／治理评审闭环）：
  由 `tcd-dispatch` 一次触发，串行 **审计 → 自动修复到完成 → 举证**（`platform-governance` →
  `tcd-engineering` → `verify-tech-context-digest`），对齐最佳实践与高质量信息决策标准自动择优执行；
  仅在 PCE 强制点（不可逆/共享状态）暂停。提交与推送归 **必清**。
- **必清**（`skills/git-closeout/`）：保障数据完整、不影响并发会话，完成提交/合并/推送，
  并给出本会话可否安全关闭的确切结论。

两者**完全并行**：说必治不做同步，说必清不进审计；不互相触发、不混用。

## 边界

- 能力层唯一事实源仍是 `engine/skills/<unit>/SKILL.md`；本目录只做路由、装配与入口指针。
- 主题知识只在 `themes/`，不写入本目录。
- 改动引擎代码、`content/**`、`data/**`、`engine/templates/**` 前须取得确认。
