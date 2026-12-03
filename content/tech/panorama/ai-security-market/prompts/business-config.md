# 全球 AI 安全市场 · 业务专属配置（business-config）

> **定位**：`content/tech/panorama/ai-security-market` 业务线的单一事实源。变量、受众、主题矩阵、来源分级、触发器、交付格式一律以本文件为准；提示词不复制这些内容，只给路径。
> **类型继承声明（四层体系）**：业务提示词 = [通用基座](../../../../../engine/templates/prompt-generic-base.md) × [监测报告通用规范](../../../../../engine/templates/monitoring-common-spec.md) × [全景信息图型基线模板](../../../../../engine/templates/panorama/prompt-baseline-setup-template.md) × 本文件。冲突时以业务提示词为准。

---

## 一、变量区（固定值）

```
{{REGION}}               = 全球（聚焦 MENA / 阿联酋）
{{TOPIC}}                = 全球 AI 安全市场
{{TOPIC_EN}}             = Global AI Cybersecurity Market
{{REPORT_TYPE}}          = panorama
{{CADENCE}}              = 基线（选题制；重大读数 / 发布可触发动刷）
{{BASELINE_DATE}}        = 2026-12（首期基线信息图）
{{DATASET_PATH}}         = data/processed/tech/panorama/ai-security-market/panorama_dataset.json
{{REGISTRY_PATH}}        = data/processed/tech/panorama/ai-security-market/panorama_dataset.json
{{REGISTRY_FORMAT}}      = json-dataset
{{SOURCE_REGISTRY_PATH}} = data/processed/tech/panorama/ai-security-market/source_registry.json
{{FRESHNESS_PRIORITY}}   = 官方统计 / 行业研究一手 > 挂牌统计 > 媒体转述
{{SOURCE_LANGUAGE_RULE}} = 仅英文一手来源（官方发布 / 行业研究 / 公开统计）
{{REPO_RAW_URL_BASE}}    = https://github.com/hmbphxkw76-byte/tech-context-digest/blob/main/content/tech/panorama/ai-security-market
```

**落盘规则**：

| 周期 | 输出路径 | 生成方式 |
|---|---|---|
| 基线 | `reports/{{YYYY-MM}}_baseline_panorama.html` | `python engine/tools/build_panorama.py --config prompts/business-config.md` |

**交付格式**：纯 HTML 单页信息图（无 md 源参与自动转换，写作过程稿存 `sources/`），由数据集确定性渲染，禁止手工编辑生成物。视觉沿用 canonical 设计系统（navy 浅色基调），不另立令牌分支。

## 二、受众定位

- **受众**：科技研究与决策支持团队（Tech Research）。
- **视角**：以 AI 安全市场的规模、区域口径与模型层竞争格局为主线做总览。
- **结论边界**：不给行动建议 / 投资判断；数值标注核验状态与口径（含 F / derived），未核实项显式「待核实」。

## 三、主题矩阵（固定 4 组，对应信息图模块组，不得增删）

| 模块组 | 覆盖范围 | 不覆盖 |
|---|---|---|
| G1 市场规模与结构 | 全球 / 区域市场读数、起点-终点预测、口径对照 | 单一厂商财务审计 |
| G2 竞争格局 | 模型层份额、代表厂商（第三方研究口径） | 自有评测与基准测试 |
| G3 科教底座 | 关键读数与发布时点轴 | 人物传记与院校排行 |
| G4 治理与来源 | 来源分级、核验状态、盲区清单 | — |

## 四、来源分级（四层实例化）

| 层级 | 机构清单（示例，持续维护） | 采信规则 |
|---|---|---|
| ① 官方一手 | 政府 / 监管发布、标准组织 | 唯一可直接采信层，标「已核验」 |
| ② 行业研究 | Gartner、Grand View Research、Mordor Intelligence、Global Market Insights、Menlo Ventures、(ISC)² | 可采信；口径与年份必须随数值注明 |
| ③ 挂牌统计 | 公开转载的统计聚合 | 标「部分核验」，回溯②原始页 |
| ④ 媒体转述 | 主流英文科技媒体 | 只作线索，不进合成 |

**来源语言政策**：仅英文一手来源（政策：`engine/docs/source-language-policy.md`，门禁 `source_check` R9）。

## 五、触发器

- 主要读数发布 / 更新（Gartner、Grand View、Mordor、GMI、Menlo 年度报告或新闻稿）→ KPI 与结构刷新
- 口径冲突出现新解释（如同一市场不同机构估值差异）→ 对照卡更新
- 每期复核：F（预测）与 derived（自算）标注保持显式；核验状态变化在 sources/ 过程稿留痕

## 六、口径冲突并列清单

- 阿联酋网安市场：Mordor 口径 vs GMI 口径（约 4 倍差）——并列展示，不取中、不合并
- 企业 AI 部署支出：2025 全年 vs 2026-09 月度——口径不可直接相减
- 市场起点 / 终点：预测值（F）必须带年份与机构名

## 七、信息分层与决策交付（强制项）

- **分层交付**：页面即「决策摘要层」（≤1 屏结论）+ 证据层（模块与来源编号指针）；原始层在台账（数据集 / 来源登记）。
- **信息等级**：四级标注见信息分层规范；本线以 `verify_status`（verified / media_unverified / unverifiable / inferred）驱动 canonical `.lvl-*` 徽标。
- **指针引用**：页面数值带来源编号（S-xx），唯一定义于 `{{SOURCE_REGISTRY_PATH}}`。
- **新增信息统计**：刷新期执行信息分层规范的新增信息统计强制项（以指针引用，不复制正文）。
- **版本治理**：核验型刷新不升级版本号；结构变更走模板修订流程。

## 八、渲染差异（相对通用规范的实例化）

- 单页信息图版式；样式 = canonical 设计系统 + `report_style.PANORAMA_LAYOUT`（仅版式层，无独立令牌）。
- 页面自包含：CSS / 数据内联，零外部脚本与外部数据文件。
- 确定性：无时间戳；`build_panorama.py --check` 重放一致；改动数据集是改页面的唯一入口。
- 地理分布图为可选模块：仅当数据集含国家级条目时启用（底图 Natural Earth 110m，公共领域）。

## 九、版本记录

| 版本 | 日期 | 变更 | 说明 |
|---|---|---|---|
| v1.0 | 2026-12-03 | 初始版本 | 业务线建立：科技主题 panorama 分类下首条选题线；接入 panorama 类型与生成器；首期基线信息图产出（2026-12，AI 安全市场选题） |
