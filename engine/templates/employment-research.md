# 类型模板：employment-research（职业就业调研型）

适用：单一职业方向的月度调研型报告（岗位谱系、制度合规、薪酬口径、资质路径、落地建议）。
与 `baseline.md` 的关系：`baseline.md` 是通用基线骨架，本模板是注册的类型骨架；二者并列，按 `themes/<theme>/profile.json#template_ref` 选用。

## 固定章节顺序（映射 C6.sections）

1. **核心结论（摘要）**——结论先行；指标活值表（指标·本版值·来源·时点）；口径清单并列不合并。
2. **行业与政策发展趋势**——制度框架、合规新规、安全规范；每条数值挂 `clm-` refs。
3. **人才供需与薪酬**——多口径并列（含赏与／不含赏与等），不合并、不取均值。
4. **雇主与企业类型细分**——雇主谱系与筛查硬条件；只读引用外部登记册时注明。
5. **岗位技能要求**——岗位类型谱系、资格证照对应、工作流。（素材未达证据门槛时可并入相邻节，不虚构填充；本期报告即按此并入第三/六节。）
6. **行业认可的职业资质与证书**——证照路径与费用口径；未取得项移入决策件 uncertainty。
7. **就业落地路径建议**——建议／推断层；事实句仍须 refs，建议句标明「建议」。
8. **数据可靠性与局限说明**——核验分级、口径冲突并列、未取得项（同时写入 `decisions[].uncertainty`）。
9. **参考来源清单**——分组列出来源；正文引用以 refs 承载，来源节不重复贴URL全集。

## 硬约束

- 发布物只有 **HTML**：正文由 `C6 Draft` 经 `python -m engine.tools.report_render` 渲染（`--html-template engine/templates/report.html`），md 仅作 runtime 证据留档（`runtime/agent/<run_id>/1/rendered-<stem>.md`），不进内容层。
- 图表走 `C6.charts` 契约（cards/timeline/bar/table），图表数字必须出现在正文句子或 `C4.claims`（`chart_problems` 机检拦截虚构）；不手工另写页面。
- **页面不生成审计徽章**（蓝图 §12.2）；版本、基准日与指纹信息放行末 footer，不进正文头部。
- 每句必带 refs；md 使用 `【clm-XX】`、HTML 使用紧凑角标 `[clm-XX]` 标注来源，不得省略或改写。
- 「来源：本报告第 X 节」式自引用禁止，一律改用 refs 指向 `C4.claims`。
- `declared_level` 不高于所引证据最低秩；转引数值封顶 `single_source` 并在句内或来源节标注「未回溯原件」。
- 未取得项不写成无 ref 正文句：放入 `decisions[].uncertainty` 或 `pending`（`pending` 必须清空）；被撤下的手册/媒体层条目要在 uncertainty 中列明去向，避免静默丢失。
- HTML 版式以指标卡、时间线、条形图与对照表呈现已核验数字；视觉描述不进句子语料，句子仍以 C6 为准。
- 监测边界（不含什么、归属哪个主题）在摘要节声明，不展开。

## 渲染

- `md`：`report_render.render_markdown`；`html`：`report_render.render_html` 可注入 `engine/templates/report.html` 阅读型版式（`themes/japan/profile.json#presentation.template_ref`）。
