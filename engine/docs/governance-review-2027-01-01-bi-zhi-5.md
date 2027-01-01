# 平台治理评审报告（2027-01-01 · 必治闭环 · 第 5 份 · 新治理周期 3 · 收官）

## 一、评估口径

- 方法本体：`engine/docs/agent-skills/platform-governance-review.md`（五步法）；分级：已核验／部分核验／推断／待核实。
- 本轮范围：**不依赖 `verify` 自证的独立复算**——契约链覆盖、定级重算方向、引用闭合三项手工/独立运算；
  并对「C3/C8 未被 `contract_problems` 校验」这一疑点以蓝图条款定性。
- 会话态：`begin_cycle` 开启，`cycles=3`（**已达 `CYCLE_LIMIT`**），`prev_cycle=done`。
- 取证方式：只读检查 + 真实门禁/e2e 运行 + 独立复算；不采信自述。

## 二、运行证据（原文）

### 2.1 端到端驱动（全量）

```
doctor / happy / resume / tamper / lineage / crash / block / cleanup  均 rc=0
theme economy rc=0   theme japan rc=0   theme technology rc=0（八阶段全 accepted）
```

### 2.2 聚合门禁

```
python -m engine verify → EXIT=0「== 全部通过 ==」
  governance / gov_model / gov_formal / gov_ledger 四项 OK
  gov_ledger：未闭 0／总计 19；phase=done round=0
```

### 2.3 独立复算（不采信门禁自证）

| 项 | 方法 | 结果 |
|---|---|---|
| 定级重算 | 取真实 run `runtime/agent/f9b850017687801b/1` 的 C4.claims，按 `contracts.recompute_level` 判据逐条手工复算并比对 `self_level` | **7/7 一致**（clm-01–04/07=`official_verified`；clm-05/06=`single_source`） |
| 引用闭合 | 同 run C6：无 ref 句子数、断裂引用数、决策件数 | **0 / 0 / 5**（达标） |
| 契约写入唯一入口 | 读 `store.save_contract` 与其调用方 | `store.py:57` 为唯一入口，`:63` 调 `contract_problems`，不合格抛 `ContractInvalid` 拒写 |

## 三、十维度比对（本轮聚焦）

| 维度 | 结论（分级） | 依据 |
|---|---|---|
| 契约 C0–C8 | 已核验：校验覆盖与蓝图一致 | 见 §四 疑点证伪 |
| 定级规则 | 已核验：重算方向与自报一致 | §2.3 独立复算 7/7 |
| 引用与呈现 | 已核验 | §2.3（0 无 ref / 0 断裂 / decisions 非空） |
| 来源政策 / CrewAI / LLM 通道 / 骨架校验 / 主题零代码 / 内容层数据 | 沿用 `bi-zhi-3`/`bi-zhi-4` 结论，本轮门禁无变化信号 | 对应门禁均 OK |
| 验证资产 | 已核验：周期①修复稳定，无回归 | §2.1 全量 rc=0 |

## 四、疑点证伪（独立取证推翻的初判）

**疑点**：子代理初判「`contract_problems()` 覆盖 C0/C1/C2/C4/C5/C6/C7，缺 C3、C8」，疑似与 AGENTS.md「契约 C0–C8」声明不符。

**以蓝图为准复核后判定：非缺口。**

- **C3**：`rebuild-blueprint.md` §6 表格明示 C3「**不设契约类**：由调度器对 C3 产物做结构检查，见 §13.6 例外二」。实现侧 `engine/scheduler/runner.py:61-69` 的 `_structure_problems("C3", …)` 已执行该检查（items 列表、caliber_map、timeline 缺失即拦），并有反例 D5（`:453-455`）。豁免是**显式设计**。
- **C8**：蓝图 §6 定义为「调度器合成」，字段由合成路径保证；`Receipt.validate()`（`contracts.py:387`）仅两条弱校验且无调用方，属**死代码**，但回执一致性另有 `ledger`/`ledger_condition` 门禁承担，实际风险可忽略。建议后续清理该死代码（低优先级，非本轮缺口）。

> 结论：AGENTS.md 所称「契约 C0–C8」指**契约链定义**，而「字段与判定」的机器落点对 C3/C8 分别由调度器结构检查与回执门禁承担，与蓝图一致。

## 五、缺口清单

**本轮无新增未闭 gap。**

- `engine:verification:theme-fixture-structure-hardcoded`：`escalated`（R4 冻结，人工接管处置并修复）。
- 既有 `accepted_boundary` 3 项保持冻结，未重现。

## 六、结论与收官状态

- 本周期审计无未闭 gap + 机器校验绿 → `converged`：`phase=done, round=0`（零步收敛）。
- **`cycles=3` 已达 `CYCLE_LIMIT`**：依 R1′，此后再开新周期将被 `CycleLimitExhausted` 拒绝（机器背书，非故障）。
- 连续三轮闭环对齐结论：**架构蓝图 ↔ 实施 ↔ 功能实现一致**；唯一偏离（G1 验证资产夹具）已在周期①修复并复验，未引入回归。
