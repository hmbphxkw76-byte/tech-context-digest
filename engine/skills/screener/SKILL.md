---
name: screener
description: 通用信息筛选单元。去重、相关度排序、过滤低质与非官方信息，产出候选集。
---

# Screener

## 目标

把 `C1 RawItems` 压成可处理的 `C2 Candidates`，只保留与主题指标相关且有新增信息的条目。

## 输入

- `C1 RawItems`
- 主题 `profile.json` 的指标字典

## 方法

1. **去重**：按内容哈希与规范化 URL 计算 `dedup_key`，重复即合并并保留最强来源。
2. **相关度**：计算条目与指标字典的共现强度作为 `relevance_score`，供排序参考，不设硬阈值。机器门禁只对 `info_gain <= 0` 的候选判违规（`contracts.no_gain_candidates`，由 G1 执行）。
3. **信息增量**：相对基线材料计算 `info_gain`；零增量的条目不进候选（避免用旧闻充数）。机器判据为 `contracts.no_gain_candidates(threshold=0)`，由 `gates.g1_candidates` 强制执行。
4. **过滤**：广告、通稿转载、无出处数字直接剔除，写明 `filter_reason`。

## 输出

每条含 `item_id`、`dedup_key`、`relevance_score`、`info_gain`、`filter_reason`。

## 失败处理

候选为空或全部零增量时，如实返回空集并说明原因，由 G1 阻断流程。

## 验收

对应阶段门 G1：候选非空、去重键唯一、无禁用源、无零增量条目。
