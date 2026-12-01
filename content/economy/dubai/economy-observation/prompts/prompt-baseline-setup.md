# Dubai 经济观察 · 基线提示词（prompt-baseline-setup）

> **用途**：监测机制建立期的周期报告类型模板，产出首期基线报告与配套指标台账，作为后续月度报告的对比锚与制度基础。
> **产出**：自包含 HTML 基线报告，落盘 `{{OUTPUT_PATH}}`（`reports/{{YYYY-MM}}_baseline_report.html`，md 源同名共存）。
>
> **继承声明（四层体系）**：本文件 = [通用基座](../../../../../engine/templates/prompt-generic-base.md) × [监测报告通用规范](../../../../../engine/templates/monitoring-common-spec.md) × [market-monitoring 基线类型模板](../../../../../engine/templates/market-monitoring/prompt-baseline-setup-template.md) × [业务专属配置](./business-config.md)。冲突时以本文件为准。

---

## 运行变量（每次运行前填写）

```
{{CURRENT_DATE}}          = 本次执行日期，格式 YYYY-MM-DD
{{BASELINE_DATE}}         = 2026-12（基线锚月份）
{{REGISTRY_PATH}}         = data/processed/economy/dubai/economy-observation/dubai_econ_ledger.md（业务配置固定值）
{{OUTPUT_PATH}}           = reports/{{BASELINE_DATE}}_baseline_report.html
{{REPORT_VERSION}}        = vYYYY.MM.DD
```

其余固定值（`{{REGION}}` / `{{TOPIC}}` / `{{CADENCE}}` / `{{SOURCE_LANGUAGE_RULE}}` / `{{REPO_RAW_URL_BASE}}` / `{{FRESHNESS_PRIORITY}}`）读自 business-config.md 第一节。

**任务目标**：以英文公开来源为依据建立基线与机制——核验数据流、登记信号规则、锚定口径、给出首期读数；十节结构与本模板骨架逐字一致；无预填数据，全部取 `{{CURRENT_DATE}}` 前最新可得公开来源；与上期读数时点仅隔 1 日时在报告头部标注「T+1 刷新」。

---

## 一、基线定位

按[基线类型模板第一节](../../../../../engine/templates/market-monitoring/prompt-baseline-setup-template.md)执行：基线为对比锚而非普通首期；无「已修正事实清单」（产生后逐条补记）；须完整定义数据流、指标体系、信号规则、监测日历与数据治理；明确基线日所处发布窗口位置与「应发布但未发布」清单。

## 二、业务硬性约束

1. **事实与推断分离**：【事实】/【预测】/「推断」显式标注；媒体转述标「需核实原文」并回官方页校验。
2. **口径纪律**：UAE 联邦 vs 迪拜市口径、DLD 注册 vs 中介成交口径并列呈现，不静默择一；同比与环比、名义与实际不得混用。
3. **反方证据**：对核心结论的公开质疑必须收录进「风险与局限」。
4. **结论边界**：可执行启示标「推断」，只给「条件 → 判读 → 框架性含义 → 风险提示」；来源语言规则见业务配置第一、四节（仅英文）。

## 三、十节固定结构（不得增删节、调整顺序）

1. **执行摘要：结论先行**——核心判断 + 3 条支撑论据（含数据、口径、来源）+ 先行信号综述（红 / 绿 / 灰灯计数 + 方向）+ 关键数字卡 + 来源与时点。
2. **持续监测机制设计**——数据流（来源层 → 台账层 → 信号规则层 → 决策输出层）、三级监测节拍、宏观 → 目标市场传导链（先行 / 中间 / 时滞 / 验证）。
3. **多维指标体系与来源**——G1–G4 维度总表、官方权威来源与发布节奏表、口径冲突标注。
4. **首期基线数据（2026-12）**——按 G1–G4 展开「读数 + 口径 + 来源」；只呈现读数与口径，不做信号判定与预测。
5. **先行指标判读**——沿第 2 节传导链合成方向性判断；信号网格 + 反向声音（≥2 条）。
6. **信号规则与决策框架**——K01–K10 阈值表（取自台账）、条件化决策框架、边界说明；只给规则不给本期判定结论。
7. **月 / 季 / 年监测日历**——时点来自第 3 节发布节奏。
8. **数据治理：来源分级、口径优先与核验状态**——来源分级表、口径裁决规则、未核验项单列。
9. **风险、局限与监测盲区**——市场与资产风险 + 机制局限。
10. **交付物与后续运行方式**——交付物表与运行说明。

## 四、执行步骤

1. 填变量 → 按来源分级采集基线日最新可得事实（建议按渠道并行研究子代理，逐点引用 URL）。
2. 建立台账全部工作表（指标追踪、信号规则、来源清单、监测日历、首期基线值、使用说明）。
3. 撰写十节基线报告，落盘 `{{OUTPUT_PATH}}`；顶部导航使用简化锚点导航（基线特例）。
4. 生成英文单语版 `reports/en/{{BASELINE_DATE}}_baseline_report.md`，由 `md2html.py` 统一转换。
5. 回填 `{{BASELINE_REPORT_PATH}}` 至 business-config 与后续周期提示词。

## 五、结果验证

```powershell
python engine/tools/validate.py                    # 0 错误
python engine/tools/lint_reports.py                # 0 错误
python engine/tools/compliance_check.py --file content/economy/dubai/economy-observation/reports/{{BASELINE_DATE}}_baseline_report.html
python engine/tools/build_index.py && python engine/tools/build_hub.py
```

---

## 版本记录

| 版本 | 日期 | 变更 | 说明 |
|---|---|---|---|
| v1.0 | 2026-12-01 | 初始版本 | 按 market-monitoring 基线类型模板实例化（G1–G4 维度，K01–K10 信号规则） |
