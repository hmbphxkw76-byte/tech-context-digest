# 人工清单：日本区自产报告（累计 42 个 run）

- [x] 结构规范：按 `engine/templates/employment-research.md` 类型模板组织；各节按证据门槛裁剪，未虚构填充
- [x] 发布形态：仅 HTML 单份（指标卡/时间线/对照表）；md 仅作 runtime 证据留档
- [x] 文风：页面不生成审计徽章（蓝图 §12.2）；「事实／推断／建议」分层标注
- [x] 口径纪律：正文仅收录官方直读条目；数值型 PDF、市场数值与旧档线索不作断言，去向写入决策件 uncertainty 并指向冻结档案
- [x] 证据可回溯：各 run claims 全部挂快照 archive 哈希且 anchor 命中（多数快照为来源语言原文摘录）；图表数字经 `chart_problems` 机检
- [x] 版式：阅读型长文＋卡片化图表（`engine/templates/report.html`），无占位符残留

覆盖主题：career-driver、ssw-driver、visa-immigration、safety-disaster、politics-law、industry-logistics、education-qualification、language-japanese、industry-autonomous、economy-finance、exit-transition-return、migration-compliance、health-wellbeing、family-parenting、regional-info、life-operations、industry-technology、culture-life、decision-hub、overseas-china（各 2026-11／2026-12）。
本批（wave9–12）新增：industry-technology（経産省・IPA 人材基盘）、culture-life（文化庁生活文化行政）、decision-hub（四主题阈值复用汇总）、overseas-china（入管庁在留统计中国读数）；career-driver 补齐 2026-12。
上批（wave8）新增：career-management（運行管理者試験センター CBT 要项・受験資格・合格基準）；两期契约并渲染。
上批（wave7）新增：regional-info（厚労省全国一覧＋サイトTop 种类说明）、life-operations（デジタル庁暮らし入口・保険証切换告知）；两主题的 2026-11 期由 2026-12 期契约克隆并替换期次标记后重跑门禁。
产物与回执：`content/regions/japan/reports/*.html`；`runtime/agent/<run_id>/1/`（台账 RUN_ACCEPTED／RECEIPT）；冻结档案 `data/raw/japan/archive/reference/`

对齐试产（report-align-jp-2026-12）：industry-logistics 按 `themes/japan/report_structures.yaml`「行业深度研究型・标准骨架」重跑（run `jp-logi-align-2026-12`，13 节 / 13 条官方证据 / G1–G5 全 accepted），产物原位覆盖 `2026-12-30-industry-logistics.html`；补采信快照 29–38（mlit.go.jp），复用 11/14。
去基线占位整改（2026-12-30 晚）：删除全部「待基线确立／归后续补证／缺位／未取得项」类推迟与占位表述（C5/C6 同步修订，44 句 → 38 句）；两处清空节以可回溯事实句与口径使用注意收束；该主题此后按**单份滚动更新**维护（更新即整体重命名，不另立基线版）。
全批对齐（japan-align-all-2026-12）：其余 20 篇日本区报告按 `report_structures.yaml` 各类型骨架重排＋全量补采官方源（每篇新 run `jp-<slug>-align-2026-12`；新增快照约 200 份，单篇证据池由 2–7 条扩至 17–49 条），产物原位覆盖 `2026-12-30-*.html`；G1–G5 全 accepted、全仓 `verify` 通过、independence 零残留。正文无占位推迟表述（仅 market 型骨架固定节名保留「首期基线」字样，属结构配置）。
