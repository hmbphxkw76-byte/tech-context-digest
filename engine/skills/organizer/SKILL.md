---
name: organizer
description: 通用信息整理单元。把候选归一化为统一口径与时间轴，产出可核验台账。
---

# Organizer

## 目标

将 `C2 Candidates` 转成 `C3 Intake`：字段统一、口径明确、时间轴对齐，供核验与后续引用。

## 输入

- `C2 Candidates`
- 主题 `profile.json` 的指标定义（单位、基线、季节调整说明）

## 方法

1. 数值字段统一单位与精度；缺失值显式标注，不插补。
2. 同名指标建立 `caliber_map`，记录口径差异（统计范围、季调方式、发布机构）；冲突写入 `data/processed/**/source_registry.json::cross_checks`。
3. 按 `period` 对齐时间轴，跨期数据标注基线版本。
4. 为每条整理结果分配稳定 id，供 `C4.claims` 引用。

## 输出

`items[]`（含归一化值与口径）、`caliber_map`、`timeline`。

## 失败处理

口径冲突无法消解时保留双方并标注冲突，不擅自合并；分歧记入 C3 的口径标注与 `data/processed/**/source_registry.json::cross_checks`。run 目录的 `failures.jsonl` 只记门禁失败，不承载口径分歧。

## 验收

每条有稳定 id；`caliber_map` 覆盖全部同名指标；时间轴无空洞期被静默填补。
