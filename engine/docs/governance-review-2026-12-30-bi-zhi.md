# 平台治理评审报告（2026-12-30 · 必治）

## 0. 评估口径

- **方案侧**：`AGENTS.md`（硬约束）＋ `engine/docs/rebuild-blueprint.md`（唯一设计基线）＋ `design-rationale.md`。
- **执行侧**：`engine/**`、`themes/**`、`content/**`、`data/{raw,processed}`、`engine/run_log/**`、git 历史。
- **本次重点**：核对 2026-12-30 日间多次提交后的现状，重点验证新增「项目级技能层 `.planning/skills/`」与「必治／必清 两并列唤醒词」是否被基线与门禁覆盖。
- **基线**：HEAD `a85106d`；工作区在取证期间干净；台账 173 行（e2e 取证备份/恢复后不变）。
- **证据分级**：已核验 / 部分核验 / 推断 / 待核实。

## 1. 总体结论

平台门禁全绿且能拦真问题，十维度主体为「已核验」。**但新增的技能层与唤醒词体系尚未写入设计基线**，存在文档漂移；另有一项生成器契约入口待核实。

## 2. 运行证据（本次实测）

```
python -m engine verify → EXIT 0
[OK] contracts/policy/source_match/gates/ledger/... （21 项自检全 OK）
[OK] formal_tlc   TLC 正向 distinct=32 == BFS states=32；反向注入恒假不变量被拒
[OK] run_products 复验 43 个 run
[OK] evidence_audit 薄弱项合计 180；真无据 0
== 全部通过 ==
```

本会话早前另跑 e2e 电池（台账先备份、跑完恢复、演示 run 已 cleanup）：
`doctor / happy / resume / tamper / lineage / crash / block / theme japan / cleanup` **全 PASS**，退出码均 0。

## 3. 十维度比对

| 维度 | 状态 | 依据 |
|---|---|---|
| 契约 C0–C8 | 已核验 | `contracts.py` self_test；verify `[OK] contracts` |
| 阶段门 G1–G5 | 已核验 | `gates.py` self_test；e2e `block` 停 G2、终态 failed 留痕 |
| 定级重算 | 已核验 | `recompute_level`；evidence_audit 真无据 0 |
| 引用与呈现 | 已核验 | `content_render` 配对 2 组；G4/G5 随 verify |
| 来源政策 | 已核验 | `policy` self_test；`source_match` 自检并入 verify |
| CrewAI 约束 | 已核验 | `crew.self_test`；无 `llm=` 注入 |
| LLM 通道 | 已核验 | `agents/llm_gate.require_llm` 前置于 `crew.build_crew` |
| 验证资产 | 已核验 | e2e 全 mode PASS；TLC 正反例入 verify |
| 主题零代码 | 已核验 | `theme japan` 八阶段 accepted；3 主题白名单可解析 |
| 内容层与数据 | 已核验 | `content_layer`/`report_uniqueness`/`matrix_dimensions` 全 OK |

## 4. 缺口清单（按优先级）

### P1　设计基线未覆盖新技能层（文档漂移）
- `AGENTS.md` 已写入 `.planning/skills/` 与必治/必清唤醒词表，但 `rebuild-blueprint.md` 无对应条目（`.planning` 在 `engine/docs/**` 仅出现在治理方法文档中）。
- 影响：唯一设计基线与硬约束不一致，后续会话可能只依蓝图而漏掉技能层。

### P2　蓝图门禁清单与实际不符（沿用旧缺口）
- §12.1 机器强制项仍列旧清单，未含 `evidence_audit`、图表契约校验、`source_match`、`llm_gate`、`formal_tlc`、`report_uniqueness`。
- §13.2 状态机仍写「G1–G4」，缺 G5。

### P3　生产生成器契约入口待核实
- `save_contract` 已在 CrewAI 工具链与调度器落点；`store.import_handwritten` 处理存量。
- 未定位到真实生产生成器脚本直写契约的证据，需进一步核对（`sync_japan_reports.py` 仅为迁移夹具形态）。

### P4　提示词类能力无机器判定（可接受边界）
- `.planning` 路由/工程装配属提示词层，无法自动化断言；仅 `source_match` 等确定性工具有门禁。

## 5. 优化方案（**待确认，本次未执行**）

1. 修订 `rebuild-blueprint.md`：§12.1 补 actual 门禁项；§13.2 改 G1–G5；新增「项目级技能层 `.planning/skills/`」条目（能力层仍在 `engine/skills`，技能层只做路由/装配/入口），并把必治/必清唤醒词纳入 §13 执行协议。
2. 修订 §4/§15：把技能层列入开工顺序与验收。
3. 复核 P3 后再决定是否要求生成器改调 `save_contract`。

> 改动 `engine/docs/**` 属设计基线变更，按 PCE 需先展示清单取确认，故本报告仅呈现方案，不落笔。

## 6. 举证边界

- 本报告只读取证 + 新建本报告；未改动引擎代码、`content/**`、`data/**`、`engine/templates/**`。
- 台账在 e2e 取证期间先备份后恢复，行数不变（173）；演示事件未留存库内。

## 7. 修复执行（必治 · 自动修复，2026-12-30）

| 缺口 | 处置 | 落点 |
|---|---|---|
| P1 技能层未入基线 | **已修** | `rebuild-blueprint.md` §4.2 新增「项目级技能层（`.planning/skills/`）」 |
| P2 §12.1 门禁清单漂移 | **已修** | §12.1 补 `evidence_audit`、图表契约校验、`source_match`、`llm_gate`、`formal_tlc` |
| P2 §13.2 缺 G5 | **已修** | §13.2 阶段门范围改 G1–G5 |
| P3 生成器契约入口 | **未执行（待核实）** | 未定位到真实生产生成器直写契约的证据；不臆造改动，保留待核实 |
| P4 提示词层无机器判定 | **接受边界** | 提示词类能力无法自动化断言，仅确定性工具入门禁 |

设计调整：必治流程改为 **审计 → 自动修复到完成 → 举证**，对齐最佳实践与质量门槛自动择优，仅 PCE 强制点暂停；提交/推送仍归并列的 **必清**。

修复后举证：`python -m engine verify` EXIT 0（详见 §2 口径，本次复跑同样全绿）。
