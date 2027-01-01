# 区域报告 · 日本（content/regions/japan）

> 日本区域月度报告集：22 个主题方向 × 月度期次，全部由本平台七单元自产（C0–C8 真实运行 ＋ 门禁）。2026-12-30 起按**主题类型**采用固定骨架（就业调研 / 行业研究 / 政策合规 / 市场监测 / 决策枢纽，含升学方向选择变体），并保留置信度标注 / 信息差与未核验清单 / 自动验证结果三个跨主题必选节；类型模板见 `engine/templates/`，逐主题锚点见 `themes/japan/report_structures.yaml`。
> 命名规范 `YYYY-MM-DD-<主题slug>.html`（日期＝更新当日；发布物仅 HTML）；**每主题只保留一份，后续更新整体重命名为新日期、不留历史期次**；md 只作 `runtime/agent/<run_id>/<attempt>/rendered-*.md` 证据留档。
> 每主题对应 `runtime/agent/<run_id>/<attempt>/` 回执并入台账；当前已发布 22 份 HTML（22 主题，最新更新 2027-01-01）。

## 主题清单

| 来源主题目录 | 主题 slug | 文件名模式 |
|---|---|---|
| 00-decision-hub | decision-hub | `YYYY-MM-DD-decision-hub.html` |
| 01-ssw-driver | ssw-driver | `YYYY-MM-DD-ssw-driver.html` |
| 02-career-driver | career-driver | `YYYY-MM-DD-career-driver.html` |
| 03-career-management | career-management | `YYYY-MM-DD-career-management.html` |
| 04-industry-logistics | industry-logistics | `YYYY-MM-DD-industry-logistics.html` |
| 05-industry-autonomous | industry-autonomous | `YYYY-MM-DD-industry-autonomous.html` |
| 06-industry-technology | industry-technology | `YYYY-MM-DD-industry-technology.html` |
| 07-economy-finance | economy-finance | `YYYY-MM-DD-economy-finance.html` |
| 08-visa-immigration | visa-immigration | `YYYY-MM-DD-visa-immigration.html` |
| 09-politics-law | politics-law | `YYYY-MM-DD-politics-law.html` |
| 10-education-qualification | education-qualification | `YYYY-MM-DD-education-qualification.html` |
| 11-language-japanese | language-japanese | `YYYY-MM-DD-language-japanese.html` |
| 12-culture-life | culture-life | `YYYY-MM-DD-culture-life.html` |
| 13-regional-info | regional-info | `YYYY-MM-DD-regional-info.html` |
| 14-life-operations | life-operations | `YYYY-MM-DD-life-operations.html` |
| 15-health-wellbeing | health-wellbeing | `YYYY-MM-DD-health-wellbeing.html` |
| 16-exit-transition-return | exit-transition-return | `YYYY-MM-DD-exit-transition-return.html` |
| 17-migration-compliance | migration-compliance | `YYYY-MM-DD-migration-compliance.html` |
| 18-family-parenting | family-parenting | `YYYY-MM-DD-family-parenting.html` |
| 19-safety-disaster | safety-disaster | `YYYY-MM-DD-safety-disaster.html` |
| 20-overseas-china | overseas-china | `YYYY-MM-DD-overseas-china.html` |
| 21-gradschool-selection | gradschool-selection | `YYYY-MM-DD-gradschool-selection.html` |

## 说明

- 区域默认行业集为**全行业**（21 个主题方向）；新增月份/主题按同一管线重生。
- 产物发布物只有 HTML；图表走 C6.charts，数字由门禁 `chart_problems` 机检；如同名 md 出现，md/html 逐句一致性由门禁 `content_render` 把关（当前发布目录不含 md）。
- 无快照不可回溯的数值不入正文；撤下条目在决策件 `uncertainty` 列明去向。
- 数据层历史档案（如 `data/raw/**/archive/`）仅作隔离存档，**不作为发布底本或来源**（蓝图 §1.2 内容独立）；报告内容只取自本仓库采集快照与契约。
