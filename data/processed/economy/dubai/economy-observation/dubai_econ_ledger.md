# Dubai 经济观察 · 指标台账（md-ledger）

> **定位**：`content/economy/dubai/economy-observation` 业务线的活值登记载体（业务配置 `{{REGISTRY_PATH}}`）。运行前读 → 核验 → 运行后回写；prompt 模板内严禁预填活值。
> **格式**：md-ledger。台账修改采用增量方式：报告层补充与台账更新严格区分。

---

## 一、数据看板追踪表（指标追踪，月报 s3 / s4 联动，K01–K10）

| 编号 | 指标 | 基线值（2026-12） | 统计期 | 来源 | 口径 | 是否更新 |
| --- | --- | --- | --- | --- | --- | --- |
| K01 | UAE 非石油 GDP 增速 | +5.3%（2025Q1，IMF 引） | 2025Q1 | IMF Article IV（2025-12-08） | 非石油实际增速 | 基线 |
| K02 | UAE CPI 通胀同比 | +1.6%（2025E）；2024 实际 +1.7% | 2024 / 2025E | IMF Article IV | 联邦 CPI 同比 | 基线 |
| K03 | CBUAE 基准利率 | 3.90%（2026-10-28 议息维持） | 2026-10 | CBUAE 新闻稿 | 隔夜存款便利基准利率 | 基线 |
| K04 | S&P Global UAE PMI | 52.7（2026-07） | 2026-07 | S&P Global / Arab News | 季调指数 | 基线 |
| K05 | DXB 旅客吞吐量同比 | -28.1%（2026 年 1–9 月累计）；Q3 -22.1% | 2026-01~09 | Dubai Airports | 旅客人次同比 | 基线 |
| K06 | 迪拜国际过夜游客 | 697 万（2026 年 1–8 月累计） | 2026-01~08 | Government of Dubai Media Office（引 DET） | 国际过夜游客数 | 补采 |
| K07 | DLD 注册租赁 | 新签 118,385 份 / 续租 135,607 份，合同额 AED 32.2bn（2026Q1）；交易代理口径 Q3 29,912 笔 / AED 73.07bn（量 -49.6%、额 -57.2% YoY） | 2026Q1 / 2026Q3 | DLD；fäm Properties | 注册租约（官方）与成交（代理）并列 | 补采 |
| K08 | 新签公寓租金（中位年租） | AED 68,000/年（2026Q3，37,715 份，92 AED/sqft）；续租 AED 59,000 | 2026Q3 | fäm Properties（DLD 数据） | 中位年租 | 补采 |
| K09 | UAE FDI 流入（联邦口径） | US$48,243m（2025，+5.7%） | 2025 | UNCTAD WIR 2026 | 联邦 FDI 流入（≠迪拜市级） | 补采 |
| K10 | UAE 财政盈余 / GDP | +5.1%（2025E）；+4.7%（2026E） | 2025E / 2026E | IMF Article IV | 一般政府财政余额/GDP | 基线 |

> 口径警示：UAE 联邦口径与迪拜市口径（DSC）并列；DLD 注册口径与中介成交口径不可混用；旅游客运（Dubai Airports）与国际过夜游客（DED/Media Office）统计范围不同；K09 为 UAE 联邦口径，<strong>联邦≠迪拜</strong>。读数时点 2026-12-01。

## 二、信号规则阈值表（与 business-config 第五节一致，运行前核对）

| 编号 | 监测对象 | 绿灯 | 黄灯 | 预警红 | 硬红 |
| --- | --- | --- | --- | --- | --- |
| K01 | UAE 非石油 GDP 增速 | ≥4.0% | 3.0–4.0% | 2.0–3.0% | <2.0% 连续 2 期 |
| K02 | UAE CPI 通胀同比 | 1.5–2.5% | 1.0–1.5% 或 2.5–3.0% | 0.5–1.0% 或 3.0–4.0% | <0.5% 或 >4.0% |
| K03 | CBUAE 基准利率 | ≤3.0% | 3.0–3.9% | 3.9–4.5% | >4.5% 或 12 个月内变动 >200bp |
| K04 | S&P Global UAE PMI | ≥51 | 50–51 | 49–50 | <49 连续 2 月 |
| K05 | DXB 旅客吞吐量同比 | ≥+5% | -5–+5% | -15–-5% | <-15% 连续 2 季 |
| K06 | 迪拜国际过夜游客同比 | ≥+5% | -5–+5% | -15–-5% | <-15% 连续 2 年 |
| K07 | DLD 租赁注册额同比 | ≥+5% | -5–+5% | -15–-5% | <-15% 连续 2 年 |
| K08 | 新签租约租金同比 | ≥-5% | -15–-5% | -25–-15% | <-25% 连续 2 季 |
| K09 | 迪拜 FDI 流入 | 同比 ≥0% | -10–0% | -25–-10% | <-25% 连续 2 年 |
| K10 | UAE 财政盈余 / GDP | ≥4% | 2–4% | 0–2% | <0% 连续 2 年 |

