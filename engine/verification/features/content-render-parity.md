# content-render-parity：内容层双份产物一致性

## 坑

C6/C7 在 runtime 里有 G4/G5 逐句把关，但**发布之后的 md/html 不在任何门禁视野内**：
手改 `content/**/<stem>.html` 一个数字，`python -m engine verify` 照样全绿——
「呈现句逐字取自草稿」在内容层失效。

## 机制

`engine/tools/report_render.py::doc_pair_problems(markdown, html_doc)`：

- md 每个非结构行（去掉 `【clm-XX】` 标记后）必须原样出现在 html 正文文本中；
- html 保留紧凑来源角标 `[clm-XX]`（不得省略、改写 refs）；**md 出现过的每个 clm id 都必须在 html 中以 `[clm-XX]` 形式出现，缺失即报**；全宽 `【…】` 仅用于 md 证据稿，不进入 html；
- 来源引用：`render_run` 从快照元数据解析真实 URL，生成「编号上标＋参考文献」块（详见 [source-links.md](source-links.md)）；缺 URL 拒绝渲染；
- 结构行（标题 `#`/`>`、表格 `|`、分隔线 `---`、空行）不参与句子比对；
- 决策件与 footer 的 `- ` 列表行取正文参与比对。

`engine/verify.py::check_content_render()` 将其接入门禁：对每份自产 html
（外部参考区豁免）找同名 md 配对，不成对不报；无配对时 SKIP，不伪造绿灯。

## 驱动与判据

```bash
python -m engine verify     # 新增 [content_render] 一项
```

- 正例：当前全部配对产物应 OK。
- 反例（演示后可还原）：改任一自产 html 的一句话 → FAIL 报「html 缺失 md 句子」。
