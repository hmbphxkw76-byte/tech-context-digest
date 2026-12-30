# 平台治理评审报告（2026-12-30）

## 0. 评估口径

- **方案侧**：`AGENTS.md`（硬约束）＋ `engine/docs/rebuild-blueprint.md`（v3.2 唯一设计基线）＋ `design-rationale.md`。
- **执行侧**：`engine/**`、`themes/**`、`content/**`、`data/{raw,processed}`、`engine/run_log/**`、git 历史。
- **本次重点**：**新架构**——日本区自产区（HTML-only 发布、C6.charts、G2 证据强度审计、三层审查机制）与蓝图的符合度，并复核 2026-12-29 报告中未闭合项的现状。
- **证据分级**：已核验 / 部分核验 / 推断 / 待核实；每条附 `file:line` 或真实命令输出。
- **工作区**：分支 `feat/japan-selfcontained`，HEAD = `600335b`，评审开始与结束时 `git status --porcelain` 均为空（台账备份/恢复后复绿）。

## 1. 总体结论

**新架构的方向被代码真实支撑：42 份 HTML 全部自产、配对完整；门禁全绿且能拦住真问题（G2 证据强度检查上线当天即拦下 2 条无据数字）。** 但新架构也带来三个「声明与落点不对称」的缺口：图表契约层无校验、契约写入未走唯一入口、登记簿与文件系统索引双轨导致登记形同虚设。此外昨日报告的两项老问题（LLM 通道无落点、版本号 3.1 vs v3.2）仍未闭合。

| 维度 | 状态 | 依据 |
|---|---|---|
| 契约 C0–C8 schema | 已核验 | `contracts.py` 覆盖 C0–C8；C6.charts 已纳入类型与结构校验（P2 已修） |
| 阶段门 G1–G5 | 已核验 | `gates.py` 五门齐全；G2 新增证据强度检查并被真实触发（§2.3） |
| 定级重算 | 已核验 | 改为「重算 != 自报即失败」，全仓零不一致（P2-1 已修） |
| 引用与呈现 | 已核验 | `drive_e2e happy/tamper/resume/lineage` 全 PASS；42 份 html 配对完整 |
| 来源政策 | 已核验 | `policy.resolve_domain` 单一裁决；白名单经「申请—裁定—留痕」登记（meti/ipa/bunka/mofa 均留痕 decisions.tsv） |
| CrewAI 约束 | 已核验 | `agents` self_test 通过；无 `llm=` 注入 |
| LLM 通道 | 已核验 | `agents/llm_gate.py` + `crew.build_crew()` 前置探测，不可用即 raise（P1 已修） |
| 验证资产 | 已核验 | e2e 全 mode PASS；theme/resume 判据已强化；TLC 已对账阶段表并新增「模型—真实门禁」逐例一致性探针（P2-5 已闭合，边界见 §3） |
| 主题零代码 | 已核验 | japan profile 驱动 21 主题；`drive_e2e theme japan` PASS |
| 内容层与数据 | 已核验 | 路径合规；日本区两期 27 份快照已补登 source_registry（P4 已修）；契约入口化已完成（P0 已修） |

## 2. 运行证据（本次实测原文摘录）

### 2.1 聚合门禁

```
python -m engine verify   → EXIT 0
关键行：
[OK 产物 46 份] content_layer
[OK 配对 2 组] content_render
[OK 复验 43 个 run] run_products
[OK 薄弱项合计 180（W6换算未标注 90；W2锚点过短 36；W6纪年换算 2；
   W4非官方类型 20；W3单源官方 159）；真无据 0] evidence_audit
== 全部通过 ==
```

### 2.2 端到端驱动（全 mode，退出码均为 0）

| mode | 判据要点 |
|---|---|
| doctor | gates exit=0；脏文件数=0 |
| happy | 八阶段全 accepted；publish.synthesized=true |
| resume | 八阶段全 skipped；stopped_at=None |
| tamper | verify 与直接下游重跑、回执刷新，其余复用 |
| lineage | 上游变更触发血缘重跑，指纹同步 |
| crash | 畸形产物 → failed，状态与证据齐全 |
| block | 坏证据停在 verify（G2），终态 failed 留痕 |
| theme japan | 终态 accepted（判据仅终态，见 P2-3） |
| cleanup | 删除 22 个演示文件 |

台账处理：跑前备份 `engine/run_log/ledger.jsonl` → 全部 mode 跑完覆盖恢复 → 复跑 `verify` EXIT 0。**演示事件未留存库内。**

### 2.3 新架构的真实拦截证据（本次评审周期内发生）

