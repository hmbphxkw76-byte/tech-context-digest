# source-links：来源引用链接完整性

## 坑

渲染器只保证「生成时」带来源；发布后的 HTML 可以被手改成裸角标、伪链接或删掉文献块，而
`python -m engine verify` 全绿——「每条论断可一键回到真实原文」在内容层失效。
另一个方向同样危险：快照没有 `source_url` 元数据时静默产出无出处产物，把缺源伪装成正常。

## 规范

全项目统一「编号上标＋参考文献」（蓝图 §6.1）：

- 正文 `<sup><a href=URL target="_blank" rel="noopener">[n]</a></sup>`；
- footer `<section class="refs">` 文献表：`机构·题名[EB/OL].（定位） URL. 访问 YYYY-MM-DD. <tier> <claim_id>`；
- 文献表默认折叠：由 `<details class="refs-fold"><summary>参考文献（N 条·点击展开）</summary>` 包裹且不带 `open`，点击展开；打印时 `@media print` 强制展开；
- 真实 URL 由 `level_basis.archive_hash` 反查 `data/raw/**` 的 `source_url:`／`抓取来源：`／`# 快照：` 得到；
- **无 URL 拒绝渲染**（`require_urls`），不允许静默缺源；来源域以 `data/processed/**/source_registry.json` 登记口径为准。

## 机制

`engine/tools/report_render.py::reference_problems(html_doc)`：文献块存在、条目含 http(s) 链接与
访问日期、权威等级标注齐全、正文上标 href 全部收入文献表（断链即报）；并强制文献块被
默认闭合的 `<details><summary>` 包裹（未折叠或缺 `</details>`、带 `open` 即报），使后续所有
HTML 版式/新模板遵循同一折叠规则。

`engine/verify.py::check_reference_links()` 将其接入门禁：仅审计带 `<meta name="engine-render">`
标记的产物（report_render 唯一入口注入；deck 等其它形态豁免）。

## 驱动与判据

```bash
python -m engine verify     # [reference_links] 审计 N 份
```

- 正例：渲染产物 OK。
- 反例（演示后可还原）：删文献块 / 删访问日期 / 去权威标注 / 正文插一条孤立上标 → 分别 FAIL。
