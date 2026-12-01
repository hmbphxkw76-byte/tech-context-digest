# Dubai 经济观察 · 业务专属配置（business-config）

> **定位**：`content/economy/dubai/economy-observation` 业务线的单一事实源。变量、受众、主题矩阵、来源分级、触发器、交付格式一律以本文件为准；周期提示词不复制这些内容，只给路径。
> **类型继承声明（四层体系）**：业务提示词 = [通用基座](../../../../../engine/templates/prompt-generic-base.md) × [监测报告通用规范](../../../../../engine/templates/monitoring-common-spec.md) × [市场指标监测型模板](../../../../../engine/templates/market-monitoring/) × 本文件。冲突时以业务提示词为准。

---

## 一、变量区（固定值）

```
{{REGION}}               = dubai
{{TOPIC}}                = 迪拜经济观察
{{TOPIC_EN}}             = Dubai Economic Observation
{{REPORT_TYPE}}          = market-monitoring
{{CADENCE}}              = 基线 + 月（monthly）
{{BASELINE_DATE}}        = 2026-12（基线锚）
{{REGISTRY_PATH}}        = data/processed/economy/dubai/economy-observation/dubai_econ_ledger.md
{{REGISTRY_FORMAT}}      = md-ledger
{{SOURCE_REGISTRY_PATH}} = data/processed/economy/dubai/economy-observation/source_registry.json
{{FRESHNESS_PRIORITY}}   = 最新官方页 > 上期值 > 预测值
{{SOURCE_LANGUAGE_RULE}} = 仅英文（非中国宏观例外线；中文来源一律排除）
{{REPO_RAW_URL_BASE}}    = https://github.com/hmbphxkw76-byte/tech-context-digest/blob/main/content/economy/dubai/economy-observation
```

**落盘规则**：

| 周期 | 输出路径 | 版本号 | 上期报告 |
|---|---|---|---|
| 基线 | `reports/{{YYYY-MM}}_baseline_report.html`（md 源同名共存） | vYYYY.MM.DD | 无 |
| 月度 | `reports/{{YYYY-MM}}_monthly.html`（md 源同名共存） | vYYYY.MM.DD | `reports/` 最近一期报告 |

**双语交付**：中文正文位于 `reports/`；英文单语版位于 `reports/en/`（同名文件）。

**输出格式**：自包含 HTML（canonical 设计系统），同时保留 `.md` 源（双格式交付，HTML 由 `md2html.py` 生成）。

## 二、受众定位

- **受众**：关注海湾市场的研究与投研团队 · 迪拜 / 阿联酋宏观经济观察（Dubai & UAE Macro Watch）。
- **视角**：从增长与政策、航空与旅游、房地产与交易、外资与财政四条主线解读迪拜及阿联酋宏观经济的传导机制与决策含义。
- **结论边界**：可执行启示只给「条件 → 判读 → 框架性含义 → 风险提示」，不给具体买卖价位与仓位建议。

## 三、主题矩阵（固定 4 组，对应指标分组，不得增删）

| 指标组 | 覆盖范围 | 不覆盖 |
|---|---|---|
| G1 宏观与政策 | UAE 与迪拜 GDP（石油 / 非石油）、通胀、政策利率、PMI 与就业的宏观读数与政策动态 | 个股行情与企业微观财报 |
| G2 航空与旅游 | DXB 机场客运、国际过夜游客、酒店入住率与房价收益等旅游业先行指标 | 单个景区 / 酒店经营数据 |
| G3 房地产与交易 | DLD 土地局交易与租赁登记、租金与价格走势、新增供应 | 未公开的非标交易与传闻 |
| G4 外资与财政 | FDI 流入、财政平衡、政府债务与主权信用相关宏观财政指标 | 主权基金资产配置的逐笔明细 |

## 四、来源分级（四层实例化）

| 层级 | 机构清单（示例，持续维护） | 采信规则 |
|---|---|---|
| ① 官方一手 | CBUAE（阿联酋央行）、DSC（迪拜统计局）、FCSC（联邦竞争力与统计中心）、DLD（迪拜土地局）、Dubai Airports、DED/DET（迪拜经济与旅游部）、Government of Dubai Media Office（引 DET）、IMF（UAE Article IV / WEO）、World Bank、UNCTAD | 唯一可直接采信层，标「已核验」 |
| ② 行业机构 | S&P Global（UAE PMI）、fDi Intelligence、fäm Properties（DLD 数据合作）、JLL / CBRE / Knight Frank（市场季报）、Oxford Economics、EIU | 可采信；预测分歧并列 |
| ③ 挂牌门户 / 数据库 | FRED、Trading Economics（仅作交叉核对线索，不作唯一来源） | 数据快照须注日期与版本 |
| ④ 媒体转述 | Reuters、Bloomberg、FT、Arab News、The National 等主流英文媒体 | 只作线索；数值标「需核实原文」并回官方页校验 |

