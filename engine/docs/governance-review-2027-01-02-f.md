# 平台治理评审与必治复核（2027-01-02-f）

> 触发：用户「再跑一遍必治，确保对齐；如仍有未闭环则完成完整闭环」。
> 方法：`.planning/skills/platform-governance/` 五步法 × 闭集基线 v2；取证全程只读，运行证据实测。
> 性质：第 13 治理周期（人工授权复核，`cycles` 14→15）。

## 1. 起飞前检查

| 项 | 结果 |
|---|---|
| `git status --porcelain` | 干净；HEAD=`34958ee`（与 origin/main 一致） |
| `python -m engine verify`（基线） | EXIT 0，全部通过 |
| 台账只读解析 | `phase=done, round=0, cycles=14/15, basis_version=v2, last_verify=ok`，未闭 0／总计 40 |

## 2. 十维度比对结论（按闭集基线 v2）

契约 C0–C8、G1–G5、定级重算、引用与呈现、来源政策、CrewAI 约束、LLM 通道、验证资产、主题零代码、内容层与数据——**主体一致**，无新增行为面缺口。发现 4 处「声明↔实现/机制」不对齐（见 §3），其中 3 处文档同步、1 处机制语义。

## 3. 本轮闭合差距（4 条，均已入账并修复）

| gap_id | 级别 | 证据 | 处置 |
|---|---|---|---|
| `docs:blueprint:gate-summary-lag` | P2 | `rebuild-blueprint.md:386`（§12.1 缺 `audit_basis`/`registry_tier`/e2e 零残留，且写「待处置回归」） | §12.1 补齐三项门禁并改为「待处置真回归」 |
| `docs:blueprint:skill-frontmatter-version-stale` | P3 | `platform-governance-review.md:3` 写 v3.2；蓝图 `rebuild-blueprint.md:1` 为 v3.5 | frontmatter 版本标签订正 |
| `engine:governance:agents-protected-assets-list-lag` | P3 | `AGENTS.md:16` 仅列 `ledger.jsonl`；`verify.py:210` PROTECTED_FILES 已为 3 文件 | AGENTS.md 核心资产清单补齐两个台账文件 |
| `engine:governance:r5-wake-word-reopen-blocked` | P2 | `governance.py::_check_reopen_scope` 基线未变即拒开，与 `AGENTS.md:39` 必治定义冲突 | R5 增「人工显式授权」出口（`begin_cycle/reset_session(human_authorized=True, reason)`），`scope_change.kind=human_review` 留痕；自检反例 5b；五处文档措辞同步 |

## 4. 运行证据（原文要点）

- `python -m engine verify`：`== 全部通过 ==`（43 项：29 自检 + 14 状态检查；含 `audit_basis` 基线 v2／维度 17、`gov_ledger`、`e2e_regression modes=4；数据层零残留）。
- 治理模型：BFS 可达 273、自动路径上界 53、无环；TLC 正向 distinct=273==BFS，反向拦截通过。
- 收敛语义实测：本轮经 `begin_cycle(human_authorized=True)` → `begin_round` → `record_audit(4)` → `record_fix_many(4)` → `record_verify(ok, items=43 项)` → `done`。

## 5. 蓝图自身可疑处

1. §12.1 明言「本节为摘要，全量以 verify 实测为准」，但摘要长期滞后会削弱可执行性——本轮已回写；建议后续每次新增门禁同步（已属本轮修复范围）。
2. §21 R5 原表述「重开须先扩大基线」与「必治」唤醒词冲突，已修正为「两显式出口」。

## 6. 遗留与操作提示

- **跨周期额度已用满**：`cycles=15 == CYCLE_LIMIT=15`。下一次任何 `begin_cycle`/`reset_session`（含人工授权复核）都会 `CycleLimitExhausted`——这是设计内硬停点，须人工裁定是否上调 `CYCLE_LIMIT`（架构常量，须 `governance.py`、`governance_model.py`、台账 `max_cycles` 三处同步并复验）。
- backlog（`engine/docs/governance-backlog.md`）现有 6 条非闭环事项，未耗预算、不阻塞收敛。

## 7. 收敛证据

| 项 | 值 |
|---|---|
| 修复步数 | `round=4 / ROUND_LIMIT=8` |
| 跨周期 | `cycles=15 / CYCLE_LIMIT=15`（**已用满**） |
| 终态 | `phase=done, last_verify=ok, regressed=false, open=[]`，`next_action=converged` |
| 收尾门禁 | `python -m engine verify` 全部通过 |