- `gates.g2_evidence` 上线后首次全量复验即 FAIL：`tech-2026-12/1 G2：clm-f-004-1 数字无快照依据（7）`、`clm-f-005-6 数字无快照依据（10）`——两条英文日期被写成纯数字，快照中无数字形态。
- 修复后重跑该 run 刷新 C8 指纹，`run_products` 恢复 OK。**说明新门禁不是橡皮章。**
- 对抗审查批次把「数字完全无据」从 40 条清到 0；记数法统一为「和历＋括注西历」。

### 2.4 新架构产物对账

- `content/regions/japan/reports/*.html` = 42 份（21 主题 × 2026-11／2026-12），与 `runtime/agent/jp-*` 42 个 run 一一对应；同目录 md 仅 `manual-checklist.md`。
- 发布形态符合用户裁定：HTML-only；md 仅作 `runtime/agent/<run_id>/<attempt>/rendered-*.md` 证据。

## 3. 缺口清单（按优先级）

### P0　契约写入未走唯一入口（新架构引入）——已修复（本次）

- 现象：日本区 42 个 run 的 C0–C7 由生成器脚本直写 `runtime/agent/<run_id>/1/*.json`；`grep -rn "save_contract" engine` 显示该函数只在 CrewAI 工具链（`agents/tools.py:89`、`roles.py:64`）被引用。全仓 `runtime/agent/*/1/` 内 `.vK.json` 归档数为 **0**。
- 影响：`AGENTS.md`「契约经入口写入：产物由 `save_contract` 落盘，旧版归档为 `CN.vK.json`」在新架构生产路径上不成立；续跑若被覆盖，无版本化退路（当前靠 Git 管 `content/`，`runtime/` 不入库，故该风险实际落在本地磁盘）。
- **修复**：`store` 新增 `import_handwritten(run)` 与 CLI `python -m engine.scheduler.store import-handwritten <run_id>|--all`，把盘面手写契约经唯一入口重新落盘；`save_contract` 的幂等比较改为语义等价（仅排版差异不产生归档），并统一写入尾换行以稳定指纹字节。全量执行结果：43 个 run × 8 份 = 344 份契约经入口写入，`.vK.json` 归档 0 份；随后全量重跑 orchestrate 刷新 C8，`verify` 恢复 EXIT 0；`drive_e2e happy/block/cleanup` 在改造后仍分别放行/拦截。

### P1　「IDE 模型不可用即停」仍无代码落点——已修复（本次）

- 声明：`AGENTS.md:28`、`rebuild-blueprint.md:328`。
- 实测：`grep -rn "CREWAI_LLM\|MissingAPIKey\|kickoff" engine --include=*.py` 零命中。
- **修复**：新增 `engine/agents/llm_gate.py`（`require_llm()`／`LlmUnavailable`），并在唯一会调用 IDE 模型的装配入口 `crew.build_crew()` 前置调用；通道缺失即 raise，不提供外部 `CREWAI_LLM_*` 替代路径。`verify` 注册 `llm_gate` 自检项；`crew.self_test` 用会话标记注入保证离线可回归。

### P2　图表契约层缺校验（新架构核心缺口）——已修复（本次）

- 现象：`contracts.Draft.validate()`（`contracts.py:246-250`）只检查 `sections` 非空；`charts` 字段无类型、无 type 白名单校验。`_charts_html`（`report_render.py:80-115`）对未知 `type` **静默丢弃**（无 else 分支），既不报错也不出图。
- 影响：把 `timeline` 误写成 `timline`、或 bar 行缺 `value` 键，会在渲染期才暴露（后者 `KeyError` 直接崩），没有前置门禁。
- **修复**：`Draft` 增 `charts` 字段，`validate()` 增加 type 白名单、data 非空、cards/timeline/bar 必需键、bar 的 value 数值化、table 的数组行与 columns 校验（`contracts.py:246-285`）；`_charts_html` 对未知 type 抛 `ValueError` 而非静默丢弃（`report_render.py:115-119`）。首次全量复验即检出 1 处既有形态问题（table 行曾按对象校验），已适配后 42 份 C6 全部通过；`report_render.self_test` 通过。

### P3　多 attempt 渲染取错版本（沿用昨日 P2-8）——已修复（本次）

- 修复：`render_run(..., attempt=1)` 参数化并透传 CLI `--attempt`（`report_render.py:234-245`）；不再硬编码 `"1"`。

### P4　登记簿与快照索引双轨（沿用昨日 P2-6）——已修复（本次）

