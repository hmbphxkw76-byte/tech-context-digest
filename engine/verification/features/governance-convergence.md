# governance-convergence ｜ 必治会不会无限循环

## 用户视角

「必治」一路审计→修复→举证，会不会某次卡住反复修同一处、或者每轮都冒出新问题，永远无法关闭会话？

## 答案：不会——五条机器约束 + 一条闭集基线，把「必然终止」变成机器性质

**预算单位 = 自动推进步数**：每次 `record_fix`、失败的 `record_verify`、以及
「修复前重新评估」（审计↔修复振荡）各耗 1 步，上限 `ROUND_LIMIT=8`（约 4 次完整
「修复＋校验」尝试）。另有跨周期总上限 `CYCLE_LIMIT`。这样「修了但没用」
「根本没 gap 却一直红」「方向不对反复重估」三类空转共用同一本账。

| 约束 | 触发 | 结果 |
|---|---|---|
| R1 步数预算 | 自动推进满 8 步（含空转与重评估振荡） | `record_fix`/`record_verify(False)`/`begin_round(fix)` 抛 `BudgetExhausted` |
| R1′ 跨周期上限 | 开新周期／重置累计满 `CYCLE_LIMIT` 次 | `CycleLimitExhausted`：防「升级→重置」套娃 |
| R2 重复升级 | 同一 gap 累计复现满 2 次未闭 | 转人工裁定，不再自动重试 |
| R3 真回归守卫 | **机器门禁由绿转红**（上次绿、本次出现 FAIL 项） | 停下取人工裁定；首次发现的新 gap 不算回归，按既有欠账自动修 |
| R4 终态冻结 | `accepted_boundary`／`escalated` 的 gap 再现 | 直接忽略；人工只能经 `reopen_gap` 留痕重开 |
| R5 检查项级基线终态 | `basis_version` 未变时要求**自动**重开 `done` | 拒绝（`ScopeUnchanged`）；显式出口：扩大基线（新增/修改检查项并 bump version）或人工显式授权（如「必治」复核，`human_authorized`＋理由留痕） |

> **为什么必须区分「新发现」与「回归」**：旧口径把「上轮收敛后本轮又出现新 gap」
> 一律当回归 ⇒ 审计每深挖一层就升级人工一次，而人工解锁后又可以再挖——循环永不
> 闭合。新口径下，审计首次发现的欠账在预算内自动修；只有门禁由绿转红才停手。
>
> **审计面是检查项级闭集**：gap 必须绑定 `engine/run_log/audit_basis.json` 已登记的
> `check_id`；未登记检查项/维度外发现写 `engine/docs/governance-backlog.md`（不耗预算）。
> 因此同一基线下重跑必治是幂等的：审计=重放有限清单 → 无新发现 → 立即 `done`。

## 怎么验

```bash
python -m engine.tools.governance      # 台账反例 13 组（收敛/预算/换id/空转/重复/真回归/基线终态/冻结/假收敛/套娃/矛盾/重置/升级/结构/闭集维度）
python -m engine.verification.governance_model          # BFS：可达 273、无环、路径上界 53
python -m engine.verification.governance_model formal   # TLC 正向 distinct=273==BFS；反向恒假不变量被拦
python -m engine verify                # 门禁项 governance / gov_model / gov_formal / gov_ledger / audit_basis
```

## 反向探针（证明判据不是橡皮章）

- 去掉步数守卫 → `RoundBounded`／`TypeOK` 违例被抓；
- 让计数器被重置（预算永久失效）→ 自动子图检出长度 5 的**环**；
- 台账自检注入「基线外维度」「基线未变重开」「门禁绿→红」等反例，均被拒。

## 关键防绕过设计（每一条都对应一次实测漏洞）

- **真回归判定**：`record_verify(items=...)` 记录逐项结果，只有「上次绿、这次红」
  的项才置 `regressed`；无法归因时退回保守口径（由绿转红即算）。
- **失败修复不被空审计关闭**：只有上一次校验为绿，`record_audit` 才把在修项转 `closed`
  （否则「修了但没用→审计没报到→直接判完成」就是假收敛）。
- **修↔验不耗预算的洞已封**：两处动作均计入同一本账，无限 fix-verify 不可能。
- **审计自环也计费**：`begin_round` 在 audit/fix 相位重复调用各耗 1 步——否则
  「一路审计不推进」就是零成本死循环（实测漏洞 H1）。
- **升级↔重开振荡被封**：`mark_escalated` 拒绝重复升级，「重开」在会话终态时
  必须经受跨周期上限约束的重置（实测漏洞 H2）。
- **基线终态**：`done_basis` 记录收敛时的基线版本；未 bump `basis_version` 又无人工授权就重开，
  `begin_cycle`/`reset_session` 直接抛 `ScopeUnchanged`——闭合不是「暂时没查到」。
  显式出口仅两个：扩大基线（架构变更并 bump version），或人工显式唤醒授权的复核周期
  （`human_authorized=True`＋理由留痕，`session.scope_change.kind=human_review`）。
- **`save` 原子落盘**（临时文件 + `os.replace`）：并发下不会留下半截 JSON。
- **状态矛盾直接报错**：verify 通过却仍有未闭项、未审计即修复，均抛 `InconsistentState`。

## 边界（如实登记）

- 模型抽象了「修复可能无效」「校验可能红」「跨周期复现」，不模拟具体修复内容；
  R3/R5 属台账层约束，不在穷举状态向量内，由 `governance.py` 机器判定；
- `escalated` 后的人工裁定、扩大基线后的 `begin_cycle`/`reset_session` 是**显式人工动作**，
  不在自动闭环内；
- 跨周期上限（`CYCLE_LIMIT`）与主 TLA 模型不含同一维度，由 `cycle_probe()` 单独穷举背书
  （去上限的反例版必须检出越界）；主模型负责单周期内的无环与有界；
- 台账由本会话独占写：多会话并发跑必治不被支持（并发保护靠原子写与必清收口，而非锁）；
- 台账缺失（骨架期）按既有口径 SKIP，但已纳入 `protected_assets`（删除即 FAIL）。

相关：`engine/docs/rebuild-blueprint.md` §21、`engine/docs/Governance.tla`、
`.planning/skills/tcd-dispatch/SKILL.md` 闭环模式。
