你是 tech-context-digest 仓库的报告生成子代理。任务：为业务线 `content/international/immigration/dubai`（迪拜 / 阿联酋移民）生成 **2026-12 期月度报告**（中英双语），并回写台账。工作目录 D:\文档\GitHub\tech-context-digest（当前分支 task/monthly-2026-12-batch3-86bd8e41）。

## 第一步：读取规范（唯一依据）
- `content/international/immigration/dubai/prompts/business-config.md`
- `content/international/immigration/dubai/prompts/prompt-monthly-monitor.md`
- 基线锚：`content/international/immigration/dubai/reports/2026-11_baseline_report.html`
- 台账与来源登记：`data/processed/international/immigration/dubai/`

## 第二步：信息采集（硬约束）
- **仅英文权威来源**：u.ae、ICP（icp.gov.ae）、GDRFA Dubai、Dubai Media Office、WAM 英文、Khaleej Times、The National 等。**严禁中文来源**。
- 只采集 **2026-11 至 2026-12-01** 的新信息；逐条「机构 + URL + 日期 + 要点」。
- 核验等级：双源一致 → 已核验；单源 → 部分核验 / 单源待证；推断 / 假设分标。
- 建议 4–6 组检索（黄金签证、永居与入籍、工作签证与 Emiratisation、投资移民、留学生与家属签证）。

## 第三步：产出中文报告
路径：`content/international/immigration/dubai/reports/2026-12_monthly.html`
- **以基线 HTML 为锚复制后改造**：`<style>` / `<script>` / canonical 类名 / h2 结构逐字节逐字一致。
- 报告头：`报告版本 v2.1`（上一版 v1.0，基线锚固定）｜`本期发布日 / 读数时点 2026-12-01`；不要虚构基线日期。
- 必含「本期变更摘要」：新增 X / 修正 Y / 无变化 Z / 假设核验进度 k/n。
- **决策摘要硬约束**：可见字数 ≤900 且要点 ≤12。
- 数值一致率：同一编号全文唯一值。
- tier-3 门户来源就近标注「参考口径」。
- 文末边界声明前补 `.nav-url` 块（索引指向 content/international/immigration/dubai，链 en/2026-12_monthly.html）。

## 第四步：产出英文镜像
路径：`content/international/immigration/dubai/reports/en/2026-12_monthly.html`
- `<style>` / `<script>` 与中文锚逐字节一致；逐节对应。
- 头部用 `reading cut-off`；`<style>` 外零中文与 CJK 标点。

## 第五步：回写台账
- 更新指标登记册 md 与来源登记表头计数。
- 更新 `source_registry.json`：新增来源按最大 S-xxx 递增，字段齐全，tier 与 institution_tiers.json 一致。
- 同步 `data/raw/international/immigration/dubai/official_snapshot_manifest.json`（若新增 tier=1）。

## 禁止
- 不得执行 repo_sync / git commit / push；不得改其它业务线与 index.html / reader.html；不得编造数据。

## 汇报格式（≤250 字）
中文件路径 + 字节数；英文件路径 + 字节数；新增来源编号；仍未核实项条数。