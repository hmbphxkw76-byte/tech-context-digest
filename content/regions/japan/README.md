# 区域报告 · 日本（content/regions/japan）

> 日本区域月度报告集：21 个主题方向 × 月度期次，md + html 双份，由本平台七单元自产（C0–C8 真实运行 + 门禁）。
> 命名规范 `YYYY-MM-<主题slug>.{md,html}`；每主题对应 `runtime/agent/<run_id>/<attempt>/` 回执并入台账。

## 主题清单

| 来源主题目录 | 主题 slug | 文件名模式 |
|---|---|---|
| 00-decision-hub | decision-hub | `YYYY-MM-decision-hub.{md,html}` |
| 01-ssw-driver | ssw-driver | `YYYY-MM-ssw-driver.*` |
| 02-career-driver | career-driver | `YYYY-MM-career-driver.*` |
| 03-career-management | career-management | `YYYY-MM-career-management.*` |
| 04-industry-logistics | industry-logistics | `YYYY-MM-industry-logistics.*` |
| 05-industry-autonomous | industry-autonomous | `YYYY-MM-industry-autonomous.*` |
| 06-industry-technology | industry-technology | `YYYY-MM-industry-technology.*` |
| 07-economy-finance | economy-finance | `YYYY-MM-economy-finance.*` |
| 08-visa-immigration | visa-immigration | `YYYY-MM-visa-immigration.*` |
| 09-politics-law | politics-law | `YYYY-MM-politics-law.*` |
| 10-education-qualification | education-qualification | `YYYY-MM-education-qualification.*` |
| 11-language-japanese | language-japanese | `YYYY-MM-language-japanese.*` |
| 12-culture-life | culture-life | `YYYY-MM-culture-life.*` |
| 13-regional-info | regional-info | `YYYY-MM-regional-info.*` |
| 14-life-operations | life-operations | `YYYY-MM-life-operations.*` |
| 15-health-wellbeing | health-wellbeing | `YYYY-MM-health-wellbeing.*` |
| 16-exit-transition-return | exit-transition-return | `YYYY-MM-exit-transition-return.*` |
| 17-migration-compliance | migration-compliance | `YYYY-MM-migration-compliance.*` |
| 18-family-parenting | family-parenting | `YYYY-MM-family-parenting.*` |
| 19-safety-disaster | safety-disaster | `YYYY-MM-safety-disaster.*` |
| 20-overseas-china | overseas-china | `YYYY-MM-overseas-china.*` |

## 说明

- 区域默认行业集为**全行业**（21 个主题方向）；新增月份/主题按同一管线重生。
- 产物必须由 C6 Draft 经 `python -m engine.tools.report_render` 生成（含模板版式），md/html 双份一致性由门禁 `content_render` 把关。
- 无快照不可回溯的数值不入正文；撤下条目在决策件 `uncertainty` 列明去向。
- 2026-11 之前的上游导入档案已冻结于 `data/raw/japan/archive/reference/`（一次性历史留存，不在内容层发布）。
