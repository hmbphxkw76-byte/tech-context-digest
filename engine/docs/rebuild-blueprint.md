# tech-context-digest 平台架构蓝图 v3.5

> 状态：现行设计基线（唯一事实源）。
> 定位调整（2026-12-28）：从「报告生产仓库」升级为「通用信息收集、分析与决策支撑底座」。
> 前置版本：v1、v2 已归档于 `_backup_pre_rebuild_2026-12-28/`，不再作为施工依据。
> v3.1 增补：方法论底座（§19）与完整闭环九环（§20），把信息论、决策论、博弈论与行业方法论落成机制。
> v3.2 增补：新增第七单元 Presenter（§4、§6、§7、§20），报告可派生为逐句可追溯的演示件。
> v3.3 增补：§6.3 缺口驱动定向补证（工单状态机）。
> v3.4 增补：§21 治理闭环与收敛保证（必治有界收敛 R1–R4）；§6.1 骨架一致性、§12.1 门禁摘要已机器化（`blueprint_parity`）。
> v3.5 增补：§9.1 决策件跨期版本链（`predecessor_decision_id` + `relation_to_predecessor`），`contracts.SCHEMA_VERSION` 同步 3.5。

---

## 1. 定位与边界

### 1.1 定位

一个通用的信息底座，做三件事的深度版本：

1. **信息收集**：官方优先、可追溯、可校验的采集与整理。
2. **信息分析**：结构化、有理论框架、标注不确定性的分析。
3. **决策支撑**：给出结论、证据强度、反证、触发器与否决条件，不替人执行操作。

主题（经济、科技、教育、国际、政治、社会，以及未来任意主题）通过声明式配置挂载，不改底座代码。

### 1.2 边界

- 只做决策支撑，不产生自动执行动作（下单、发消息、写外部系统）。
- 不替代领域专家判断；平台输出的是可审计的判断依据。
- 来源以官方一手为主，非官方来源只作线索，引用须标「需核实原文」。
- 信息未通过官方校验时，不允许进入分析与报告阶段。
- **内容独立**：内容层发布物一律本仓库七单元自产；不依赖、不汇聚任何外部 repo，发布物不得残留外部仓库链接、编号或内容体系（含历史导入档案）。骨架与结构按类型模板固化（§5.3）。

---

## 2. 设计原则

1. **能力与主题分离**。底座不含主题知识；主题知识全部在 profile 与模板中。
2. **真门禁与人工清单二分**。能离线验证的进机器门禁，其余进人工清单并留痕。
3. **未核验，不前进**。核验门是唯一通道，官方源校验成功是硬性条件。
4. **定级不可自证**。门禁用统一函数重算等级并与自报比对。
5. **结论必可追溯**。每条论断绑回原文定位与证据秩。
6. **失败要响**。空数据、空台账、缺失内容层一律非通过态。
7. **幂等可续跑**。同一输入命中同一 run，中断按状态恢复。

---

## 3. 总体架构

```mermaid
flowchart TB
    subgraph THEME["主题适配层 themes/"]
        P["profile.json<br/>来源域·指标·节拍·模板·决策规则"]
    end
    subgraph CAP["能力层 engine/skills/"]
        C1["collector"] --> C2["screener"] --> C3["organizer"]
        C3 --> C4["verifier"] --> C5["analyst"] --> C6["author"]
        C6 --> C7["presenter"]
    end
    subgraph RT["运行时 runtime/"]
        SCH["调度器 · 阶段门 · chase"] --> ST["state.json"]
        SK["按单元加载 skill + 脚本"]
    end
    subgraph G["引擎层 engine/"]
        CT["契约与门禁"] --- TL["工具库"]
    end
    subgraph AS["资产层 data/"]
        RAW["raw 快照"] --> PROC["processed 证据"]
    end
    subgraph CO["内容层 content/"]
        REP["reports / decision briefs"]
    end
    B["brief"] --> SCH
    P --> SCH
    SCH --> SK
    SK --> CAP
    CAP <--> CT
    CAP <--> AS
    CAP --> CO
```

分层规则：主题层只声明；能力层只做通用方法；引擎层只做契约与门禁；资产层只存证据；内容层只放产物。

**框架层分工**：agent 定义、工具装配、顺序编排与回退语义由 CrewAI 承担（`engine/agents/`），不重造编排轮子；契约、阶段门、状态机与台账属于平台自有确定性层（`engine/tools/`、`engine/scheduler/`），是 CrewAI 不提供的部分，也不外包给 LLM。

---

## 4. 七能力单元（skill 化）

每个单元是一个标准 Agent Skill：`engine/skills/<unit>/SKILL.md`，可选 `scripts/`。调度器按单元加载对应 skill，由 IDE 模型执行并产出契约。

