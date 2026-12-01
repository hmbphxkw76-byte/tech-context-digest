# 全球宏观经济趋势 · 业务专属配置（business-config）

> **定位**：`content/economy/trends` 业务线的单一事实源。变量、受众、主题矩阵、来源分级、触发器、交付格式一律以本文件为准；周期提示词不复制这些内容，只给路径。
> **类型继承声明（四层体系）**：业务提示词 = [通用基座](../../../../engine/templates/prompt-generic-base.md) × [监测报告通用规范](../../../../engine/templates/monitoring-common-spec.md) × [周期更新类型模板（市场指标监测型）](../../../../engine/templates/market-monitoring/prompt-monthly-monitor-template.md) × 本文件。冲突时以业务提示词为准。

---

## 一、变量区（固定值）

```
{{REGION}}               = 全球
{{TOPIC}}                = 全球宏观经济趋势（主要经济体视角）
{{TOPIC_EN}}             = Global Macro Trends (Major Economies)
{{REPORT_TYPE}}          = market-monitoring
{{CADENCE}}              = 月（monthly，日历节拍）
{{BASELINE_DATE}}        = 2026-12（首期月度，结构与结论锚）
{{REGISTRY_PATH}}        = data/processed/economy/trends/economy_trend_ledger.md
{{REGISTRY_FORMAT}}      = md-ledger
{{SOURCE_REGISTRY_PATH}} = data/processed/economy/trends/source_registry.json
{{FRESHNESS_PRIORITY}}   = 最新官方页 > 上期值 > 预测值
{{SOURCE_LANGUAGE_RULE}} = 英文优先；中国宏观数据可用中文官方来源作参考（须标需核实原文）
{{CHINA_MACRO}}          = true
{{REPO_RAW_URL_BASE}}    = https://github.com/hmbphxkw76-byte/tech-context-digest/blob/main/content/economy/trends
```

**落盘规则**：

| 周期 | 输出路径 | 版本号 | 上期报告 |
|---|---|---|---|
| 月度 | `reports/{{YYYY-MM}}_monthly.html`（md 源同名共存） | vYYYY.MM.DD | `reports/` 最近一期月度报告 |

**双语交付**：中文正文位于 `reports/`；英文单语版位于 `reports/en/`（同名文件）。英文版不得作为独立来源线重复登记。

**输出格式**：自包含 HTML（canonical 设计系统），同时保留 `.md` 源（双格式交付，HTML 由 `md2html.py` 生成）。

## 二、受众定位

- **受众**：宏观经济研究团队 · 跨市场趋势监测（Macro Research）。
- **视角**：从主要经济体宏观基本面、贸易与产业链、新兴市场与大宗商品出发解读全球经济趋势。
- **结论边界**：可执行启示只给「条件 → 判读 → 框架性含义 → 风险提示」，不给具体买卖价位、汇率点位与仓位建议。

## 三、主题矩阵（固定 3 组，对应月度报告指标分组，不得增删）

| 指标组 | 覆盖范围 | 不覆盖 |
|---|---|---|
| G1 主要经济体宏观基本面 | 美国、中国、欧盟、日本、韩国、德国、法国、英国、新加坡、澳大利亚、新西兰等主要经济体的 GDP、通胀、就业、货币政策与财政动态 | 企业微观财报与个股行情 |
| G2 货币、贸易与供应链产业政策 | 跨境贸易、关税与贸易协定、产业补贴、供应链重构与地缘经济措施 | 公司层面并购交易与未落数据的传闻 |
| G3 新兴市场与大宗商品 | 越南、马来西亚、沙特、阿联酋、卡塔尔等新兴与资源型经济体；能源与大宗商品价格对宏观的影响 | 加密资产与未公开的市场传闻 |

## 四、来源分级（四层实例化）

| 层级 | 机构清单（示例，持续维护） | 采信规则 |
|---|---|---|
| ① 官方一手 | IMF（WEO）、世界银行、OECD、BIS、BLS、BEA、美国财政部、ECB、欧盟统计局、英国 ONS、日本内阁府、韩国 BOK、新加坡 MAS、澳大利亚 ABS、新西兰 Stats NZ / RBNZ、CBUAE、GASTAT、越南 GSO、马来西亚 DOSM / BNM、卡塔尔 PSA / QCB | 唯一可直接采信层，标「已核验」 |
| ② 行业机构 | IMF Blog、OECD Economic Outlook、各国央行研究简报与会议纪要 | 可采信；PDF 记录发布日期；预测分歧并列 |
| ③ 挂牌门户 / 数据库 | FRED、e-Stat、各国官方统计数据库 | 仅作数据快照，须注日期与版本 |
| ④ 媒体转述 | Reuters、Bloomberg、Financial Times 等主流英文媒体 | 只作线索；数值标「需核实原文」并回官方页校验 |

