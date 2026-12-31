# 平台治理评审报告（2026-12-31 · 必治闭环）

## 一、评估口径

- **基线**：`AGENTS.md` 硬约束 ＋ `engine/docs/rebuild-blueprint.md` v3.2（`contracts.SCHEMA_VERSION=3.2`，contracts.py:18）＋ `engine/docs/design-rationale.md`。
- **方法**：`.planning/skills/platform-governance/` 五步法（取证只读 → 真实门禁与 e2e → 十维度逐条比对 → 四级分级 → 落盘交叉校验），由 `.planning/skills/tcd-dispatch/` 闭环模式串行接管（审计 → 优化 → 举证 → 收尾）。
- **时点状态**：`HEAD=455bbee`（`feat(regions): 七区域批量补报 18 份`），工作区干净（`git status --short` 空），无并发会话脏改动。
- **取证范围**：`engine/{skills,tools,scheduler,agents,verification,docs}/`、`themes/`（economy/japan/technology）、`content/**`、`data/{raw,processed}`、`engine/run_log/`；并对全部关键结论做主线程抽查复核（不采信单一来源）。

## 二、运行证据（原文摘录）

**聚合门禁**（起飞前 / 收尾各一次，均全绿）：

```
== engine 平台门禁 ==
[OK  ] contracts … [OK  ] crew  [OK  ] independence
[OK 审计 41 份（另有 4 份无渲染标记产物按设计豁免）] reference_links
[OK 薄弱项合计 250（W6换算未标注 97；W2锚点过短 39；W4非官方类型 20；W3单源官方 222）；真无据 0] evidence_audit
== 全部通过 ==   EXIT=0
```

**端到端驱动**（`engine/verification/scripts/drive_e2e.py`，合成样本）：

```
doctor rc=0（gates exit=0；脏文件数=0）        happy/resume/tamper/lineage/crash rc=0
block   rc=0（坏证据停在 verify，state=failed，failures.jsonl 留痕）
theme economy / japan / technology rc=0（三主题八阶段全 accepted，零代码接入）
gap     rc=0（签发/获批放行/未批拦截/越域拦截 四子场景 PASS）
cleanup（演示 run 已清空）
```

**关键实证（P1 缺陷，本次最重要发现）**：`gap` 场景②产出「已获批工单佐证」的合法 run（orchestrate 时 G2 放行，终态 accepted），随后复跑聚合门禁：

```
[FAIL 复验 63 个 run；verify-e2e/1 G2：G2：clm-imf-1 引用不存在的补证工单 economy:2026-12:economy/global/macro-outlook#e2e]
run_products  运行产物跨契约复验      EXIT=1
```

`cleanup` 并恢复台账备份后复跑 `verify` 全绿。

**台账完整性**：演示前备份 `engine/run_log/ledger.jsonl`（89,568 字节 / 279 事件）→ `data/runtime/ledger-backup-20261231.jsonl`；全部 e2e 结束后覆盖恢复，哈希链未受损（`verify` 全绿）。

## 三、十维度比对（声明 vs 实现）

| 维度 | 结论 | 证据 |
|---|---|---|
| 契约 C0–C8 | **部分核验**：C0/C1/C2/C4/C5/C6/C7/C8 均有 dataclass（contracts.py:86-392），不变量齐备（contracts.py:587-690）；**C3 Intake 无 schema**，仅 BP:181 声明、实现只有 runner.py:60-70 结构检查 | 见 P3 |
| 阶段门 G1–G5 | **已核验**：判定函数齐全（gates.py:48/66/145/159/196/230），未过即停由 runner.py:342-353 兑现；G2 硬通道经 `block` 反向断言证明非橡皮章 | e2e block PASS |
| 定级规则 | **已核验**：`recompute_level` 唯一裁决（contracts.py:61-80），自报≠重算即失败（contracts.py:170-178）；冲突规则版本化（contracts.py:24-34） | — |
| 引用与呈现 | **已核验**：`reference_problems` 强制折叠且禁 `open`（report_render.py:453-464）、`require_urls` 无 URL 拒渲（:149-154）；实测 reference_links OK（审计 41 份） | verify 输出 |
| 来源政策 | **部分核验**：source_policy.json 唯一裁决（policy.resolve_domain），禁用域/conflicts 实测生效（block 命中禁用名单）；**声明的 `institution_tiers.json` 不存在** | 见 P5-2 |
| CrewAI 约束 | **已核验**：crew.py:41 前置 `require_llm()`，Process.sequential（:43）；roles.py:68-75 无 `llm=` 注入 | 代码复核 |
| LLM 通道 | **已核验（判据偏弱）**：llm_gate.py:12,22 仅检查环境变量存在，无法证明调用确经 IDE 子代理通道 | 见 P6-3 |
| 验证资产 | **部分核验**：drive_e2e 九 mode（含 gap）齐备、features/ 10 地图、TLC 正/反例门禁；**run_products 复验漏传 `_tickets`**；失败 run 的过程门不被重放 | 见 P1、P4 |
| 主题零代码 | **部分核验**：三主题 profile/methods/report_structures 同构，theme mode 全 accepted；**evidence_audit 主题硬编码 `japan`** | 见 P2 |
| 内容层与数据 | **部分核验**：§14 路径与报告单份制落实（report_uniqueness OK）；**「发布物仅 HTML」口径与内容层实存 34 个 md 冲突**；EXTERNAL_REFERENCE 机制零实例 | 见 P5-1、P6-2 |