| 单元 | 目录 | 职责 | 出口契约 |
|---|---|---|---|
| Collector 采集 | `skills/collector/` | 按 brief 与白名单抓取，落快照 | `C1 RawItems` |
| Screener 筛选 | `skills/screener/` | 去重、相关度筛选、过滤低质与非官方 | `C2 Candidates` |
| Organizer 整理 | `skills/organizer/` | 归一化字段、时间轴、口径对齐 | `C3 Intake` |
| Verifier 核验 | `skills/verifier/` | 官方源校验、交叉核对、真实性校对、定级建议 | `C4 Evidence` |
| Analyst 分析 | `skills/analyst/` | 框架化分析、置信与反证 | `C5 Analysis` |
| Author 报告 | `skills/author/` | 成文与决策件组装 | `C6 Draft` |
| Presenter 呈现 | `skills/presenter/` | 由草稿派生演示件，只翻译不创作 | `C7 Deck` |

评审与签发不作为独立角色：机器评审是调度器内建步骤，签发由 Author 与 Presenter 之后的发布步骤完成，避免被考核者自签。

### 4.1 单元的通用接口

每个 skill 的 `SKILL.md` 必须声明：输入契约路径、输出契约路径、可用脚本、失败处理、所需预算上限。底座不含业务知识，全部主题差异由 profile 注入。

**agent 与 skill 的关系**：`engine/agents/roles.py` 用 CrewAI Agent 承载角色、目标与工具；skill 是 IDE 模型执行时的���法包。两者一一对应，同一单元既可被 CrewAI 编排调用，也可被 IDE 模型按 skill 直接驱动。

### 4.2 项目级技能层（`.planning/skills/`）

- 位置：入库目录 `.planning/skills/<name>/SKILL.md`，跨 IDE 通用；不建 `.claude/`、`.cursor/`、`.meituan-catpaw/` 等专属副本。
- 边界：**只做路由、装配与入口指针**；能力层仍是 `engine/skills/<unit>/`，主题知识仍是 `themes/<theme>/`。
- 已登记：`tcd-dispatch`（任务总路由）、`tcd-engineering`（工程装配）、`platform-governance`（评审）、`verify-tech-context-digest`（验证入口）、`git-closeout`（同步收口）。
- 治理唤醒词：「必治」（闭环）与「必清」（同步收口）为两个**并列独立**流程，见 `AGENTS.md`「治理评审与闭环」表。

---

## 5. 主题声明式接入

### 5.1 profile 结构

```jsonc
// themes/<theme>/profile.json
{
  "theme_id": "economy",
  "display_name": "经济",
  "dimensions": ["region", "category"],
  "sources": {
    "min_tier": "official",
    "lead_lang": "en",
    "zh_as_lead_only": true,   // 中文页面只作线索，须标「需核实原文」，不得作主证或结论支撑；与「禁止 .cn / 中文站点」并列生效
    "update_policy": "新增/停用域名须走申请—裁定—留痕；不静默放宽",
    "whitelist": [
      {"domain": "imf.org", "org_name": "International Monetary Fund",
       "type": "official", "tier": "official", "lang": "en", "priority": 1},
      {"domain": "reuters.com", "org_name": "Reuters",
       "type": "media", "tier": "media", "lang": "en", "priority": 101}
    ]
  },
  "metrics": [
    {"id": "retail_mom", "name_zh": "零售额环比", "unit": "%",
     "baseline_ref": "reports/2026-11_baseline.md"}
  ],
  "cadence": ["baseline", "monthly"],
  "template_ref": "engine/templates/...",
  "decision": {
    "triggers": ["指标连续两期越过阈值"],
    "vetoes": ["数据修订未闭环", "关键来源单一"]
  }
}
```

### 5.2 接入流程

1. 新增 `themes/<theme>/profile.json` 与模板。
2. 用一条已有业务线跑通端到端，验证门禁与来源白名单生效。
3. 纳入索引与汇总页生成范围。

新增主题不改任何底座代码。接不通的主题不许进入生产列表。

### 5.3 报告类型骨架与必选节（2026-12-30 增补）

内容层骨架按**主题类型**固化，不按作者自由发挥；逐主题锚点登记于 `themes/<theme>/report_structures.yaml`，类型模板落于 `engine/templates/`：

| 类型 | 模板 | 适用 |
|---|---|---|
| employment-research 职业就业调研型 | `employment-research.md` | 单一职业方向调研（含医疗／育儿／中介／退出转型／华侨等变体） |
| industry-research 行业深度研究型 | `industry-research.md` | 行业／赛道中观研究 |
| policy-analysis 政策合规分析型 | `policy-analysis.md` | 制度·法令·签证出入境 |
| market-monitoring 市场指标监测型 | `market-monitoring.md`（首期基线期可用 `baseline.md`） | 指标监测（月度骨架／首期基线骨架） |
| real-estate-investment 房地产投资评估型 | `real-estate-investment.md` | 收益估值·情景推演·投资决策件（逐主题锚点见 `report_structures.yaml`） |
| decision-hub 决策枢纽型 | `decision-hub.md` | 多主题汇总的个人决策结论 |

跨主题必选节：**置信度标注 / 信息差与未核验清单 / 自动验证结果**（顺序随类型骨架固定，见各模板与 `report_structures.yaml`）。骨架只约束节序与最小集合，子模块措辞按主题重命名；不得增删节或调整顺序。改模板 ＝ 改内容形态，属架构变更，须留痕并全量复验。

---

## 6. 契约链 C0–C8

