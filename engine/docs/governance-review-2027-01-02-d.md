# 平台治理评审报告（必治·第 10 周期审计 · 2027-01-02-d）

> 性质：本应是第 10 个治理周期（`cycles` 9→10）的审计产出。审计与举证已完成；**入账与修复被 R1′/R3 硬约束阻塞**，故本报告以「停手待裁定」形式交付（详见 §7）。本报告未修改台账 session，仓库保持全绿。
>
> 方法：`.planning/skills/platform-governance/` → `engine/docs/agent-skills/platform-governance-review.md` 五步法。取证全程只读；运行证据在本机实测。
> 证据分级：已核验 / 部分核验 / 推断 / 待核实。

## 1. 评估口径

- 基线：`AGENTS.md`（硬约束）＋ `engine/docs/rebuild-blueprint.md` v3.5（唯一设计基线）＋ `engine/docs/design-rationale.md`。
- 对象：契约 C0–C8、阶段门 G1–G5、定级重算、来源政策、CrewAI 装配、LLM 通道、验证资产、主题零代码、内容层与数据。
- 取证方式：3 个并行只读取证子代理（file:line 级）＋ 主线程对关键项亲自复核 ＋ 全部 e2e mode 实跑。
- 台账：`engine/run_log/governance_gaps.json`（评审开始时 `phase=done, round=3, cycles=9/10, last_verify=ok`，未闭 0／总计 33）。

## 2. 运行证据（实测）

| 证据 | 结果 |
|---|---|
| `python -m engine verify`（起飞前、收尾前各一次） | `== 全部通过 ==`，EXIT=0；含 governance/gov_model/gov_formal/gov_ledger/blueprint_parity/e2e_regression 等 |
| `python -m engine.tools.gates` | `[OK] 阶段门自检通过` rc=0 |
| `drive_e2e doctor` | rc=0（gates exit=0；脏文件数=0） |
| `happy` / `resume` / `tamper` / `lineage` / `crash` | 全 rc=0，逐阶段状态符合判据（tamper 仅 verify+analyze 重跑；lineage 血缘重跑且指纹刷新） |
| `block` | rc=0，停在 verify、`state=failed`、`failures.jsonl` 留痕（禁用域＋伪造哈希＋平级未解决冲突均被拦） |
| `gap`（签发/获批放行/未批拦截/越域拦截） | 四子场景全 PASS，工单域定向生效 |
| `theme economy` / `technology` / `japan` | 全 rc=0，八阶段全 accepted（零代码接入实证） |
| `cleanup` | 删除 12 个演示文件 |
| 台账 `ledger.jsonl` | 280 行（与基准一致，未被污染；verify 的 e2e_regression 自清生效） |
| `git status` | 干净（本轮产生的两处夹具污染已定位并清理，见 §5 G5） |

> 说明：首轮批量调用时 `theme xxx` 因 PowerShell 变量传参被当作单个参数而 rc=2，属调用方式问题；改用独立参数后全部 rc=0，非平台缺陷。

## 3. 十维度逐条结论

| # | 维度 | 结论 | 关键证据 |
|---|---|---|---|
| 1 | 契约 C0–C8 | 主体**一致**；偏差 G1 | `contracts.py:87/106/129/146/188/226/268/351/374/406`；C3 无类由 `contracts.py:431-444`＋`runner.py:61-70` 落实 |
| 2 | 阶段门 G1–G5 | **一致** | `gates.py:50/68/157/171/208/272`；未过即停 `runner.py:366-382`；G2 六条件齐备（快照/locator/anchor/冲突实算/ticket 状态机） |
| 3 | 定级规则 | 主体一致；偏差 G1、边界 B2 | `contracts.recompute_level:62-81`；`source_match.CEILING` 已由 `gates.py:104-110` 消费 |
| 4 | 引用与呈现 | **一致**；观察 O1 | `contracts.py:657-675/696-704/741-744`；`report_render.py:167-184/459-480`；`verify.py:258-283` |
| 5 | 来源政策 | **一致** | `policy.resolve_domain policy.py:68-96` 唯一裁决；`registry_tier:223-258`；F2 破自证 `independence.py:39-65` |
| 6 | CrewAI 约束 | **一致** | `agents/roles.py:13-56/68-75`；`crew.py:42-43` Process.sequential；全仓 grep 无 `llm=`；scheduler/tools/verification 不 import agents |
| 7 | LLM 通道 | **一致** | `llm_gate.py:12/19-26`（缺宿主标记即 raise）；`verify.py:436`；全仓无 `CREWAI_LLM_*` 读取 |
| 8 | 验证资产 | 分层合理；偏差 G3/G4、边界 B1 | `drive_e2e.py` 判据强弱分层；`governance_model.py:279-319`；`blueprint_parity.py:70-109` |
| 9 | 主题零代码 | **一致**；观察 O3 | `policy.py:137-141`、`skeleton.py:23` 按目录动态发现；三主题 profile 键同构 |
| 10 | 内容层与数据 | **一致**；观察 O2 | `content/regions|industries/<slug>/reports`；`report_uniqueness`；`data/raw`＋5 份 registry；`runtime/` 未入库 |