**来源语言政策**：本业务线为**仅英文线**（非中国宏观例外），任何中文网页 / 中文研报 / 中国官方机构英文发布一律不作来源（政策：`engine/docs/source-language-policy.md`，门禁 `source_check` R9）。

## 五、信号规则阈值（K01–K10，首版预校准 ex-ante）

| 编号 | 监测对象 | 绿灯 | 黄灯 | 预警红 | 硬红 |
|---|---|---|---|---|---|
| K01 | UAE 非石油 GDP 增速（年化同比口径） | ≥4.0% | 3.0–4.0% | 2.0–3.0% | <2.0% 连续 2 期 |
| K02 | UAE CPI 通胀同比 | 1.5–2.5% | 1.0–1.5% 或 2.5–3.0% | 0.5–1.0% 或 3.0–4.0% | <0.5% 或 >4.0% |
| K03 | CBUAE 基准利率 | ≤3.0% | 3.0–3.9% | 3.9–4.5% | >4.5% 或 12 个月内变动 >200bp |
| K04 | S&P Global UAE PMI | ≥51 | 50–51 | 49–50 | <49 连续 2 月 |
| K05 | DXB 旅客吞吐量同比 | ≥+5% | -5–+5% | -15–-5% | <-15% 连续 2 季 |
| K06 | 迪拜国际过夜游客同比（缺同比基数时判灰灯） | ≥+5% | -5–+5% | -15–-5% | <-15% 连续 2 年 |
| K07 | DLD 注册租赁（新签租约量 / 合同额同比） | ≥+5% | -5–+5% | -15–-5% | <-15% 连续 2 年 |
| K08 | 新签公寓租金（中位年租同比） | ≥-5% | -15–-5% | -25–-15% | <-25% 连续 2 季 |
| K09 | UAE FDI 流入（联邦口径，年度同比；≠迪拜市级） | 同比 ≥0% | -10–0% | -25–-10% | <-25% 连续 2 年 |
| K10 | UAE 财政盈余 / GDP（IMF 口径） | ≥4% | 2–4% | 0–2% | <0% 连续 2 年 |

**三层合成**：领先层 K05/K06/K09；同步层 K01/K02/K04/K07；滞后层 K03/K08/K10。

## 六、结构红线（RL-01–RL-04）

| 编号 | 监测对象 | 硬阈值 | 触发后动作 |
|---|---|---|---|
| RL-01 | 航空枢纽 | DXB 吞吐量同比 <-15% 连续 2 季 | 切换外需受损情景；下修旅游与零售地产假设 |
| RL-02 | 价格稳定 | K02 硬红或 K08 <-25% 连续 2 季 | 重算实际收入与债务实际负担；暂停通缩外推 |
| RL-03 | 外部平衡 | K10 <0% 连续 2 年 | 切换财政可持续性情景；重估主权信用溢价 |
| RL-04 | 货币环境 | K03 >4.5% 或 12 个月变动 >200bp | 重算杠杆与再融资假设；下修高负债板块评级 |

## 七、重大事件触发器（月度）

- CBUAE 议息与 IMF/WEO/Article IV 发布 → G1/G4 当期升级
- DSC / FCSC 月度 CPI 与 PMI 发布 → G1 当期升级
- Dubai Airports 客运月度公报、DED 旅游统计 → G2 当期升级
- DLD 交易 / 租赁季报、JLL / CBRE / Knight Frank 季报 → G3 当期升级
- fDi Markets 季度 FDI 报告 → G4 当期升级
- OPEC+ 产量决议与油价异动（影响 UAE 财政与利率）→ G1/G4 当期升级

## 八、口径冲突并列清单

- GDP：UAE 联邦口径 vs 迪拜市口径（DSC）；石油 / 非石油拆分口径逐年可能修订
- 通胀：UAE CPI 联邦 vs 迪拜 CPI（DSC 分区）口径并存
- 旅游：机场客运（Dubai Airports）vs 国际过夜游客（DED）统计范围不同
- 房地产：DLD 注册口径 vs 中介机构成交口径；现房与期房不可混用
- 利率：CBUAE 基准利率跟随美联储的传导时滞须注明

## 九、信息分层与决策交付（强制项）