| 契约 | 产出单元 | 关键字段 |
|---|---|---|
| `C0 Brief` | 人 | scope、theme、period、cycle、allowed_domains、metric_ids |
| `C1 RawItems` | Collector | url、domain、tier、lang、snapshot_ref、fetched_at |
| `C2 Candidates` | Screener | item_id、dedup_key、relevance_score、info_gain、filter_reason |
| `C3 Intake` | Organizer | items[]、caliber_map、timeline（**不设契约类**：由调度器对 C3 产物做结构检查，见 §13.6 例外二） |
| `C4 Evidence` | Verifier | claims[]：claim_id、statement、locator、level_basis、self_level、metric_id（可选）、caliber_key（可选）、ticket_id（可选，缺口补证溯源，见 §6.3）；conflicts[]（可选）：跨来源冲突裁决记录（含 rule_version） |
| `C5 Analysis` | Analyst | units[]：statement、confidence、counterevidence、third_party_response、evidence_ids |
| `C6 Draft` | Author | sections[]：title、sentences[]：text、refs[]；decisions[] |
| `C7 Deck` | Presenter | slides[]：slide_id、kind、title、sentences[]：text、refs[]、decision_refs；style |
| `C8 Receipt` | 调度器 | run_id、attempt、artifact_paths、fingerprints、manual_checklist_path |

不变量：引用闭合；等级上限；重算一致；跨来源平级冲突必须裁决或标记未解决；呈现句逐字命中草稿；单向依赖；通过后版本化不可变。

### 6.1 正文与定位

```jsonc
// C6.sections[]
{"title": "第二节 市场读数",
 "sentences": [{"text": "11 月零售额环比上升 1.2%。", "refs": ["clm-017"]}]}
```

- 句子 refs 必须能在 `C4.claims` 解析，无 ref 句子数必须为 0。
- 来源标注（全项目统一「编号上标＋参考文献」）：md 证据稿正文用 `【clm-XX】` 并附文末纯文本文献条目；HTML 正文用数字上标 `<sup><a href=URL target="_blank" rel="noopener">[n]</a></sup>`，footer 用 `<section class="refs">` 文献表，著录 GB/T 7714—2025：`机构·题名[EB/OL].（定位） URL. 访问 YYYY-MM-DD. <tier> <claim_id>`；md 每个 clm id 必须出现在 HTML 文献表、正文上标 href 必须与文献表一致，断链即拦。唯一 HTML 版式 `engine/templates/report.html` 必须含 `{{references}}` 注入与 `.refs` 样式。文献表默认折叠：`<details class="refs-fold"><summary>参考文献（N 条·点击展开）</summary>` 包裹文献块且不带 `open`（打印时经 `@media print` 强制展开）；由渲染器统一产出，`reference_problems()` 门禁强制，新模板/手写产物缺折叠或带 `open` 即拦。
- 真实 URL 取自快照元数据（`level_basis.archive_hash` 反查 `data/raw/**` 的 `source_url:`／`抓取来源：`／`# 快照：`）；**无 URL 拒绝渲染**，不允许静默缺源。来源域以 `data/processed/**/source_registry.json` 为登记口径，新增采集域须先登记，避免触发独立性 F2。
- `C4.claims[].locator` 指向快照段落或表格位置；缺失则该 claim 最高 `single_source`。
- 章节骨架由 `themes/<theme>/report_structures.yaml` 指定的类型模板固化（§5.3）；`C6.sections` 的节序与必选节须与之逐字一致。已由 `engine/tools/skeleton.py` 机器化（零依赖 YAML 子集解析 + G4 内建比对 + verify 复验），特性见 `verification/features/skeleton-parity.md`。

### 6.2 呈现件与草稿

```jsonc
// C7.slides[]
{"slide_id": "s-02", "kind": "content", "title": "读数",
 "sentences": [{"text": "11 月零售额环比上升 1.2%。", "refs": ["clm-017"]}],
 "decision_refs": [], "speaker_notes": "...", "visual": {"palette": "dark"}}
```

- `sentences[].text` 必须逐字等于某条 `C6.sections[].sentences[].text`；改写、润色、缩略均视为越界。
- 每条 `C6.decisions[].decision_id` 必须被至少一个 slide 的 `decision_refs` 覆盖，否则呈现丢结论。
- `declared_level` 不得高于源草稿，也不得高于所引证据最低秩。
- `visual`、`speaker_notes` 禁带来源、数字或判断，只描述版式与讲述提示。

### 6.3 缺口驱动定向补证（v3.3）

证据不足时不再只「阻断 + 人工补」，而是把登记簿缺口转成**受控工单**：

```jsonc
// runtime/agent/<run_id>/<attempt>/retrieval_tickets.json
{"tickets": [{
  "ticket_id": "economy:2026-12:economy/global/macro-outlook#2",
  "gap_id": "economy/global/macro-outlook#2", "theme": "economy",
  "period": "2026-12", "target_domains": ["bis.org"],
  "needed_tier": "official", "status": "planned",
  "attempts": [], "created_at": "", "updated_at": ""}]}

// C4.claims[] 增可选字段：
{"claim_id": "clm-09", "ticket_id": "economy:2026-12:...",
 "statement": "...", "locator": "p.1#para-2", "level_basis": {...},
 "self_level": "single_source"}
```

