# 聚合门禁 verify

## Sub-features

- 模块自检：contracts / policy / gates / ledger / ledger_merge / fingerprint / snapshots / report_render / plan / state / rehearsal / agents / crew。
- 条件检查：台账对账、内容层存在性、运行产物跨契约复验。
- 明确失败态：空台账判失败，骨架期无产物输出 SKIP，不伪造绿灯。

## How to get to it (user POV)

「我改了代码，底座还成立吗？」→ 在仓库根目录执行 `python -m engine verify`，退出码 0 表示全绿。它同时是提交与推送的门禁（`.githooks/pre-commit`、`pre-push`）。

## Driving it with drive_e2e.py

`doctor` 会以子进程调用 `python -m engine.tools.gates`（只覆盖阶段门），完整的聚合判定仍应直接跑 `python -m engine verify`。把两者一起作为每次改动的收口动作。

## Gotchas

- `run_products` 只在 `runtime/agent/*/*/` 存在完整产物时才校验；清理演示 run 后会回到 SKIP，**SKIP 不是失败**。
- 台账为空时 `ledger_condition` 会 FAIL（设计如此）：有已发布产物却无可审计数据，属红线。
- 全量自检比单模块慢，提交耗时长属正常。
