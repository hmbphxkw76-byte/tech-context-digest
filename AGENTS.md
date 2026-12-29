## 总原则：agent 主导（硬性约束，适用于任何 Agent 平台）

本仓库由 agent 主导开发与维护：采集、筛选、整理、核验、分析、写作、呈现、评审、发布由 `engine/skills/` 的七能力单元与调度器承担；人只在大方向、发布与不可逆动作上把关。

## 规范分层（硬性约束，适用于任何 Agent 平台）

`AGENTS.md` 只保留**硬性约束 + 指针**；实现细节、清单、阈值与操作手册下沉到专用文档。新增规范内容遵循「新增即删旧」：每新增一层表述，同步删除等量旧表述，避免复述漂移。

## 平台分层（tech-context-digest）

- **`themes/` — 主题适配层**：每主题一份 `profile.json`（来源域、指标字典、节拍、模板、决策规则）与 `methods.yaml`（方法论包）。新增主题零代码。
- **`content/` — 内容层**：报告与决策件（md/html），路径规范见 [rebuild-blueprint.md](engine/docs/rebuild-blueprint.md) §14。
- **`engine/` — 引擎层**：`skills/`（七能力单元）、`tools/`（契约、门禁、来源政策、指纹与台账）、`scheduler/`（编排·状态机·归档·穷举）、`verification/`（运行验证资产）、`templates/`、`docs/`（唯一设计基线）。
- **`data/` — 资产层**：`raw/`（快照）、`processed/`（证据台账）。
- **运行期**：`runtime/` 不入库；回执哈希入库 `engine/run_log/`。
- **核心资产保护**：`content/**`、`data/**`、`engine/fact_cards/**`、`engine/vocabulary/**`、`engine/templates/**` 是仓库产出与参考数据，不得删除。

## 平台生产（唯一生产方式）

信息收集、分析、决策支撑由七能力单元串行完成，人工脚本流水线已废弃：

- **七单元**：`collector → screener → organizer → verifier → analyst → author → presenter`，各自是 `engine/skills/<unit>/SKILL.md` 标准技能。**agent 框架层为 CrewAI**（`engine/agents/`：角色、工具、顺序 crew）；机器评审是调度器内建步骤，作者不得自审签发。
- **单一事实源**：[rebuild-blueprint.md](engine/docs/rebuild-blueprint.md)（平台架构蓝图 v3.2）。
- **契约 C0–C8**：Brief → RawItems → Candidates → Intake → Evidence → Analysis → Draft → Deck → Receipt。正文逐句带 refs 与 locator；引用必须闭合；结论等级不得高于所引证据最低秩；呈现句逐字取自草稿。
- **阶段门 G1–G5**：任一未过即停。G2 为硬通道，未通过官方校验的信息不得进入分析与报告；G5 拦截越界呈现句与未上屏的决策件。
- **定级重算**：门禁按 `level_basis` 重算信息等级并与自报比对，不一致即失败；单一来源封顶 `single_source`。
- **执行**：IDE 模型按执行单加载对应 skill 产出契约；`state.json` 续跑，重试写入新 attempt，不覆盖已验收契约。
- **LLM 通道**：七单元一律用 IDE 模型（子代理/Task）执行；不使用外部 `CREWAI_LLM_*` 端点；IDE 模型不可用即停，不静默降级。**禁止擅自改造 CrewAI**（不改 engine/agents 装配、不注入 `llm=`、不加提供器绕过子代理路径）；crew 装配仅作自检/演示。

## 验证（交付前必过）

门禁清单见 [rebuild-blueprint.md](engine/docs/rebuild-blueprint.md) §12：契约 schema、引用闭合、无 ref 句子、呈现句逐字命中草稿、等级重算一致、等级上限、白名单交叉、独立性、快照完备、台账链、语义插件、内容层存在性、指纹、阶段门状态合法。

```bash
python -m engine verify          # 聚合门禁（兼容顶层 --verify）
```

该命令为新体系门禁入口；提交钩子 `.githooks/pre-commit` 调用同一命令。

**运行验证资产**：[engine/verification/SKILL.md](engine/verification/SKILL.md)＋`scripts/drive_e2e.py`（8 个 mode，覆盖放行／拦截／续跑／血缘／畸形）与 `features/` 功能地图；形式化规格见 [Pipeline.tla](engine/docs/Pipeline.tla)，不变量穷举与 TLC 背书（`engine/verification/tlc.py`，门禁项 `formal_tlc`）已在门禁内；工程方法论见 [engineering-runbook.md](engine/docs/engineering-runbook.md)。

