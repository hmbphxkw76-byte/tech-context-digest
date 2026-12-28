# Agent 编排设计基线（AGENT-ORCHESTRATION-DESIGN v1.0）

> **状态**：现行规范（骨架已落地，契约 / 存储 / 工具 / 编排四项离线自检通过）
> **日期**：2026-12-27
> **范围**：以 CrewAI 为编排框架的多 agent 报告生产架构，替代原 N0–N8 固定流水线。
> **上位约束**：本文件为仓库唯一设计基线；`AGENTS.md` 与 `engine/docs/` 已按其重写完成。
> **目标读者**：本仓库的后续会话与协作者。

---

## 1. 目标与非目标

### 1.1 目标

1. 把报告生产改为 **8 个职责单一的 agent**（CrewAI Agent），agent 间只传结构化产物。
2. 保留本仓库的底线能力：**来源可溯源、信息等级不越界、产物确定性**，把它们实现为契约 schema 与 reviewer agent 的机器校验，而不是靠人读文档。
3. agent 内部自主规划，**agent 边界确定性**：输入/输出 schema、工具白名单、失败退回目标全部写死。
4. 内容资产（`content/**` 六主题报告、`data/**` 原始/加工数据）**保留**，由新架构接管生产与维护。

### 1.2 非目标（本期不做）

- 不移植 Cursor 专属机制（多模型路由规则、custom mode、automations）——妙手环境不提供等价物。
- 不追求"无人值守全自动发布"：发布动作仍经 PR 与人工确认。
- 不保留已被契约取代的传统门禁 / CI / 测试层（已于 2026-12-27 移除，见 §8）。

---

## 2. 总体架构

```mermaid
flowchart LR
    BRIEF["任务简报 brief"] --> ORCH["Orchestrator<br/>crew.py"]
    subgraph CREW["CrewAI Crew（固定流程 · sequential + 显式回退）"]
        A1["scope-resolver"] --> A2["collector"]
        A2 --> A3["normalizer"]
        A3 --> A4["verifier"]
        A4 --> A5["analyst"]
        A5 --> A6["writer"]
        A6 --> A7["reviewer"]
        A7 -->|pass| A8["publisher"]
        A7 -->|fail| A6
    end
    ORCH --> CREW
    subgraph STORE["产物层（落盘 · 幂等）"]
        P1[("P1 ScopeContext")]
        P2[("P2 RawItem")]
        P3[("P3 SourceRecord")]
        P4[("P4 VerifiedClaim")]
        P5[("P5 AnalysisUnit")]
        P6[("P6 ReportDraft")]
        P7[("P7 PublishReceipt")]
    end
    A1 -.-> P1
    A2 -.-> P2
    A3 -.-> P3
    A4 -.-> P4
    A5 -.-> P5
    A6 -.-> P6
    A7 -.-> P6
    A8 -.-> P7
```

**纪律**：每个 agent 的产物按契约落盘（`runtime/agent/<run_id>/`），下一 agent 只读上一份契约文件；reviewer 不通过则携带失败清单退回 writer，不流入下游。

---

## 3. Agent 角色表

| # | Agent | 职责 | 输入 | 输出契约 | 工具白名单 |
|---|---|---|---|---|---|
| 1 | `scope-resolver` | 解析简报，确定主题/维度路径、周期、信源白名单、语言规则 | brief | P1 | layout.json 读取、business-config 读取 |
| 2 | `collector` | 按白名单检索并抓取，落原始证据 | P1 | P2 | 现有抓取模块（hot-news-monitor/fetch 语义）、source registry |
| 3 | `normalizer` | URL/机构名/主机/日期归一化，去重登记 | P2 | P3 | source_normalize 语义、登记册读写 |
| 4 | `verifier` | 双源核验、死链探测、分级标注、台账追加 | P3 | P4 | verification_ledger / vocab / institution_tiers 语义 |
| 5 | `analyst` | 指标合成、信号过滤、产出事实卡片候选 | P4 | P5 | fact_cards、量化脚本语义 |
| 6 | `writer` | 按类型模板 + 维度布局生成报告草稿 | P5 | P6 | 四层提示词、report_style、layout.json |
| 7 | `reviewer` | 边界机器校验：引用闭合、信息等级不越界、登记唯一性（dedup_key）、fc_refs 闭合、P1↔P6 周期一致、全量证据闭合、结构合规、确定性 | P1–P6 | ReviewVerdict | check_draft 校验器（`engine/agents/tools.py`） |
| 8 | `publisher` | 渲染 canonical HTML、索引、归档、发布留痕 | P6 + Verdict(pass) | P7 | md2html / build_hub / publish_fingerprint 语义 |

