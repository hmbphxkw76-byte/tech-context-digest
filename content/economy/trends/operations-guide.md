# 全球宏观经济趋势 · 操作手册（业务差异）

> **定位**：本文件是 market-monitoring 类型通用流程的**业务实例**，只写本线差异；通用执行步骤、变量表、校验关卡与异常排查以 [月度类型模板](../../../../engine/templates/market-monitoring/prompt-monthly-monitor-template.md) 与通用基座为准。
> **单一事实源**：业务参数以 [prompts/business-config.md](./prompts/business-config.md) 为准。

---

## 0. 本线目录速查

| 资产 | 路径 |
|---|---|
| 月报提示词（启动入口） | `prompts/prompt-monthly-monitor.md` |
| 业务参数 | `prompts/business-config.md` |
| 指标台账 | `data/processed/economy/trends/economy_trend_ledger.md` |
| 来源登记 | `data/processed/economy/trends/source_registry.json` |
| 报告产物 / 英文单语版 / 归档 | `reports/` / `reports/en/` / `reports/archives/` |
| 类型模板（只读） | `engine/templates/market-monitoring/` |

## 1. 本线要点

- **指标组**：固定 3 组（G1 主要经济体宏观基本面 / G2 货币、贸易与供应链产业政策 / G3 新兴市场与大宗商品），月报共 8 节（结论先行 / 关键数字卡 / 逐项对比 / 信号灯判定 / 基线偏离 / 数据缺口 / 下期观察 / 台账更新与来源）。
- **来源语言**：仅英文权威来源；中文来源及中国官方机构英文页一律不采信、不登记、不引用（政策：`engine/docs/source-language-policy.md`）。
- **交付**：md + HTML 双格式；HTML 由 `md2html.py` 生成；英文单语版 `reports/en/` 同名同结构。
- **触发器**：见 business-config 第七节（央行议息 / 宏观数据 → G1；关税与产业政策 → G2；OPEC+ 与大宗商品 → G3；地缘冲突 → G2/G3）。

## 2. 本线特有排查项

| 现象 | 处置 |
|---|---|
| 官方统计修订历史值 | 以最新发布为准，并在台账「已修正事实清单」留痕，不覆盖历史 |
| 多国数据发布窗口错位（T+1 / 空窗） | 报告头部标注「T+1 刷新」；无变化时降级核验轻运行 |
| 汇率/大宗口径冲突 | 并列呈现，不静默择一；交叉核对官方口径 |
| 中英文版本数值不一致 | 以中文正文为准回查 en 稿；`md2html.py` 重新转换后复跑死链校验 |

其余通用异常（validate/lint/compliance/classify/build_hub 退出码、上期报告缺失、词汇速览误编辑等）见 [月度类型模板第五节](../../../../engine/templates/market-monitoring/prompt-monthly-monitor-template.md) 与通用基座第九节。

## 版本记录

| 版本 | 日期 | 变更 | 说明 |
|---|---|---|---|
| v1.0 | 2026-11-14 | 重构 | 通用流程下沉至类型通用层；本文件瘦身为业务差异 |
| v2.0 | 2026-12-01 | 月度化 | 对齐 market-monitoring 月度流程；删除 sources/ 存档与基线提示词占位 |
