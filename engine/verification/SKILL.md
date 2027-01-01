---
name: verify-tech-context-digest
description: 驱动 tech-context-digest 平台真实流程并证明其行为，适用于「本次 run 真的过了门」「门禁在生产路径成立」「续跑是否真的复用验收」这类需要运行证据的场景。当用户要求验证平台、跑端到端、复现 G2 拦截、或怀疑某次 run 没真正过门时使用。
---

# verify-tech-context-digest

给 agent 读的验证技能：它冷启动、从未见过本仓库，照着做就能拿到「平台真的做了它声称做的事」的运行证据。

**Surface**：Python CLI（`python -m engine <cmd>`），无 UI。
**证据落点**：`runtime/agent/<run_id>/<attempt>/`（不入库）＋ `engine/run_log/ledger.jsonl`（入库）。

## Launch

无需启动服务。每次驱动前确认解释器与门禁：

```powershell
cd "D:\文档\GitHub\tech-context-digest"
python -m engine verify
```

`verify` 非 0 就不要往下走——底座不绿时，任何端到端结论都不可信。

## Doctor

驱动前先回答「这个仓库现在值不值得跑」：

```powershell
python -m engine.tools.gates        # 阶段门负向断言
git status --short                   # 有未提交改动时先问用户，别把脏状态跑进证据
```

判定：`gates` 输出 `[OK] 阶段门自检通过` 且工作区干净 → 可跑。

## Drive

用随技能提供的驱动脚本，它负责造合成 run 并调真实 `orchestrate`：

```powershell
$env:PYTHONPATH = $PWD.Path          # 仅在从脚本目录外调用时需要
python engine/verification/scripts/drive_e2e.py <mode>
```

| mode | 动作 | 期望观测 |
|---|---|---|
| `happy` | 造 C0–C7 合成 run，首轮 orchestrate | 8 阶段全 `accepted`，`publish.synthesized=true`，终态 `accepted` |
| `resume` | 对同一 run 再跑一轮 | 8 阶段全 `skipped`，`stopped_at=null` |
| `tamper` | 改 C4 后再跑 | `verify` 与其直接下游 `analyze` 重跑为 `accepted`，其余仍 `skipped` |
| `lineage` | 改上游 C2 后再跑 | `screen`/`organize` 重跑；C8 回执指纹同步刷新 |
| `theme <theme> [scope]` | 任选主题造 run（读 profile＋快照） | 八阶段全 `accepted`，验证新主题零代码接入 |
| `crash` | 把 C4 写成损坏 JSON | 停在 `verify`、`state=failed`，状态与判定证据齐全且不崩溃 |
| `block` | 造含禁用域／伪造哈希／平级未解决冲突的坏证据 | 停在 `verify`，`state.status=failed`，`failures.jsonl` 留痕 |
| `gap` | 缺口驱动定向补证四子场景：签发／获批放行／未批拦截／越域拦截 | 阻断时 `retrieval_tickets.json` 落地且 `issued_tickets` 非空；approved＋同域全 accepted；planned／越域停在 `verify` |
| `cleanup` | 删掉演示 run 目录 | `runtime/agent/verify-e2e/` 清空 |

每轮跑完读这些文件作为判据（不要只看退出码）：

- `runtime/agent/verify-e2e/1/orchestrate.json`：逐阶段 `status` 与 `problems`
- `runtime/agent/verify-e2e/1/state.json`：`status` 与 `history`（各阶段验收哈希）
- `python -m engine verify`：`run_products` 应从 SKIP 变 `OK`（复验 1 个 run）

**关于 `block` 与聚合门禁**：`block` 会把演示 run 留在失败态，此时 `python -m engine verify` 的 `run_products` 会 **FAIL**——这是复验在起作用，不是平台坏了。跑完 `block` 务必 `cleanup`，再跑一次 `verify` 确认恢复全绿。

**`run_products` 复验口径**（2026-12-31 必治闭环订正）：

- 复验 payload 必须携带 `_tickets`（读 `run/retrieval_tickets.json`），与生产路径 `runner._gate_problems` 对齐；否则带 `ticket_id` 的合法 claim 会被误判为「引用不存在的补证工单」（已由 `gap` 场景实证并修复，见 `engine/docs/governance-review-2026-12-31-bi-zhi.md` P1）。
- 阶段门重放限于契约齐备（C2/C4/C5/C6）的 run；失败 run 由 C1 来源政策检查与 `failures.jsonl` 存在性兜底。当前 63 个 run 中唯一失败 run（`teach-e2e`）无 C2–C6，该边界暂无实例，登记为已知接受边界。

**快照缓存失效口径**（2027-01-01 必治闭环登记）：`snapshots.snapshot_index()` 按 `(相对路径, mtime_ns, size)` 签名复用、`snapshot_text()` 按 `(mtime_ns, size)` 复用，缓存为进程内状态；同尺寸且 mtime 未变的内容替换不会触发失效。当前引擎均为一次性 CLI 进程，无实际误判实例，登记为已知边界；若改为长驻服务须加内容哈希兜底。