---

## 4. 契约 schema（P1–P7）

单一事实源：`engine/agents/contracts.py`。字段摘要（完整定义见代码）：

| 契约 | 关键字段 | 不变量 |
|---|---|---|
| P1 ScopeContext | theme, dimension_path, period, cycle, source_whitelist, language_rules | 维度序列须与 layout.json 声明一致；region 缺省合法 |
| P2 RawItem | id, url, title, snippet, published_at, fetched_at, source_hint, content_hash | content_hash = sha256(正文)；fetched_at 为 UTC |
| P3 SourceRecord | norm_url, host, institution, tier, dedup_key, first_seen_at | dedup_key 唯一；tier 只能取白名单枚举 |
| P4 VerifiedClaim | claim_id, statement, evidence_ids[], verification_level, ledger_ref | verification_level ∈ {verified, media_unverified, unverifiable}；evidence_ids 必须存在于 P3 |
| P5 AnalysisUnit | unit_id, metric, value, basis, fc_refs[], confidence | fc_refs 必须存在于事实卡片；confidence 与 verification_level 上限一致 |
| P6 ReportDraft | schema_version, period, sections[]，每节含 claims[] 与来源指针 | 所有 claims 必须来自 P4；信息等级不得高于其核验状态上限 |
| P7 PublishReceipt | artifacts[], fingerprints{}, verdict, run_id | 指纹与产物一一对应；无 verdict=pass 不得发布 |

**信息等级硬约束（跨契约）**：任何上层产物的信息等级不得高于其所引用条目的核验状态上限。该规则由 `contracts.validate_report()` 与 reviewer agent 双重强制。

---

## 5. 编排与失败语义

- **流程**：`Process.sequential`，顺序固定为上表 1→8；不允许 agent 自行改序。
- **回退**：reviewer 返回 `ReviewVerdict(pass=False, findings[])` 时，编排层携带 findings 重新调度 writer（最多 2 次）；仍失败则整个 run 标记 `blocked`，产物停在 P6，不发布。findings 经 `crew.execute_phase` / `select_active_task` 注入 writer 的重跑提示词（缺少该接线时重试只是盲跑同一 Task——2026-12-28 修复）。
- **部分失败**：单个 agent 异常由 CrewAI 的 task 级错误处理捕获，写入 `runtime/agent/<run_id>/failures.jsonl`，run 立即终止于该阶段，不产生半成品下游契约。
- **幂等**：同一 `(brief_hash, scope_hash)` 的重复运行复用已有 run_id 目录，不重复抓取。

---

## 6. LLM 后端与配置

- **默认执行方式（IDE 模型）**：真实 kickoff 由 IDE 环境的模型承担——`python -m engine.agents --plan <brief.json>` 生成分阶段执行单（`engine/agents/plan.py`），IDE 模型逐阶段读入上游契约、产出并落盘本阶段契约；reviewer 由机器校验器判定，收尾以 `--verify` 聚合自检把关。
- **run_id 派生（唯一口径）**：所有入口一律经 `store.derive_hashes(brief)` 计算 `(brief_hash, scope_hash)`，scope 键覆盖 theme/region/category/subcategory/period/cycle。历史上 `plan.py`（canonical JSON 子集）与 `crew.run_brief`（文件原始字节）各算一套，导致同一任务落到两个 run 目录、同维度跨期撞 run_id 而静默复用上一期契约；现收敛为单一函数。
- **外部通道（兜底）**：Provider 抽象在 `engine/agents/llm.py`：OpenAI 兼容协议，配置取自环境变量 `CREWAI_LLM_BASE_URL` / `CREWAI_LLM_API_KEY` / `CREWAI_LLM_MODEL`；仅在 IDE 通道不可用时作为显式兜底。
- 未配置外部端点时直连 kickoff 明确报错，不静默降级；模型端点保持 provider 可插拔。

---

## 7. 迁移映射（旧 → 新）