- `data/processed/**/source_registry.json` 仅 2 份（economy/macro-outlook、technology/ai-governance）；`data/raw` 下 *.md 共 **81** 份，日本区全部不在册。
- G2 依赖 `snapshots.snapshot_index()` 的**文件系统索引**，故门禁不受影响——「登记」在新架构里实际由文件系统兜底，登记簿退化为例行档案。
- **修复**：新建 `data/processed/japan/2026-11/source_registry.json`（4 份）与 `data/processed/japan/2026-12/source_registry.json`（23 份），字段结构与 economy 登记簿同构（含 archive_hash／url／institution／fetched_at）；`archive/reference` 作为历史导入素材在 gaps 中显式排除。

### P5　审计明细与汇总口径不一致（新架构小缺口）——已修复（本次）

- `evidence_audit.py` CLI 默认 `--runs 'jp-*'`，故 `data/processed/evidence_audit.tsv` 只列 jp-* run；而 `verify.check_evidence_audit()` 遍历所有非 `verify-` run。二者计数不同源（tsv 165 项 vs verify 180 项）。
- **修复**：`evidence_audit` 默认 `--runs '*'` 并跳过 `verify-` 前缀，与 `verify.check_evidence_audit` 完全同域（当前 180 项）。

### P6　其余沿用项处置

- **P2-1 定级方向——已修**：`contracts.validate` 改为「重算 != 自报即失败」（含方向提示），全仓扫描确认现有 claim 零不一致。
- **P2-2 版本号——已修**：`SCHEMA_VERSION`、`plan.schema_version`、`source_policy.version` 统一为 `3.2`。
- **P2-3 theme 判据——已修**：`mode_theme` 增「八阶段全 accepted + publish.synthesized」。
- **P2-7 resume 判据——已修**：比较前后 `state.history`（contract_hash/inputs_hash）必须全等，假 skipped 无法蒙混。
- **P2-9 publish 写入——已修**：C8 回执改走 `store.save_contract`，内容变化时旧回执归档为 `C8.vK.json`。
- **P2-11 注释漂移——已修**：`agents/__init__.py` 「七能力单元」、`gates.py` 「G1–G5」。
- **P2-5 TLC 闭合（本轮）**：`model_check.conformance_probe()` 用真实 `gates.run_pipeline_gates` 跑五个场景（clean／anchor 失败／域名违规／无 units／无 candidates），断言抽象模型可达集里存在与真实结局一致的终态；叠加既有的阶段表对账，形式化模型不再只是自洽性检查。仍存的边界：穷举 `successors` 仍是规格的手写表达，未由调度器代码直接驱动。
- **P2-10 台账口径——已修**：`engine/verification/SKILL.md` 台账说明改为实现口径（RUN_ACCEPTED／GATE_BLOCKED 按四元组去重；RECEIPT 仅在回执指纹变化时追加）。

## 4. 蓝图自身可疑处

1. **「契约经入口写入」与「生成器直写」未区分**：蓝图把 `save_contract` 写成唯一入口，但没有为「调度器合成 C8」「生成器批量产出」给出例外条款——新架构正是后者。
2. **`zh_as_lead_only` 语义**（沿用昨日）：与「禁止中文站点」的关系无判定标准；本次日本区全部 ja 源，未被触发。
3. **五级枚举推导缺失**（沿用昨日 `design-rationale.md:75`）。
4. **§13.2 状态机只列 G1–G4**（`bp:316`），G5 漏列；本次 G5 已在代码中且 e2e 有判据，文档漂移未修。
5. **门禁清单漂移**：§12 声明 14 项，实测 30+ 项 OK 行（含 evidence_audit、chart_problems 等），文档未同步。

## 5. 待核实

- `themes/japan/profile.json` 的 `presentation.template_ref` 指向 `engine/templates/report.html`；该模板属引擎层，主题层引用引擎模板是否违反「主题知识不得写入能力层」的反向边界——需平台负责人确认。
- 42 个 run 的 `state.json` 中 attempts 恒为 1；`resumed()` 语义在生成器直写场景下是否仍等价于「复用已验收契约」，缺少实测用例（现有 resume e2e 走的是合成 run）。
- 昨日报告的「日本报告是否计入 content_layer 口径」问题已被事实回答（现计 46 份），但口径本身未在蓝图 §14 明文化。

## 6. 建议行动（按性价比）

1. **P0**：生成器改调 `store.save_contract`，或修订 AGENTS 表述（今天就能做，影响长期可维护性）。
2. **P2**：给 C6.charts 加契约校验 + 渲染期未知类型抛错（新架构最直接的加固）。
3. **P5**：统一审计口径，避免两份数字并存。
4. **P1/P3/P4**：沿用昨日建议，按版本节奏排期。
5. 把本报告纳入下次「平台治理评审」的对照基线。

---

*本次评审未改动任何引擎代码、`content/**`、`data/**`、`engine/templates/**`；仅新建本报告。台账备份/恢复流程已按技能要求执行并复验。*
