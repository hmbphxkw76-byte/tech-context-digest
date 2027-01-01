# 平台治理评审报告（2027-01-01 · 必治闭环 · 第 3 轮 · 新治理周期 1）

## 一、评估口径

- 方法本体：`engine/docs/agent-skills/platform-governance-review.md`（五步法）；结论分级：已核验／部分核验／推断／待核实。
- 本轮范围：**聚焦「架构蓝图 ↔ 实施 ↔ 功能实现」三方在本轮最新提交后的对齐**，重点核验
  `f577100`（骨架/蓝图一致性机器化与契约链接线）、`dcae198`（有界收敛闭环）两笔提交的实现是否符合
  `AGENTS.md` 硬约束与 `engine/docs/rebuild-blueprint.md` v3.4（含 §21 治理闭环条款）。
- 其余维度沿用 `governance-review-2027-01-01-bi-zhi-2.md` 的已核验结论，本轮未重复取证（见 §三 标注）。
- 取证方式：只读检查 + 真实门禁/e2e 运行 + 台账哈希链与 seq 对账；不采信自述。
- 本轮为**连续 3 个新治理周期**的第 1 个（`begin_cycle`：cycles 0→1，prev_cycle=done）。

## 二、运行证据（原文）

### 2.1 起飞前门禁（`tcd-dispatch` 第 0 步）

```
python -m engine verify → rc=0；无 FAIL/SKIP；末行「== 全部通过 ==」
  含 governance / gov_model / gov_formal / gov_ledger 四项；gov_ledger: 未闭 0／总计 18；phase=done round=7
git status --short → 仅本次会话产生的两份台账文件（governance_gaps.json / ledger.jsonl），无无关改动
HEAD = f577100（feat(governance): 必治第2周期——骨架/蓝图一致性机器化与契约链接线）
```

### 2.2 端到端驱动（`engine/verification/scripts/drive_e2e.py`，逐 mode 取真实退出码）

| mode | rc | mode | rc |
|---|---|---|---|
| doctor | 0 | crash | 0 |
| happy | 0 | block | 0 |
| resume | 0 | **theme economy** | **0** |
| tamper | 0 | **theme japan** | **1** |
| lineage | 0 | **theme technology** | **1** |
| cleanup | 0 | | |

失败原文（稳定复现，重跑一致）：

```
theme japan      author failed  骨架与注册表不一致（hint 未唯一命中，按全部变体比对）：
                                [标准骨架（多数主题）] 节数 5 != 12；[医疗养老主题] 5 != 12；[家庭育儿主题] 5 != 12
theme technology author failed  骨架与注册表不一致（hint 未唯一命中，按全部变体比对）：
                                [治理框架追踪骨架（AI 安全）] 节数 5 != 7
```

台账对两次拦截留有硬证据（本轮追加，append-only）：

```
seq 298  GATE_BLOCKED  run_id=verify-japan       gate=G4 phase=author reason=骨架与注册表不一致…节数 5 != 12
seq 299  GATE_BLOCKED  run_id=verify-technology  gate=G4 phase=author reason=骨架与注册表不一致…节数 5 != 7
```

### 2.3 台账并发安全复核

- 跑 e2e 前备份 `engine/run_log/ledger.jsonl` → `runtime/ledger.backup-cycle1.jsonl`（295 行，sha256 `991d9043…`）。
- 跑完比对：**前 295 行逐行一致**（本会话无并发写入）；追加 `seq 296–299`（RECEIPT×2 + GATE_BLOCKED×2），均为本轮自测事件。
- 依「台账只做追加、不删改」，保留追加事件，不恢复备份。

## 三、十维度比对（本轮聚焦项）

