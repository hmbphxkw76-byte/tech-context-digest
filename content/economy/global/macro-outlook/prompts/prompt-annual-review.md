# 全球经济展望 · 年度提示词（市场指标监测型）

> **用途**：执行《全球经济展望》年度报告，动态获取英文权威来源，产出 `reports/{{YEAR}}_annual.html`（含 `.md` 源与 `reports/en/` 英文版）。可直接复制，替换顶部变量后提交执行。
> **继承声明（四层体系）**：本文件 = [通用基座](../../../../../engine/templates/prompt-generic-base.md) × [监测报告通用规范](../../../../../engine/templates/monitoring-common-spec.md) × [年度复盘类型模板](../../../../../engine/templates/market-monitoring/prompt-annual-review-template.md) × [业务专属配置](./business-config.md)。冲突时以本文件为准。

---

## 运行变量（每次运行前填写）

固定值见[业务配置](./business-config.md)第一节；运行时变量：

```
{{CURRENT_DATE}}         = 本次执行日期（YYYY-MM-DD）
{{YEAR}}                 = 被预测年份（如 2027）
{{DATA_CUTOFF}}          = 数据截止日（未发布时写最近已发布周期）
{{OUTPUT_PATH}}          = reports/{{YEAR}}_annual.html
{{PREVIOUS_REPORT_PATH}} = reports/ 最近一期年度报告（首期填「无」）
{{REPORT_VERSION}}       = vYYYY.MM.DD
```

**命名规则**：报告用「被预测年份」。例如 2027 年展望 → `reports/2027_annual.html`。

## 任务目标

作为全球宏观研究分析师，产出《{{YEAR}} 年全球经济展望》：

1. **增长与政策**：全球 / 发达 / EM 的 GDP 与通胀读数、主要央行政策利率路径（G1）。
2. **贸易与分工**：货物与服务贸易量、关税与供应链政策动向（G2）。
3. **货币与金融**：美元与主要货币、主权债务与金融条件（G3）。
4. **风险与分歧**：机构预测分歧并列、尾部风险与传导链（G4）。
5. **情景与决策矩阵**：低 / 中 / 高三情景 + 至少 4 行决策矩阵（条件组合 → 周期判读 → 框架性含义 → 风险提示）。
6. **盲区与未核验清单**：数据缺口、未核验条款、替代方案。

## 硬性约束

- 只采信[来源登记册](../../../data/processed/economy/global/macro-outlook/source_registry.json) tier 1–2；tier 3 仅作线索，tier 4 必须回官方页核验后才可使用。
- 每个论断携带来源指针；预测值与已发布实际值分列标注性质。
- 首年机制无自有历史预测：「预测 vs 实际偏离」改为「机构预测并列与分歧分析」，全程标注 ex-ante，不做事后拟合。
- 阈值与红线见[业务配置第五节](./business-config.md)（K01–K08、RL-01–RL-03）。
- 结论边界：只给「条件 → 判读 → 框架性含义 → 风险提示」，不给点位与仓位建议。

## 收尾

产物落 `content/economy/global/macro-outlook/reports/{{YEAR}}_annual.html`（+ `.md` 源 + `reports/en/`）；执行收尾校验：

```bash
python -m engine.agents --verify
python -m engine.agents --verify --with-rehearsal
```
