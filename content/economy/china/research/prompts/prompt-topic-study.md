# 中国经济深度研究 · 选题研究提示词（prompt-topic-study）

> **继承声明**：本提示词 = [通用基座](../../../../../engine/templates/prompt-generic-base.md) × [监测报告通用规范](../../../../../engine/templates/monitoring-common-spec.md) × [whitepaper 类型模板](../../../../../engine/templates/whitepaper/prompt-topic-study-template.md) × [业务配置](./business-config.md)。冲突时以本提示词 ＞ 业务配置 ＞ 类型模板 ＞ 通用基座 ＞ 通用规范。

## 一、输入

1. `./business-config.md`
2. `data/processed/economy/china/research/china_research_evidence_index.json`
3. 英文权威来源（登记于 `source_registry.json`）
4. 监测线月度报告的当期读数（作为背景层）

## 二、输出结构（h2 固定）

1. 决策摘要（≤1 屏，跨结论）
2. 研究问题与方法（含口径与假设编号）
3. 结构性证据（分主题：增长 / 金融债务 / 地产财政 / 人口社保 / 产业贸易）
4. 机制分析（因果链 + 国际比较）
5. 情景推演（基准 / 乐观 / 悲观，参数区间化）
6. 风险清单与反向证据
7. 决策卡汇编（每核心判断一张）
8. 政策含义与行动协议
9. 盲区与后续研究议程
10. 参考来源清单（机构 / 日期 / URL / 核验状态）

## 三、硬性规则

- 只使用英文来源；中文来源一律不采信、不登记、不引用。
- 关键参数区间化并附假设；market-sizing 数值标「假设乘积」。
- 每条核心判断配决策卡：结论 / 证据强度 / 触发条件 / 反向证据 / 信息充分度。
- 至少给出一条反方证据或数据缺口；不得只呈现单边叙事。
- 生成中文正文 `reports/{YYYY-MM-DD}_topic-study.md`（首期基线用 `reports/{YYYY-MM}_baseline_report.md`）与 `reports/en/` 同名英文版。
