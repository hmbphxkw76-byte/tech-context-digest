# 区域 × 行业交叉矩阵设计（实施 v0.3）

> 定位：本文件是 [rebuild-blueprint.md](rebuild-blueprint.md) 的**专项扩展设计**，只描述新增的「区域 × 行业」内容组织维度；与蓝图冲突时以蓝图为准。落地实施需按蓝图修订流程同步更新蓝图 §14 存储布局与 §15 开工顺序（见文末「实施前提」）。
>
> 状态：实施 v0.3（机制已落地并接入门禁；日本区域视图已汇聚）。

## 1. 目标与场景

在主题内建立「区域 × 行业」双维度交叉的内容矩阵：

1. **区域视图（默认呈现）**：报告以区域为主入口，如《日本报告》《美国报告》。区域报告默认覆盖其默认行业集；未单独指定时为**全行业**（见 §7）。日本落地为该区域全部 21 个主题报告的汇聚。
2. **行业视图（聚合呈现）**：支持按行业跨区域聚合，如「全球经济报告」= 从各区域国家报告的经济条目中抽取合并，覆盖美国、法国、德国等主要国家；国家集可动态增补（此为最初需求举例；落地规则以 §7 为准：取当前已存在区域报告集合）。聚合报告**从区域报告派生**，不重新采集（derive）。

## 2. 维度定义（配置化，可动态增补）

两个维度均为 `themes/<theme>/profile.json` 中的一等公民；新增取值零代码，只改 `themes/` 配置。

### 2.1 区域维度 `regions[]`

初始集（12 个，slug + 中文名，可扩）：

| slug | 名称 |
|---|---|
| china / usa / germany / france / australia / new-zealand / finland / netherlands / ireland / malaysia / japan / korea | 中国 / 美国 / 德国 / 法国 / 澳大利亚 / 新西兰 / 芬兰 / 荷兰 / 爱尔兰 / 马来西亚 / 日本 / 韩国 |

每个区域可经 `default_industries` 显式覆盖默认行业集；未显式配置时一律回退顶层 `["*"]`（全行业，含物流等全部已注册行业）。日本即按此落地为全 21 主题汇聚；后续新增区域同样默认全行业。（区域视图的「行业」条目来自该区域已汇聚的主题报告集，不要求行业树穷举；行业树 §2.2 用于本平台自产报告的聚合视图。）

### 2.2 行业维度 `industries`（树形，可扩）

```
economy        经济      ← 特殊：官方源供给层，见 §4
logistics      物流
technology     科技
├── ai         人工智能
└── ai-safety  AI 安全
real-estate    房地产
```

- 一级/二级用 `parent` 表达；报告按一级行业聚合时含其全部子级。
- **已定：`ai` / `ai-safety` 不单列独立报告**，作为《科技报告》的重要章节，置于显著位置；行业聚合「科技」包含其全部子级。
- 未来可加：energy、healthcare、finance……（仅改配置）。

## 3. 呈现规则

### 3.1 区域视图（默认）

- 入口：`content/regions/<region_slug>/reports/[<lang>/]<file>.html`（已落地：`content/regions/japan/reports/`）
- 内容 = 该区域 × 其默认行业集的交叉；行业子集可被显式覆盖（如《日本·物流专刊》= regions/japan + industries=[logistics]）。

### 3.2 行业视图（聚合）

- 内容 = 跨区域派生汇总：从各区域报告中抽取该行业条目合并；覆盖国家集 = **当前已存在的区域报告集合**，随区域扩充自动更新（配置项 `aggregations` 只登记行业名，不锁死国家清单）。
- 入口分两类：① `economy`（全球经济）沿用现有实体路径 `content/industries/economy/global/macro-outlook/`（见 §4）；② 其余行业用 `content/industries/<industry_slug>/reports/[<lang>/]<file>.html`。
- 派生链：聚合报告 → 引用的区域报告（C 链下游）；每条结论的 refs/locator 必须回指区域报告中的原始条目，证据等级不高于来源条目（门禁「结论等级不得高于所引证据最低秩」自动满足）。

## 4. 「经济」定位的择优决定

**决定：行业树保留「经济」取值；`themes/economy` 主题保留并改造为全球经济聚合的官方源供给层。两者并存但内容实体唯一。**

理由（对齐最佳实践）：

- 若把 economy 降为纯行业值，将与现有 `themes/economy`（官方源采集的全球宏观基线）产生两份「全球经济」内容实体，违背单一事实源；且官方宏观来源（IMF/世行/OECD…）本就不属于「区域 × 行业」采集面。
- 分工：`themes/economy` 继续用其官方白名单采集**全球宏观**条目；区域报告的「经济」行业条目是**区域本地**经济动态。行业聚合视图《全球经济报告》= 官方源全球条目 + 各区域报告经济条目的派生合并，唯一实体沿用现有路径 `content/economy/global/macro-outlook/`，不新开第二份。
- 效果：聚合数据源 = 派生（derive），符合「不重新采集」；无重复内容；现有 economy 主题资产得到复用而非废弃。

