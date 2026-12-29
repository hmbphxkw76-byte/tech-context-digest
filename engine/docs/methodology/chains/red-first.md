# M1　反例先行（Red-first）

> **一句话**：先造「必须被拦」的坏输入，证明门真拦；再证明好输入能过；把拦截证据落盘。

## 链条

造负例 → 走完整生产链路上行 → 只在目标门被拦 → 记录失败态与证据 → 清理负例 run → 复验全绿

## 为什么有效

门禁最容易骗人的地方是「只会放行」。一个从未拦过任何东西的门，与不存在的门无法区分。反例先行把「门存在」变成可观测事件。

## 技能组合

| 技能 | 角色 |
|---|---|
| `verify-tech-context-digest` | 唯一驱动入口，提供 `block`／`tamper`／`crash` 等 mode |
| `interrogate` | 对抗评审；只有跑出结果的 finding 才算数 |
| `principle-test-behavior-not-implementation` | 断言用户可观测行为，而非内部返回值 |
| `benchmark-checklist` | 若负例涉及性能／阈值，先确认测量本身成立 |

## 本仓库落点

- `engine/verification/SKILL.md` 的 Drive 段与 `features/` 功能地图。
- `engine/verification/scripts/drive_e2e.py`：`block` 会把演示 run 留在失败态，此时 `python -m engine verify` 的 `run_products` **FAIL**——这是复验在起作用，不是平台坏了；跑完必须 `cleanup` 再复验。
- `engine/run_log/decisions-p5-p6.tsv:14`：v1 负例因「主 run 之后复制目录、未走采集链路」被自己推翻，重做 v2，坏证据经 C0→C4 全链路上行，只在 G2 被拦。
- `engine/run_log/decisions-p5-p6.tsv:15`：聚合门禁新增 `run_products`，对已落盘 C0–C7 重放阶段门，避免「verify 全绿只证明门禁代码自检能过」。

## 完成判据

1. 至少一个负例 run 停在预期门，`failures.jsonl` 有条目。
2. `python -m engine verify` 在负例存在时按预期变红。
3. `cleanup` 后 `python -m engine verify` 恢复全绿。
4. 负例结论写入 `decisions.tsv`，并标注「合成样本」，不得冒充真实统计（沿用 `decisions.tsv:6` 口径）。