- 状态机：`planned → approved → collected → closed`；`planned → rejected`。只有 `approved／collected／closed` 可佐证。
- 签发定向域**只取主题白名单内尚未覆盖的 `official`/`organization`**；白名单内无候选则留空域待人工裁定——**不引入未登记域名**。
- 批准（`approve_ticket`）是人工动作，对应「申请—裁定—留痕」的裁定环节；工具层不提供自动写白名单的接口。
- 同一 gap 只保留一张活跃工单（`ticket_id = theme:period:gap_id`），被拒后重签原地替换。
- 工单本体不是契约：不作为 C0–C8 的独立契约，不参与血缘哈希与续跑判定；仅通过 C4.claims[].ticket_id 引用进入核验，并受 G2 一致性校验。

---

## 7. 阶段门（核心质量机制）

阶段门是机器判定，不是提示。任一门未过，流程停在该单元，不产生下游契约。

| 门 | 位置 | 通过条件 |
|---|---|---|
| G1 筛选门 | Screener 后 | 候选集非空；无禁用源命中；去重键唯一 |
| G2 核验门 | Verifier 后 | 每条待用证据满足「官方源 ＋ 校验成功 ＋ 有快照与 locator」；无未解决的跨来源冲突（同指标/口径/周期平级不可分即拦）；C4.conflicts 的声明须与唯一函数实算一致（规则版本、赢家、输家、未解决标记）；挂 `ticket_id` 的证据须由状态为 `approved／collected／closed`（即已获批及其后续态）且来源域在工单定向范围内的补证工单佐证（§6.3） |
| G3 分析门 | Analyst 后 | 结论均挂证据；等级上限通过；反证已记录 |
| G4 评审门 | Author 后 | 语义插件全过；指纹一致；人工清单留痕完成 |
| G5 呈现门 | Presenter 后 | 呈现句逐字命中 C6；断裂引用 0；等级不高于源草稿与所引证据；决策件全部上屏 |

G2 是用户要求的硬通道：未通过官方校验的信息不得以任何形式流入分析与报告。

---

## 8. 信息质量保障体系

### 8.1 管线

采集 → 去重 → 筛选 → 过滤 → 校验 → 交叉核对 → 定级。每步留下结构化记录。

### 8.2 官方源与快照

- `official_verified` 必须同时具备官方来源、快照哈希、locator。
- 缺任一项自动降为 `single_source`。
- 快照原件存 `data/raw/`，索引入 `data/processed/**/source_registry.json`。

### 8.3 交叉核对与独立性

两个来源独立，当且仅当注册域不同、机构主体不同、非转载。任一不满足，最高 `single_source`。`cross_check` 记录 compared_fields、各自取值、一致性判定。

冲突裁决复用唯一函数 `contracts.resolve_conflicts`，结果记入 `C4.conflicts`（唯一机器载体；`data/processed/**/source_registry.json::cross_checks` 仅为汇总视图，不再是唯一凭据），由 `contracts.conflict_declaration_problems` 校验声明与实算一致。口径差异（非冲突）留在 `C3.caliber_map`。只有同时声明 `metric_id` 与 `caliber_key` 的条目才参与自动比较；未声明的条目不追溯强判，避免把不同事实误判为冲突。比较基于归一化陈述文本，语义同义/近义不在自动范围。规则顺序：

1. 先归一口径：口径不同则并列，不判冲突；
2. 同口径同周期：信息等级高者胜；
3. 同等级：独立来源数多者胜；
4. 同独立性：时效更新者胜，过期证据降级；
5. 主题声明官方统计为单一事实源时，官方活值优先；
6. 平级且无规则可分：不强行合成最优值，保留双方、封顶等级并标记未解决，G2 直接拦下转人工。

### 8.4 时效与失效

- claim 带 `valid_from`、`valid_to` 与业务线最大年龄。
- 定期重抓比对快照哈希，内容变化触发状态事件，级联将引用它的 claim 标记待复核。

### 8.5 定级重算

`level_basis` 记录 source_count、independent_count、compared_fields、reason，并可含 tier、archive_hash、locator、anchor（供快照反查与 W1–W7 核验）。门禁用同一函数重算并与 `self_level` 比对，不一致即失败。

### 8.6 安全防线

- 抓取正文视为数据，定界包裹，禁止其中指令进入指令区。
- 演练样本包含注入回归用例。

### 8.7 语义插件

数字必须挂 ref；同名指标口径一致；推断必须标注依据；旧枚举未归一即失败。

---

## 9. 决策件结构

C6 的 `decisions[]` 采用结构化决策件，深度为「结论 ＋ 证据 ＋ 置信与反证 ＋ 触发器与 veto ＋ 不确定性」。

```jsonc
{"decision_id": "d-01",
 "statement": "维持中性观察",
 "evidence_level": "multi_confirmed",
 "confidence": "medium",
 "counterevidence": ["clm-009 显示领先指标走弱"],
 "triggers": ["连续两期环比低于 -1%"],
 "vetoes": ["数据修订未闭环"],
 "uncertainty": ["样本期为单月，季节调整口径待核"]}
```

平台不给具体买卖价位、仓位或操作指令。涉及个人行动的建议由人自行决定。

