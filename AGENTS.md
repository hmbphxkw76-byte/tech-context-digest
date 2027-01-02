## 总原则（硬性约束，适用于任何 Agent 平台）

**首要原则**：本项目以高质量信息决策标准为纲，对齐信息理论与行业最佳实践规范，自动决策、择优执行，尽量减少人工干预；除非涉及项目架构的变更或优化，此类须人工逐一确认后方可执行。

采集→筛选→整理→核验→分析→写作→呈现→发布由 `engine/skills/` 七能力单元与调度器承担；人只在大方向、发布与不可逆动作上把关。
本文件只留**硬性约束 + 指针**，实现细节下沉专用文档；新增表述须同步删除等量旧表述（新增即删旧）。

## 结构与归属

- `themes/<theme>/`：`profile.json`（来源域/指标/节拍/模板/决策）＋ `methods.yaml`；新增主题零代码。
- `content/`：发布物为 HTML（报告与决策件）；md 仅用于说明／人工清单／runtime 留档，不维护 md/html 双份。路径规范见 [rebuild-blueprint.md](engine/docs/rebuild-blueprint.md) §14。
- `data/`：`raw/` 快照、`processed/` 证据台账；`runtime/` 不入库，回执哈希入 `engine/run_log/`。
- `engine/`：`skills/<unit>/SKILL.md`（七单元能力，可选 `scripts/`）、`tools/`（契约·门禁·政策·指纹·台账）、`scheduler/`、`verification/`、`templates/`、`docs/`（唯一设计基线）。
- `.planning/skills/`：项目级技能（入库、跨 IDE）。
- 归属：能力只在 `engine/skills/<unit>/`，工具只在 `engine/tools/`，主题知识只在 `themes/`；不得另写平行 skill/工具，跨单元验证能力归 `engine/verification/`。
- **核心资产保护**：`content/**`、`data/**`、`engine/templates/**` 与 `engine/run_log/` 下 `ledger.jsonl`、`governance_gaps.json`、`audit_basis.json` 不得删除或删空；`engine/fact_cards/**`、`engine/vocabulary/**` 已于 v3.1 平台化重建移除，若日后重建则重新受保。由 `python -m engine verify` 的 `protected_assets` 项机器拦截，不再仅靠文字约束。

## 生产方式（唯一）

- 七单元串行 `collector → screener → organizer → verifier → analyst → author → presenter`，各自 `engine/skills/<unit>/SKILL.md`；机器评审为调度器内建步骤，**作者不得自审签发**。CrewAI（`engine/agents/`）仅作装配与自检。内容层发布物一律七单元自产，**不依赖、不汇聚任何外部 repo**（含历史档案）；报告骨架按 `engine/docs/rebuild-blueprint.md` §5.3 的类型模板固化。
- 契约 C0–C8、阶段门 G1–G5 的字段与判定：[rebuild-blueprint.md](engine/docs/rebuild-blueprint.md) §6/§7/§12 ＋ `engine/tools/{contracts,gates}.py`；任一未过即停，**G2 为硬通道**。定级由 `level_basis` 经 `contracts.recompute_level` 重算并受上限约束。
- 续跑/重试走 `state.json`，重试写新 attempt，不覆盖已验收契约。
- **LLM 通道**：一律 IDE 模型（子代理/Task），不用外部 `CREWAI_LLM_*`，不可用即停不降级。**禁止改造 CrewAI**：不改 `engine/agents/` 装配、不注入 `llm=`、不加提供器绕过子代理。

## 验证（交付前必过）

```bash
python -m engine verify
```

门禁项见 [rebuild-blueprint.md](engine/docs/rebuild-blueprint.md) §12；`.githooks/pre-commit` 与 `pre-push` 同命令非 0 阻断。运行验证资产：[verification/SKILL.md](engine/verification/SKILL.md)（含 `scripts/drive_e2e.py`、`features/`）、[Pipeline.tla](engine/docs/Pipeline.tla)、[engineering-runbook.md](engine/docs/engineering-runbook.md)。

## 治理评审与闭环（硬性约束）

