# AI 网络安全监测 · 指标登记册

> **格式**：md-table ｜ **用途**：存放 14 项监测指标的活值，供提示词运行前读取、运行后回写。
> **维护规则**：单元格内数值后附 `[来源, 年份]`；未核实项留空并注明"待核实"；prompt 模板内严禁填写活值。
> **初始值**：首轮运行前从基线报告 `sources/2026-11_baseline_report.md` 提取填入。

| # | 监测指标 | 口径/单位 | 优先数据源（英文） | 当前值 | 最近核实 |
|---|---|---|---|---|---|
| 1 | MENA 信息安全支出 & 增速 | 亿美元 / 同比 % | gartner.com/newsroom | 33 亿美元，同比 +14% [Gartner, 2025] | 2026-12 |
| 2 | 阿联酋网安市场规模 & CAGR | 亿美元 / % | mordorintelligence.com / gminsights.com | 8.2 亿→15.1 亿，CAGR 10.66% [Mordor, 2025]；34 亿，CAGR 12.29% [GMI, 2025] | 2026-12 |
| 3 | 日均攻击量 / 国家背景占比 | 次/日 / % | khaleejtimes.com / uaecsc.gov.ae | 约 20 万次/日；71.4% 国家背景 [Khaleej Times, 2026]；GISEC 官网转引 UAE CSC 称日均缓解 >60 万次（口径冲突，并列不合并）[GISEC, 2026] | 2026-12 |
| 4 | ISC2 人力研究（技能缺口/AI 占比） | % / 人数 | isc2.org/Insights | AI 为最缺技能（41%）；88% 遭遇安全后果 [ISC2, 2025] | 2026-12 |
| 5 | 五大薪酬指南最新年版网安分表 | 年版 | hays.ae / roberthalf.ae / cooperfitch.ae / michaelpage.ae / charterhouseme.ae | Michael Page UAE 2027（窗口 2026-01-01–09-30）；Hays GCC 2026 / Cooper Fitch UAE 2026 / Charterhouse UAE 2026 在线；Robert Half 未见新版 [各机构, 2026] | 2026-12 |
| 6 | AI 安全岗薪资抽样 | AED/月 | hiredeveloper.ae / gulftalent.com / bayt.com | 资深 5.5–7.5 万 [hiredeveloper.ae, 2026] | 2026-12 |
| 7 | Numbeo 迪拜 vs 阿布扎比生活成本 | 含租等效月度 | numbeo.com | 含租低 12.1%、不含租低 11.0%；等效收入 21,985 vs 25,000 AED [Numbeo, 2026-12] | 2026-12 |
| 8 | ILOE 费率 & 黄金签证门槛 | AED/月 / AED | iloe.ae / u.ae / icp.gov.ae | ILOE 每月 5/10（+5% VAT）；黄金签证基本月薪 ≥30,000 [ILOE/u.ae, 2026] | 2026-12 |
| 9 | Stargate UAE 状态 | — | openai.com / coloprice.com | 在建，首批 200MW 计划 2026 上线 [OpenAI, 2025] | 2026-12 |
| 10 | GISEC / GITEX 最新届次 | 日期 | gisec.ae / gitexglobal.com | GISEC Global 2027 = 2027-05-04–06 @ DEC Expo City；GITEX Global 2026 = 2026-12-07–11 [GISEC/GITEX, 2026] | 2026-12 |
| 11 | G42/Core42/CPX/e&/Moro Hub 动态 | — | 各公司官网 / WAM | G42 23,000+ 员工；CPX ~600 专家 [各公司官网/WAM, 2026] | 2026-12 |
| 12 | OWASP LLM Top 10 / MITRE ATLAS 版本 | 版本/计数 | genai.owasp.org / atlas.mitre.org | OWASP GenAI LLM Top 10（2026-08-04 版）；ATLAS 16 战术/235 技术/44 缓解/85 案例 [OWASP/MITRE, 2026-12] | 2026-12 |
| 13 | 新发 AI 安全证书 & 本地考点 | — | giac.org / isc2.org / comptia.org / eccouncil.org / sans.org | GIAC GAIPS/GASAE；CompTIA SecAI+；ISACA AAIA/AAIR/AAISM；ISC2 Building AI Strategy Certificate（6 课 / 16 CPE）[各发证方, 2026] | 2026-12 |
| 14 | DESC ISR v3.1 / ISR 审核员计划 | 版本/控制域 | desc.gov.ae | ISR v3.1（13 控制域）；2026-09 发布 ISR 审核员认证 [DESC, 2026] | 2026-12 |

> 每次运行须逐项核对：未变动项保留本册值并注明"截至本次运行日期无更新"；变动项更新"当前值"与"最近核实"，并在报告"数据变更摘要"中体现。
