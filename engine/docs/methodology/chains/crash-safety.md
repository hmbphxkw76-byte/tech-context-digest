# M5　崩溃安全／幂等收敛

> **一句话**：假定任意点崩溃，重跑后必须收敛到同一终态；并发写同一份状态，先消除共享再谈串行化。

## 链条

识别可重入步骤 → 验收判据写成幂等谓词 → 崩溃／中断注入 → 重跑比对终态 → 共享写入改为单写者或确定性缝合 → 留痕只追加

## 为什么有效

agent 主导的运行必然伴随崩溃、重试与并发会话。若终态依赖「一次跑完」，任何中断都会留下半可信状态，而半可信状态比失败更危险。

## 技能组合

| 技能 | 角色 |
|---|---|
| `principle-make-operations-idempotent` | 让重跑收敛到同一终态 |
| `principle-separate-before-serializing-shared-state` | 先消除共享，再结构性串行化 |
| `ledger_merge.py`（仓库工具） | 并发 append 后台账的确定性缝合 |
| `git sync`（`.githooks/sync`） | rerere 自动重放解法、变基前备份 |

## 本仓库落点

- 续跑：`state.json` 记录各阶段验收哈希；`drive_e2e.py resume` mode 的期望观测是 8 阶段全 `skipped`、`stopped_at=null`。
- 血缘：`lineage` mode 改上游 C2 后，只有受影响单元重跑，C8 回执指纹同步刷新。
- 台账：`engine/run_log/ledger.jsonl` 为 append-only 审计流，**设计行为**是不删改；`decisions.tsv:8` 记录新增 `ledger_merge.py` 与并发会话协议。
- 叠加留痕：`decisions-p5-p6.tsv:27`——回执事件允许按新哈希叠加，其余事件仍幂等；同时保留新旧两条 `RECEIPT`，链完整。

## 完成判据

1. 同一 run 连续跑两轮，第二轮全 `skipped`，终态一致。
2. 人为注入崩溃（`crash` mode）后重跑，能停在明确阶段并携上游契约恢复。
3. 两个并发会话同时写台账，缝合后哈希链完整、无事件丢失。
4. `python -m engine verify` 全绿。
