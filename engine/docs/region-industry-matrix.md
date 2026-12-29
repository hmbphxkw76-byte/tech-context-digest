# 区域 × 行业交叉矩阵设计（提案）

> 定位：本文件是 [rebuild-blueprint.md](rebuild-blueprint.md) 的**专项扩展提案**，只描述新增的「区域 × 行业」内容组织维度；与蓝图冲突时以蓝图为准。落地实施需按蓝图修订流程同步更新蓝图 §14 存储布局与 §15 开工顺序（见文末「实施前提」）。
>
> 状态：提案 v0.1，待确认后转入实施。

## 1. 目标与场景

在主题内建立「区域 × 行业」双维度交叉的内容矩阵：

1. **区域视图（默认呈现）**：报告以区域为主入口，如《日本报告》《美国报告》。每个区域报告默认覆盖其默认行业集（例：日本默认含物流），而非全行业。
2. **行业视图（聚合呈现）**：支持按行业跨区域聚合，如「全球经济报告」= 从各区域国家报告的经济条目中抽取合并，覆盖美国、法国、德国等主要国家；国家集可动态增补。聚合报告**从区域报告派生**，不重新采集（derive）。

## 2. 维度定义（配置化，可动态增补）

两个维度均为 `themes/<theme>/profile.json` 中的一等公民；新增取值零代码，只改 `themes/` 配置。

### 2.1 区域维度 `regions[]`

初始集（12 个，slug + 中文名，可扩）：

| slug | 名称 |
|---|---|
| china / usa / germany / france / australia / new-zealand / finland / netherlands / ireland / malaysia / japan / korea | 中国 / 美国 / 德国 / 法国 / 澳大利亚 / 新西兰 / 芬兰 / 荷兰 / 爱尔兰 / 马来西亚 / 日本 / 韩国 |

每个区域挂 `default_industries`（该区域报告的默认行业集）；未显式配置时回退到主题级 `default_industries`。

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
- 未来可加：energy、healthcare、finance……（仅改配置）。

## 3. 呈现规则

### 3.1 区域视图（默认）

- 入口：`content/<theme>/regions/<region_slug>/reports/[<lang>/]<file>.{md,html}`
- 内容 = 该区域 × 其默认行业集的交叉；行业子集可被显式覆盖（如《日本·物流专刊》= regions/japan + industries=[logistics]）。

### 3.2 行业视图（聚合）

- 入口：`content/<theme>/industries/<industry_slug>/reports/[<lang>/]<file>.{md,html}`
- 内容 = 跨区域派生汇总：从各区域报告中抽取该行业条目合并；覆盖国家集来自区域维度的启用子集，可动态增补（配置项 `aggregations`）。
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
  "theme_id": "japan-logistics",
  "display_name": "日本",
  "dimensions": ["region", "industry"],   // 由原 ["region","category"] 演化
  "regions": [
    {"id": "japan", "name_zh": "日本", "default_industries": ["logistics"]},
    {"id": "usa", "name_zh": "美国"}        // 未配置 → 回退主题级默认
  ],
  "industries": [
    {"id": "logistics", "name_zh": "物流"},
    {"id": "technology", "name_zh": "科技"},
    {"id": "ai", "name_zh": "人工智能", "parent": "technology"},
    {"id": "ai-safety", "name_zh": "AI 安全", "parent": "technology"},
    {"id": "real-estate", "name_zh": "房地产"},
    {"id": "economy", "name_zh": "经济", "official_layer": true}
  ],
  "default_industries": ["logistics"],     // 主题级回退
  "aggregations": {
    "economy": {"name_zh": "全球经济", "regions": ["usa","germany","france"]}  // 可动态扩
  }
}
```

- 新增区域/行业：仅在 `regions`/`industries`/`aggregations` 追加取值，引擎与门禁零改动。
- `official_layer: true` 标记该行业值由官方源主题供给，不与区域采集面混算。

## 6. 门禁与契约影响（实施前必须裁定）

- G2：派生条目的官方校验状态继承自其来源条目（区域报告已过 G2）；聚合过程只做抽取合并，不产生新的待核验 claim。
- C 链：聚合 Draft 必须携带 `derived_from: [<区域报告 contract path>]`，新增 C9「派生血缘」契约或在 C6/Draft 上加字段。
- 存储布局：§14 需扩为 `content/<theme>/regions|industries/<维度段>/...`；原 `<维度段>` 语义不变。
- 呈现：行业聚合报告的呈现句同样逐字取自草稿（G5 语义插件不变）。

## 7. 待决 / 开放问题

1. 区域默认行业集：除日本=物流外，其余 11 区的默认集未指定——按「全行业」还是「主题级回退」执行？（草案默认回退 `default_industries`）
2. 行业聚合的国家集 `aggregations.economy.regions` 初始只列美/法/德，是否需要「主要国家」自动选取规则（如按区域报告数量≥N）？
3. 二级行业（ai/ai-safety）是否单独出报告，还是仅作为科技报告的章节？

## 8. 实施前提（需另行确认）

本提案落地涉及蓝图 §14/§15 修订与引擎维度模型扩展，属共享设计变更；确认后再按「先配置后内容」推进。