| 唤醒词 | 同义 | 作用 | 入口 |
|---|---|---|---|
| 平台治理评审 | 治理评审／方案执行对齐评估／执行治理评审 | 只跑审计段 | [platform-governance-review.md](engine/docs/agent-skills/platform-governance-review.md) |
| 必治 | 平台治理闭环／治理闭环／审计优化闭环／架构治理闭环／治理评审闭环 | 一次触发：审计 → **自动修复到完成** → 举证（`platform-governance` → `tcd-engineering` → `verify-tech-context-digest`），收尾 `python -m engine verify`；仅 PCE 强制点暂停 | `.planning/skills/tcd-dispatch/` |
| 必清 | — | 保障数据完整、不影响并发会话，完成提交／合并／推送；收尾给本会话可否安全关闭的确切结论 | `.planning/skills/git-closeout/` |

- 新增唤醒词只在上表加一行：一词一义、彼此并行，不互相触发、不混用。
- **必治有界收敛**：单周期自动推进 ≤8 步（每次修复/失败校验各耗 1 步；无未闭 gap 却仍不绿同样计费）、同一 gap 累计复现满 2 次即升级人工、**仅机器门禁由绿转红才算回归**（审计首次发现的新 gap 按既有欠账自动修）、接受边界与已升级项冻结（仅可显式 `reopen_gap`）、跨周期次数受 `CYCLE_LIMIT` 约束（防「升级→重置」套娃）、重置仅终态可用；**审计面为闭集**（`engine/run_log/audit_basis.json` 登记维度与检查项，gap 须绑定 `check_id`），`basis_version` 未变时 `done` 即终态、**自动续跑被拒**；重开仅限显式出口——扩大基线（架构变更）或人工显式授权（如「必治」复核，留痕）（R1–R5）；台账 `engine/run_log/governance_gaps.json`，判定器 `engine/tools/governance.py`，规格 [Governance.tla](engine/docs/Governance.tla)（基线 blueprint §21）。
- 动 `engine/`、`content/**`、`data/**` 前先展示变更清单取确认。
- 项目级技能统一放 `.planning/skills/`（入库、跨 IDE），不建 IDE 专属目录、不维护副本。

## 报告生成规则（硬性约束）

- **「执行xx报告」**：读对应模板与业务提示词（business-config 为单一事实源），结构/排版/数据/术语对齐模板后交付。
- **「执行报告」**：对象按上下文最近报告/当前业务线确定，无法确定时确认一次后立即执行。

## Git 协作（硬性约束）

- 唯一同步入口 `git sync`（`.githooks/sync`），手册见 [git-collab.md](engine/docs/git-collab.md)；直推 `main` 允许，无需 PR。
- 并发会话用独立 worktree 与分支（`.worktrees/` 不入库）；**只 `git add` 自己改动的路径，禁用 `git add .`**。
- 红线：禁 `--force` / `reset --hard` / 删除 `main` / 覆盖或回退他人提交；共享热点 `engine/run_log/ledger.jsonl` 用 `ledger_merge.py` 缝合，分片目录禁止整目录覆写。
- 不可逆操作（删文件、force-push、改共享状态）执行前取得确认（见 PCE）。

<!-- BEGIN agent-rules managed -->
## 输入润色与确认门禁（PCE，硬性约束，适用于任何 Agent 平台）

**唯一事实源**：用户级全局交互规则（`agent-rules` 仓库的 `global-interaction-rule.md`）；本节为其在仓库内的受管镜像，内容须一致。

- **触发**：任务型输入——要求 Agent 执行动作（写码 / 改文件 / 跑命令 / 生成报告 / 调研 / 提交 / 推送等）。
- **不触发**：纯提问、确认、补充信息、闲聊、凡以 `/` 开头或由技能标签调起的输入（含 `/，` 等带标点变体，一律按命令处理），以及以疑问号（？/?）结尾的疑问句（直接回答）。
- **强制触发**：不可逆或影响共享状态的操作（push、删文件、改 main、发外部消息）——即使用户语气随意。
- **四步（顺序固定，不可跳过）**：① 润色——不先执行，补足目标 / 背景 / 约束 / 期望输出，保持原意；② 展示——完整展示润色稿；③ 确认——暂停等待用户明确确认或修改；④ 执行——仅按最终确认稿连续推进，不自行扩展、不改写。
<!-- END agent-rules managed -->