| 旧资产 | 新归属 |
|---|---|
| N1/N2 采集与分级 | collector + normalizer + verifier |
| N4 内容生成 | analyst + writer |
| N5 渲染 | writer（产出 P6）+ publisher（渲染） |
| N6 质量校验与审计 | reviewer（机器校验） |
| N7 发布/索引/归档 | publisher |
| G0–G8 门禁 | 契约不变量 + reviewer 校验项（不再是独立脚本入口） |
| `optimization_gate.py` 33 项 | 已删除；其语义由契约 validate() 与 reviewer 校验器承接 |

---

## 8. 删除计划（已执行：2026-12-27）

判定原则：**凡功能已被 agent + 契约取代、且无独立留存价值的资产，删除**。候选类别（已于 2026-12-27 执行完毕）：

1. 被契约校验取代的确定性脚本与统一门禁入口；
2. 已无测试对象的单测与性能基线；
3. 与 agent 架构冲突的 CI 工作流与 action；
4. 历史审计/评审留痕中已过期的条目（保留结论性文件，删除过程性噪音）；
5. 规范文档按新架构重写，旧文不保留双轨。

**保留**：`content/**`、`data/**`、`engine/fact_cards/**`、`engine/vocabulary/**`（作为 analyst 的参考数据）、`.githooks`/分支规范（协作纪律）。

---

## 9. 风险与回退

| 风险 | 缓解 |
|---|---|
| LLM 输出不稳导致契约破坏 | 契约校验前置在 agent 边界；不通过即退回，不流入下游 |
| 无 API 凭证时全链不可跑 | 分阶段交付：契约与校验器可离线自测；LLM 环节配置齐备后启用 |
| 旧资产删除不可逆 | 全部改动在 `task/*` 分支 + PR；删除前在 PR 中列明清单，可整批回退 |
| 规范双轨期冲突 | 旧规范已随阶段④删除，无并行口径 |
| 回退接线断开致 retry 盲跑 | `crew.self_test` 以录制 executor 验证 findings 确实送达 writer 执行路径（2026-12-28 修复） |
| run_id 口径分裂 / 跨期碰撞 | 统一 `store.derive_hashes`；自测断言不同 period 产生不同 scope_hash |
| 指纹 / 台账 / 归一化多口径 | agent 工具层与 `engine/tools` 对齐（CRLF 归一、紧凑 canonical、`source_normalize` 单一源） |
| 网关门禁静默失效 | `repo_sync` 改用 `--verify --with-rehearsal`，任何非 0 退出码阻断 |
| 存量产物污染不影响绿灯 | `--verify` 增 `artifacts` 项，扫描 `runtime/agent` 身份 / 引用闭合 / 指纹 |
| reviewer 判定域窄（仅 P3/P4/P6） | `check_draft` 扩至 P1–P6：登记唯一性、fc_refs 闭合、周期一致、全量证据闭合（2026-12-28） |
| 网关在 Windows 下无法建 PR | `repo_sync.create_pr` 于 `gh pr create` 失败时自动回退 `gh api` |
| 采集语义平行实现 | feed 解析 / ID / 日期归一至 `engine/tools/feed_fetch.py` 单一事实源（2026-12-28） |
| 现行文档指向已删脚本 | 全库悬空引用清零；交付前门禁统一 `--verify --with-rehearsal`（2026-12-28） |

---

## 10. 版本记录

| 版本 | 日期 | 变更 |
|---|---|---|
| v0.1 | 2026-12-27 | 初始草案：8 agent 划分、P1–P7 契约、编排/回退语义、迁移与删除原则 |
| v1.0 | 2026-12-27 | 骨架落地：契约 / 存储 / 工具 / 编排状态机全部自检通过；传统门禁、CI、审计与测试层移除 |
| v1.1 | 2026-12-28 | 架构审计修复：run_id 派生口径统一；reviewer findings 回退接线闭合且可测；网关门禁 fail-closed；三处平行口径统一；新增存量产物审计（`--verify` artifacts 项）；`.githooks` 落地 |
| v1.2 | 2026-12-28 | 对齐批次：reviewer 判定域扩至 P1–P6；`create_pr` Windows 兜底；`build_index` 去除墙钟与 mtime（输出字节确定） |
| v1.3 | 2026-12-28 | 清理收口：删死模块与悬空工具引用；feed 采集语义收敛为 `engine/tools/feed_fetch.py`；hot-news-monitor 并发串行化与 HTTP 兜底；build_hub 类型解析走 canonical |