| 维度 | 结论（分级） | 证据 |
|---|---|---|
| 验证资产（drive_e2e 判据强度） | **发现缺口 G1** | 见 §四；`engine/verification/SKILL.md:50` 声明 `theme <theme>` 应「八阶段全 accepted」 |
| 功能地图与 mode 对应 | 部分核验：`skeleton-parity`/`blueprint-parity` 两特性文件已登记（`features/README.md`），但 theme mode 判据被夹具缺陷架空 | `engine/verification/features/skeleton-parity.md` |
| 门禁真实性 | 已核验：`verify` 全绿且经独立复算；G4 对不合规夹具**确实拦截**（seq 298/299），非橡皮章 | §2.1/§2.2 |
| 治理框架本体（R1–R4） | 已核验：常量与判据在三处载体一致，详见 §五 | `governance.py` / `Governance.tla` / `governance_model.py` |
| 文档一致性 | 已核验：`verification/SKILL.md:50` 与 `features/multi-theme.md` 的 promise 未被满足（即 G1 的另一面） | 同上 |
| 契约 C0–C8 / 阶段门 G1–G5 / 定级 / 引用呈现 / 来源政策 / CrewAI / LLM 通道 / 主题零代码 / 内容层数据 | 沿用上轮已核验结论，本轮未发现变化信号（`verify` 对应门禁均 OK） | `governance-review-2027-01-01-bi-zhi-2.md` §三 |

## 四、缺口清单

### G1（新发现）　e2e theme 夹具硬编码 economy 骨架，导致「任意主题零代码接入」在验证层失效

- **`gap_id`：`engine:verification:theme-fixture-structure-hardcoded`**（稳定标识，不含行号）
- **严重级别：P1**
- **现象**：`theme japan`、`theme technology` 两个 mode 稳定 rc=1，均在 author 阶段被 G4 拦下；`theme economy` 恰好通过。
- **根因（已核验）**：
  - `engine/verification/scripts/drive_e2e.py:44-50` 定义 `C6_TITLES`＝economy/global-macro-outlook 的 5 节注册骨架，并在 `:117` 由 `theme_payloads()` 对**所有主题**套用 `c6_sections()`；
  - 注册表现值为 12 节（japan 各变体）/ 7 节（technology），故逐字比对必然失败；
  - `skeleton.resolve_variants()` 的 hint 匹配（`skeleton.py:166-170`）按 run 标识整词匹配变体 `themes` 列表，`verify-japan` / `verify-technology` / `global/macro-outlook` 均无法命中（实测 `unique=False`），于是退化为「与全部变体比对」。
- **引入点（已核验）**：提交 `f577100` 把夹具从 1 节「读数」改为 economy 注册骨架（5 节）以适配新 G4，但未做主题参数化；提交说明称「e2e 合成夹具改为合规注册骨架……e2e 五场景全 PASS」，与实测不符（当时未覆盖非 economy 主题）。
- **影响**：`engine/verification/SKILL.md:50` 与 `features/multi-theme.md` 声明的「任选主题造 run → 八阶段全 accepted」在 japan/technology 上不成立；生产路径 G4 本身正确，受影响的是**验证资产的可信度**（e2e 判据对多数主题失效），故定 P1 而非 P0。
- **蓝图依据**：`rebuild-blueprint.md:23`「未来任意主题…不改底座代码」、`:438`「新主题零代码接入」；§12.1/§15 将 `drive_e2e` 列为验证资产。
- **处置建议（供人工裁定，本轮不自动实施）**：
  - F-A：`theme_payloads()` 改为读 `themes/<theme>/report_structures.yaml`，按 scope/主题选取变体骨架构造 `C6.sections`；无法唯一确定时显式报错退出，**不得静默套 economy 模板**。
  - F-B：修正 hint 传递链，使 e2e 的 run 标识能命中注册表 `themes` 列表（如 `mode_theme` 传主题段，或 `resolve_variants` 支持受控的子串匹配并同步收紧判据说明）。注意 F-B 涉及放宽匹配口径，须评估是否让真实漂移漏过。
  - F-C：`features/multi-theme.md` 补充判据边界说明（哪些主题/变体可被唯一命中）。

## 五、蓝图自身可疑处与待核实项