**来源语言政策**：本业务线为中国宏观数据例外线（`{{CHINA_MACRO}} = true`），英文优先；中文官方来源仅限白名单机构（中国人民银行 / 中国商务部 / 中国国家统计局 / 中国政府网），作参考并标「需核实原文」；其他中文来源一律禁止（政策：`engine/docs/source-language-policy.md`，门禁 `source_check` R9）。

## 五、信号规则阈值（K01–K13，首版预校准 ex-ante）

> 阈值为本项目自设，首次中期回测 2027-06；校准与版本治理口径统一见信息分层规范（`engine/templates/information-layering-spec.md`），本文件不复述。运行前以 `{{REGISTRY_PATH}}` 为准。

| 编号 | 监测对象 | 绿灯 | 黄灯 | 预警红 | 硬红 |
|---|---|---|---|---|---|
| K01 | 美国 CPI 同比 | 2.0–3.0% | 1.5–2.0% 或 3.0–3.5% | 1.0–1.5% 或 3.5–4.0% | <1.0% 或 >4.0% 连续 2 期 |
| K02 | 美国核心 CPI 环比（年化） | ≤3.5% | 3.5–4.5% | 4.5–5.5% | >5.5% 连续 3 月 |
| K03 | 美国实际 GDP 年化季率 | ≥2.0% | 1.0–2.0% | 0–1.0% | <0% 连续 2 季 |
| K04 | 美国联邦基金利率目标上限 | ≤3.0% | 3.0–4.0% | 4.0–5.0% | >5.0% 或 12 个月内变动 >300bp |
| K05 | 欧元区 HICP 同比 | 1.8–2.5% | 1.3–1.8% 或 2.5–3.0% | 0.8–1.3% 或 3.0–4.0% | <0.8% 或 >4.0% |
| K06 | 中国 GDP 同比 | ≥4.8% | 4.3–4.8% | 3.8–4.3% | <3.8% 连续 2 季 |
| K07 | 中国 PPI 同比 | 0–3% | -1–0% 或 3–6% | -3–-1% | <-3% 连续 3 月 |
| K08 | 日本全国核心 CPI 同比 | 1.5–2.5% | 1.0–1.5% 或 2.5–3.0% | 0.5–1.0% | <0.5% 连续 3 月 |
| K09 | 日本央行政策利率 | ≤1.0% | 1.0–1.5% | 1.5–2.0% | >2.0% 或 12 个月内变动 >100bp |
| K10 | 英国银行利率 | ≤4.0% | 4.0–4.5% | 4.5–5.0% | >5.0% |
| K11 | 布伦特原油（美元/桶） | 70–90 | 60–70 或 90–105 | 50–60 或 105–120 | <50 或 >120 连续 1 月 |
| K12 | 黄金（美元/盎司） | 2500–4000 | 2000–2500 或 4000–4500 | 1800–2000 或 4500–5000 | <1800 或 >5000 |
| K13 | 全球制造 PMI（摩根大通全球 PMI） | ≥51 | 50–51 | 49–50 | <49 连续 2 月 |

**三层合成**：领先层 K04/K09/K10/K13；同步层 K01/K03/K05/K06/K08；滞后层 K02/K07/K11/K12。

## 六、结构红线（RL-01–RL-05）

| 编号 | 监测对象 | 硬阈值 | 触发后动作 |
|---|---|---|---|
| RL-01 | 美国通胀 | K01 硬红或 K02 硬红 | 重算美联储路径假设；暂停乐观利率情景 |
| RL-02 | 美国增长 | K03 <0% 连续 2 季 | 切换衰退情景；下修全球贸易与大宗商品假设 |
| RL-03 | 中国价格 | GDP 平减指数连续 2 季为负且 K07 <-1% | 切换通缩传导情景；修正新兴市场外需假设 |
| RL-04 | 能源供给 | 布伦特 >120 美元连续 1 月，或霍尔木兹海峡通行中断 >7 天 | 上修全球通胀与滞胀权重；重算航运费率传导 |
| RL-05 | 货币体系 | 主要央行政策利率 12 个月内累计变动 >300bp（美）/ >200bp（欧） | 重算利差、套息与新兴市场资本流动假设 |

## 七、重大事件触发器（月度）

- 主要央行议息会议与利率决议（美联储 / ECB / BOJ / BoE / BOK 等）→ G1/G2 当期升级
- 主要经济体重磅宏观数据发布（GDP、CPI、就业）→ G1 当期升级
- 关税、贸易协定与产业政策重大动作 → G2 当期升级
- OPEC+ 产量决议、能源与大宗商品价格异动 → G3 当期升级
- 地缘冲突或突发事件影响供应链与新兴市场 → G2、G3 当期升级
- IMF WEO / World Bank / OECD 展望发布 → 全球基线预测表刷新

## 八、口径冲突并列清单

- 美国 CPI：同比 vs 环比；headline vs 核心（食品能源剔除口径）
- GDP：不变价同比 vs 名义增速 vs 年化季率；PPP 口径与市场汇率口径不混用
- 通胀：HICP（欧元区）vs CPI（美 / 中 / 日），核心口径各异
- 「全球主要经济体」范围口径须逐处注明（G20 / IMF WEO / G7 等）
- 预测值：IMF / World Bank / OECD / ADB 并列，差异 >0.3pp 时区间化

