# 缺口驱动定向补证

## Sub-features

- 登记簿 `data/processed/**/source_registry.json::gaps` 支持结构化对象（`gap_id／kind／status／ticket_id／note`），并兼容旧字符串格式（自动包成 `kind=其他`）。
- verifier 阻断（G2 失败）时，对 `open` 缺口**幂等签发**定向工单（初始 `planned`）：定向域只取**主题白名单内尚未覆盖的 `official`/`organization`**。
- 白名单内无候选时生成空域 `planned` 工单，等待人工商定新域——**不自动放宽来源**。
- 人工裁定（`approve_ticket`）后工单方可佐证；`rejected` 后重签原地替换并追加 `attempts`。
- G2 校验：挂 `ticket_id` 的 claim 必须匹配**存在、已获批（approved／collected／closed）、同域**的工单；工单的每个定向域还须过 `policy.check_domain`。

## How to get to it (user POV)

「证据不够时，系统会不会自己去找补证？」→ `python engine/verification/scripts/drive_e2e.py gap`：坏证据停在 `verify` 并签发工单；获批且同域放行；未获批／越域一律停在 `verify`。

## Driving it with drive_e2e.py

`gap` 含四个子场景：①阻断→签发（断言 `retrieval_tickets.json` 落地且 `issued_tickets` 非空）；②`approved`＋同域→全 `accepted`；③`planned`→停在 `verify`；④来源域超出定向范围→停在 `verify`。正向对照用 `happy`（无缺口、不签发）。

## Gotchas

- **同一 gap 只有一张活跃工单**：`ticket_id = theme:period:gap_id`，重复签发复用同 id；被拒后重签原地替换，避免同 id 双份。
- **签发 ≠ 放行**：`planned` 工单一律不得佐证，必须人工 `approve_ticket`（对应「申请—裁定—留痕」的裁定环节）。
- **工单不是契约**：不参与 `_inputs_hash` 与续跑判定，不影响已验收阶段的复用。
- **语言纪律**：定向域来自白名单，而白名单禁 `.cn`／中文站，故工单也不会指向中文源。
- **TLC 未纳入**：ticket 未进入 `Pipeline.tla` 状态向量，形式化背书暂由 `model_check` 穷举与 e2e 承担（理由见 [design-rationale.md](../docs/design-rationale.md) §五）。
- `gap` 结束时会留下失败 run，`python -m engine verify` 将因 `run_products` 复验报 FAIL；执行 `cleanup` 后恢复全绿。
