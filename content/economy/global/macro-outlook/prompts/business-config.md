---
theme: economy
region: global
category: macro-outlook
scope: 全球宏观展望基线（增长、通胀、能源冲击与政策含义）
period: "2026-12"
cycle: baseline
lang: zh
source_lang: en
dimensions: [region, category]
template_ref: engine/templates/baseline.md
reports_dir: reports
---

# 业务线配置：economy / global / macro-outlook

本文件是该**业务线**的单一事实源，只记录本线特有的范围、节拍与口径纪律。
主题级知识（允许来源域、最低档位、指标字典、决策规则）不在本文件重复维护，统一读 `themes/economy/profile.json` 与 `themes/economy/methods.yaml`。

## 1. 范围与节拍

- 范围：全球层面的增长、通胀、能源价格与政策展望，不覆盖单一国家的内部政策细节。
- 周期：`baseline`（基线）＋ `monthly`（月度跟踪）。当前基线期 `2026-12`。
- 维度段：`region=global`，`category=macro-outlook`。

## 2. 本线指标口径

- 主用指标：`gdp_growth_global`、`gdp_growth_developing`（定义见 `themes/economy/profile.json`）。
- 口径纪律：实际增速；预测年份需在句中标明；估计年份与预测年份分列。
- 「发展中经济体」（世行 developing economies 宽口径）与 IMF 的 EMDE 不可直接互换，跨口径比较须注明。
- 同名指标须区分统计范围与季节调整方式（见 `themes/economy/methods.yaml`）。

## 3. 来源与台账

- 允许域／禁用域唯一裁决：`engine/tools/source_policy.json`；主题最低档位 `official`。
- 采用台账：`data/processed/economy/global/macro-outlook/source_registry.json`。
- 官方核验须附快照哈希 + locator + **anchor**（可在快照正文逐字命中的原文字样）。
- 独立来源判定：注册域不同、机构主体不同、非转载；同一机构前后版本不算独立。

## 4. 决策纪律

- 触发器：关键指标连续两期越过预注册阈值。
- 否决条件：数据修订未闭环；关键结论仅依赖单一来源。
- 前景对称：任何收益表述必须配风险表述。
- 因果纪律：相关升级为因果必须声明识别策略（DID/IV/RDD/自然实验），否则只能表述为相关。

## 5. 产物约定

- 报告模板：`engine/templates/baseline.md`。
- `reports/baseline.md` 与 `reports/baseline.html` 由 `C6` 经 `python -m engine.tools.report_render` 生成，句子集合必须一致。
- 通过验收的 run 回执（C7）与台账事件入库 `engine/run_log/`。

## 6. 动态扩展约定

- 新增业务线：建 `content/<theme>/<region>/<category>/prompts/business-config.md` 与 `reports/`，并在 `themes/<theme>/profile.json` 登记指标。
- 新增主题：建 `themes/<theme>/profile.json` 与 `methods.yaml`，不改底座代码。
- 目录即索引：业务线由目录结构枚举，不维护手写清单。