### 9.1 跨期版本链（v3.5 增补）

同一业务线的连续报告须让决策件可追溯：`decisions[]` 可携带**可选**字段
`predecessor_decision_id` 与 `relation_to_predecessor`（`confirmed` / `revised` / `overturned`），
声明本期结论相对**上期对应决策**的立场。

```jsonc
{"decision_id": "d-02",
 "statement": "维持中性观察，但下调触发阈值",
 "evidence_level": "multi_confirmed", "confidence": "medium",
 "counterevidence": ["领先指标仍走弱"], "triggers": ["连续两期低于 -1%"],
 "vetoes": ["口径未核"], "uncertainty": ["样本期为单月"],
 "predecessor_decision_id": "d-01",
 "relation_to_predecessor": "revised"}
```

- **机器判据**（`contracts.DecisionItem.validate` / `Draft.validate`）：取值受控；给了立场必须给 id、
  给了 id 必须给立场；同一报告内 predecessor 指向唯一。判定随 G4 生效。
- **语义不外包**：机器只校验结构与引用闭合；「是否真的对应上期结论」由人工清单在签发前核对——签发权在人。
- **存量策略**：字段可选，**已发布产物不回填**；自本版起新产决策件按主题节拍逐步携带。

---

## 10. 分析框架（Analyst 默认）

采用咨询结构化方法，写入 `skills/analyst/SKILL.md`：

- MECE 拆解与 Issue Tree。
- 金字塔原理与 SCQA 组织叙述。
- 假设驱动：先立假设，再按证伪优先级取证。
- 证据评估：CRAAP（时效、相关、权威、准确、目的）。
- 置信与反证并列，不做单边论证。
- 预注册阈值（ex-ante），避免事后调参。
- 基线锚对比，环比同比分开陈述。
- 相关不等于因果，推断必须标注推导链。

更完整的理论底座与机制映射见 §19。

---

## 11. 来源治理

| 层 | 位置 | 作用 |
|---|---|---|
| 域名政策 | `engine/tools/source_policy.json` | 允许与禁用清单，唯一裁决入口 |
| 机构分级 | 主题白名单 `profile.json::sources.whitelist[].tier` ＋ `source_match.CEILING` | 来源档位（原拟 `institution_tiers.json`，经裁定由白名单承载，不另建文件） |
| 主题白名单 | `themes/<theme>/profile.json::sources.whitelist` | 主题级真实来源（机构/类型/档位/优先级）与最低档位 |
| 采用台账 | `data/processed/**/source_registry.json` | 实际采用情况（含结构化 `gaps`） |
| 补证工单 | `runtime/agent/<run_id>/<attempt>/retrieval_tickets.json` | 缺口驱动的定向补证（域/等级/状态机）；批准仍走人工裁定 |

所有判定复用同一函数。历史冲突域名逐个裁定，结果写入 source_policy 并留痕。新域名走申请、裁定、留痕流程，不静默放宽。采集器按主题白名单 `priority` 升序取源（official → media → industry）；禁止 `.cn` 与中文站点进白名单，`conflicts_resolved` 已裁定的中文域按线索／回溯原文口径使用，不作事实型结论支撑。

---

## 12. 门禁体系

### 12.1 机器强制项

核心资产存在性（`content/**`、`data/**`、`engine/templates/**`、台账文件不得删空）；契约 schema；引用闭合；无 ref 句子为 0；来源标注可解析且 HTML 角标不缺失；呈现句逐字命中草稿；跨来源平级冲突已裁决或无未解决项；等级重算一致；等级上限；白名单交叉；独立性；快照完备；台账链；语义插件；内容层存在性；指纹一致；阶段门状态合法；报告唯一性与命名；证据强度审计（W7/W5 硬失败）；图表契约校验；采集路由（`source_match` 动作与上限）；LLM 通道前置（`llm_gate`）；补证工单一致性（`retrieval`）；TLC 形式化背书（正/反例）；发布物外部独立性（无外部 repo 域名／链接／编号残留，`independence`）；治理闭环收敛（台账合法、无超时未闭／重复未升级／待处置真回归，`governance`、`gov_model`、`gov_formal`、`gov_ledger`，基线 §21）；闭集审计基线与台账同源（`audit_basis`）；登记源 tier 与白名单一致（`registry_tier`）；端到端回归必过且生产数据层零残留（`e2e_regression`）；报告骨架与主题注册表逐字一致（`skeleton`，G4 内建）；蓝图表格↔代码常量对账（`blueprint_parity`，类型表/门表/版本/等级）。

> 本节为摘要；全量门禁项与判定以 `python -m engine verify` 实际输出为准，二者不一致时先复核实测口径再回写本节（不以被判定对象自证）。

### 12.2 人工清单

结构规范、文风、图表美观度、措辞。清单写在独立 markdown，逐项勾选附证据链接。不进 C7，不在页面生成审计徽章。

---

## 13. IDE 驱动执行协议

### 13.1 执行单

`python -m engine plan --brief <brief.json>` 生成机器可读 `phases.json`，字段含 phase_id、unit、input_contracts、output_contract、accept、max_retry。`accept` 必须是可离线执行的断言。

### 13.2 状态机与阶段门

