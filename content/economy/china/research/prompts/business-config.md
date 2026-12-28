# 中国经济深度研究 · 业务专属配置（business-config）

> **定位**：本文件是 `content/economy/china/research` 的**单一业务事实源**。该线以白皮书（whitepaper）形式产出中长期结构性问题的系统研究，与 `content/economy/china/monitoring` 共享信源政策但独立成册。
>
> **继承声明**：周期提示词 = [通用基座](../../../../../engine/templates/prompt-generic-base.md) × [监测报告通用规范](../../../../../engine/templates/monitoring-common-spec.md) × [类型模板](../../../../../engine/templates/whitepaper/) × 本文件。

---

## 一、运行变量固定值

```
{{REGION}}               = 中国
{{TOPIC}}                = 中国经济中长期结构性问题与风险
{{TOPIC_EN}}             = China's Long-Term Structural Challenges and Risks
{{REPORT_TYPE}}          = whitepaper
{{BASELINE_DATE}}        = 2026-12（重建后首期基线）
{{REGISTRY_PATH}}        = data/processed/economy/china/research/china_research_evidence_index.json
{{REGISTRY_FORMAT}}      = json-index
{{SOURCE_REGISTRY_PATH}} = data/processed/economy/china/research/source_registry.json
{{FRESHNESS_PRIORITY}}   = 国际组织 / 官方一手英文页 > 行业机构 > 主流英文媒体
{{SOURCE_LANGUAGE_RULE}} = 仅英文（严禁中文来源）
{{REPO_RAW_URL_BASE}}    = https://github.com/hmbphxkw76-byte/tech-context-digest/blob/main/content/economy/china/research
```

**落盘规则**：

| 产出 | 输出路径 | 版本号 |
|---|---|---|
| 基线研究 | `reports/{{YYYY-MM}}_baseline_report.html` | v1.0 |
| 选题研究 | `reports/{{YYYY-MM-DD}}_topic-study.html` | vYYYY.MM.DD |
| 年度刷新 | `reports/{{YYYY}}_annual_refresh.html` | vYYYY.MM.DD |

**双语交付**：中文正文位于 `reports/`；英文单语版位于 `reports/en/`。

---

## 二、研究范围（固定框架）

经济增长与潜在增速、金融体系与债务、房地产与地方财政、人口与社保、产业结构与创新、贸易与地缘经济。每期须给出：因果机制、国际比较、情景推演、政策含义、反向证据。

## 三、术语口径

- 「潜在增速」标注测算方法与假设，不使用单一来源点值
- 「调整后广义债务」区分 IMF 口径与本地研究机构口径
- 「产能过剩」区分绝对产能与相对需求缺口，须给定量口径
- 「人口红利关闭」用抚养比与劳动年龄人口变化双向表述

## 四、来源优先级

沿用监测线同一信源政策：仅非中国机构的英文来源；禁止中文来源与中国官方英文发布；主流英文媒体仅作线索，数值须回一手核验。优先级明细见 `../../monitoring/prompts/business-config.md` 第四节。

## 五、信息分层与决策交付

- 决策摘要（≤1 屏）/ 证据层 / 原始层三层交付，规范指针 `engine/templates/information-layering-spec.md`
- 每条核心判断配决策卡：结论 / 证据强度 / 触发条件 / 反向证据 / 信息充分度（`engine/templates/decision-delivery-spec.md`）
- 关键参数必须区间化并附假设；market-sizing 数值标「假设乘积」
- 影响分级：`impact_tier = high`
- 场景切片：**投资决策** / **政策制定** / **就业与人才决策**

## 六、版本记录

| 版本 | 日期 | 变更 | 说明 |
|---|---|---|---|
| v1.0 | 2026-11-30 | 初始版本 | 新建 China 经济深度研究线（whitepaper） |
| v1.0 | 2026-12-28 | 重建后首期基线 | run_id 18daad258ebe（契约链 P1–P7）；结构与口径与 2026-11 旧基线同构，新增 C1-03、C6-03 断言与 S-015–S-017 来源 |