跨契约不变量（引用闭合、等级上限、重算一致、冲突裁决、呈现逐字命中、单向依赖、版本化不可变）均已找到落点：`contracts.py:667/714/678/725/553-610/696-704`、`phases.py:9-18`、`store.py:57-74`、`runner.py:305-317`。

## 4. 运行期实证的一个新实例（重要）

`drive_e2e` 的 `block`/`gap`/`theme` 场景会经真实调度器路径把**合成 run** 的薄弱项写入生产登记簿：

- `engine/scheduler/runner.py:122-124`：verifier 阻断时 `R.write_gaps(registry_path, ...)` 写生产 `source_registry.json`，无「合成 run」守卫。
- `engine/tools/evidence_audit.py:91-94`（经 `:154` 调用）：`archive_run_inputs` 无条件归档 run 输入至 `data/processed/evidence_audit_inputs/`。

实测（2027-01-02 13:29）：跑 `theme economy` 后 `data/processed/economy/2026-12/source_registry.json` 新增 `economy/uae/dubai#5`（metric_id=`clm-imf-1`，系夹具 claim）；同时生成 `data/processed/evidence_audit_inputs/verify-e2e.json`。二者均为夹具产物混入生产数据层。

已即时清理：回退 registry 改动、删除该归档文件；复跑 `verify` 全绿、`git status` 干净。**根因未除**，与历史 G-B「真库清库」同类（当时只补了 ledger.compact，未覆盖 registry／归档写入口）。

## 5. 缺口清单（建议 gap_id，待人工裁定入账）

> 依 R3/R1′：上周期 `done`，本轮为新发现；入账即触发回归守卫且当前 `cycles=9/10` 无续跑出口。以下条目**尚未写入台账**，请裁定（见 §7）。

| 建议 gap_id | 级别 | 证据（file:line） | 修复要点 |
|---|---|---|---|
| `engine:contracts:locator-missing-not-capped` | P1 | 声明 `rebuild-blueprint.md:206`（缺 locator 最高 single_source）；实现 `contracts.py:62-81` 仅 official 分支查 locator；实测 media 双源无 locator 仍得 multi_confirmed | `recompute_level` 中 locator 为空 ⇒ 最高 single_source；补自检反例。现存 14 条 C4 无 multi_confirmed，零回归 |
| `engine:verification:synthetic-runs-write-production-registry` | P2 | `runner.py:122-124`、`evidence_audit.py:91-94/154`；实证见 §4 | 新增 `retrieval.is_synthetic_run(run_id)`（前缀 `verify-`）守卫接入两处；补自检；行为级复验（跑 block/theme 后 registry 与归档零变化） |
| `docs:blueprint:c2c5-field-list-drift` | P2 | 蓝图 `rebuild-blueprint.md:185`（C2 缺 `info_gain`）、`:188`（C5 缺 `third_party_response`）；代码 `contracts.py:136`、`:196`、`:209-210` | 蓝图表格补字段（文档修正，不动版本号） |
| `engine:verification:blueprint-parity-one-way` | P3 | `blueprint_parity.py:24-25` 硬编码六类；`:70-77` 仅查「硬编码 ⊆ 表」与模板存在性，表内新增类型不会被发现 | 增加反向检查（表内未登记类型即报）＋ self_test 反例 |
| `engine:verification:drive-e2e-usage-docstring-drift` | P3 | `drive_e2e.py` 头部用法/判据未列 `lineage`/`crash`，实际 `MODES`（约 :472-474）含之 | 补 docstring 两行 |

