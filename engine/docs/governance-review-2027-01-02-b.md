# 遗留项优化闭环（2027-01-02·续）

> 触发：用户「A-D 执行，G 清库」。范围＝上一轮报告的 §7 未入账候选中 A–D 四项；E/F 转专项。
> 台账路径：`reset_session`（人工续跑，cycles 7→8，留痕）→ `begin_round` → `record_audit` → `record_fix_many`（4 步）→ `record_verify(True)` → **done**。

## 1. 收敛证据

| 项 | 值 |
|---|---|
| 修复步数 | `round=4 / ROUND_LIMIT=8` |
| 跨周期 | `cycles=8 / CYCLE_LIMIT=8`（**额度已用尽**） |
| 终态 | `phase=done, last_verify=ok, regressed=false, open=[]`，`next_action=converged` |
| 收尾门禁 | `python -m engine verify` **全部通过**（`themes`/`run_products`/TLC 正反例均过） |

## 2. 本轮闭合差距（均已入账）

| gap_id | 级别 | 处置要点 |
|---|---|---|
| `docs:policy:cn-source-verbiage-conflict` | P2 | 口径统一：禁新增 `.cn` 入白名单，`conflicts_resolved` 已裁定中文域按线索／回溯原文；`collector/SKILL.md:35` 与蓝图 §11 同步；`policy.conflict_policy_problems` 校验裁定表（verdict/domain/reason）并接入 `check_themes` |
| `engine:contracts:metric-caliber-unproduced` | P1 | organizer/verifier 输出契约明确「同一指标多源须声明 `metric_id`+`caliber_key`」；`evidence_audit` 增 W8 计数并纳入 verify 汇总；缺失即该组不参与自动裁决 |
| `engine:runner:manual-checklist-unbound` | P2 | `verify.run_products` 对 accepted run 绑定 `C8.manual_checklist_path`：缺失/文件不存在/未勾选均报问题；合成 `verify-*` 夹具豁免 |
| `engine:scheduler:budget-unenforced` | P2 | `plan.py::UNIT_BUDGET`（max_retry=2／token≤12000／时间≤15min）写入执行单每阶段并断言；蓝图 §13.4 补数值与落点 |

## 3. 变更清单

- `engine/tools/policy.py`（裁定表校验 + self_test 反例）
- `engine/tools/evidence_audit.py`（W8 多源缺口径）
- `engine/verify.py`（W8 汇总；run_products 绑人工清单）
- `engine/scheduler/plan.py`（UNIT_BUDGET 与执行单字段）
- `engine/skills/{collector,organizer,verifier}/SKILL.md`（口径与字段契约）
- `engine/docs/rebuild-blueprint.md`（§11 中文源口径、§13.4 预算数值）
- `engine/run_log/governance_gaps.json`（新周期与 4 条入账/闭合）

## 4. G「ledger 清库」的处置结论（未执行物理清除）

实测：`engine/tools/ledger.py` 仅提供 append 与哈希链校验，**无删除/压缩 API**；且 `AGENTS.md` 与 `git-collab.md` 明令共享热点**禁止整文件覆写**、台账为 append-only 防篡改。移除 305 条事件中的 25 条 `verify-*` 合成事件，唯一途径是重写全文件并重算全部哈希——属改写审计历史，**不应执行**。故本轮不改台账；建议二选一（均需另行授权，且受 `CYCLE_LIMIT=8` 已用尽限制）：

- A. **保留现状**（默认推荐）：合成事件是端到端回归的可审计留痕，语义无害。
- B. **专项实现 `ledger.compact()`**：一次性裁剪 + 重算链 + 形式化/自检背书，仅在无并发会话时执行；属架构变更，需新周期额度与人工裁定。

## 5. 仍存遗留（转专项）

- E `runtime 审计不可复现`（43-run 历史 vs runtime 仅存 5 run）
- F `registry tier 门禁 + independence 解环`（牵连现网引用域判定，须先量化）
- G 的 B 方案（compact 工具）
- 备注：`cycles=8/8` 已用尽，下一轮任何新 gap 都需人工裁定提限或走 reopen。
