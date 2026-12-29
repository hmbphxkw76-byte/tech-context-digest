# 平台治理评审报告（2026-12-29）

## 0. 评估口径

- **方案侧**：`AGENTS.md`（硬约束）＋ `engine/docs/rebuild-blueprint.md`（v3.2 唯一设计基线）＋ `design-rationale.md`。
- **执行侧**：`engine/**`（skills / tools / scheduler / agents / verification / docs）、`themes/**`、`content/**`、`data/**`、`engine/run_log/**`、git 历史。
- **方法**：编号声明清单 → 实测门禁与端到端 → 十维度逐条比对 → 四级标注结论。
- **证据分级**：已核验 / 部分核验 / 推断 / 待核实。每条附 `file:line` 或真实命令输出。
- **工作区**：分支 `feat/japan-selfcontained`，与 `origin/feat/japan-selfcontained` 同步；HEAD = `50208da`。

## 1. 总体结论

**方案与执行高度一致：声明的机制基本都有代码落点，聚合门禁与端到端驱动真实可过、真能拦截。** 缺口集中在两处性质不同的问题：

1. **少数硬约束只有声明、没有可回归的实现落点**（尤其「IDE 模型不可用即停」）；
2. **文档与版本号漂移**（`3.1` vs `v3.2`、「六能力单元」vs 七单元、「G1–G4」vs G1–G5），以及内容层若干布局偏离 §14。

| 维度 | 状态 | 依据 |
|---|---|---|
| 契约 C0–C8 schema 与不变量 | 已核验 | `engine/tools/contracts.py:73-330`；C3 无独立数据类（见 P2-4） |
| 阶段门 G1–G5 判定与拦截 | 已核验 | `gates.py:46/64/112/126/195`；`drive_e2e block` 停在 verify |
| 定级重算与上限 | 部分核验 | `contracts.py:157` 只拦「自报高于重算」，与 AGENTS「不一致即失败」不符 |
| 引用闭合 / 呈现句逐字 | 已核验 | `contracts.py:396/406/435/490` |
| 来源政策唯一裁决 | 已核验 | `tools/policy.py` + `source_policy.json` |
| CrewAI 装配禁令 | 已核验 | `roles.py:13-56` 恰七单元、无 `llm=`；`crew.py:38-40` sequential |
| LLM 通道「不可用即停」 | **未落地** | 全仓无 `MissingAPIKey`/`CREWAI_LLM`/kickoff 入口，仅蓝图叙述（`rebuild-blueprint.md:332`） |
| 验证资产 | 部分核验 | e2e 多数 mode 判据扎实；`theme` 偏弱；TLC 验证抽象模型而非代码 |
| 主题零代码 | 已核验 | 3 主题配置同构；`theme japan` / `theme economy` 端到端放行 |
| §14 内容层路径 | 部分核验 | 主体符合，4 类偏离（见 P3-1） |
| 快照登记 | 部分核验 | 16 份 raw 仅 5 份登记（11 份未登记，见 P2-6） |

## 2. 运行证据（本次实测）

### 2.1 聚合门禁

```
python -m engine verify   → EXIT 0
22 项常规门 + 7 项计数门全绿，含：
  formal_tlc   TLC 正向 distinct=32 == BFS states=32（generated=49）
  formal_tlc   反向注入恒假不变量被拒（门禁非橡皮章）
  state        状态机不变量穷举（可达状态 32，转移边 32）
  crew / agents CrewAI 七单元与顺序 crew 装配自检通过
  run_products 复验 2 个 run｜content_layer 自产产物 5 份｜content_render 配对 3 组
  themes 3 个｜checklists 2 份｜matrix_dimensions 一级维度段 2 个
```

蓝图 §12 声明 14 项门禁，实测 29 条 OK 行（含计数项）——**实现强于声明**，但门禁清单文档未同步。

### 2.2 端到端驱动（全 mode）

| mode | 结果 | 判据要点 |
|---|---|---|
| doctor | EXIT 0 | gates exit=0，脏文件数=0 |
| happy | EXIT 0 | 八阶段全 accepted，publish.synthesized=true |
| resume | EXIT 0 | 八阶段全 skipped，stopped_at=None |
| tamper | EXIT 0 | verify + analyze 重跑，其余 skipped，回执刷新 |
| lineage | EXIT 0 | 改 C2 后 screen/organize/publish 重跑，指纹同步 |
| crash | EXIT 0 | 畸形产物 → failed，证据文件齐全 |
| block | EXIT 0 | 坏证据停在 verify（G2 来源不合规），state=failed 留痕 |
| theme japan / economy | EXIT 0 | 均终态 accepted（判据仅终态，见 P2-3） |
| cleanup | EXIT 0 | 删除 33 个演示文件 |

