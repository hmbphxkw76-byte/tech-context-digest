---
name: tcd-dispatch
description: tech-context-digest 任务总路由。接到「执行报告／跑一期／采集／筛选／整理／核验／分析／写作／呈现／验证平台／治理评审」等请求时，先分类再自动装配对应单元技能、脚本与阶段门，逐阶段执行、失败即停并留痕。跨 IDE 通用，不绑定任何客户端专属机制。
---

# tcd-dispatch（任务总路由）

## 这个技能做什么

把任意任务译成一条可执行的装配链：**分类 → 选单元技能 → 选脚本/工具 → 过阶段门 → 落盘留痕**。
它**不复制能力层逻辑**，只保证「每次都用对技能、用对门禁、失败能停下」。

## 第 0 步　起飞前检查（每次必做，不可跳过）

1. `python -m engine verify` 非 0 → **停**，底座不绿时任何结论都不可信。
2. `git status --short`：出现与本次任务无关的暂存/未提交改动 → 先查清来源，**不覆盖、不代为提交**；只 `git add` 自己改动的路径，禁 `git add .`。
3. LLM 通道：只用 IDE 子代理（妙手 `Task` / `general-purpose`）。不可用即停，**不降级、不注入外部端点、不改 CrewAI 装配**。

## 路由表（先分类，再装配）

| 触发信号 | 自动装配 | 门禁 / 工具 |
|---|---|---|
| URL、域名、「采集/抓取」 | `engine/skills/collector/` + `source_match` | `policy.theme_whitelist`、`check_domain`、快照 → G1 |
| 数值、单位、「口径」 | `engine/skills/organizer/` | `caliber_map` 对齐 → G1 |
| 「筛选/去重/相关度」 | `engine/skills/screener/` | `contracts.no_gain_candidates` → G1 |
| 「核验/真实性/定级/来源可靠性」 | `engine/skills/verifier/` | 独立性三判 + `contracts.recompute_level` + EA W 规则 → **G2（硬通道）** |
| 「分析/结论/因果/反证」 | `engine/skills/analyst/` + `themes/<theme>/methods.yaml` | 假设驱动 + 因果识别策略 → G3 |
| 「写报告/执行报告」 | `engine/skills/author/` + 主题模板 | 引用闭合 + 等级上限 → G4 |
| 「呈现/HTML/PPT」 | `engine/skills/presenter/` | `render_check.py` → G5 |
| 「架构/设计」 | `.planning/skills/tcd-engineering/` → architect | 改码后必过 `verify` |
| 「实现/改码」 | tcd-engineering → implement → code-review | `tdd` + `verify` |
| 「评审」 | tcd-engineering → code-review（标准/规格双轴） | — |
| 「验证平台/过门/复现 G2」 | `.planning/skills/verify-tech-context-digest/` | 读 `engine/verification/SKILL.md` |
| 「平台治理评审」及同义唤醒词 | `.planning/skills/platform-governance/` | 读 `engine/docs/agent-skills/platform-governance-review.md` |
| 治理唤醒词「必治」及同义 | 闭环模式：platform-governance → tcd-engineering → verify-tech-context-digest | 见下节 |
| 无法归类 | **先问一次**归类（采集/分析/核验/工程/验证），确认后立即执行 | — |

> 报告类请求遵循 AGENTS.md「报告生成规则」：读对应模板与业务提示词，结构/排版/数据/术语全维度对齐模板。

## 闭环模式（一次唤醒，串行执行）

唤醒词 **必治**（同义：平台治理闭环／治理闭环／审计优化闭环／架构治理闭环／治理评审闭环）命中后，不再逐步唤醒，按序自动推进：

| 序 | 阶段 | 装配 | 产出 |
|---|---|---|---|
| 1 | 审计 | `.planning/skills/platform-governance/` | `engine/docs/governance-review-<YYYY-MM-DD>.md`（差距清单带证据分级；只就基线维度立项，其余入 backlog） |
| 2 | 优化 | `.planning/skills/tcd-engineering/` | 按差距清单**自动修复到完成**；仅在 PCE 强制点暂停 |
| 3 | 举证 | `.planning/skills/verify-tech-context-digest/` | 运行证据（`orchestrate.json` / `state.json` / 台账） |
| 4 | 收尾 | `python -m engine verify` | 回执：差距清单＋变更清单＋证据落点 |
| 5 | 关闭判定 | 核对提交/推送状态与工作区残留 | **本会话可否安全关闭的确切结论** |

- 第 2 步默认**自动实施修复**：以预注册优先级与质量门槛（`AGENTS.md` 硬约束、`rebuild-blueprint.md` 基线、`python -m engine verify`）自动决策、择优执行，直到任务全部完成。仅 **PCE 强制触发点**（删文件、force-push、改 main、发外部消息等不可逆/共享状态动作）才暂停取确认。
- 提交、推送另需确认；收口走并列的 **必清**（`.planning/skills/git-closeout/`），不在本链内。

### 收敛保证（硬性约束，防无限循环）

闭环**有界收敛**：任何不升级人工的自动运行必须在有限步内到达终态。开工前先读台账
`engine/run_log/governance_gaps.json`（缺失则建空账）与闭集审计基线
`engine/run_log/audit_basis.json`，随后受五条约束：

