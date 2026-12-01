# 全球宏观经济趋势 · 月度提示词（prompt-monthly-monitor）

> **用途**：周期性（每月）刷新三大指标组与数据看板，产出十节月报；触发器命中时对应分组重点更新。
> **产出**：自包含 HTML 月报，落盘 `{{OUTPUT_PATH}}`（`reports/{{YYYY-MM}}_monthly.html`，md 源同名共存）。
>
> **继承声明（四层体系）**：本文件 = [通用基座](../../../../engine/templates/prompt-generic-base.md) × [监测报告通用规范](../../../../engine/templates/monitoring-common-spec.md) × [market-monitoring 月度类型模板](../../../../engine/templates/market-monitoring/prompt-monthly-monitor-template.md) × [业务专属配置](./business-config.md)。冲突时以本文件为准。

---

## 运行变量（每次运行前填写）

```
{{CURRENT_DATE}}          = 本次执行日期，格式 YYYY-MM-DD
{{PERIOD}}                = 本期周期标识 YYYY-MM（月报命名与标题锚定此月份）
{{PREVIOUS_REPORT_PATH}}  = reports/ 中最近一期月报（首期为空，仅锚定首期月报）
{{BASELINE_REPORT_PATH}}  = reports/ 首期月报（结构与结论锚；首期运行后回填实际文件名，见 business-config.md）
{{REGISTRY_PATH}}         = data/processed/economy/trends/economy_trend_ledger.md（业务配置固定值）
{{OUTPUT_PATH}}           = reports/{{PERIOD}}_monthly.html
{{REPORT_VERSION}}        = 本次版本号，格式 vYYYY.MM.DD
```

其余固定值（`{{REGION}}` / `{{TOPIC}}` / `{{CADENCE}}` / `{{REPO_RAW_URL_BASE}}` / `{{FRESHNESS_PRIORITY}}` / `{{SOURCE_LANGUAGE_RULE}}`）读自 business-config.md 第一节。

**任务目标**：以英文公开来源为依据、以上期月报为对比锚，完成「核验 → 判定 → 偏离 → 缺口 → 观察」闭环；十节结构与首期月报逐字一致；继承已修正事实清单；无实质变化时降级为核验轻运行（台账标注「截至 {{CURRENT_DATE}} 无更新」），不得虚构变化；与上期读数时点仅隔 1 日时在报告头部标注「T+1 刷新」。

---

## 一、节拍与触发

月节拍 + 事件触发升级设计见[月度类型模板第一节](../../../../engine/templates/market-monitoring/prompt-monthly-monitor-template.md)；触发器清单见业务配置第七节，命中即当期核实并升级对应指标组，不等待下月窗口。

## 二、业务硬性约束

1. **事实与推断分离**：【事实】/【预测】（带来源与置信度）/「推断」显式标注；媒体转述标「需核实原文」并回官方页校验。
2. **口径纪律**：同一指标多口径并列（同比与环比、headline 与核心、HICP 与 CPI、不变价与名义、年化季率），不平均、不静默择一；跨机构数字不可相加；「全球主要经济体」范围口径须逐处注明（G20 / IMF WEO 等）。
3. **反方证据**：对核心结论的公开质疑必须收录进「风险与不确定性」。
4. **结论边界**：可执行启示标「推断」，只给「条件 → 判读 → 框架性含义 → 风险提示」；不给汇率点位与仓位建议；来源语言规则与全篇来源边界见业务配置第一、四节。

## 三、十节固定结构（业务固化锚，不得增删节、调整顺序）

1. **决策摘要**：市场状态 + 信号矩阵计数 + 是否翻转；本期性质（T+0 / T+1 / 空窗）；按 G1–G3 展开要点。
2. **关键数字卡**：12–16 张，每张含指标名、数值（含单位）、统计周期、发布日期、来源简称 + 卡片内行内链接；标注「实际值 / 预测值 F / 计划值」。
3. **月度指标逐项对比**：按 G1–G3 分组逐组呈现；每行：编号、指标、上期值、本期读数、方向、信号 / 阈值距离、来源（机构 · 周期 · 发布日 · 核验状态）；口径冲突并列呈现。
4. **信号灯判定**：K01–K13 先行信号矩阵（注明「较上期是否变化」）；信号规则逐条判定（阈值、本期读数、判定、确认进度）；三层合成结果。
5. **与首期基线的偏离**：逐项基线值、本期值、偏离度、性质（复核确认 / 修订 / 结构性 / 版本修正 / 无新期）。
6. **专题与风险传导**：触发器命中或红线临近时的专题分析（如关税冲击、能源供给），含传导链与情景。
7. **数据缺口与未核验项**：编号、缺口项、应为 / 预计时点、本期状态、影响与处理。
8. **下期观察清单**：8–10 条，带日期与触发条件。
9. **行动协议**：五要素（动作 / 触发条件 / 责任角色 / 时限 / 验证指标）+ 三档优先级。
10. **台账更新编号与来源**：更新编号按五类分组；来源清单（级别、机构 / 文件、统计周期、发布日期）。

## 四、执行步骤

1. 填变量 → 读 `{{PREVIOUS_REPORT_PATH}}` 与 `{{BASELINE_REPORT_PATH}}`（首期月报，结构与结论锚），提取台账「已修正事实清单」全部条目（防回退）。
2. 按来源分级采集本月新事实（业务配置第四节机构清单；建议按渠道并行研究子代理，逐点引用 URL）。
3. 逐组更新指标；数据看板逐行核对并回写台账（逐项填「是否更新」，未变动项注明「截至 {{CURRENT_DATE}} 无更新」）。
4. 撰写十节月报（顶部导航锚点与节标题逐字一致；表格 `class="fixed"` + 百分比列宽），落盘 `{{OUTPUT_PATH}}`。
5. 生成英文单语版 `reports/en/{{PERIOD}}_monthly.md`（同名同结构），由 `md2html.py` 统一转换。

## 五、渲染与交付

- md + HTML 双格式交付；HTML 由 `md2html.py` 从 md 生成（canonical 设计系统）。
- 命名遵循仓库统一约定；月报按归档保留策略执行（monthly 18 期，hub 近 6 个月直展 + 6–18 月折叠）。

## 六、结果验证

```powershell
python engine/tools/validate.py                    # 0 错误
python engine/tools/lint_reports.py                # 0 错误
python engine/tools/compliance_check.py --file content/economy/trends/reports/{{PERIOD}}_monthly.html
python engine/tools/build_index.py && python engine/tools/build_hub.py
```

---

## 版本记录

| 版本 | 日期 | 变更 | 说明 |
|---|---|---|---|
| v1.0 | 2026-12-01 | 初始版本 | 按 market-monitoring 月度类型模板实例化（八节骨架对齐业务配置 G1–G3 指标组），替代原周报提示词 |