台账处理：跑前备份 `engine/run_log/ledger.jsonl` → 跑后覆盖恢复 → 复跑门禁复绿。**演示事件不得留存库内**。

## 3. 关键缺口

### P0　工作区存在未归属的已暂存迁移（需你处置）

评审期间 `git status` 出现 **84 条已暂存重命名**：`content/regions/japan/reports/*.md|html` → `data/raw/japan/archive/reference/`，源目录已空，文件内容零变化（rename 0 字节）。

- HEAD 中 `content/regions/japan/reports` 有 85 个文件，`data/raw/japan/archive` 在 HEAD 中不存在（0）。
- `git reflog` 无 reset/checkout 等异常；最新提交仍是 `50208da`；目标文件 mtime 为 2026-12-29 15:12。
- 本次会话未执行任何 `git mv` / 文件移动；首次 `git status` 时工作区干净。

**处置建议**：确认这是你或另一会话的在途工作。若是预期的归档迁移，请补一次提交（`8d6bcc7` 已引入「归档布局」修复，方向一致）；若非本意，`git restore --staged` + 复原即可。本次评审未触碰这批文件，也未提交。

### P1　「IDE 模型不可用即停」无代码落点

- 声明：`AGENTS.md:28`、`rebuild-blueprint.md:328`。
- 实测：全仓 grep `MissingAPIKey` / `kickoff` / `CREWAI_LLM` **零命中**（仅蓝图与 AGENTS 的文字声明）；`engine/agents/` 内只有 `self_test()` 的 `SystemExit`（`crew.py:55`、`roles.py:91`）。
- 影响：该约束无法回归、无法证伪；蓝图 `:332` 的「2026-12-29 实测」是一次性叙述，不是可执行判据。
- 建议：要么在装配层加一个显式的可用性探测（不可用即 raise，供自检断言），要么把声明降级为「文档约定」并删除「实测」措辞。

### P2　缺口清单

| # | 缺口 | 证据 | 影响 |
|---|---|---|---|
| P2-1 | 定级比对只拦「自报高于重算」，自报低于重算放行；与 AGENTS「不一致即失败」不符 | `contracts.py:157`（`if RANK[expected] < RANK[self.level]`） | 保守方向偏离声明，可能被利用低报 |
| P2-2 | 版本号漂移：`SCHEMA_VERSION="3.1"`（`contracts.py:17`）、`plan.py:46`、`source_policy.json:2`，而蓝图为 v3.2 | 三处 | 契约版本与基线对不上，溯源歧义 |
| P2-3 | e2e `theme` mode 只断言 `stopped_at=None && status=accepted`，不逐阶段、不查 synthesized | `drive_e2e.py:298-316` | 「新主题零代码接入」判据偏弱 |
| P2-4 | C3 Intake 无契约数据类，仅结构检查（缺 caliber_map/timeline 才拦），弱于「C0–C8 schema」声明 | `runner.py:58-67` | 契约链有一环不是强类型 |
| P2-5 | TLC 验证的是**抽象模型**：`model_check.py` 是 `Next` 的手写克隆，不 import `scheduler/runner.py` / `state.py`；TLA 变量不含契约哈希/台账/门禁语义 | `Pipeline.tla:12`、`model_check.py:39-60` | `formal_tlc` 名为形式化背书，实为模型自洽 |
| P2-6 | 快照登记不全：`data/raw` 16 份，`data/processed` 仅登记 5 份；日本 4 份与 2026-12 技术 6 份全部未登记 | 见 §4 | 回溯链缺口，G2 的 locator 无处锚定 |
| P2-7 | `resume` 只断言全 skipped，不校验 `contract_hash/inputs_hash` 是否真未变 | `drive_e2e.py:216-222` | 假报 skipped 也能过 |
| P2-8 | `report_render.render_run` 硬编码 `attempt=1`，忽略重试后的 attempt>1 | `report_render.py:169` | 多 attempt 渲染取错版本 |
| P2-9 | publish 的 C8 由 `_write_json` 直接覆写，未走 `store.save_contract` 归档 | `runner.py:254` | 旧回执不版本化，与「通过后不可变」张力 |
| P2-10 | 台账 RUN_ACCEPTED 按 `(type,run_id,phase,gate)` 去重，重复 run 不再落账；`SKILL.md:76` 称每次成功 run 都追加 | `runner.py:139-143` | 文档与实现不符 |
| P2-11 | 注释漂移：`agents/__init__.py:1` 写「六能力单元」、`gates.py:1` 写「G1–G4」 | 两处 | 低风险但会误导 |
| P2-12 | `agents/tools.py:56` 的 `append_ledger_event` 未注册进 `TOOL_REGISTRY`，无 agent 使用 | `roles.py:58-65` | 孤儿工具 |

