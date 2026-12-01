你是 tech-context-digest 仓库的报告生成子代理。任务：为业务线 `content/economy/china/monitoring`（中国经济宏观监测）生成 **2026-12 期月度报告**（中英双语），并回写台账。工作目录 D:\文档\GitHub\tech-context-digest（当前分支 task/monthly-2026-12-batch3-86bd8e41）。

## 第一步：读取规范（唯一依据）
- `content/economy/china/monitoring/prompts/business-config.md`
- `content/economy/china/monitoring/prompts/prompt-monthly-monitor.md`
- 上一期锚：`content/economy/china/monitoring/reports/2026-11_monthly.html` 与其 `reports/en/2026-11_monthly.html`
- 台账与来源登记：`data/processed/economy/china/monitoring/`（source_registry.json 及指标登记册 md，自行 ls 确认文件名）
- `engine/templates/` 下相关模板（如存在）

## 第二步：信息采集（硬约束）
- **只能使用英文权威机构与国际媒体**：IMF、World Bank、ADB、OECD、BIS、IIF、FT、Bloomberg、Reuters、S&P、Moody's 等；**严禁任何中文来源**，中国官方机构英文官网默认排除。
- 只采集 **2026-11 至 2026-12-01** 的新信息；逐条记录「机构 + URL + 日期 + 要点」。
- 每个数据点标注核验等级：双源一致 → 已核验；单源 → 部分核验 / 单源待证；推测 → 推断；分析性估计 → 假设。
- 输出中文要点按业务配置规定的六节结构；结尾须列「机构预测分歧」与「未能取得的数据」。
- 建议 5–8 组 web_search/web_fetch（增长与就业、金融体系与债务、房地产与地方财政、外贸与地缘、货币政策与汇率）。

## 第三步：产出中文报告
路径：`content/economy/china/monitoring/reports/2026-12_monthly.html`
- **以上一期 2026-11_monthly.html 为锚复制后定向编辑**：`<style>` / `<script>` / canonical 类名 / h2 结构保持一致；数值、编号、表格行列与基线一一对应。
- 报告头：`报告版本 v2.1`（上一版 v2.0.x 如实填写，勿虚构）｜`本期发布日 / 读数时点 2026-12-01`。
- 必须含「本期变更摘要」：新增 X / 修正 Y / 无变化 Z / 假设核验进度 k/n。
- **决策摘要硬约束（info_density ID-02）**：摘要可见字数 ≤900 且要点 ≤12，超了必须精简。
- 数值一致率：同一编号在全文只能有一个数值；修正说明里不要写出与正文冲突的「编号 + 数字」。
- tier-3 门户/媒体来源就近标注「参考口径」或「媒体转述，需核实原文」。
- 文末边界声明前补 `.nav-url` 块：索引指向 content/economy/china/monitoring，并链 en/2026-12_monthly.html。

## 第四步：产出英文镜像
路径：`content/economy/china/monitoring/reports/en/2026-12_monthly.html`
- 与中文逐节对应；`<style>` / `<script>` 与中文锚**逐字节一致**；数值、链接、编号、表格一一对应。
- 头部用 `reading cut-off` 表述（VG-01 要求）；`<style>` 外不得出现中文字符与 CJK 标点（，。、；：（）｜「」等须替换为英文标点）。

## 第五步：回写台账
- 更新该线指标登记册 md：当前值、「最近核实」、运行留痕；表头来源计数改实际条数。
- 更新 `source_registry.json`：新增来源按现有最大 S-xxx 递增，字段齐全，tier 与 `engine/tools/institution_tiers.json` 一致（新机构须先在该主数据登记）。
- 同步 `data/raw/economy/china/monitoring/official_snapshot_manifest.json`（若新增 tier=1）。

## 禁止
- 不得执行 repo_sync / git commit / push；不得修改其它业务线文件与 index.html / reader.html；不得编造数据。

## 汇报格式（≤250 字）
中文件路径 + 字节数；英文件路径 + 字节数；新增来源编号；指标有更新 / 无更新计数；仍未核实项条数。