### 5.1 建议登记为接受边界（R4）

| 建议 gap_id | 级别 | 理由 |
|---|---|---|
| `engine:formal:tlc-behavior-gap` | P3 | `Pipeline.tla`/`Governance.tla` 只验规格与常量，不验代码行为（代码漂移只能靠常量对账兜底）；`design-rationale.md:124` 已将「retrieval_tickets 未纳入状态向量」登记为待办，属结构性局限 |
| `engine:contracts:independence-triage-unverifiable` | P3 | §8.3:280 的独立性三判（注册域不同/机构不同/非转载）无机器落点，`independent_count` 为可信输入（`contracts.py:68`），仅由 `min(source_count)`（:74）夹紧；文字纪律在 `verifier/SKILL.md:31`。机器化需 C4 schema 增逐源明细，属架构级变更 |

### 5.2 观察项（不立项，登记备查）

- **O1 角标反向未拦**：`report_render.py:477-480` 仅校验「正文 href ⊆ 文献表」，文献表中未被正文引用的孤立编号条目不会报。声明未要求，属增强建议。
- **O2 baseline.md 双份**：`content/**/reports/baseline.md` 与同名 html 并存，与 §14「不维护 md/html 双份」表面张力，现由 `content_render`（`verify.py:233-257`）转为「配对须逐句一致」，属既有接受边界。
- **O3 主题字面量残留**：`build_summary.py:40/75`（展示名与顺序）、`verify.py:540`（e2e 回归枚举三主题）、`evidence_audit.py:31`（默认回退值）。均非生产路径限制；新增主题仍需补回归枚举，建议后续纳入「新增主题检查单」。

## 6. 蓝皮书自身可疑处

1. §6 表字段清单滞后于代码（见 G3），而 `blueprint_parity` 不解析字段清单——**字段级漂移机器不可见**，仅类型表/门名/版本/等级词被覆盖。
2. §6.1:206 的 locator 封顶声明与 `recompute_level` 实现不一致（G1），声明本身清晰、可实现，属实现缺口而非蓝图矛盾。
3. §14 与 content 层 baseline 双份的表面张力（O2），建议在 §14 补一句「基线稿配对豁免」以免后续评审反复。

## 7. 触限说明与请裁定事项（R1′/R3）

- 台账现状：`cycles=9/10`、上周期 `done`、`last_verify=ok`、未闭 0。
- 若入账上述任一 gap：`record_audit` 将置 `regressed=True` → `next_action=ESCALATE`；`record_fix` 被 `_non_budget_reasons` 拦截。
- 唯一解锁路径为终态 `reset_session`（或 `begin_cycle`），但两者都经 `_spend_cycle`，将 `cycles` 推到 11 > `max_cycles=10` → `CycleLimitExhausted`。
- 结论：**在现有常量下不存在合法的自动闭环出口**；「必治循环 3 次」中第 1 次的审计/举证已完成，修复与第 2、3 周期须人工裁定。

请择一裁定：

- **A（继续闭环）**：授权将 `CYCLE_LIMIT` 由 10 上调（建议 ≥13，为 3 个周期留额度；属架构常量，须三处同步：`governance.py:52`、台账 `max_cycles`、`Governance.cfg`/TLA 对账），并确认本轮 gap 性质为「审计新发现、非上周期修复引入」，随后我将按批量修复（预计 5 步，预算 8 内）推进并收口。
- **B（终次收束）**：本轮审计即终次，§5 清单转「已登记待办」由后续专项处理，不再开新周期。

## 8. 附：本轮变更与清理清单

- 无代码/文档修改（除本报告新增）。
- 清理：回退 `data/processed/economy/2026-12/source_registry.json` 的夹具新增条目；删除 `data/processed/evidence_audit_inputs/verify-e2e.json`；`runtime/agent/verify-*` 已经 `drive_e2e cleanup` 清空。
- 临时件：`data/runtime/ledger.backup.2027-01-02-pre-cycle10.jsonl`、`data/runtime/e2e-cycle10.log`、`data/runtime/e2e-theme-rerun.log`（`data/runtime/` 不入库，可保留备查）。