**三层合成**：领先层 K05/K06/K09；同步层 K01/K02/K04/K07；滞后层 K03/K08/K10。

## 三、已修正事实清单

```
【已修正事实清单】
- （基线首建为空；产生修正后逐条补记）
```

- 防回退规则：每期月报运行前必须完整继承本清单；与清单冲突的旧结论不得复活。

## 四、来源清单（持续维护）

| # | 来源 | 层级 | 官方 URL | 状态 |
|---|---|---|---|---|
| 1 | IMF — UAE 2025 Article IV | ② 行业机构 | https://www.imf.org/en/publications/cr/issues/2025/12/08/united-arab-emirates-2025-article-iv-consultation-press-release-staff-report-and-statement-572397 | 已引用 |
| 2 | IMF — UAE 国家页 | ② 行业机构 | https://www.imf.org/en/Countries/ARE | 已引用（人口 / CPI 预测） |
| 3 | Dubai Airports 新闻稿 | ① 官方一手 | https://media.dubaiairports.ae/ | 已引用（DXB 客运） |
| 4 | S&P Global / Arab News | ④ 媒体转述 | https://www.arabnews.com/tags/uae-economy | 已引用（PMI，需核实原文） |
| 5 | CBUAE | ① 官方一手 | https://www.centralbank.ae/ | 待补（利率） |
| 6 | DSC 迪拜统计局 | ① 官方一手 | https://www.dsc.gov.ae/ | 待补 |
| 7 | FCSC 联邦竞争力与统计中心 | ① 官方一手 | https://fcsc.gov.ae/ | 待补（CPI） |
| 8 | DLD 迪拜土地局 | ① 官方一手 | https://www.dubailand.gov.ae/ | 待补（交易 / 租赁） |
| 9 | DED/DET 迪拜经济与旅游部 | ① 官方一手 | https://www.ded.gov.ae/ | 待补（国际游客） |
| 10 | fDi Intelligence | ② 行业机构 | https://www.fdiintelligence.com/ | 待补（FDI） |
| 11 | JLL / CBRE / Knight Frank | ② 行业机构 | — | 已引用（地产季度定性） |
| 12 | Government of Dubai Media Office（引 DET） | ① 官方一手 | https://mediaoffice.ae/ | 已引用（国际过夜游客） |
| 13 | fäm Properties（DLD 数据合作） | ② 行业机构 | https://famproperties.com/real-estate-reports/2026/q3 | 已引用（租金中位 / 成交口径） |
| 14 | UNCTAD | ② 行业机构 | https://unctad.org/ | 已引用（UAE FDI 联邦口径） |

> **来源语言政策**：仅英文线；中文网页 / 中文研报 / 中国官方机构英文发布一律不作来源（政策：`engine/docs/source-language-policy.md`，门禁 `source_check` R9）。

## 五、监测日历（摘要，完整版见台账维护）

| 周期 | 时点 | 任务 | 主要来源 | 输出 |
|---|---|---|---|---|
| 月度 | 每月 5–10 日 | 刷新 CPI / PMI / 利率 | FCSC / DSC / S&P Global / CBUAE | 月报 |
| 月度 | 每月 15–25 日 | 刷新航空客流与旅游 | Dubai Airports / DED | 月报（G2） |
| 季度 | 季后 45 日内 | 刷新 GDP / 地产季报 / FDI | DSC / DLD / 机构 / fDi | 月报（重点组） |
| 年度 | WEO / Article IV 发布 | 校准预测与财政 | IMF / World Bank | 基线复核 |

## 六、版本记录

| 版本 | 日期 | 变更 | 说明 |
|---|---|---|---|
| v1.0 | 2026-12-01 | 首建台账 | 基线首建：K01–K10 播种；信号规则表登记；来源清单建立；监测日历摘要 |
| v1.1 | 2026-12-01 | 缺口补采 | K03（CBUAE 3.90%）、K06（697 万，1–8 月）、K07（DLD Q1 + 代理 Q3）、K08（中位年租 AED 68,000）回填；K09 降级为 UAE 联邦口径并标注「联邦≠迪拜」；来源清单新增 4 条 |
