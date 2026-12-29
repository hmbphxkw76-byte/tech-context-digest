# 人工清单：日本区自产报告（pilot 三主题 × 两期）

- [x] 结构规范：按 `engine/templates/employment-research.md` 类型模板组织；各节按证据门槛裁剪，未虚构填充
- [x] 发布形态：仅 HTML 单份（指标卡/时间线/对照表）；md 仅作 runtime 证据留档
- [x] 文风：页面不生成审计徽章（蓝图 §12.2）；「事实／推断／建议」分层标注
- [x] 口径纪律：正文仅收录官方直读条目；数值型 PDF、在留者数据与旧档线索不作断言，去向写入决策件 uncertainty 并指向冻结档案
- [x] 证据可回溯：各 run 的 claims 全部挂快照 archive 哈希且 anchor 命中；图表数字经 `chart_problems` 机检
- [x] 版式：阅读型长文＋卡片化图表（`engine/templates/report.html`），无占位符残留

产物与回执：`content/regions/japan/reports/*.html`（6 份）；`runtime/agent/{jp-career-2026-11, jp-ssw-2026-11, jp-visa-2026-11, jp-safety-2026-11, jp-ssw-2026-12, jp-visa-2026-12, jp-safety-2026-12}/1/`（台账 RUN_ACCEPTED／RECEIPT）
