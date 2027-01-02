# 平台治理评审与必治闭环（2027-01-02）

> 触发：用户唤醒词「必治，审计→自动修复到完成」。方法对齐 `engine/docs/agent-skills/platform-governance-review.md` 五步与 `AGENTS.md` 治理表。
> 口径：全程只读取证 → 台账登记 → 修复 → 机器校验 → 落盘；不改 `content/**` 既有发布物、不动 `data/**` 快照与历史审计。

## 1. 起飞前检查

| 项 | 结果 |
|---|---|
| `git status --porcelain` | 评审开始时工作区干净；`HEAD=4af3daf` |
| `python -m engine verify`（基线） | **EXIT 0**，29 项自检 + 15 项状态检查全通过 |
| 台账只读解析 | `phase=done, round=0, cycles=6, max_cycles=6, last_verify=ok`，无未闭项，`next_action=converged` |

十维度比对结论：契约 C0–C8、G1–G5、定级重算、引用与呈现、CrewAI 约束、LLM 通道、验证资产、主题零代码、内容层与数据——**主体已核验且门禁背书充分**；本轮缺口集中在「来源类型上限未接线」与「骨架注册表自身合宪性未校验」两处机制层。

## 2. 硬性阻塞与人工裁定

- **R1′ 触发**：`cycles=6 == max_cycles=6`，无任何合规开新周期入口。
- **R3 触发**：上一周期已 `done`，本轮审计出现新 gap。
- 人工裁定（用户回复「A」）：授权将 `CYCLE_LIMIT` 由 6 上调至 8，并判定本轮差距为**审计新发现、非上周期修复引入**，授权登记并修复。
- 处置：经 `reset_session`（人工续跑入口，history 留痕）→ `begin_round` → `record_audit` → `record_fix_many` → `record_verify(True)` → `done`。

常量同步点（修正：主 TLA 模型不含跨周期维，仅代码与台账两处）：
`engine/tools/governance.py::CYCLE_LIMIT`、`engine/verification/governance_model.py::CYCLE_LIMIT`、台账 `max_cycles`、`rebuild-blueprint.md` §21 R1′ 行。

## 3. 本轮差距清单（全部入账，台账可查）

| gap_id | 级别 | 处置 | 证据 |
|---|---|---|---|
| `engine:gates:source-ceiling-unwired` | P0 | **closed** | G2 此前只判域允许性，`source_match.CEILING` 无 gates/contracts 消费者；实证 `unkan.or.jp`(industry)、`jpf.go.jp`(organization) 曾以 `official_verified` 记录。修复：G2 对带明确 type 的裁决校验上限（全局/冲突裁定不作越权推断），新增 industry/media 越级反例 |
| `engine:skeleton:registry-not-conformance-checked` | P1 | **closed** | `skeleton.problems` 只比对「C6 ↔ 注册表」，不校验注册表本身；economy/technology 缺 `common_required_sections` 与三节。修复：新增 `registry_problems`（变体级 `required_sections` 覆盖主题级 common，子串匹配兼容编号前缀）；economy/technology 补声明与三节；japan decision-hub 两变体声明类型专属必选节；`baseline.md` 补三节 |
| `engine:contracts:third-party-response-unvalidated` | P2 | **closed** | `AnalysisUnit.validate` 只强制 `counterevidence`；`third_party_response` 声明必填却无机器判据。修复：补非空校验 |
| `engine:verify:e2e-skip-env` | P3 | **closed** | `VERIFY_SKIP_E2E=1` 可静默跳过端到端回归。修复：移除旁路，e2e 为必过项 |
| `engine:gates:anchor-length-not-gated` | P2 | **accepted_boundary**（冻结） | G2 仅要求 anchor 非空，长度 <24 仅 W2 计数。硬拦将波及全部夹具与既有 live 证据（现计 W2 1 条），须专项设计阈值口径并同步订正样本/历史数据；依 R4 转接受边界，下周期专项处理 |

## 4. 变更清单（本轮实际改动）

