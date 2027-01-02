# 必治三连闭环留痕报告（2027-01-02-e）

> 触发：用户「必治循环执行 3 次，确保完全对齐治理框架」。
> 方法：`.planning/skills/tcd-dispatch/` 闭环模式（审计 → 优化 → 举证 → 收尾），每周期受 R1–R4 约束。
> 前置报告：[governance-review-2027-01-02-d.md](governance-review-2027-01-02-d.md)（第 10 周期审计全文与十维度结论）。

## 1. 三周期总览

| 周期 | 目标 | 关键动作 | 结果 |
|---|---|---|---|
| #10（cycles 9→11） | 审计发现的 5 项偏差闭环 | 入账 5 gap → R3 人工裁定（用户选项 A）→ 升级载体/重置/重开 → 批量修复 5 项（round=5/8）→ 校验 | `done`，5 gap 全 closed |
| #11（cycles 12→13） | 结构性边界登记收束 | 入账 2 项接受边界 → R3 再次触发 → 人工路径解锁 → 边界转终态 → 复审计校验（round=0） | `done`，B1 escalated / B2 accepted_boundary |
| #12（cycles 14） | 修复后复核 | 独立抽样证据（block/theme japan rc=0、verify 全绿、数据层零污染）→ 无新 gap → 校验 | `done`，未闭 0 |

**终态**：`phase=done, round=0, cycles=14/15, last_verify=ok`；`python -m engine verify` 全绿；台账「未闭 0／总计 40」。

## 2. 修复清单（5 项，均经 `record_fix` 计费并复验）

| gap_id | 级别 | 修复内容与证据 |
|---|---|---|
| `engine:contracts:locator-missing-not-capped` | P1 | `recompute_level` 增 locator 封顶（§6.1:206）：缺 locator 即最高 `single_source`；`contracts.self_test` 补 3 组正反例（有 locator→multi_confirmed；无 locator 双源→single_source；official 缺 locator→single_source） |
| `engine:verification:synthetic-runs-write-production-registry` | P2 | 新增 `retrieval.is_synthetic_run()`（前缀 `verify-`）；`runner._issue_tickets` 与 `evidence_audit.archive_run_inputs` 各加守卫。**行为实测**：跑 `block`/`theme economy`/`gap` 后 `git status` 中 registry 与 `evidence_audit_inputs` 零变化（修复前会新增 `economy/uae/dubai#5` 与 `verify-e2e.json`） |
| `docs:blueprint:c2c5-field-list-drift` | P2 | 蓝图 §6 表 C2 补 `info_gain`、C5 补 `third_party_response`（对齐 `contracts.py:136/196/209-210`） |
| `engine:verification:blueprint-parity-one-way` | P3 | `blueprint_parity.problems()` 增反向闭合（表内未登记类型即报）；顺带修正 `_table_first_cells` 分隔行解析（`|---|` 误当单元格）；`self_test` 增补第七类反例 |
| `engine:verification:drive-e2e-usage-docstring-drift` | P3 | `drive_e2e` 用法/判据补 `lineage`、`crash`（与 `MODES` 一致） |

## 3. 结构性边界（R4 终态，不入自动修复流）

| gap_id | 终态 | 理由 |
|---|---|---|
| `engine:formal:tlc-behavior-gap` | escalated | TLC 只验规格与常量、不验代码行为；`retrieval_tickets` 未纳入状态向量已由 `design-rationale.md:124` 登记待办 |
| `engine:contracts:independence-triage-unverifiable` | accepted_boundary | §8.3 独立性三判机器化需 C4 schema 增逐源明细，属架构级变更 |

观察项（不立项，备查）：角标反向未拦（文献表孤立条目）、`content/**/baseline.md` 与 §14 表面张力（由 content_render 门禁吸收）、主题字面量残留于 `build_summary.py:40/75` 与 `verify.py:540` 回归枚举（非生产路径限制）。

## 4. 架构常量变更留痕（人工裁定授权）

`CYCLE_LIMIT`：10 → 13（用户选项 A）→ 15（用户选项 A 延续，R3 双触发多耗 2 格 reset，预留 1 格余量）。三处同步：`engine/tools/governance.py`、`engine/verification/governance_model.py`、台账 `max_cycles`；`conformance_probe` 四方对账（常量↔模型↔cfg↔台账）每次修改后实测通过。

## 5. 运行证据（末次实测）

- `python -m engine verify`：`== 全部通过 ==`（含 governance/gov_model/gov_formal/gov_ledger/blueprint_parity/e2e_regression）。
- `drive_e2e`：doctor/happy/resume/tamper/lineage/crash/block/gap（四子场景）/theme economy/technology/japan 全 `rc=0`。
- 台账 `ledger.jsonl`：稳定 280 行（夹具零残留）；合成 run 不再写生产登记簿/归档。
- 工作区：仅本报告与 -d 报告为新增；代码改动 9 个文件（清单见下）。

## 6. 本会话变更清单

**代码**：`engine/tools/{contracts,retrieval,governance,evidence_audit}.py`、`engine/scheduler/runner.py`、`engine/verification/{blueprint_parity,governance_model}.py`、`engine/verification/scripts/drive_e2e.py`
**文档/配置**：`engine/docs/rebuild-blueprint.md`（§6 表）、`engine/run_log/governance_gaps.json`（台账+max_cycles）、新增 `engine/docs/governance-review-2027-01-02-{d,e}.md`

> 未提交、未推送（提交/推送另需授权，收口走「必清」）。
