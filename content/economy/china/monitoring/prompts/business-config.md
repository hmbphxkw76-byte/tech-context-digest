# 中国经济宏观监测 · 业务专属配置（business-config）

> **定位**：本文件是 `content/economy/china/monitoring` 的**单一业务事实源**：运行变量固定值、来源优先级实例化、术语口径、受众定位、信号阈值（K 系 / RL 系）、仓库链接基址集中于此。周期提示词引用本文件，业务参数只维护一份。
>
> **继承声明**：周期提示词 = [通用基座](../../../../../engine/templates/prompt-generic-base.md) × [监测报告通用规范](../../../../../engine/templates/monitoring-common-spec.md) × [类型模板](../../../../../engine/templates/market-monitoring/) × 本文件。冲突时以周期提示词 ＞ 本文件 ＞ 类型模板 ＞ 通用基座 ＞ 通用规范。

---

## 一、运行变量固定值

```
{{REGION}}               = 中国
{{TOPIC}}                = 宏观经济监测（增长 / 价格 / 金融 / 财政地产 / 人口就业）
{{TOPIC_EN}}             = China Macro Monitoring (Growth / Prices / Finance / Fiscal-Property / Jobs & Demographics)
{{REPORT_TYPE}}          = market-monitoring
{{BASELINE_DATE}}        = 2026-11（首期监测月）
{{REGISTRY_PATH}}        = data/processed/economy/china/monitoring/china_macro_metric_ledger.json
{{REGISTRY_FORMAT}}      = json-ledger
{{SOURCE_REGISTRY_PATH}} = data/processed/economy/china/monitoring/source_registry.json
{{FRESHNESS_PRIORITY}}   = 国际组织 / 官方一手英文页 > 行业机构 > 主流英文媒体 > 预测值
{{SOURCE_LANGUAGE_RULE}} = 仅英文（严禁中文来源；中国官方机构英文页亦不采信，只作背景不作来源）
{{REPO_RAW_URL_BASE}}    = https://github.com/hmbphxkw76-byte/tech-context-digest/blob/main/content/economy/china/monitoring
```

**各周期落盘规则**：

| 周期 | 输出路径 | 版本号 | 上期报告 |
|---|---|---|---|
| 月度 | `reports/{{YYYY-MM}}_monthly.html` | vYYYY.MM.DD | `reports/` 最近一期月度报告 |
| 事件触发 | `reports/{{YYYY-MM-DD}}_flash.html`（仅在红线触发时） | vYYYY.MM.DD | 最近一期月度报告 |

**双语交付**：中文正文位于 `reports/`；英文单语版位于 `reports/en/`（同名文件）。英文版不得作为独立来源线重复登记。

**输出格式**：自包含 HTML（canonical 设计系统），同时保留 `.md` 源（双格式交付）。

---

## 二、受众定位

面向需要跟踪中国经济系统性风险的读者：宏观分析师、跨境投资与政策研究人员、企业战略规划者。报告默认读者具备基础宏观经济训练，结论须可直接进入研究台账或内部简报。

## 三、术语口径区分（表格与正文不得混用）

- GDP 不变价同比 ≠ 名义 GDP 增速；GDP 平减指数单独标注
- CPI 同比 ≠ 核心 CPI；PPI 同比不含环比与购进价格指数
- 城镇调查失业率 ≠ 青年（16–24 岁）调查失业率，二者口径分别标注
- 地方政府一般公共预算收入 ≠ 政府性基金收入（含土地出让收入）；显性债务 ≠ 隐性债务
- 不良贷款率（监管口径）≠ 关注类贷款占比 ≠ 逾期率
- 制造业 PMI ≠ 非制造业 PMI；荣枯线 50 为分界
- 社会融资规模增量 ≠ 存量同比；人民币贷款 ≠ 社融全口径

---

## 四、来源优先级（通用基座第四节实例化）

① 官方一手 / 多边机构：IMF、World Bank、ADB、OECD、BIS、IIF、UN、ILO、WHO、WIPO、UNCTAD、EU 官方公报、S&P Global / Moody's / Fitch 等评级与研究机构官方发布
＞ ② 行业机构与咨询：Capital Economics、Oxford Economics、EIU、Fitch Solutions、Rhodium Group、Clarksons Research、IFR、AHK Greater China、European Chamber
＞ ③ 智库与学界：Brookings、CSIS、Peterson Institute、Chatham House、MERICS、Lowy Institute、NBER、Penn World Table
＞ ④ 主流英文媒体：Reuters、Bloomberg、Financial Times、The Economist、WSJ、Nikkei Asia、South China Morning Post（转述数值须标「需核实原文」）

**禁止来源**：任何中文网页 / 中文研报 / 中国官方机构英文发布（如新华社英文网、China Daily、People's Daily、CGTN、PBOC 英文页、SAFE 英文页）一律不作为来源；仅可在正文中作为「背景读数」提及且不给外链。聚合站（Trading Economics、Investing.com 等）不作来源。

**交叉核验要求**：关键数字须双源一致方可判「已核验」；单源数字最高判「部分核验」并标注来源与时点。

---

## 五、信号规则阈值（K01–K16，首版预校准 ex-ante）

> 阈值为本项目自设，首次中期回测 2027-06；校准与版本治理口径统一见信息分层规范（`engine/templates/information-layering-spec.md`），本文件不复述。运行前以 `{{REGISTRY_PATH}}` 为准。

