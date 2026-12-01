# 全球宏观经济趋势 · 业务线说明

> **类型**：市场指标监测型（market-monitoring） · **地区**：全球 · **节拍**：月（monthly）
> **类型模板**：[market-monitoring](../../../../engine/templates/market-monitoring/)；本文件只写本业务线身份与差异。

## 一、业务身份

- **定位**：面向宏观经济研究团队（Macro Research）的全球宏观经济趋势月报。
- **首期锚**：`reports/2026-12_monthly.html`（结构与结论锚）。
- **台账**：`data/processed/economy/trends/economy_trend_ledger.md`（md-ledger）。
- **指标组**：固定 3 组 —— G1 主要经济体宏观基本面 / G2 货币、贸易与供应链产业政策 / G3 新兴市场与大宗商品。
- **交付**：md + HTML 双格式（`reports/{YYYY-MM}_monthly.*`），英文单语版 `reports/en/`。

## 二、与类型通用模板的差异（本线特有）

| 维度 | 本线规则 |
|---|---|
| 受众 | 宏观经济研究团队 · 跨市场趋势监测（Macro Research） |
| 来源优先级 | 仅英文：官方一手（IMF / 世界银行 / OECD / 各国统计局与央行）＞ 行业机构 ＞ 挂牌数据库（FRED / e-Stat）＞ 媒体转述 |
| 信号阈值 | K01–K13（business-config 第五节）；三层合成：领先 K04/K09/K10/K13，同步 K01/K03/K05/K06/K08，滞后 K02/K07/K11/K12 |
| 触发器 | 主要央行议息 → G1/G2；重磅宏观数据（GDP/CPI/就业）→ G1；关税与产业政策 → G2；OPEC+ 与大宗商品异动 → G3；地缘冲突 → G2/G3 |
| 结论边界 | 不给具体买卖价位、汇率点位与仓位建议 |

## 三、快速上手

1. 前置检查（`validate.py` / `classify_reports.py` / `build_hub.py --check`）通过。
2. 打开 `prompts/prompt-monthly-monitor.md` 填写运行变量并执行。
3. 落盘后收尾：`lint_reports.py` → `compliance_check.py` → `classify_reports.py` → `build_index.py` + `build_hub.py` → `archive_reports.py`。

完整执行步骤、变量表与异常排查见 [operations-guide.md](./operations-guide.md)。

## 版本记录

| 版本 | 日期 | 变更 | 说明 |
|---|---|---|---|
| v1.0 | 2026-11-14 | 重构 | 通用接入指南下沉至类型通用层；本文件只保留业务身份与差异 |
| v1.1 | 2026-11-18 | 归档 | 首批文档跟进执行方案迁入 `sources/archives/`（原 `followup/` 目录非规范业务线子目录，已撤销） |
| v2.0 | 2026-12-01 | 月度化 | 类型由 trend-weekly 迁移至 market-monitoring；节拍由周改月；交付改 md + HTML + reports/en |