### P3　内容层与数据层细节

1. **§14 布局偏离 4 处**：`content/industries/economy/selftest/reports/zh/`（lang 子目录仅区域路径允许）；`macro-outlook/prompts/business-config.md`（reports 之外）；两份 `manual-checklist.md` 置于 `reports/` 内；`baseline-deck.html` 未配对且落 reports/。
2. **配对统计**：97 份产物中 45 对 md/html；日本 42 对齐全。html-only 2（`baseline-deck.html`、`economy_2026-12.html`），md-only 5（2 清单、README、EXTERNAL_REFERENCE、business-config）。
3. **EXTERNAL_REFERENCE 口径矛盾**：`content/regions/japan/EXTERNAL_REFERENCE.md` 声明该区为历史导入参考素材、不含契约链、不参与对账；但被抽样的 `2026-11-ssw-driver.md:5` 标「已审计 AUD-202611-003」，`2026-12-career-driver.md:5` 与 `:7` 同时出现「已审计」与「未提交审计」。
4. **报告引用密度不均**：`2026-11-ssw-driver.md` 有 Source 87 处；`2026-12-career-driver.md` 仅 8 处，多靠内部指向。抽样见无 ref 句（如 `:52`、`:81`、`:99`、`:115`），其中 `:115` 为无来源的绝对因果断言（待核实是否越界）。
5. **japan 指标基线跨主题指向**：5 项 `baseline_ref` 全部指向 `content/industries/logistics/reports/2026-11-career-driver.md`（`themes/japan/profile.json:34-38`）。
6. **`runner.py:164`** 主题未命中时回退取任意 `manual-checklist.md`，可能错配他主题清单。

## 4. 快照登记对账

| 主题 | raw | 已登记 | 未登记 |
|---|---|---|---|
| economy/global/macro-outlook | 4 | 4 | 0 |
| economy/selftest | 1 | 0 | 1 |
| japan/2026-11 | 4 | 0 | 4 |
| technology/2026-12 | 6 | 0 | 6 |
| technology/global/ai-governance | 1 | 1 | 0 |
| **合计** | **16** | **5** | **11** |

注：`technology/2026-12/01-nist-si-rmf-framework.md` 与已登记的 `nist-si-rmf.md` 主题相同但 sha256 不同，不能互相顶替。

## 5. 蓝图自身可疑处

1. **非官方来源无合法通路**：§1.2（`bp:27`）允许非官方作线索，但 Screener 职责是过滤非官方（`bp:90`）、G1 又查禁用源命中——线索如何既被采用又不违反 G2，未定义路径。
2. **`zh_as_lead_only` 语义不明**：`profile` 示例（`bp:120`）与该字段同「禁止中文站点进白名单」（`bp:292`）的关系无判定标准。
3. **五级枚举无推导**：`design-rationale.md:75` 自认只有使用没有 derivation；`inference` 与 `single_source` 边界无可操作定义（`dr:76`）——与「无判据即未定义」自相矛盾。
4. **「通过后版本化不可变」（`bp:166`）与复盘回写阈值（`bp:427`）的张力**未说明哪些字段可变。
5. **C0–C8 命名歧义**：七单元却九契约，计数口径未显式声明。
6. **§13.2 状态机只列 G1–G4**（`bp:316`），G5 漏列，与 §7/§12 不一致。
7. **`bp:332` 自述「实测跑通」**属叙述性声明，非可离线核验判据。

## 6. 建议行动（按性价比排序）

1. 处置 P0 的未归属暂存迁移，避免误入提交。
2. 修 P2-1：把 `contracts.py:157` 改为「重算 != 自报即失败」，与 AGENTS 一致（或改文档承认只拦高报）。
3. 统一版本号为 3.2（3 处常量），修正两处注释漂移。
4. 补登 11 份 raw 快照到 `data/processed/**/source_registry.json`。
5. 把「IDE 模型不可用即停」落成可自检的探测，或改写声明。
6. 强化 `drive_e2e.py` 的 `theme` 与 `resume` 判据；`block` 增加 failures 内容断言；同步 `SKILL.md` 功能地图与 mode 表。
7. 澄清 EXTERNAL_REFERENCE 区的审计标注口径（要么去掉报告内的「已审计」字样，要么纳入对账）。

## 7. 待核实

- `content/regions/japan/reports/*` 抽样报告的等级表（S1/A1…）是否与 `normalize_level` 的五级枚举同一体系——蓝图未给映射，无法自动核对。
- 日本 84 份报告是否应计入 `content_layer` 门禁口径（当前 `verify.py` 将其排除，自产产物计 5 份）——需平台负责人确认口径是否符合 §14 原意。
- P0 迁移的意图归属。