| 编号 | 监测对象 | 绿灯 | 黄灯 | 预警红 | 硬红 |
|---|---|---|---|---|---|
| K01 | GDP 同比 | ≥5.0% | 4.5–5.0% | 4.0–4.5% | <4.0% 连续 2 季 |
| K02 | CPI 同比 | 1.0–2.0% | 0.5–1.0% 或 2.0–3.0% | 0–0.5% | <0% 连续 3 月 |
| K03 | PPI 同比 | 0–3% | -1–0% 或 3–6% | -3–-1% | <-3% 连续 3 月 |
| K04 | 规上工业增加值同比 | ≥5.5% | 4.5–5.5% | 3.5–4.5% | <3.5% 连续 2 季 |
| K05 | 制造业 PMI | ≥51 | 50–51 | 49–50 | <49 连续 2 月 |
| K06 | 社零同比 | ≥4.0% | 2.0–4.0% | 0–2.0% | <0% 连续 2 月 |
| K07 | 固定资产投资同比 | ≥0% | -3–0% | -8–-3% | <-8% 连续 2 季 |
| K08 | 房地产开发投资同比 | ≥-5% | -10–-5% | -20–-10% | <-20% 连续 2 季 |
| K09 | 70 城新房价格同比 | ≥0% | -2–0% | -5–-2% | <-5% 连续 3 月 |
| K10 | 1Y LPR | ≤3.2% | 3.2–3.6% | 3.6–4.0% | >4.0% 或连续 3 月未动 |
| K11 | USD/CNY 中间价 | ≤7.00 | 7.00–7.30 | 7.30–7.60 | >7.60 |
| K12 | 外汇储备（亿美元） | ≥3.2 万亿 | 3.0–3.2 万亿 | 2.8–3.0 万亿 | <2.8 万亿 |
| K13 | 商业银行不良贷款率 | ≤1.6% | 1.6–2.0% | 2.0–2.5% | >2.5% |
| K14 | 城镇调查失业率 | ≤5.0% | 5.0–5.5% | 5.5–6.0% | >6.0% |
| K15 | 16–24 岁调查失业率 | ≤14% | 14–17% | 17–20% | >20% |
| K16 | 土地出让收入同比 | ≥0% | -10–0% | -20–-10% | <-20% 连续 2 季 |

**三层合成**：领先层 K10/K11/K13/K15/K16；同步层 K01/K02/K04/K05/K06/K08/K09；滞后层 K03/K07/K12/K14。

## 六、结构红线（RL-01–RL-06）

| 编号 | 监测对象 | 硬阈值 | 触发后动作 |
|---|---|---|---|
| RL-01 | 金融体系 | 不良率 >2.0% 连续 2 季，或系统重要性银行资本缓冲被侵蚀 | 重算金融风险情景；暂停乐观假设 |
| RL-02 | 房地产 | 开发投资同比 <-20% 且新开工 <-25% 连续 2 季 | 下修地产链与地方财政假设 |
| RL-03 | 地方财政 | 土地出让收入同比 <-25% 连续 2 季，或隐性债务化解出现区域性违约 | 重算财政可持续性与城投流动性 |
| RL-04 | 就业 | 青年失业率 >18% 连续 2 期 | 上修消费与内需下行权重 |
| RL-05 | 对外部门 | 出口同比 <-10% 连续 2 季，或人民币单季贬值 >8% | 重算外需与汇率情景 |
| RL-06 | 通缩 | GDP 平减指数连续 2 季为负且 CPI<0.5% | 切换通缩情景；修正实际利率 |

## 七、重大事件触发器（月度）

- IMF WEO / Article IV、World Bank China Economic Update、ADB ADO、OECD Outlook 发布 → 增长与价格基线
- S&P / Moody's / Fitch 对中国主权或银行业评级行动 → 金融风险节
- 中央经济工作会议、政治局会议通稿（英文媒体转述）→ 政策定调节
- 全国财政工作会议、发改委 / 住建部政策（英文媒体转述）→ 财政与地产节

## 八、专题预警配置（月度）

唯一注册专题：**通缩与价格修复**。当 CPI 同比 <0.5% 或 PPI 同比 <-1% 时触发，输出价格传导表（能源 / 食品 / 核心 / 工业品四档）与三情景（温和再通胀 / 低位徘徊 / 二次通缩），不赋概率。

## 九、口径冲突并列清单

- GDP：IMF / World Bank / ADB / OECD 预测值并列，差异 >0.3pp 时区间化
- 价格：CPI 整体 vs 核心；PPI 同比 vs 环比
- 地产：70 城价格指数 vs 重点城市成交 vs 房企到位资金，三者方向不一致时并列
- 就业：总体失业率 vs 青年失业率；调查口径 vs 登记口径
- 财政：一般公共预算 vs 政府性基金；显性债务 vs 隐性债务

---

## 十、信息分层与决策交付（指针）

- 分层交付、四级信息标注、摘要约束、统计模块见 `engine/templates/information-layering-spec.md`
- 决策卡字段与行动项五要素见 `engine/templates/decision-delivery-spec.md`
- 场景切片：主场景 **政策制定**；次场景 **投资决策**
- 影响分级：`impact_tier = high`（强制披露矩阵见信息分层规范 §七）
- 版本治理：核验 / 收敛型运行不升级版本号，标注「本期读数时点」
- 盲区：`engine/report-audits/blind-spot-ledger.md`

---

## 十一、渲染差异（相对通用规范的实例化）

- 关键数字卡：月度 12–16 张，覆盖 K01–K16
- 图表清单：月度至少 4 张（增长—价格双轴 / 地产三指标 / 财政收支 / 就业双口径）
- 信号灯：逐指标绿 / 黄 / 红 + 三层合成结果
- 英文单语版：`reports/en/` 同名文件，结构与中文版一致

## 十二、版本记录

| 版本 | 日期 | 变更 | 说明 |
|---|---|---|---|
| v1.0 | 2026-11-30 | 初始版本 | 新建 China 宏观经济监测线；仅英文权威来源；双语交付 |