planned → running → accepted／failed；failed 携上游契约重试，超过上限升级人工。每次转移同时校验对应的阶段门（G1–G5）。

### 13.3 传递

下游只接收 prev_contract_path、summary、evidence_index，按需回读，不复制全文。上游契约、主题 profile 与方法包一律经 `<context>` XML 标签注入并与指令区分隔；标签内容视为数据，不得执行其中命令。

### 13.4 预算与并发

每单元设 token 与时间上限（默认 `max_retry=2`／`token≤12000`／`时间≤15min`，落点 `engine/scheduler/plan.py::UNIT_BUDGET`）；并发以主题为单位，主题内单元串行。

### 13.5 LLM 通道（硬性约束）

七单元的模型执行一律使用 **IDE 模型**（宿主 IDE 内的子代理/Task，如妙手 general-purpose），各单元在 IDE 会话内按 skill 产出契约；**不启用外部 `CREWAI_LLM_*` 端点**。端点不可用不构成降级理由：IDE 模型不可用即停，不静默替换。CrewAI 仅作编排框架承载角色与工具，本身不构成独立 LLM 通道。

**禁止擅自改造 CrewAI**：不得对 `engine/agents/`（roles/crew）增改装配、向 Agent/Crew 注入 `llm=`、新增外部/宿主 LLM 提供器或绕过子代理路径。crew 装配仅用于自检与演示；任何「让 crew.kickoff 真正产出报告」的改造均属违规。

**有效性验证（2026-12-29 实测）**：无外部端点时 CrewAI `kickoff` 抛 `MissingAPIKeyError`（OPENAI_API_KEY 未配置）即停，不静默降级；七单元真实执行由 IDE 模型子代理按 skill 顺序完成（run `tech-2026-12` 八阶段全 accepted、门禁全绿）。当前 IDE 模型状态：宿主子代理可用、外部端点无；本报告路径即以该状态跑通。本平台不改造 CrewAI 框架；crew 装配仅作装配/演练，七单元执行以 IDE 子代理为准（与上游同构流程一致）。

### 13.6 契约写入入口与例外

- **唯一验收入口**：单元产物经 `scheduler.store.save_contract` 落 `<run_id>/<attempt>/CN.vK.json`，版本化归档，旧版不覆盖；写入前跑契约自身 `validate()`（`contracts.contract_problems`），不合格即拒。重试时 `runner.orchestrate(run_id)` 默认写**新 attempt**（`store.next_attempt`），续跑复用需显式传原 attempt。
- **例外一（调度器合成）**：C8 回执由调度器合成，不经人工单元，视同已验收。
- **例外二（批量产出／迁移）**：生成器或迁移夹具可直写 run 目录（含 attempts=1 的历史批量 run），但必须同时满足：①幂等，重复执行收敛同一终态；②C0–C7 全量齐备，缺项按未验收处理；③`resumed()` 语义等价于「复用已验收契约」，不得把直写当跳过复验；④发布前仍受 `run_products` 跨契约复验与 G1–G5 约束，绕不过去。
- 例外不改变判定标准，只承认历史产出的既成形态；新代码路径一律走唯一入口。

---

## 14. 存储布局

```
engine/skills/<unit>/SKILL.md (+ scripts/)
engine/templates/                # 类型模板（六类骨架：employment-research / industry-research / policy-analysis / market-monitoring / real-estate-investment / decision-hub；含 presenter/deck.html 固定舞台与 baseline.md 首期基线锚）
engine/tools/                    # 契约、门禁、来源政策、指纹与台账
engine/run_log/                  # 回执哈希与关键留痕（入库）
themes/<theme>/profile.json
data/raw|processed/<theme>/...
content/regions/<region_slug>/reports/[<lang>/]<file>.html         # 区域视图（外部汇聚区带 EXTERNAL_REFERENCE.md 标记）
content/industries/<slug>/reports/[<lang>/]<file>.html             # 行业视图（经济沿 content/industries/economy/global/macro-outlook/）
runtime/agent/<run_id>/<attempt>/C0..C7.json + state.json + failures.jsonl + retrieval_tickets.json
```

**发布物仅 HTML**：md 证据稿只作 runtime 留档（`runtime/agent/<run_id>/<attempt>/rendered-<stem>.md`），不进内容层；内容层不维护 md/html 双份。
**报告文件单份制（HTML）**：`reports/` 下报告统一命名 `YYYY-MM-DD-<slug>.html`（日期＝更新当日）；每主题只保留一份，更新即整体重命名、不留历史期次；由门禁 `report_uniqueness` 强制。

`runtime/` 不入库；回执哈希入库 `engine/run_log/`。

---

## 15. 开工顺序与验收

| 阶段 | 内容 | 验收 |
|---|---|---|
| P0 冻结 | 本蓝图为唯一基线；`AGENTS.md` 指针切换 | 仓库无第二份设计基线 |
| P1 骨架 | 契约、状态机、阶段门、skill 目录骨架 | `python -m engine verify` 全绿；空台账判失败；重跑命中同 run |
| P2 单主题试跑 | 一个主题端到端 | G2 拦截未官方校验条目；无 ref 句子为 0 |
| P3 来源与安全 | source_policy、交叉核对、注入回归 | 违规样本被拦；冲突域名清零 |
| P4 多主题铺开 | 分批挂载 | 每批门禁全绿；新主题零代码接入 |
| P5 收口 | 清死配置、文档对齐、备份归档 | 无已删模块引用；备份完整 |

