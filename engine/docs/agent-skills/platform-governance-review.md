---
name: platform-governance
description: 平台治理评审（唤醒词：平台治理评审 / 治理评审 / 方案执行对齐评估 / 执行治理评审）。评估 tech-context-digest 的方案（AGENTS.md 硬约束 + engine/docs/rebuild-blueprint.md v3.5 基线）与实际执行是否一致，逐条比对契约 C0–C8、阶段门 G1–G5、定级重算、来源政策、CrewAI 装配约束、LLM 通道与验证资产，产出带证据分级的差距报告。适用于任何 Agent IDE（妙手 / Cursor / Claude Code），不依赖任何单一 IDE 的专属机制。
---

# 平台治理评审（platform-governance）

## 这个技能做什么

评估 `tech-context-digest` 仓库的**方案设计**与**实际执行**之间的符合度，输出一份可追溯的差距报告。它回答四类问题：

1. 蓝图声明了但未落地的是哪些（缺文件 / 缺实现 / 被绕过）；
2. 落地了但与蓝图不符的是哪些（字段、判定条件、禁令、口径）；
3. 蓝图自身是否有不可执行、自相矛盾或缺判定标准的声明；
4. 门禁与端到端驱动是否真能过、真能拦截。

## 唤醒词

> **平台治理评审** ｜ 治理评审 ｜ 方案执行对齐评估 ｜ 执行治理评审 ｜ 平台评审

任一词触发本技能。跨 IDE 通用：词本身是纯文本短语，不绑定 `/` 命令、Custom Mode 或某个客户端。

## 固定方法（五步，顺序不可换）

### 第 1 步　取证（全程只读）

- 读规则与基线：`AGENTS.md`（硬约束）、`engine/docs/rebuild-blueprint.md`（唯一设计基线）、`engine/docs/design-rationale.md`。
- 清点结构：`engine/{skills,tools,scheduler,agents,verification,docs}/`、`themes/*`、`content/**`、`data/{raw,processed}`、`engine/run_log/`。
- 查历史：`git status --porcelain`、`git log --oneline -15`、`git reflog -5`。**发现与本次任务无关的暂存或未提交变更时，先查清来源，不得覆盖、不得代为提交**，只在报告中登记。
- 抽取**编号声明清单**（每条含类别 + 出处 `file:line`），作为比对基准。
- 读治理台账 `engine/run_log/governance_gaps.json`：**复现项按同一 `gap_id` 累计 `occurrences`，不得新建条目**。`gap_id` 用稳定标识（`维度:对象:短 slug`），禁止行号或措辞原文——字面漂移会伪造「新」差距，使闭环无法收敛（blueprint §21 R2）。
- 读检查项级闭集审计基线 `engine/run_log/audit_basis.json`：**gap 必须引用已登记 `check_id`**；未登记检查项或维度外的发现写入 `engine/docs/governance-backlog.md`（不耗闭环预算）。新增/修改检查项＝扩大审计范围，属架构变更，须人工裁定并 bump `version`（R5）。

### 第 2 步　跑真实证据（本地、可逆）

```bash
python -m engine verify          # 聚合门禁：记录退出码与门禁项数
python engine/verification/scripts/drive_e2e.py doctor
python engine/verification/scripts/drive_e2e.py happy      # 放行
python engine/verification/scripts/drive_e2e.py resume     # 续跑复用
python engine/verification/scripts/drive_e2e.py tamper     # 直接下游重跑
python engine/verification/scripts/drive_e2e.py lineage    # 血缘重跑
python engine/verification/scripts/drive_e2e.py crash      # 畸形产物
python engine/verification/scripts/drive_e2e.py block      # G2 拦截
python engine/verification/scripts/drive_e2e.py theme <theme>
python engine/verification/scripts/drive_e2e.py cleanup
```

**必须先备份台账再跑**：`happy` / `block` / `crash` 会向 `engine/run_log/ledger.jsonl` 追加审计事件，而 `cleanup` 只删 `runtime/agent/verify-*`，不撤销台账。**不得整文件覆盖**——先记录基准 `seq` 与链尾哈希；跑完优先用 `python -m engine.tools.ledger_merge --out engine/run_log/ledger.jsonl <备份> <当前>` 缝合（`ledger.jsonl` 是共享热点，多会话并发时覆盖会吞掉他人并行追加的事件），仅在确认无并发会话时才可用备份直接回写。最后跑一次 `python -m engine verify` 确认恢复全绿。

### 第 3 步　逐条比对

按下列十个维度核对「声明 vs 实现」，每条给出 `file:line`：