| 约束 | 触发 | 必须做的事 |
|---|---|---|
| R1 步数预算 | 单周期自动推进满 `ROUND_LIMIT=8` 步（每次修复 / 失败校验 / 修复前重评估各耗 1 步；**含「无未闭 gap 却仍不绿」的空转**） | 停止自动推进，`mark_escalated` 并取人工确认 |
| R1′ 跨周期上限 | 累计开新周期/重置满 `CYCLE_LIMIT` 次（当前 20） | 拒绝再开（`CycleLimitExhausted`），须人工裁定 |
| R2 重复升级 | 同一 `gap_id` **累计**复现满 2 次未闭 | 转人工裁定，不再重试同一处 |
| R3 真回归守卫 | **机器门禁出现由绿转红的项**（首次发现的新 gap 不算回归，按既有欠账在预算内自动修） | 停下取人工裁定；不得自动续修 |
| R4 终态冻结 | `accepted_boundary`／`escalated` 的 gap 再现 | 直接忽略；人工只能经 `reopen_gap` 留痕重开 |
| R5 基线终态 | `basis_version` 未变时 `done` 后**自动**再开周期/重置 | 拒绝（`ScopeUnchanged`）；显式出口：扩大基线（bump version，架构变更）或人工显式授权（如「必治」复核，`human_authorized`＋理由留痕） |

- `gap_id` 用稳定标识（`维度:对象:短 slug`），**禁止**用行号或措辞原文；否则字面漂移会伪造「新」gap，台账永远清不空；每条 gap 必须绑定审计基线已登记的 `check_id`（维度前缀须一致），未登记项入 `engine/docs/governance-backlog.md`（新增检查项＝扩基线）。
- 状态迁移一律调 `engine/tools/governance.py`（`begin_cycle/begin_round/record_audit/record_fix/record_verify/mark_escalated/mark_accepted_boundary/reopen_gap`），不得绕过台账直接改文件。
- 达 R1–R5 任一停点条件即**停手报告**，不得为求绿灯放宽判据；升级后重开须显式 `begin_cycle`/`reset_session` 并写明理由（人工确认；从 `done` 重开仅限「扩基线」或「人工显式授权」两个出口，见 R5）。
- 机器背书：`python -m engine verify` 的 `governance`/`gov_model`/`gov_formal`/`gov_ledger`；规格 `engine/docs/Governance.tla`（设计基线见 blueprint §21）。
- 收尾必须给出确切答复（三条全满足才可判「可安全关闭」）：① 本会话改动已全部提交并推送到远端；② 工作区无任何本会话的未提交/未暂存残留；③ 并发会话的改动与数据完整未受影响。任一不满足即答「不可关闭」并说明缺哪一条。

## 采集子路由（自动匹配来源可靠性）

任何采集动作先跑 `engine/tools/source_match.py`，不要凭印象选源：

1. `match(domain, theme)` → 允许性 + 机构 + `type/tier` + `priority` + **必做动作** + **可支撑上限**。
2. 按返回的 `actions` 逐条执行；抓取后写快照，`archive_hash` 入 `C1.snapshot_ref`。
3. 整个白名单的工单由 `plan_collection(theme)` 给出，按 `priority` 升序消费。
4. 命中禁用或未登记域名 → **停并记 `failures.jsonl`**，绝不静默跳过。

| type | 可支撑上限 | 关键约束 |
|---|---|---|
| official / organization | `official_verified` | 快照哈希 + anchor + locator；转引须降级 |
| media | `multi_confirmed`（独立≥2）/ `single_source` | 只作线索，标「需核实原文」，不得单独支撑官方核验 |
| industry / platform / enterprise | `single_source` | 仅行情/样本/他方反应线索，禁入事实型结论 |

## 执行协议（七单元串行）

`collector → screener → organizer → verifier → analyst → author → presenter`

- 每单元读对应 `engine/skills/<unit>/SKILL.md`，按其输入/输出契约产出；
- 产物经 `scheduler.store.save_contract` 落 `<run_id>/<attempt>/CN.vK.json`，旧版归档 `CN.vK.json`；
- 阶段门由 `gates.run_pipeline_gates` 判定；任一未过即停，写 `failures.jsonl`，不覆盖已验收契约；
- 续跑用 `state.json`：`runner.orchestrate()` 只重跑受影响阶段。

## 证据质量协议（自动装配）

- 采集期：`source_match` 的动作与上限（见上）。
- 核验期：`engine/tools/evidence_audit.py` 的 W1–W7（数字/日期无据、锚点过短、单源官方、非官方类型）；
  `W7无据` / `W5日期无据` 是硬失败，其余为薄弱项计数。
- 定级：`self_level` 必须等于 `contracts.recompute_level(level_basis)`；越界即违规。
- 详见 `engine/verification/SKILL.md` 的「证据质量协议」。

## 输出回执

每次路由结束给出：`run_id`、分类结果、装配链、各阶段状态、门禁结果、证据落点（含台账事件）。
**作者不得自审签发**：机器评审是调度器内建步骤，签发权在人。

## 禁止

平行 skill/工具；外部 LLM 与静默降级；改造 CrewAI；`git add .`、force-push、删 `main`；
把「跑过了」当证据（必须录动作与结果两样）。