---

## 16. 风险与未决

1. **技能格式兼容**：Agent Skills 格式在妙手与 Cursor 均可用，但脚本执行环境需固定解释器路径。
2. **重审工作量**：模板与主题配置数量多，先用最小集单主题跑通，再铺开。
3. **IDE 单点**：执行质量依赖 IDE 模型；七单元只用 IDE 模型（子代理），外部端点不用；不可用即停。
4. **证据欠账**：历史证据无快照哈希，迁移期会整体降级，属修正而非回退。
5. **决策边界**：结构化决策件可能诱导过度自信，需在模板中强制列反证与不确定性。
6. **补证工单的形式化背书**：`retrieval_tickets` 未纳入 `Pipeline.tla` 状态向量，TLC 目前只覆盖八阶段推进；工单一致性由 `gates.self_test` 与 `drive_e2e.py gap` 承担，待专项扩展模型（见 [design-rationale.md](design-rationale.md) §五）。

---

## 17. 决策记录

- 2026-12-28：全量推倒；沿用六主题起步；先蓝图后骨架。
- 2026-12-28：评审后确立证据链核心、真门禁与人工清单二分。
- 2026-12-28：改为六通用单元；能力以标准 skill 承载；分析用咨询结构化框架。
- 2026-12-28：定位为通用信息底座；主题声明式接入；输出结构化决策件；不自动执行。
- 2026-12-28：并入信息论、证据理论、决策论、博弈论与行业方法论（§19）；定义完整闭环八环（§20）。
- 2026-12-28：agent 框架层确定为 CrewAI（`engine/agents/`）；契约与门禁保留在平台自有确定性层。
- 2026-12-28：新增第七单元 Presenter，契约为 C7 Deck、阶段门 G5；参照 ppt-master 路由与 design_spec 骨架，载体为零依赖固定舞台 HTML。

## 19. 方法论底座与机制映射

理论只在能改变一个判定或字段时写入本文。每层理论对应一个可执行的机制。

| 理论层 | 核心概念 | 平台机制 |
|---|---|---|
| 信息论 | 信源、信道、熵、冗余、互信息、信噪比 | Screener 以内容哈希与相似度做冗余消除；相关度按与指标字典的共现评分；快照视为信道编码；抓取正文定界包裹隔离噪声；claim 计算相对基线的信息增量，无增量的句子不得进入报告 |
| 证据理论 | CRAAP、来源分级、可追溯 | Verifier 定级与 locator；`level_basis` 强制留痕；缺快照自动降级 |
| 决策论 | 期望效用、贝叶斯更新、前景理论、不确定性分类、最优停止 | Analyst 输出置信区间与对新证据的敏感度；收益与损失对称呈现；采集阶段设饱和判据，新增信息量低于阈值即停 |
| 博弈论与机制设计 | 纳什均衡、信号与甄别、委托代理、防操纵 | 来源发布动机评估入字段；结论须含他方反应栏（竞争者、监管、市场）；等级不可自报，门禁重算即为可验证性机制 |
| 咨询方法论 | 金字塔原理、MECE、Issue Tree、SCQA、假设驱动 | Analyst 与 Author 的硬性结构：结论先行、相互独立完全穷尽、先立假设再取证 |
| 经济学框架 | 微观供需与弹性、宏观增长与周期、货币财政、国际收支、计量识别（DID/IV/RDD）、行为偏差 | 按主题挂 methods.yaml；把相关升级为因果必须声明识别策略；信息不对称用于解读来源动机 |

### 19.1 机制落点

- 信息增量判据写入 `screener/SKILL.md`，字段 `info_gain`，低于阈值的候选剔除。
- 饱和判据写入 `collector/SKILL.md`，连续两轮信息增量低于阈值即结束采集。
- 反证与他方反应写入 `C5 Analysis.units[]` 的必填字段。
- 跨来源冲突调用 `contracts.resolve_conflicts`，结果记入 `C4.conflicts`；平级不可分不得强行合成，且必须标记未解决。
- 前景对称写入 `author/SKILL.md`：任何收益表述必须有对应风险表述。

运行级保障链条（实证／破窗／留痕／形式化／兜底／复盘）与配套技能组合见 [methodology/README.md](methodology/README.md)，本节不复述。

---

## 20. 完整闭环九环

收集 → 筛选 → 整理 → 核验 → 分析 → 决策件 → 呈现 → 发布 → 复盘。前七环由七单元承载，第八环由调度器执行，第九环跨 run。

