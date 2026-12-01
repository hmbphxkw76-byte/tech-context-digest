你是 tech-context-digest 仓库的报告生成子代理。任务：为业务线 `content/education/study-abroad`（留学）生成 **2026-12 期月度报告**（中英双语），并回写台账。工作目录 D:\文档\GitHub\tech-context-digest（当前分支 task/monthly-2026-12-batch3-86bd8e41）。

## 第一步：读取规范（唯一依据）
- `content/education/study-abroad/prompts/business-config.md`
- `content/education/study-abroad/prompts/prompt-monthly-monitor.md`
- 基线锚：`content/education/study-abroad/reports/2026-11_baseline_report.html`（该线暂无月度报告，本期为**月度首期**）
- 台账与来源登记：`data/processed/education/study-abroad/`

## 第二步：信息采集（硬约束）
- **仅英文权威来源**：IIE、UIS-UNESCO、HESA、British Council、EAIE、各国教育部 / 移民局英文官网、大学官方、English UK 等。**严禁中文来源**。
- 只采集 **2026-11 基线之后至 2026-12-01** 的新信息；逐条「机构 + URL + 日期 + 要点」。
- 核验等级：双源一致 → 已核验；单源 → 部分核验 / 单源待证；推断 / 假设分标。
- 建议 4–6 组检索（国际学生流动、主要目的国政策、奖学金与签证、英语测试与路径课程）。

## 第三步：产出中文报告
路径：`content/education/study-abroad/reports/2026-12_monthly.html`
- **以基线 HTML 为锚复制后改造**：`<style>` / `<script>` / canonical 类名 / h2 结构逐字节逐字一致；按 business-config 声明的节结构组织。
- 报告头：`报告版本 v2.1`（上一版 v1.0，基线锚固定）｜`本期发布日 / 读数时点 2026-12-01`；**不要虚构基线日期**。
- 必含「本期变更摘要」：新增 X / 修正 Y / 无变化 Z / 假设核验进度 k/n。
- **决策摘要硬约束**：可见字数 ≤900 且要点 ≤12。
- 数值一致率：同一编号全文唯一值（如 G42 这类编号后不要紧跟冲突数字）。
- tier-3 门户来源就近标注「卖方预期 / 参考口径」。
- 文末边界声明前补 `.nav-url` 块（索引指向 content/education/study-abroad，链 en/2026-12_monthly.html）。

## 第四步：产出英文镜像
路径：`content/education/study-abroad/reports/en/2026-12_monthly.html`
- `<style>` / `<script>` 与中文锚逐字节一致；逐节对应。
- 头部用 `reading cut-off`；`<style>` 外零中文与 CJK 标点。

## 第五步：回写台账
- 更新指标登记册 md 与来源登记表头计数。
- 更新 `source_registry.json`：新增来源按最大 S-xxx 递增，字段齐全，tier 与 institution_tiers.json 一致。
- 同步 `data/raw/education/study-abroad/official_snapshot_manifest.json`（若新增 tier=1）。

## 禁止
- 不得执行 repo_sync / git commit / push；不得改其它业务线与 index.html / reader.html；不得编造数据。

## 汇报格式（≤250 字）
中文件路径 + 字节数；英文件路径 + 字节数；新增来源编号；仍未核实项条数。