# Dubai 经济观察 · 业务线说明

> **类型**：市场指标监测型（market-monitoring） · **地区**：dubai · **节拍**：基线 + 月（monthly）
> **类型模板**：[market-monitoring](../../../../engine/templates/market-monitoring/)；本文件只写本业务线身份与差异。

## 一、业务身份

- **定位**：面向海湾市场研究与投研团队的迪拜 / 阿联酋宏观经济观察。
- **基线锚**：`reports/2026-12_baseline_report.html`（结构与结论锚）。
- **台账**：`data/processed/economy/dubai/economy-observation/dubai_econ_ledger.md`（md-ledger）。
- **指标组**：固定 4 组 —— G1 宏观与政策 / G2 航空与旅游 / G3 房地产与交易 / G4 外资与财政。
- **交付**：md + HTML 双格式（基线 `{{YYYY-MM}}_baseline_report.*`，月度 `{{YYYY-MM}}_monthly.*`），英文单语版 `reports/en/`。

## 二、与类型通用模板的差异（本线特有）

| 维度 | 本线规则 |
|---|---|
| 受众 | 海湾市场研究与投研团队 · 迪拜 / 阿联酋宏观观察 |
| 来源优先级 | 仅英文：官方一手（CBUAE / DSC / FCSC / DLD / Dubai Airports / DED / IMF）＞ 行业机构 ＞ 挂牌门户 ＞ 媒体转述 |
| 信号阈值 | K01–K10（business-config 第五节）；三层合成：领先 K05/K06/K09，同步 K01/K02/K04/K07，滞后 K03/K08/K10 |
| 触发器 | CBUAE / IMF 发布 → G1/G4；机场客运 / 旅游统计 → G2；DLD 与机构季报 → G3；fDi 与油价 → G4 |
| 结论边界 | 不给具体买卖价位与仓位建议 |

## 三、快速上手

1. 前置检查（`validate.py` / `classify_reports.py` / `build_hub.py --check`）通过。
2. 打开 `prompts/prompt-monthly-monitor.md` 填写运行变量并执行。
3. 落盘后收尾：`lint_reports.py` → `compliance_check.py` → `classify_reports.py` → `build_index.py` + `build_hub.py` → `archive_reports.py`。

完整执行步骤、变量表与异常排查见 [operations-guide.md](./operations-guide.md)。

## 版本记录

| 版本 | 日期 | 变更 | 说明 |
|---|---|---|---|
| v1.0 | 2026-12-01 | 初始版本 | 业务线建立：接入 market-monitoring（基线 + 月度）；台账骨架首建；词汇库 economy 主题绑定接入「词汇速览」标记区间 |