## 5. 数据模型草案（profile.json 扩展）

```jsonc
{
  "_note": "区域视图示例（非 themes/ 下的主题）；regions 仅列 2 条示例，完整 12 区域见 §2.1",
  "theme_id": "japan",
  "display_name": "日本",
  "dimensions": ["region", "industry"],   // 由原 ["region","category"] 演化
  "regions": [
    {"id": "japan", "name_zh": "日本"},     // 未指定 → 默认全行业（已落地 21 主题）
    {"id": "usa", "name_zh": "美国"}        // 同上，默认全行业
  ],
  "industries": [
    {"id": "logistics", "name_zh": "物流"},
    {"id": "technology", "name_zh": "科技"},
    {"id": "ai", "name_zh": "人工智能", "parent": "technology"},
    {"id": "ai-safety", "name_zh": "AI 安全", "parent": "technology"},
    {"id": "real-estate", "name_zh": "房地产"},
    {"id": "economy", "name_zh": "经济", "official_layer": true}
  ],
  "default_industries": ["*"],             // 回退值：未显式指定的区域一律全行业
  "aggregations": {
    "economy": {"name_zh": "全球经济"}       // regions 不锁死：取当前已存在区域报告集
  }
}
```

- 新增区域/行业：仅在 `regions`/`industries`/`aggregations` 追加取值，引擎与门禁零改动。
- `official_layer: true` 标记该行业值由官方源主题供给，不与区域采集面混算。

## 6. 门禁与契约影响（实施前必须裁定）

- G2：派生条目的官方校验状态继承自其来源条目（区域报告已过 G2）；聚合过程只做抽取合并，不产生新的待核验 claim。
- C 链：聚合 Draft 必须携带 `derived_from: [<区域报告 contract path>]`，新增 C9「派生血缘」契约或在 C6/Draft 上加字段。
- 存储布局：§14 需扩为三类——`content/regions/<region_slug>/reports/...`（区域视图）、`content/industries/<slug>/reports/...`（非经济行业聚合）、`content/industries/economy/global/macro-outlook/`（全球经济唯一实体，沿用现状）；原 `<维度段>` 语义不变。
- 呈现：行业聚合报告的呈现句同样逐字取自草稿（G5 语义插件不变）。

## 7. 已决事项（2026-12-28 定）

1. 区域默认行业集：未单独指定 = **全行业**（日本已按此落地 21 主题全集）。
2. 行业聚合国家集：取**当前已存在的区域报告集合**，后续新增区域报告自动纳入、动态更新。
3. `ai` / `ai-safety`：默认作为**科技报告的重要章节，置于显著位置**；经裁定的区域可单列独立报告（首例：美国 2026-12 批，见 decisions.tsv）。

## 8. 实施现状（已落地）

- **区域汇聚**：`content/regions/japan/reports/` 21 份 HTML（21 主题，单份制，更新日期 2026-12-30）+ README；**发布物仅 HTML**，md 只作 `runtime/agent/<run_id>/<attempt>/rendered-*.md` 证据留档（见该目录 README 与蓝图 §14）。失效交叉引用已由 `engine/tools/cleanup_xrefs.py` 清除（可复用、幂等）。上游同步由 `engine/tools/sync_japan_reports.py` 承担（源→去链一条管线）。行业侧移入 `content/industries/`（economy、technology），矩阵两层结构：`content/regions/<区域>/` 与 `content/industries/<行业>/`。
- **配置体系**：themes/economy/profile.json 增 `matrix_registry`（12 区域 + default_industries + aggregations.economy 指向现有实体路径）；themes/technology 增 industries 树（ai/ai-safety 标 `render: section` + `display: prominent`），渲染约定见 methods.yaml（单一事实源在 profile）。
- **门禁接线**：`matrix_dimension_segments`（区域/行业白名单校验，外部区豁免）、`matrix_derived_from`（派生血缘）、聚合器 `engine/tools/aggregate_industry.py`（区域 Draft → 聚合 Draft，取最低等级、refs 保留、decision 去重）；均已接入 `python -m engine verify`。
- **产物口径**：verify 区分自产产物与外部参考区（`产物 4 份（另有外部参考区 42 份，不计入自产产物）`）。

未落地（需真实 run 触发）：七单元实际跑通《科技报告》《全球经济报告》产物（需 LLM 端点与来源快照，超出本次范围）；蓝图 §14/§15 修订属共享设计变更。