## Evidence

举证标准（缺一不可）：

1. **走真实用户路径**：用 `runner.orchestrate()`，不要直接断言内部函数返回值来代替。
2. **录下动作与结果两样**：既存 `orchestrate.json`，也存 `state.json`；只报「跑过了」不算证据。
3. **验证副作用**：确认 `runtime/agent/verify-e2e/1/` 真的出现了契约文件，而不是只看 stdout。
4. **反向证据**：至少跑一次 `block`，证明门会拦，而不只是会通过。
5. **合成本质要标注**：合成的 C0–C7 必须在证据里写明「合成样本」，不得冒充真实统计（沿用 `decisions.tsv:6` 口径）。
6. **呈现层零夹带**：`speaker_notes`/`visual` 不含数字与链接；标题中的数字由同页句子承载。
7. **决策句真上屏**：每个决策件的 `statement` 原文出现在某页，而不只是挂了 `decision_refs`。
8. **契约经入口写入**：产物由 `save_contract` 落盘，旧版归档为 `CN.vK.json`；验证后确认没有非预期归档残留。

台账说明：run 成功结束时写 `RUN_ACCEPTED`，发布回执写 `RECEIPT`。`RUN_ACCEPTED`／`GATE_BLOCKED` 按 `(type, run_id, phase, gate)` 去重；`RECEIPT` 只在**回执指纹变化**时追加（哈希变了就是新事实，可叠加）。因此同一 run 简单重跑不会重复落账。这是 append-only 审计流的**设计行为**，不要删改台账来「保持干净」；用 run_id 前缀 `verify-` 区分验证 run。

## Cleanup

```powershell
python engine/verification/scripts/drive_e2e.py cleanup
```

清理只删 `runtime/agent/verify-*/` 下的演示产物，**不动** `data/`、`content/`、`engine/`。证据文件（台账事件）按上文保留。

## 证据质量协议（自动装配）

采集与核验阶段按同一份机器清单执行，不靠人工记忆：

| 阶段 | 入口 | 硬判据 |
|---|---|---|
| 采集路由 | `engine/tools/source_match.py` | 禁用/未登记域 `blocked`；动作与上限随域返回 |
| 核验 | `engine/tools/evidence_audit.py` | W7 数字无据 / W5 日期无据 → FAIL；W2/W3/W4 计数 |
| 定级 | `engine/tools/contracts.recompute_level` | `self_level` 必须等于重算值 |
| 门禁 | `engine/tools/gates.g2_evidence` | 官方等级须命中快照索引且 anchor 可回查 |

执行顺序：`source_match.plan_collection` 取工单 → 逐条 `match` → 抓取留快照 → 
`gates.run_pipeline_gates` → `evidence_audit` 复核。任何一步失败即停并写 `failures.jsonl`。

## 接受边界（已知且显式接受）

以下项**当前不做机器判定**，属显式接受的边界，不是漏项；若要收敛需先立判定标准，不得静默默认通过：

1. **提示词层能力**（七单元 XML 上下文分隔、反幻觉纪律、统一语调）：无法离线自动断言，靠人工清单＋模板对齐验收（对应蓝图 §12.2）。
2. **未持久化的冲突声明**：C4 未写 `conflicts[]` 时 G2 仍以 `resolve_conflicts` 实算为准，不把「未持久化」放大成阻断；已声明则必须与实算一致。
3. **历史产物的来源对照**：C4 未留存的旧产物无从补 `claim_id｜域名｜定位` 图例，不臆造补齐（已在 content-render-parity 登记）。
4. **语义等价冲突**：同义改写、跨语言表述差异不在确定性比较范围内；仅做数值/写法归一化（`contracts.CONFLICT_RULE_VERSION` 约束），语义建模需单独立项。
5. **无渲染标记的遗留发布物**：`content/regions/japan/reports/2026-12-30-industry-logistics.html` 为旧版式（无 `engine-render` 标记／正文上标），其源 run（claim 前缀 `clm-lg-*`）未留存于仓库，无可信数据重渲，不臆造改造；按遗留豁免不审计，由 `reference_links` 在 detail 中显式计数公开（另有汇总页／呈现件／自测件按设计不适用本门禁）。

## Helpers

- `scripts/drive_e2e.py` — 上述全部 mode 的唯一驱动入口。脚本顶部注释写明每个 mode 的判据，不要另写平行脚本。本目录是技能的**唯一事实源**（随仓库入库）；`.planning/skills/verify-tech-context-digest/` 只是指回这里的入口。
- `features/` — 功能地图，每个特性一文件，记录「用户视角怎么到达／怎么驱动／坑」。新增特性先改地图再改脚本。