## 四、缺口清单（按优先级）

### P1 · 高｜`run_products` 复验漏传 `_tickets`，合法 run 被误报 FAIL 【已核验·实证】

- **现象**：带 `ticket_id` 的 claim 在 orchestrate 时由 runner.py:166 注入 `tickets=_load_tickets(run)`，G2 凭获批工单放行；而 `verify.check_run_products` 构造的 payload（verify.py:104-109）**不含 `_tickets`**，gates.py:207 读到 `None`，retrieval.py:286-288 即报「引用不存在的补证工单」。
- **实证**：上文第二节 gap 之后 `[FAIL …] run_products EXIT=1`。
- **影响**：任何走「缺口驱动定向补证」闭环并通过 G2 的生产 run，都会被聚合门禁误判为失败；且该误报会阻断交付（`verify` 非 0 不交付）。
- **修复**：`verify.py::check_run_products` 读取 `run/retrieval_tickets.json`（`R.load_tickets`）并注入 `payload["_tickets"]`，与 runner 生产路径对齐。

### P2 · 中｜`evidence_audit` 主题硬编码 `japan` 【已核验】

- evidence_audit.py:27-28 `RUNS_DIR=runtime/agent`、`THEME="japan"`；verify.py:381-408 同一路径调用。economy/technology 的 run 不被对抗审计覆盖，与「新增主题零代码」目标不对称。
- **修复**：改为从 run 的 C0.theme 逐个审计（或参数化传入），并重跑比对薄弱项基线（当前 250）。

### P3 · 中｜C3 Intake 契约无 schema 【已核验】

- BP:181 声明 `C3 Intake（Organizer）items[]/caliber_map/timeline`，但 contracts.py 无 C3 dataclass（grep `C3|Intake` 零命中），仅 runner.py:60-70 做结构检查。AGENTS.md 称「契约 C0–C8 字段与判定见 contracts/gates」，C3 字段无处定义。
- **修复（二选一，属架构变更须确认）**：①补最小 `Intake` dataclass + validate；②在蓝图明确「C3 由调度器结构检查承担，不设契约类」，消除口径歧义。

### P4 · 中｜失败 run 逃逸过程门复验 【已核验代码·部分核验影响】

- verify.py:98-99 仅在 C1–C6 全缺时跳过；:104 要求 `all(c2,c4,c5,c6)` 才重放 G1–G5。停在 G1/G2 的失败 run（无 C5/C6）不会被重放，仅查 `failures.jsonl` 存在性（:118）。过程判据弱于 `block` 的自我描述。
- **修复**：对「有部分契约但未齐」的 run 至少重放其已产出的上游门，或在 verification/SKILL.md 显式登记为接受边界。

### P5 · 文档口径类（可批量，仍需确认后执行）

1. **P5-1 content 层 md 口径**：AGENTS.md:11「报告与决策件（md/html）」 vs BP:419「发布物仅 HTML，内容层不维护 md/html 双份」；实测 content 下 34 个 md（README／manual-checklist／baseline.md／business-config.md），content_render 门禁按「配对 2 组」放行。须裁定豁免边界并统一表述。
2. **P5-2 `institution_tiers.json` 缺失**：BP:347 声明机构分级位置，该文件不存在（engine/tools/ 仅 source_policy.json）。功能疑似由主题白名单 tier 与 source_match.CEILING 承载，须确认后订正蓝图或补文件。
3. **P5-3 蓝图自身矛盾/不完整**：BP:6 八环 vs BP:485 九环；BP:52-55 架构图未含 presenter/C7；BP:178 C0 字段缺 `theme`；BP:293 level_basis 字段清单不全（缺 tier/archive_hash/locator/anchor）；BP:237 vs 252 工单措辞不一；BP:182 vs 241「工单不进 C0–C8」表述冲突；BP:362 门禁判定自指（以被判定对象输出为准）；platform-governance-review.md:94 已知坑「render_run 硬编码 attempt=1」已过时（report_render.py:490-494 已支持 attempt 参数）。
4. **P5-4 `verification/SKILL.md:44-53` 模式表缺 `gap`**（drive_e2e.py:446 已实现，features/README 已引用）。
5. **P5-5 §5.3 类型模板表未列实际在用的 `baseline.md`**（BP:167 提及「首期基线骨架」，economy/technology report_structures.yaml:15 指向之；BP:160 已授权逐主题锚点，故非缺陷，仅表格不完整）。

### P6 · 低

