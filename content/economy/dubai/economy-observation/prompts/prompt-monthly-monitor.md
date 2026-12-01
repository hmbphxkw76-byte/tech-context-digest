# Dubai 经济观察 · 月度提示词（prompt-monthly-monitor）

> **用途**：周期性（每月）刷新四条主线与数据看板，产出十节月报；触发器命中时对应分组重点更新。
> **产出**：自包含 HTML 月报，落盘 `{{OUTPUT_PATH}}`（`reports/{{YYYY-MM}}_monthly.html`，md 源同名共存）。
>
> **继承声明（四层体系）**：本文件 = [通用基座](../../../../../engine/templates/prompt-generic-base.md) × [监测报告通用规范](../../../../../engine/templates/monitoring-common-spec.md) × [market-monitoring 月度类型模板](../../../../../engine/templates/market-monitoring/prompt-monthly-monitor-template.md) × [业务专属配置](./business-config.md)。冲突时以本文件为准。

---

## 运行变量（每次运行前填写）

```
{{CURRENT_DATE}}          = 本次执行日期，格式 YYYY-MM-DD
{{PERIOD}}                = 本期周期标识 YYYY-MM（月报命名与标题锚定此月份）
{{PREVIOUS_REPORT_PATH}}  = reports/ 中最近一期报告（基线或上一期月报）
{{BASELINE_REPORT_PATH}}  = reports/2026-12_baseline_report.html（结构与结论锚；首期后回填实际文件名）
{{REGISTRY_PATH}}         = data/processed/economy/dubai/economy-observation/dubai_econ_ledger.md（业务配置固定值）
{{OUTPUT_PATH}}           = reports/{{PERIOD}}_monthly.html
{{REPORT_VERSION}}        = 本次版本号，格式 vYYYY.MM.DD
```

其余固定值读自 business-config.md 第一节。

**任务目标**：以英文公开来源为依据、以上期报告为对比锚，完成「核验 → 判定 → 偏离 → 缺口 → 观察」闭环；十节结构与基线逐字一致；继承已修正事实清单；无实质变化时降级为核验轻运行；与上期读数时点仅隔 1 日时在报告头部标注「T+1 刷新」。

---

## 一、节拍与触发

月节拍 + 事件触发升级设计见[月度类型模板第一节](../../../../../engine/templates/market-monitoring/prompt-monthly-monitor-template.md)；触发器清单见 business-config 第七节（CBUAE / DSC / PMI → G1；机场客运 / 旅游统计 → G2；DLD 与机构季报 → G3；fDi 与财政 → G4）。

## 二、业务硬性约束

1. **事实与推断分离**：【事实】/【预测】/「推断」显式标注；媒体转述标「需核实原文」并回官方页校验。
2. **口径纪律**：UAE 联邦 vs 迪拜市 GDP / CPI 口径并列；DLD 注册 vs 中介成交不混用；同比 / 环比、名义 / 实际不混用。
3. **反方证据**：对核心结论的公开质疑必须收录进「风险与不确定性」。
4. **结论边界**：可执行启示标「推断」，只给「条件 → 判读 → 框架性含义 → 风险提示」；来源语言规则见 business-config 第一、四节（仅英文）。

## 三、十节固定结构（不得增删节、调整顺序）

1. **决策摘要**：市场状态 + 信号矩阵计数 + 是否翻转；按 G1–G4 展开要点。
2. **关键数字卡**：8–12 张，每张含指标名、数值（含单位）、统计周期、发布日期、来源简称 + 行内链接。
3. **月度指标逐项对比**：按 G1–G4 分组；每行：编号、指标、上期值、本期读数、方向、阈值距离、来源与等级。
4. **信号灯判定**：K01–K10 先行信号矩阵；信号规则逐条判定；三层合成结果。
5. **与基线的偏离**：逐项基线值、本期值、偏离度、性质（复核确认 / 修订 / 结构性 / 版本修正 / 无新期）。
6. **专题与风险传导**：触发器命中或红线临近时的专题分析（如油价—财政传导、航空客流），含传导链与情景。
7. **数据缺口与未核验项**：编号、缺口项、应为 / 预计时点、本期状态、影响与处理。
8. **下期观察清单**：8–10 条，带日期与触发条件。
9. **行动协议**：五要素（动作 / 触发条件 / 责任角色 / 时限 / 验证指标）+ 三档优先级。
10. **台账更新编号与来源**：更新编号按五类分组；来源清单（级别、机构 / 文件、统计周期、发布日期）。

## 四、执行步骤

1. 填变量 → 读 `{{PREVIOUS_REPORT_PATH}}` 与 `{{BASELINE_REPORT_PATH}}`，提取台账「已修正事实清单」全部条目（防回退）。
2. 按来源分级采集本月新事实（建议按渠道并行研究子代理，逐点引用 URL）。
3. 逐组更新指标；数据看板逐行核对并回写台账。
4. 撰写十节月报，落盘 `{{OUTPUT_PATH}}`。
5. 生成英文单语版 `reports/en/{{PERIOD}}_monthly.md`，由 `md2html.py` 统一转换。

## 五、渲染与交付

- md + HTML 双格式交付；HTML 由 `md2html.py` 从 md 生成。
- 命名遵循仓库统一约定；月报按归档保留策略执行（monthly 18 期）。

## 六、结果验证

```powershell
python engine/tools/validate.py                    # 0 错误
python engine/tools/lint_reports.py                # 0 错误
python engine/tools/compliance_check.py --file content/economy/dubai/economy-observation/reports/{{PERIOD}}_monthly.html
python engine/tools/build_index.py && python engine/tools/build_hub.py
```

---

## 版本记录

| 版本 | 日期 | 变更 | 说明 |
|---|---|---|---|
| v1.0 | 2026-12-01 | 初始版本 | 按 market-monitoring 月度类型模板实例化（G1–G4 指标组、十节骨架） |