## 九、信息分层与决策交付（强制项）

- **分层交付**：决策摘要（≤1 屏，仅结论）/ 证据层 / 原始层；共享 boilerplate 上移通用基座第十节，不复制（规范：`engine/templates/information-layering-spec.md`）。
- **信息等级**：四级标注与摘要引用约束见 `engine/templates/information-layering-spec.md` 第二 / 四节；新增信息统计模块见第四节。
- **指针引用**：事实唯一定义于台账 / 事实卡片（`[FC-…]`），正文用「指标编号 + 指针」。
- **决策卡与行动协议**：核心判断输出决策卡；行动项字段与三档优先级见 `engine/templates/decision-delivery-spec.md` 第三节。
- **阈值校准**：首次中期回测 2027-06；校准前标注口径见 `engine/templates/decision-delivery-spec.md` 第六节。
- **场景切片**：主场景 **政策制定**；次场景 **投资决策**。
- **版本治理**：核验 / 收敛型运行不升级版本号，标注「本期读数时点」。
- **盲区**：P0 四类（就业 / 收入 / 空置 / 竣工）优先消号。

## 十、渲染差异（相对通用规范的实例化）

- 关键数字卡：月度 12–16 张，覆盖 K01–K13
- 图表清单：月度至少 2 张（主要央行政策利率与阈值区间 / 大宗商品月内走势）
- 信号灯：逐指标绿 / 黄 / 红 + 三层合成结果
- 英文单语版：`reports/en/` 同名文件，结构与中文版一致

---

<!-- VOCAB-SYNC:BEGIN topic=economy do-not-edit -->
## 词汇速览（词汇库自动同步）

> 由 `engine/vocabulary/script/sync_vocab.py` 自动维护：词汇库 economy v1.4，共 48 条（同步于 2026-11-18T08:32:41）。标记区间内请勿手工编辑；词条变更走词汇库导入流程（engine/vocabulary/README.md 第三节），同步机制见第九节。

- **经济概念**（16）：全球主要经济体（全球主要经济体国家、Major Economies）；购买力平价（PPP、Purchasing Power Parity）；经济周期（Business Cycle、繁荣衰退周期）；滞胀（Stagflation）；软着陆与硬着陆（Soft Landing、Hard Landing）；人口红利（Demographic Dividend）；城镇化率（Urbanization Rate）；全要素生产率（TFP、Total Factor Productivity）；贸易顺差与逆差（Trade Surplus、Trade Deficit）；外汇储备（Foreign Exchange Reserves）；主权债务（Sovereign Debt、公共债务）；基尼系数（Gini Coefficient）；中等收入陷阱（Middle-Income Trap）；石油美元（Petrodollar）；产业转移（Manufacturing Relocation、供应链转移）；海湾国家（Gulf States、Gulf Countries、海湾地区国家）
- **经济体与国家**（22）：美国（United States、USA、U.S.）；中国（China、中华人民共和国）；新加坡（Singapore）；日本（Japan）；韩国（South Korea、Korea）；德国（Germany）；法国（France）；英国（United Kingdom、UK）；新西兰（New Zealand）；澳大利亚（Australia）；阿联酋（United Arab Emirates、UAE）；沙特（Saudi Arabia、沙特阿拉伯、KSA）；越南（Vietnam、Viet Nam）；马来西亚（Malaysia）；卡塔尔（Qatar）；欧元区（Eurozone、欧元经济区）；新兴市场（Emerging Markets、EM）；发达经济体（Advanced Economies）；前沿市场（Frontier Markets）；科威特（Kuwait）；巴林（Bahrain）；阿曼（Oman）
- **区域经济组织**（10）：欧盟（European Union、EU）；G7（七国集团、Group of Seven）；G20（二十国集团、Group of Twenty）；金砖国家（BRICS、金砖机制）；海湾合作委员会（GCC、Gulf Cooperation Council、海湾六国）；OPEC（石油输出国组织、欧佩克）；东盟（ASEAN、东南亚国家联盟）；APEC（亚太经合组织、Asia-Pacific Economic Cooperation）；WTO（世界贸易组织、World Trade Organization）；IEA（国际能源署、International Energy Agency）
<!-- VOCAB-SYNC:END -->

## 十一、版本记录

| 版本 | 日期 | 变更 | 说明 |
|---|---|---|---|
| v1.0 | 2026-11-13 | 初始版本 | 业务线建立：按 trend-weekly 类型接入目录规范、提示词与校验链；台账骨架首建（v1.0）；词汇库 economy 主题绑定接入「词汇速览」标记区间 |
| v2.0 | 2026-12-01 | 月度化改造 | 节拍由周报改为月度，类型迁移为 market-monitoring；删除全部周报产物与旧周期提示词；新增 K01–K13 信号阈值、RL-01–RL-05 红线与月度触发器；双语交付改 md + HTML + reports/en |