## 能力与工具

- **能力**：`engine/skills/<unit>/SKILL.md`（可选 `scripts/`），七单元与新增单元都在此扩展。
- **工具**：`engine/tools/` 下的契约、门禁、来源政策、指纹与台账模块。
- **主题**：`themes/<theme>/profile.json` 与 `methods.yaml`，不得把主题知识写进能力层。

不得为一次性任务另写平行 skill 或工具；新能力并入对应单元 skill；跨单元的验证能力统一放 `engine/verification/`（不属七单元）。

## 治理评审（硬性约束，适用于任何 Agent 平台）

**唤醒词「平台治理评审」**（同义：治理评审／方案执行对齐评估／执行治理评审）：评估方案（本文件＋蓝图）与实际执行的符合度。方法唯一事实源见 [platform-governance-review.md](engine/docs/agent-skills/platform-governance-review.md)（五步：取证 → 跑门禁与 e2e → 十维比对 → 四级结论 → 落盘复核）；`.cursor/`、`.claude/`、`.meituan-catpaw/` 下同名技能均为薄指针，不得各维护副本。

## 报告生成规则（硬性约束，适用于任何 Agent 平台）

1. **触发词「执行xx报告」**：用户说「执行xx报告」（如「执行 AI 安全周报」）时，视为完整下达报告生成指令：①定位并读取对应类型模板与业务提示词（含 business-config 单一事实源）作为规范依据；②内容结构、章节层级、格式排版、数据呈现、术语与输出格式全维度对齐模板；③完成后逐项对照模板交叉校验后才交付。
2. **触发词「执行报告」**：未指明具体报告时等效处理；对象按上下文最近提及的报告/当前打开的业务线确定，无法确定时向用户确认一次后立即执行。

## Git 协作（个人轻量流程，适用于任何 Agent 平台）

- **唯一同步入口 `git sync`**：`.githooks/sync` 固定「fetch → 备份 → 变基 origin/main → 门禁 → 推分支 → 集成远端 main（带重试）」；操作手册见 [git-collab.md](engine/docs/git-collab.md)。直推 `main` 允许，无需 PR。
- **并发会话隔离**：每个会话在独立 git worktree 与分支（`.worktrees/` 不入库）工作，主工作区留 `main` 只作集成；只 `git add` 自己改动的路径，禁用 `git add .`。
- **冲突**：`rerere` 自动重放历史解法并自动暂存；新冲突用 zdiff3 手工裁定，`git rebase --abort` 可全量回退，禁止覆盖或回退他人提交。
- **数据完整**：变基前自动备份到 `refs/sync-backup/<branch>/<时间戳>`；服务端禁 force-push 与删除 `main`，本地禁用 `--force` / `reset --hard`。共享热点：`engine/run_log/ledger.jsonl` 用 `engine/tools/ledger_merge.py` 缝合；`data/processed/**`、`content/**`、`engine/fact_cards|vocabulary/**` 按主题目录分片，禁止整目录覆写。
- **门禁**：`.githooks/pre-commit` 与 `.githooks/pre-push` 均执行 `python -m engine verify`，非 0 阻断。
- **不可逆操作**（删文件、force-push、修改共享状态）执行前必须取得确认（见下方 PCE）。

<!-- BEGIN agent-rules managed -->
## 输入润色与确认门禁（PCE，硬性约束，适用于任何 Agent 平台）

**唯一事实源**：用户级全局交互规则（`agent-rules` 仓库的 `global-interaction-rule.md`）；本节为其在仓库内的受管镜像，内容须一致。

- **触发**：任务型输入——要求 Agent 执行动作（写码 / 改文件 / 跑命令 / 生成报告 / 调研 / 提交 / 推送等）。
- **不触发**：纯提问、确认、补充信息、闲聊、凡以 `/` 开头的输入（含 `/，` 等带标点变体，一律按命令处理），以及以疑问号（？/?）结尾的疑问句（直接回答）。
- **强制触发**：不可逆或影响共享状态的操作（push、删文件、改 main、发外部消息）——即使用户语气随意。
- **四步（顺序固定，不可跳过）**：① 润色——不先执行，补足目标 / 背景 / 约束 / 期望输出，保持原意；② 展示——完整展示润色稿；③ 确认——暂停等待用户明确确认或修改；④ 执行——仅按最终确认稿连续推进，不自行扩展、不改写。
<!-- END agent-rules managed -->
