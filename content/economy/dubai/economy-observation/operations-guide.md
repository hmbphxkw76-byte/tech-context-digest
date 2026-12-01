# Dubai 经济观察 · 操作手册（业务差异）

> **定位**：本文件是 market-monitoring 类型通用流程的**业务实例**，只写本线差异；通用执行步骤、变量表、校验关卡与异常排查以 [类型模板](../../../../engine/templates/market-monitoring/) 与通用基座为准。
> **单一事实源**：业务参数以 [prompts/business-config.md](./prompts/business-config.md) 为准。

---

## 0. 本线目录速查

| 资产 | 路径 |
|---|---|
| 基线提示词 | `prompts/prompt-baseline-setup.md` |
| 月报提示词（启动入口） | `prompts/prompt-monthly-monitor.md` |
| 业务参数 | `prompts/business-config.md` |
| 指标台账 | `data/processed/economy/dubai/economy-observation/dubai_econ_ledger.md` |
| 来源登记 | `data/processed/economy/dubai/economy-observation/source_registry.json` |
| 报告产物 / 英文单语版 / 归档 | `reports/` / `reports/en/` / `reports/archives/` |
| 类型模板（只读） | `engine/templates/market-monitoring/` |

## 1. 本线要点

- **指标组**：固定 4 组（G1 宏观与政策 / G2 航空与旅游 / G3 房地产与交易 / G4 外资与财政），报告共 10 节。
- **来源语言**：仅英文；中文网页 / 中文研报 / 中国官方机构英文发布一律不采信、不登记、不引用（政策：`engine/docs/source-language-policy.md`）。
- **交付**：md + HTML 双格式；HTML 由 `md2html.py` 生成；英文单语版 `reports/en/` 同名同结构。
- **触发器**：见 business-config 第七节。

## 2. 本线特有排查项

| 现象 | 处置 |
|---|---|
| 联邦 vs 迪拜市 GDP / CPI 口径不一致 | 并列呈现，不静默择一；跨口径比较一律禁止 |
| 机场客运 vs 国际过夜游客背离 | 分别登记 K05/K06，注明统计范围 |
| DLD 注册数据与机构成交口径差异 | 并列呈现，注册口径为唯一采信口径 |
| 数据站转引的利率 / 行情 | 不作唯一来源；回 CBUAE / LBMA / ICE 官方页校验 |
| 中英文版本数值不一致 | 以中文正文为准回查 en 稿；重新转换后复跑死链校验 |

其余通用异常（validate/lint/compliance/classify/build_hub 退出码、上期报告缺失、词汇速览误编辑等）见[类型模板](../../../../engine/templates/market-monitoring/)与通用基座第九节。

## 版本记录

| 版本 | 日期 | 变更 | 说明 |
|---|---|---|---|
| v1.0 | 2026-12-01 | 初始版本 | 对齐 market-monitoring 基线 + 月度流程；建立业务差异排查项 |
