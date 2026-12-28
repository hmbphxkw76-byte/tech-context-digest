## 总原则：agent 主导（硬性约束，适用于任何 Agent 平台）

本仓库由 agent 主导开发与维护：需求解析、采集、核验、分析、写作、评审、发布均由 `engine/agents/` 的 agent 运行时承担；人只在大方向、发布与不可逆动作上把关。

## 规范分层（硬性约束，适用于任何 Agent 平台）

`AGENTS.md` 只保留**硬性约束 + 指针**；实现细节、清单、阈值与操作手册下沉到专用文档。新增规范内容遵循「新增即删旧」：每新增一层表述，同步删除等量旧表述，避免复述漂移。

## 仓库三层架构（tech-context-digest）

- **`content/` — 内容层**：六主题 `economy`（经济）/ `tech`（科技）/ `education`（教育）/ `international`（国际）/ `political`（政治）/ `society`（社会）。业务线位于 `content/<theme>/<维度段...>/`，维度顺序由 `engine/tools/layout.json` 各主题声明（`economy` 为 `<region>/<category>` 地区优先，`tech` 为 `<category>/<subcategory>/<region>`，其余主题为 `<category>/<region>`）；`region` 为可选维度，省略时直接以 category（+subcategory）段落位。
- **`engine/` — 引擎层**：跨主题能力与 agent 运行时——`templates/`、`prompts/`、`tools/`（能力库）、`fact_cards/`、`vocabulary/`、`agents/`（编排运行时）、`docs/`（唯一设计基线）。
- **`data/` — 资产层**：`raw/`（原始抓取）、`processed/<theme>/<维度段...>/`（清洗后数据）、`assets/`（图片图表）。
- **核心资产保护**：`content/**`、`data/**`、`engine/fact_cards/**`、`engine/vocabulary/**`、`engine/templates/**` 是仓库产出与参考数据，不得删除。

## 报告生产：Agent 运行时（唯一生产方式）

报告由 `engine/agents/` 的 8 个 agent 完成，不再有人工脚本流水线：

- **固定顺序**：`scope-resolver → collector → normalizer → verifier → analyst → writer → reviewer → publisher`。
- **单一事实源**：[agent-orchestration-design.md](engine/docs/agent-orchestration-design.md)（AGENT-ORCHESTRATION-DESIGN）。
- **契约 P1–P7**（`engine/agents/contracts.py`）：agent 间只传契约化产物；引用必须闭合；上层信息等级不得高于所引条目的核验上限。
- **流程控制**：`engine/agents/orchestrator.py::run_pipeline`——固定顺序、reviewer 携 findings 回退 writer（≤2 次）、前置失败即停、不产生半成品下游契约。
- **装配与 kickoff**：`engine/agents/crew.py`（CrewAI sequential）；CLI：`python -m engine.agents run --brief <path>`。
- **模型执行**：真实 kickoff 一律由 IDE 环境的模型执行——先用 `python -m engine.agents --plan <brief.json>` 生成分阶段执行单，再由 IDE 模型逐阶段产出契约并落盘（`--rehearsal` 仅用于管道演练，非生产证据）；外部 OpenAI 兼容端点仅作 IDE 通道不可用时的显式兜底。
- **LLM 端点（外部通道）**：环境变量 `CREWAI_LLM_BASE_URL` / `CREWAI_LLM_API_KEY` / `CREWAI_LLM_MODEL`；缺失即停，不静默降级。
- **产物落盘**：`runtime/agent/<run_id>/`（run_id 由 brief_hash + scope_hash 派生；幂等、字节确定性、append-only `failures.jsonl`）。

## 验证（交付前必过）

```bash
python -m engine.agents --verify                   # 聚合入口：契约 / 存储 / 工具 / 编排 / 反馈接线 / 存量产物
python -m engine.agents --verify --with-rehearsal  # 追加端到端管道演练
```

分项入口（定位问题时用）：`--selftest` / `--store-test` / `--tools-test` / `python -m engine.agents.orchestrator`。

## 能力库使用（engine/tools/）

- **渲染 / 发布**：`md2html.py`、`report_style.py`、`build_hub.py`、`build_index.py`、`archive_reports.py`、`publish_fingerprint.py`
- **采集 / 来源**：`hot-news-monitor/app/*`（抓取）、`source_normalize.py`、`verification_ledger.py` / `verification_vocab.py`、`institution_tiers.json`、`layout.json`
- **量化分析**：`market_sizing.py`、`monte_carlo.py`、`policy_multiplier.py`、`valuation.py`、`signal_synth.py`、`_quant.py`

不得为一次性任务另写平行工具；新能力并入上述模块或 `engine/agents/tools.py`。

## 报告生成规则（硬性约束，适用于任何 Agent 平台）

1. **触发词「执行xx报告」**：用户说「执行xx报告」（如「执行 AI 安全周报」）时，视为完整下达报告生成指令：①定位并读取对应类型模板与业务提示词（含 business-config 单一事实源）作为规范依据；②内容结构、章节层级、格式排版、数据呈现、术语与输出格式全维度对齐模板；③完成后逐项对照模板交叉校验后才交付。
2. **触发词「执行报告」**：未指明具体报告时等效处理；对象按上下文最近提及的报告/当前打开的业务线确定，无法确定时向用户确认一次后立即执行。

## Git 协作（个人轻量流程，适用于任何 Agent 平台）

- **直推 `main` 允许**：单人项目，`add → commit → git sync`（= `pull --rebase --autostash` 后 `push`）即可，无需 PR。
- **冲突自动解决**：`rerere` 已启用——重复冲突按历史解法自动重放并自动暂存；复杂冲突用 zdiff3 标记手工裁定。
- **数据完整**：服务端仍禁止 force-push 与删除 `main`；大改动 / 批量删除前先打 tag（如 `pre-<说明>-<日期>`）或建备份分支。
- **可选协作模式**：多 agent 并行或大改造时仍可用 `task/<slug>-<session8>` 分支 + `python engine/tools/repo_sync.py`（run / push / pr / branch 等子命令），完成后 merge 回 main；轻量开关用 `git config techctx.lightweight true`（不开则恢复完整守卫）。
- **不可逆操作**（删文件、force-push、修改共享状态）执行前必须取得确认（见下方 PCE）。

<!-- BEGIN agent-rules managed -->
## 输入润色与确认门禁（PCE，硬性约束，适用于任何 Agent 平台）

**唯一事实源**：用户级全局交互规则（`agent-rules` 仓库的 `global-interaction-rule.md`）；本节为其在仓库内的受管镜像，内容须一致。

- **触发**：任务型输入——要求 Agent 执行动作（写码 / 改文件 / 跑命令 / 生成报告 / 调研 / 提交 / 推送等）。
- **不触发**：纯提问、确认、补充信息、闲聊、`/主线` 等命令，以及以疑问号（？/?）结尾的疑问句（直接回答）。
- **强制触发**：不可逆或影响共享状态的操作（push、删文件、改 main、发外部消息）——即使用户语气随意。
- **四步（顺序固定，不可跳过）**：① 润色——不先执行，补足目标 / 背景 / 约束 / 期望输出，保持原意；② 展示——完整展示润色稿；③ 确认——暂停等待用户明确确认或修改；④ 执行——仅按最终确认稿连续推进，不自行扩展、不改写。
<!-- END agent-rules managed -->
