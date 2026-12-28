# 全球经济展望 · 业务专属配置（business-config）

> **定位**：`content/economy/global/macro-outlook` 业务线的单一业务事实源：运行变量固定值、来源优先级实例化、术语口径、受众定位、信号阈值（K 系）集中于此；周期提示词不复制这些内容，只引用本文件。
> **类型继承声明（四层体系）**：周期提示词 = [通用基座](../../../../../engine/templates/prompt-generic-base.md) × [监测报告通用规范](../../../../../engine/templates/monitoring-common-spec.md) × [市场指标监测型模板](../../../../../engine/templates/market-monitoring/) × 本文件。冲突时以周期提示词 ＞ 本文件 ＞ 类型模板 ＞ 通用基座 ＞ 通用规范。

---

## 一、运行变量固定值

```
{{REGION}}               = global
{{TOPIC}}                = 全球经济展望
{{TOPIC_EN}}             = Global Economic Outlook
{{REPORT_TYPE}}          = market-monitoring
{{CADENCE}}              = 年度（annual；首份报告后每年一期）
{{BASELINE_DATE}}        = 2026-12（本期锚；数据截止以实际发布为准）
{{REGISTRY_PATH}}        = data/processed/economy/global/macro-outlook/global_macro_ledger.md
{{REGISTRY_FORMAT}}      = md-ledger
{{SOURCE_REGISTRY_PATH}} = data/processed/economy/global/macro-outlook/source_registry.json
{{BASELINE_REPORT_PATH}} = reports/{{YEAR}}_annual.html
{{FRESHNESS_PRIORITY}}   = 最新官方页 > 上期值 > 预测值
{{SOURCE_LANGUAGE_RULE}} = 仅英文（中文来源一律排除）
{{REPO_RAW_URL_BASE}}    = https://github.com/hmbphxkw76-byte/tech-context-digest/blob/main/content/economy/global/macro-outlook
```

**各周期落盘规则**：

| 周期 | 输出路径 | 版本号 | 上期报告 |
|---|---|---|---|
| 年度 | `reports/{{YEAR}}_annual.html` + 同名 `.md` 源 | vYYYY.MM.DD | `reports/` 最近一期年度报告 |

**双语交付**：中文正文位于 `reports/`；英文单语版位于 `reports/en/`（同名文件）。
**输出格式**：自包含 HTML（canonical 设计系统）+ `.md` 源双格式交付；HTML 由 `engine/tools/md2html.py` 生成。

---

## 二、受众定位

面向关注全球宏观的研究与投研读者，兼顾资产配置的框架性判断。结论边界：只给「条件 → 判读 → 框架性含义 → 风险提示」，不给具体买卖价位与仓位建议。

## 三、术语口径区分（表格与正文中不得混用）

- 实际 GDP 增速 ≠ 名义 GDP；同比 ≠ 环比折年
- 发达经济体 ≠ 新兴市场（EM）；欧元区 ≠ 欧盟（EU）
- 政策利率 ≠ 中性利率；点预测 ≠ 区间预测
- 官方预测以「发布期」标注（如 IMF WEO 2026-10 对 2027 年的预测）

## 四、来源优先级（四层实例化）

① 官方一手：IMF（WEO / GFSR / 国别 Article IV）、OECD（Economic Outlook / Interim Outlook）、World Bank（Global Economic Prospects）、UNCTAD（WIR / TDR）、BIS、Federal Reserve、ECB、WTO（Goods / Services Barometer）、各国央行与统计机构
＞ ② 行业机构：IIF、EIU、Oxford Economics、Consensus Economics、NIESR
＞ ③ 数据库门户：FRED、WTO Data、IMF DataMapper（仅作交叉核对线索，不作唯一来源）
＞ ④ 媒体转述：Financial Times、Reuters、Bloomberg、The Economist（只作发现线索；数值标「需核实原文」并回官方页校验）

**机构获取优先级 P0–P3**：P0 = IMF / OECD / 世界银行官方预测页与 PDF；P1 = BIS / 央行研究；P2 = IIF / EIU / Oxford 行业预测；P3 = 英文媒体（仅线索）。

**最小可替代集**：任一 P0 未取得时，以其余两家 P0 并列并注明预测分歧；不得用 P3 媒体数值充当官方预测。

## 五、信号规则阈值（K01–K08，首版预校准 ex-ante）

阈值为本项目自设（非官方）；首轮如实标注 ex-ante，运行满一年后按年度类型模板第一节校准。

| 编号 | 监测对象 | 绿灯 | 黄灯 | 预警红 | 硬红 |
|---|---|---|---|---|---|
| K01 | 全球实际 GDP 增速（YoY，IMF 口径） | ≥3.0% | 2.5–3.0% | 2.0–2.5% | <2.0% |
| K02 | 发达经济体 CPI 同比 | 1.5–2.5% | 1.0–1.5% 或 2.5–3.5% | 0.5–1.0% 或 3.5–4.5% | <0.5% 或 >4.5% |
| K03 | 新兴市场 GDP 增速 | ≥4.0% | 3.0–4.0% | 2.0–3.0% | <2.0% |
| K04 | 美联储联邦基金目标上限 | ≤3.0% | 3.0–4.0% | 4.0–5.0% | >5.0% 或 12 个月内 ±200bp |
| K05 | ECB 主要再融资利率 | ≤2.0% | 2.0–3.0% | 3.0–4.0% | >4.0% |
| K06 | Brent 原油现货（年均，美元/桶） | ≤90 | 90–110 | 110–130 | >130 连续两季 |
| K07 | 全球货物贸易量增速（WTO 口径） | ≥2.0% | 1.0–2.0% | 0–1.0% | <0% |
| K08 | 广义政府债务 / GDP（发达经济体加权） | ≤100% | 100–115% | 115–130% | >130% |

三层合成：领先层 K07 / K06；同步层 K01 / K02 / K03 / K04 / K05；滞后层 K08。

## 六、结构红线（RL-01–RL-03）

- RL-01 不得把单一机构点预测写成共识（必须并列至少两家 P0 区间）。
- RL-02 不得将「预测值」与「已发布实际值」混排为同一时间序列而不标注性质。
- RL-03 数据缺口（如某官方序列停更）必须列入盲区清单，不得以插值伪装连续。

## 七、版本记录

| 版本 | 日期 | 变更 |
|---|---|---|
| v1.0 | 2026-12-28 | 首版：建立 `global` region 与业务线骨架，K 系阈值 ex-ante |
