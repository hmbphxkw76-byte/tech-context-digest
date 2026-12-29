# html-first-charts：HTML-only 发布与图表契约

## 背景

发布形态定为**单 HTML、图表丰富**，md 退出交付物；图表数据必须可核验来源。

## 机制

- `report_render.render_run` 只把 HTML 写入 `reports_dir`；md 作为证据写 `runtime/agent/<run_id>/1/rendered-<stem>.md`。
- `C6.charts`（cards / timeline / bar / table）经 `_charts_html` 渲染为纯 CSS 自包含图表（无外部依赖），插入正文与决策件之间；`engine/templates/report.html` 提供版式。
- 防虚构：`chart_problems(c6, corpus)` 要求图表每个数字（按数值比较，容忍前导零与全角写法）出现在 C6 句子或 C4.claims（含 valid_from/occurred_on）；渲染时不过即 `SystemExit`。
- 既有 `content_render` 门禁只在同名 md 存在时比对，纯 HTML 发布不误伤；md 不再是发布口径后不再产生新配对。

## 驱动与判据

```bash
python -m engine verify          # content_layer / content_render / run_products
python -m engine.tools.report_render --run-id <run> --reports-dir content/regions/japan/reports \
    --title "…" --html-template engine/templates/report.html --stem YYYY-MM-<slug>
```

- 正例：career-driver 2026-11 与 ssw-driver 2026-12 渲染通过，`render_check` G5 PASS。
- 反例：给 charts 塞一个正文没有的数字 → 渲染即报「数字 X 未在正文/证据中出现」。