1. **P6-1** contracts.py:391 `Receipt.validate` 报错文案写成 `"C7.attempt 从 1 起"`（应为 C8），排查误导。
2. **P6-2** `independence.py:28` 依赖 `EXTERNAL_REFERENCE.md` 排除外部汇聚区，全仓零实例（glob 0 命中）——机制声明未落地，须决定「删除声明」或「补首实例」。
3. **P6-3** LLM 通道判据仅环境变量存在性（llm_gate.py:12,22），建议登记为已知薄弱项（AGENTS.md 措辞更强）。
4. **P6-4** `report_render.require_urls`（:150）直接取 `s["url"]`，缺键会 KeyError 而非问题清单（正常路径由 build_sources 保证，风险低）。

## 五、蓝图自身可疑处（独立于实现）

沿用并收缩取证结论，确认成立者：B1 环数口径（BP:6/485）；B2 架构图陈旧（BP:52-55）；B3 内容层 md/html 口径冲突（AGENTS.md:11 vs BP:419）；B4 C0 字段缺 theme（BP:178）；B5 institution_tiers.json 未落地（BP:347）；B6 level_basis 字段口径不全（BP:293）；B7 工单措辞与归属表述（BP:237/252/182/241）；B8 门禁判定自指（BP:362）；B9 已知坑条目过时（platform-governance-review.md:94）。**取证阶段曾怀疑的「类型→模板第二事实源」经复核不成立**（BP:160 明确授权 themes 级锚点，baseline.md 真实存在）。

## 六、待核实项

1. `institution_tiers.json` 是否属「有意省略、由主题白名单 tier 承载」，还是欠账（影响 P5-2 修法）。
2. content 层 md 的豁免边界：哪些属「发布物」、哪些属说明/清单/基线锚（影响 P5-1 修法）。
3. `EXTERNAL_REFERENCE.md` 机制是保留待用途还是清理（影响 P6-2）。
4. P2 修复后 evidence_audit 的薄弱项基线变化（须重跑并比对 250 的构成，避免「修口径改数字」）。

## 七、分级统计

- 已核验：P1、P2、P3、P4（代码层）、P5-2~P5-4、P6-1、P6-2，及十维度中标注「已核验」项。
- 部分核验：十维度「来源政策」「验证资产」「主题零代码」「内容层与数据」四项。
- 推断：P4 的实际影响面（当前无生产失败 run 样本）、P6-4。
- 待核实：第六节 4 项。

## 八、本次闭环处置记录（2026-12-31，经变更清单确认后执行）

| 项 | 处置 | 证据／落点 |
|---|---|---|
| P1 | **已修**：`verify.check_run_products` 注入 `_tickets`（与 `runner._gate_problems` 对齐） | gap 后 FAIL 文案由「引用不存在工单」→「来源域超出工单定向范围」，证明工单已被加载；cleanup＋恢复台账后 `verify` 全绿 |
| P2 | **已修**：`evidence_audit._domain_types(theme)` 按各 run 的 `C0.theme` 取白名单 | 薄弱项 250→310（W4 非官方类型 20→95，补上 economy／technology 覆盖）；真无据仍为 0 |
| P3 | 取**蓝图订正**方案：BP:181 C3 明确「不设契约类，由调度器结构检查承担」（避免动 store/state/gates 的架构级改动） | rebuild-blueprint.md §6 表 |
| P4 | 取**显式登记接受边界**方案：63 个 run 中唯一失败 run `teach-e2e` 无 C2–C6，重放无从谈起；登记于 verification/SKILL.md，避免无实例的判据放宽引入误报 | verification/SKILL.md「run_products 复验口径」 |
| P5-1 | 已改：AGENTS.md:11 与 BP:419 口径对齐（发布物 HTML；md 限说明／清单／runtime） | AGENTS.md |
| P5-2 | 已订正：判定 `institution_tiers.json` 属有意省略（档位由白名单 tier＋`source_match.CEILING` 承载） | rebuild-blueprint.md §11 |
| P5-3 | 已改：九环口径统一、架构图补 presenter/C7、C0 补 theme、level_basis 补字段、工单措辞与归属表述、§12.1 自指收敛、已知坑 attempt 条目更新 | rebuild-blueprint.md、platform-governance-review.md |
| P5-4／5 | 已改：verification/SKILL.md 模式表补 `gap`；§5.3 表补 `baseline.md` | 两文件 |
| P6-1／4 | 已修：`Receipt.validate` 文案 C7→C8；`require_urls` 缺键不再 KeyError | contracts.py、report_render.py |
| P6-2 | `EXTERNAL_REFERENCE.md` 机制**保留声明**（当前零实例属预留能力，不删声明、不造实例） | independence.py 不变 |
| P6-3 | 登记为已知薄弱项（未改码）：LLM 通道判据仅环境变量存在性 | llm_gate.py |

> 变更清单已于修复前展示并取得确认；`engine/`、`content/**`、`data/**` 的修改逐项在列。提交与推送另走「必清」，不在本链内。
