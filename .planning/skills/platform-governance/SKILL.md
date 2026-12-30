---
name: platform-governance
description: 平台治理评审（唤醒词：平台治理评审 / 治理评审 / 方案执行对齐评估 / 执行治理评审）。评估 tech-context-digest 的方案与实际执行是否一致，产出带证据分级的差距报告。跨 IDE 通用，不依赖任何客户端专属机制。
---

# 平台治理评审（platform-governance）

**方法本体唯一事实源**：`engine/docs/agent-skills/platform-governance-review.md`（相对仓库根目录）。

请先读该文件，然后严格按其中的五步方法执行：取证（只读）→ 跑真实门禁与 e2e → 十维度逐条比对 → 四级分级结论 → 落盘报告并交叉校验。

> **治理唤醒词「必治」**（同义：平台治理闭环／治理闭环／审计优化闭环／架构治理闭环／治理评审闭环）由
> `.planning/skills/tcd-dispatch/` 接管：一次触发即串行 审计（本技能）→ 优化（tcd-engineering）→
> 举证（verify-tech-context-digest）。只说本技能的唤醒词则只跑审计段。
> 与并列的 **必清**（`.planning/skills/git-closeout/`，管提交/推送/关闭判定）互不触发。

本文件只是路由入口，不重复方法内容；如与本体有差异，一律以本体为准。本体改动只改
`engine/docs/agent-skills/platform-governance-review.md`，不要在入口维护副本。

**存放约定**：项目级技能统一放 `.planning/skills/`（入库、跨 IDE）；不建 `.claude/`、`.cursor/`、
`.meituan-catpaw/` 等 IDE 专属目录。
