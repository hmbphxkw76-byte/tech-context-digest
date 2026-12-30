---
name: verify-tech-context-digest
description: 驱动 tech-context-digest 平台真实流程并证明其行为，适用于「本次 run 真的过了门」「门禁在生产路径成立」「续跑是否真的复用验收」这类需要运行证据的场景。当用户要求验证平台、跑端到端、复现 G2 拦截、或怀疑某次 run 没真正过门时使用。
---

# verify-tech-context-digest

本技能的**唯一事实源已入库**：`engine/verification/SKILL.md`（含 `scripts/drive_e2e.py` 与 `features/` 功能地图）。

接到验证类任务时，读取并遵循仓库那份文件；本入口刻意不重复维护内容，避免双份漂移。

**存放约定**：项目级技能统一放 `.planning/skills/`（入库、跨 IDE）；不建 IDE 专属目录副本。