1. **（已核验·非缺口）`Governance.tla` 的相位集合不含 `idle`**：`Phases == {"audit","fix","verify","done","escalated"}`（`Governance.tla:24`），而 `governance.py:54` 含 `idle`。判定为形式化抽象：模型只刻画**自动推进子图**，`idle` 是等待人工的开局态；`governance_model.py:34-36` 对此有显式声明，§21 亦只承诺「自动转移子图无环」。若要求逐值同集合，属架构变更，须人工确认。
2. **（已核验·非缺口）`CYCLE_LIMIT` 无 TLA/cfg 载体**：仅存在于 `governance.py:50`、台账 `max_cycles` 与 `governance_model.py:34`；后者注明「主 TLA 模型不含该维，另由 cycle_probe 穷举背书」，与 §21 表格一致。
3. **（待核实）其余九维度未在本轮重新取证**，仅以 `verify` 全绿作为未变化信号；如需完整十维度复核，建议另行安排一轮专项审计。

## 六、结论与处置

- **R3 回归守卫已触发**：本周期由 `begin_cycle` 开启（`prev_cycle=done`），首次审计即发现新 gap G1，`record_audit` 将置 `regressed=True`。
- 因此 `escalations()` 非空 → `next_action=ESCALATE`；`check_governance_ledger` 亦将因「存在回归未处置」转 **FAIL**。
- 依 `AGENTS.md`「必治有界收敛」与 `platform-governance-review.md` §4.1，本轮**停手升级人工**：不自动修复 G1，不放宽任何判据以求绿灯。
- 定性参考：G1 由**本周期开始前的提交 `f577100`** 引入，并非本周期修复所产生；但按 R3 的机器判据，仍须人工先裁定「修复引入 vs 审计口径变化」，方可续跑。

## 七、修复与销账留痕（人工裁定后）

人工裁定（本会话确认）：授权修复 G1。执行序列与证据如下。

### 7.1 变更清单（仅 1 个文件）

`engine/verification/scripts/drive_e2e.py`：删除硬编码 `C6_TITLES`，新增 `structure_titles(theme, scope)`
从 `themes/<theme>/report_structures.yaml` 经 `skeleton.resolve_variants` 取合规骨架标题；`c6_sections()` 参数化；
`theme_payloads()` 与 `payloads()` 均走注册表；seed 打印所选变体用途。**未改动** `gates.py`/`runner.py`/`skeleton.py` 等生产判据。

### 7.2 复验证据（原文）

```
drive_e2e: doctor/happy/resume/tamper/lineage/crash/block/cleanup 均 rc=0
           theme economy rc=0；theme japan rc=0；theme technology rc=0
[fixture] 主题 japan 骨架变体：标准骨架（多数主题）      → 八阶段全 accepted
[fixture] 主题 technology 骨架变体：治理框架追踪骨架（AI 安全） → 八阶段全 accepted
python -m engine verify → EXIT=0「== 全部通过 ==」；run_products 恢复 OK（复验 1 个 run）
```

### 7.3 台账处置

| 动作 | 结果 |
|---|---|
| `mark_escalated(G1, 人工裁定留痕)` | G1 → `escalated`（终态冻结，R4）；会话 → `escalated` |
| `reset_session("人工裁定续跑：G1 已修复并复验")` | `phase=idle, round=0, cycles=2`，回归信号清除 |
| 收尾 `python -m engine verify` | EXIT=0；`gov_ledger`：未闭 0／总计 19 |

> 说明：G1 已由本轮修复并复验，但依 R3 出口登记为 `escalated` 冻结（不再自动重开），
> 措辞上的「升级」指**人工接管处置**，非「未解决」。

### 7.4 本周期结论

**架构蓝图 ↔ 实施 ↔ 功能实现**：本轮发现 1 处实施偏离（G1，验证资产夹具），已修复并复验；
治理框架本体（R1–R4 / 常量 / TLC 对账）经独立取证未发现不一致；其余维度沿用上轮已核验结论。
本周期收敛路径为「审计 → 人工裁定 → 修复 → 销账」，`cycles` 1→2。