- **分层交付**：决策摘要（≤1 屏，仅结论）/ 证据层 / 原始层；共享 boilerplate 上移至通用基座第十节（规范：`engine/templates/information-layering-spec.md`）。
- **信息等级**：四级标注与摘要引用约束见 `engine/templates/information-layering-spec.md` 第二 / 四节；新增信息统计模块见第四节。
- **指针引用**：事实唯一定义于台账 / 事实卡片（`[FC-…]`），正文用「指标编号 + 指针」。
- **决策卡与行动协议**：核心判断输出决策卡；行动项字段与三档优先级见 `engine/templates/decision-delivery-spec.md` 第三节。
- **阈值校准**：首次中期回测 2027-06；校准前标注口径见 `engine/templates/decision-delivery-spec.md` 第六节。
- **场景切片**：主场景 **政策制定**；次场景 **投资决策**。
- **盲区**：P0 四类（就业 / 收入 / 空置 / 竣工）优先消号。

## 十、渲染差异（相对通用规范的实例化）

- 关键数字卡：基线期 10–14 张，月度 8–12 张，覆盖 K01–K10
- 图表清单：基线期至少 3 张（增长—通胀象限 / 航空与旅游 / 房地产与财政），月度至少 2 张
- 信号灯：逐指标绿 / 黄 / 红 + 三层合成结果
- 英文单语版：`reports/en/` 同名文件，结构与中文版一致

---

<!-- VOCAB-SYNC:BEGIN topic=economy do-not-edit -->
## 词汇速览（词汇库自动同步）

> 由 `engine/vocabulary/script/sync_vocab.py` 自动维护：词汇库 economy v1.5，共 48 条（同步于 2026-12-01T20:17:56）。标记区间内请勿手工编辑；词条变更走词汇库导入流程（engine/vocabulary/README.md 第三节），同步机制见第九节。

- **经济概念**（16）：全球主要经济体（全球主要经济体国家、Major Economies）；购买力平价（PPP、Purchasing Power Parity）；经济周期（Business Cycle、繁荣衰退周期）；滞胀（Stagflation）；软着陆与硬着陆（Soft Landing、Hard Landing）；人口红利（Demographic Dividend）；城镇化率（Urbanization Rate）；全要素生产率（TFP、Total Factor Productivity）；贸易顺差与逆差（Trade Surplus、Trade Deficit）；外汇储备（Foreign Exchange Reserves）；主权债务（Sovereign Debt、公共债务）；基尼系数（Gini Coefficient）；中等收入陷阱（Middle-Income Trap）；石油美元（Petrodollar）；产业转移（Manufacturing Relocation、供应链转移）；海湾国家（Gulf States、Gulf Countries、海湾地区国家）
- **经济体与国家**（22）：美国（United States、USA、U.S.）；中国（China、中华人民共和国）；新加坡（Singapore）；日本（Japan）；韩国（South Korea、Korea）；德国（Germany）；法国（France）；英国（United Kingdom、UK）；新西兰（New Zealand）；澳大利亚（Australia）；阿联酋（United Arab Emirates、UAE）；沙特（Saudi Arabia、沙特阿拉伯、KSA）；越南（Vietnam、Viet Nam）；马来西亚（Malaysia）；卡塔尔（Qatar）；欧元区（Eurozone、欧元经济区）；新兴市场（Emerging Markets、EM）；发达经济体（Advanced Economies）；前沿市场（Frontier Markets）；科威特（Kuwait）；巴林（Bahrain）；阿曼（Oman）
- **区域经济组织**（10）：欧盟（European Union、EU）；G7（七国集团、Group of Seven）；G20（二十国集团、Group of Twenty）；金砖国家（BRICS、金砖机制）；海湾合作委员会（GCC、Gulf Cooperation Council、海湾六国）；OPEC（石油输出国组织、欧佩克）；东盟（ASEAN、东南亚国家联盟）；APEC（亚太经合组织、Asia-Pacific Economic Cooperation）；WTO（世界贸易组织、World Trade Organization）；IEA（国际能源署、International Energy Agency）
<!-- VOCAB-SYNC:END -->

## 十一、版本记录

| 版本 | 日期 | 变更 | 说明 |
|---|---|---|---|
| v1.0 | 2026-12-01 | 初始版本 | 业务线建立：接入 market-monitoring（基线 + 月度）；台账骨架首建；词汇库 economy 主题绑定接入「词汇速览」标记区间 |
| v1.1 | 2026-12-01 | 缺口补采 | K03/K06/K07/K08 回填；K09 由「迪拜市级」改写为「UAE 联邦口径」并显式标注≠迪拜；K08 口径定为中位年租；来源分级新增 Government of Dubai Media Office / fäm Properties / UNCTAD |