- `engine/tools/gates.py`：import `source_match`；G2 增来源类型上限校验；self_test 增两例越级反例、修正媒体源用例为「上限内放行」。
- `engine/tools/skeleton.py`：`DEFAULT_COMMON`、`registry_problems`（变体级覆盖 + 子串匹配）、`load_structure` 合宪性拦截、self_test 8 组。
- `engine/tools/contracts.py`：`AnalysisUnit.validate` 增 `third_party_response` 非空。
- `engine/verify.py`：删除 `VERIFY_SKIP_E2E` 旁路。
- `engine/tools/governance.py`、`engine/verification/governance_model.py`：`CYCLE_LIMIT` 6→8 并留痕。
- `engine/run_log/governance_gaps.json`：`max_cycles` 6→8；新开周期与 5 条 gap 入账（4 修 1 冻结）。
- `themes/economy/report_structures.yaml`、`themes/technology/report_structures.yaml`、`themes/japan/report_structures.yaml`：补必选节与变体级覆盖。
- `engine/templates/baseline.md`：补跨主题必选三节。
- `engine/verification/scripts/drive_e2e.py`：economy 夹具备注断言同步为新 8 节骨架。
- `engine/docs/rebuild-blueprint.md`：§21 R1′ 数值同步为 8。

## 5. 过程证据（原文要点）

- 修复第 1 轮 `verify`：`gates` FAIL（原媒体用例语义越级）、`skeleton`/`run_products` FAIL（japan decision-hub 缺「信息差与未核验清单」）、`e2e_regression` FAIL。逐项定位后修复。
- 修复第 2 轮 `verify`：`gates` 通过、doctor 通过；`skeleton` 仅剩 decision-hub 缺「参考来源清单」（子串匹配问题）。
- 修复第 3 轮 `verify`：**全部通过**（含 `e2e_regression modes=4`、`skeleton 8 组`、`gov_ledger`、TLC 正反例）。
- 台账迁移实录：`after fixes: phase=verify round=4 cycles=7` → `after verify: phase=done round=4 last_verify=ok open=[]`，`next_action=converged`。

## 6. 蓝图自身可疑处（本轮一并澄清）

1. §5.3「跨主题必选节」被 decision-hub 类型以「暴露的缺失清单／参考来源清单」具化，与字面三节并非逐字相同——已在注册表层引入**变体级必选节覆盖**并留注释，而非强行统一字面。
2. `drive_e2e.payloads()` 曾硬编码 economy 5 节骨架断言（资产漂移），已同步为注册表派生的 8 节。

## 7. 待核实 / 下周期候选（**未入账**，仅计划）

以下为本轮审计识别但受限于单周期 8 步预算或需专项设计的项，**不是本轮台账条目**，避免「报告 gap 无台账对应」：

- `engine:contracts:metric-caliber-unproduced`：`metric_id`/`caliber_key` 无生产链，§8.3 自动冲突检测易休眠；机器强制困难，需先定「是否保留自动比较」的设计口径。
- `engine:registry:tier-self-declared-no-gate`：registry tier 自报无门禁，`independence` F2 以 registry 为白名单源存在循环放行。
- `engine:evidence-audit:runtime-not-persisted`：`runtime/` 不入库致历史 W7/W5 审计不可复现（现网仅复验 1 个 run）。
- `engine:runner:manual-checklist-unbound`：G4「人工清单留痕完成」未作为门条件，未绑定 run。
- `engine:scheduler:budget-unenforced`：§13.4 单元预算上限无数值。
- `docs:policy:cn-source-verbiage-conflict`：collector「禁止 .cn」与 `source_policy.json` 裁定的 `lead_only/allow_official_only` 措辞冲突，`check_themes` 不校验该裁定表。

## 8. 收敛证据

- 步数：`record_fix_many` 4 步 → `round=4`（上限 8）；`record_verify(True)` 一次性收敛。
- 跨周期：`cycles=7`（上限 8），余量 1。
- 终态：`phase=done, last_verify=ok, regressed=false, open=[]`。
- 收尾 `python -m engine verify`：**全部通过**（见 §5）。

> 本报告中的每条已入账 gap 均可在 `engine/run_log/governance_gaps.json` 找到对应条目；§7 为未入账候选，已在文中显式区分。