| 维度 | 必查项 |
|---|---|
| 契约 C0–C8 | schema 定义位置、字段完整性、跨契约不变量 |
| 阶段门 G1–G5 | 各门判定函数、通过条件、未过即停、G2 硬通道 |
| 定级规则 | `level_basis` 重算、与自报比对方向、`single_source` 封顶、独立性 min(source_count) |
| 引用与呈现 | 无 ref 句子数=0、refs 闭合、呈现句逐字命中草稿、决策件上屏 |
| 来源政策 | `source_policy.json` 唯一裁决、白名单交叉、禁用域 |
| CrewAI 约束 | 七单元角色、无 `llm=` 注入、`Process.sequential`、crew 仅自检 |
| LLM 通道 | 「IDE 模型不可用即停、不静默降级」是否有代码落点 |
| 验证资产 | `drive_e2e.py` 判据强度、`features/` 功能地图与 mode 对应、TLC 正反例、TLC 是否验证代码行为 |
| 主题零代码 | profile/methods 同构性、新增主题不改底座、画布与模板派生 |
| 内容层与数据 | §14 路径规范、md/html 配对、快照登记 |

### 第 4 步　分级结论

每条结论必须标注四级之一，并附证据：

- **已核验**：读到代码 / 跑到命令，结论可直接复现；
- **部分核验**：核心成立但有边界例外；
- **推断**：由间接证据推出，未经直接验证；
- **待核实**：需要额外权限或动作才能证实——写明缺什么。

禁止把「看起来做了」写成结论。

### 第 4.1 步　升级判定（防无限循环）

差距清单形成后，先跑 `engine/tools/governance.py` 的判定并登记终态，再决定处置：

| 触发 | 处置 |
|---|---|
| 同一 `gap_id` **累计**复现满 2 次未闭 | `mark_escalated` + 人工裁定，不得再自动重试 |
| 单周期自动推进满 8 步（含「无未闭 gap 却仍不绿」的空转） | `mark_escalated`；`record_fix`/`record_verify(False)` 达上限抛 `BudgetExhausted`（R1） |
| 审计无未闭 gap 但机器门禁仍红 | 登记「口径冲突」并升级：审计与门禁必有一错（R1） |
| 机器门禁出现**由绿转红**的项（真回归） | 停下登记「回归」并取人工裁定；首次发现的新 gap 不算回归，按既有欠账在预算内自动修（R3） |
| `basis_version` 未变而要求自动重开 `done` | 拒绝（R5）；显式出口仅两个：扩大基线（架构变更并 bump version），或人工显式授权（如「必治」复核，`human_authorized`＋理由留痕） |
| 结构性局限、无实例、纯偏好 | `mark_accepted_boundary` 并写明理由（R4，冻结） |
| 需要重开冻结项 | 只能 `reopen_gap` 并写明理由留痕（人工动作） |
| 累计开新周期／重置满 `CYCLE_LIMIT` 次（当前 20） | `CycleLimitExhausted`：拒绝再开，「升级→重置」不是无限出口（R1′） |

评审只**取证与判定**，不代为修复；修复由必治的优化段执行，且同样受上表约束。

### 第 5 步　落盘与交叉校验

- 报告落 `engine/docs/governance-review-<YYYY-MM-DD>.md`（平台自身文档归 `engine/docs/`，不占用 `content/` 业务产出层）。
- 报告须含：评估口径、运行证据原文、缺口清单（按优先级，每条带稳定 `gap_id`）、蓝图自身可疑处、待核实项。
- **台账落账**：以 `record_audit` / `mark_escalated` / `mark_accepted_boundary` 更新 `engine/run_log/governance_gaps.json`；报告中的每个 gap 都必须能在台账里找到对应条目（反之亦然），且其维度在审计基线内。
- 写完重跑 `python -m engine verify`（须含 `governance`/`gov_model`/`gov_formal`/`gov_ledger`/`audit_basis`），确认未破坏仓库；如触发任何新门禁项，同步更新报告。

## 跨 IDE 执行注意

- **并行/子代理**：用宿主提供的机制——妙手 `Task`（`general-purpose` / `Explore`）、Cursor `Agent`、Claude Code `Task`。本技能不假设任何客户端的 Custom Mode。
- **Shell**：Windows 下可用 PowerShell 或 Git Bash；`python -m engine verify` 与 `drive_e2e.py` 在所有宿主一致。
- **写入边界**：默认只新建报告文件与本技能自身；改动引擎代码、`content/**`、`data/**`、`engine/templates/**` 均属超出范围，须先取得用户确认。
- **提交与推送**：一律先展示将提交的路径清单，取得确认后再执行；禁止 `git add .`。

## 已知坑（实证）

- `drive_e2e.py` 的 `theme` mode 只断言终态 accepted，不逐阶段校验——判据偏弱，不要当成八阶段的完整证明。
- 技能统一放 `.planning/skills/`（入库、跨 IDE）：主体放入库路径（如 `engine/docs/agent-skills/`），`.planning/skills/<name>/` 只放入口指针；不建 `.claude/`、`.cursor/`、`.meituan-catpaw/` 等 IDE 专属目录。
- `report_render.render_run` 已支持 `attempt` 参数（CLI `--attempt`，默认 1）；多 attempt 场景必须显式传入，否则仍取 attempt=1（旧版硬编码缺陷已修，保留此提示）。
- 台账是 append-only 哈希链，演示 run 的事件不要留在库内。