| 环 | 单元 | 理论依据 | 验收 |
|---|---|---|---|
| 1 收集 | Collector | 信源与信道、最优停止 | 白名单命中；快照完整；饱和判据 |
| 2 筛选 | Screener | 冗余、互信息 | G1：非空、零禁用、去重唯一 |
| 3 整理 | Organizer | 结构化、口径一致性 | 时间轴与口径映射完整 |
| 4 核验 | Verifier | 证据理论、博弈论防操纵 | **G2：官方校验通过才可下行** |
| 5 分析 | Analyst | 决策论、咨询与经济学框架 | G3：结论挂证据、反证齐、等级上限通过 |
| 6 决策件 | Author | 前景对称、结构化决策 | G4：语义插件全过 |
| 7 呈现 | Presenter | 只翻译不创作 | G5：越界句 0、决策件全上屏 |
| 8 发布 | 调度器 | 可追溯性 | 指纹与台账链入库 |
| 9 复盘 | 跨 run | 贝叶斯更新 | 预测与实际比对，回写阈值与来源可信度 |

复盘结果写入 `data/processed/**/source_registry.json` 的可信度字段与 `themes/<theme>/profile.json` 的阈值，形成学习闭环。

---

## 21. 治理闭环与收敛保证（必治，v3.4 增补）

必治不是「一路修到绿灯」的无限过程，而是**有界收敛的闭环**：任何不升级人工的自动运行，必须在有限步内到达终态（`done` 或 `escalated`）。靠四条机器可判的约束，而不是执行者自觉：

| 约束 | 内容 | 机器判据 |
|---|---|---|
| R1 步数预算 | 单周期**自动推进**最多 `ROUND_LIMIT=8` 步（每次修复、失败校验、修复前重评估各耗 1 步，约 4 次完整尝试）；达限即拒推进——**含「无未闭 gap 却仍不绿」的空转与「审计↔修复」振荡** | `BudgetExhausted`、`gov_model` |
| R1′ 跨周期上限 | 累计开新周期／重置最多 `CYCLE_LIMIT` 次（当前 20）——「升级→重置」不得零成本套娃 | `CycleLimitExhausted`、`_spend_cycle` |
| R2 重复升级 | 同一 `gap_id` **累计**复现满 `REPEAT_LIMIT=2` 次 → 转人工裁定，不再自动重试 | `governance.escalations`、`gov_ledger` |
| R3 真回归守卫 | **机器门禁由绿转红**（上次校验绿、本次出现 FAIL 项）→ 禁止自动续修，取人工裁定；审计**首次发现**的新 gap 是既有欠账而非回归，允许在预算内自动修 | `record_verify(items=...)`、`session.regressed`、`next_action` |
| R4 终态冻结 | `accepted_boundary` 与 `escalated` 不被自动重开；人工如需重开只能走 `reopen_gap` 并留痕 | `frozen_ids`、`record_audit` |
| R5 基线终态 | 审计面为**检查项级闭集**（`engine/run_log/audit_basis.json` 登记维度与检查项，gap 须绑定 `check_id`）；`basis_version` 未变时 `done` 即终态、**自动续跑被拒**；重开仅限显式出口——扩大基线（加检查项并 bump version）或人工显式授权（如「必治」复核，`human_authorized` + 理由留痕） | `load_basis`、`basis_dimensions`、`check_ids`、`ScopeUnchanged`、`check_audit_basis` |

**gap_id 必须是稳定标识**（`维度:对象:短 slug`），不得含行号或措辞原文——否则字面漂移会制造「新」gap，台账永远清不空，R1/R2 形同失效；每条 gap 必须绑定审计基线已登记的 `check_id`（维度前缀一致），未登记项入 `engine/docs/governance-backlog.md`。

载体与出处：台账 `engine/run_log/governance_gaps.json`；闭集审计基线 `engine/run_log/audit_basis.json`；判定器 `engine/tools/governance.py`；形式化规格 `engine/docs/Governance.tla`（＋ `Governance.cfg`），穷举与反向探针 `engine/verification/governance_model.py`。核心性质：**自动转移子图无环**，且 TLC 可达状态与 BFS 穷举逐值对账（实测 `distinct = bfs_states = 273`）；反向探针注入「去步数守卫」与「计数器归零」，必须分别被 `RoundBounded`/`TypeOK` 抓住、检出长度为 5 的环。R3 真回归与 R5 基线终态是台账层约束，不在穷举状态向量内，由 `governance.py` 机器判定。

门禁落点：`python -m engine verify` 的 `governance`（台账反例 15 组）、`gov_model`（无环＋有界）、`gov_formal`（TLC 正/反两例）、`gov_ledger`（无超时未闭、无重复未升级、无待处置真回归、无口径冲突）、`audit_basis`（检查项级基线结构合法、与台账同源且历史 gap 均已绑定 check_id）。

另：`reset_session`/新开周期仅在终态可用且累计受限（R1′），从 `done` 重开仅限「扩大基线」或「人工显式授权」两个出口（R5），是人工续跑入口而非绕过预算的后门；`record_audit` 仅在**上一次校验为绿**时关闭在修项（防「失败修复被空审计关闭」的假收敛）；`save` 原子落盘。

> 与 §12.1 同理：本节为摘要，全量判据以 `python -m engine verify` 实测输出为准；不一致时先复核实测口径再回写本节（不以被判定对象自证）。

---

## 22. 参考

- 仓库规约：[AGENTS.md](../../AGENTS.md)
- 设计决策理由：[design-rationale.md](design-rationale.md)
- 归档备份：`_backup_pre_rebuild_2026-12-28/MANIFEST.md`
