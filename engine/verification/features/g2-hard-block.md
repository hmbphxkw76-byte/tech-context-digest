# G2 硬拦截

## Sub-features

- 未登记／禁用域名拦截（含主题白名单交叉）。
- 伪造 `archive_hash` 拦截（必须命中真实快照指纹）。
- `anchor` 未在快照正文命中即拦截（内容不可回溯）。
- 独立性自报约束：`independent_count` 被夹到 `source_count`，虚报拿不到更高等级。
- 跨来源冲突：同指标且同口径的平级相反陈述由 `contracts.resolve_conflicts` 裁决；不可分时保留双方并标记未解决，G2 直接拦下转人工。
- 冲突持久化：裁决记录写入 `C4.conflicts`；已声明条目由 `contracts.conflict_declaration_problems` 校验（规则版本、赢家、输家集合、未解决标记须与实算一致），篡改/过期即报；未声明不放大成阻断。

## How to get to it (user POV)

「假证据会不会混进分析与报告？」→ `drive_e2e.py block`，期望停在 `verify`、终态 `failed`、`failures.jsonl` 留痕。

## Driving it with drive_e2e.py

`block` 会把 C4 改成禁用域 + 伪造哈希，再走完整 orchestrate。正向对照用 `tamper`（合法媒体源 reuters.com）——它应当**通过**，因为 theme=economy 的白名单生效。

## Gotchas

- **theme 必须参与判定**：不带主题时白名单内来源会被误拦（这正是 D1 修的缺口）；复现时请始终带上 `theme`。
- 官方档是短路：官方身份 + 快照即封顶，虚报 `independent_count` 不会被拦——设计如此，不是漏洞。
- 过了 G2 不等于内容正确；条件预测写成无条件预测这类失真要靠 verifier 的内容核验（见 `design-rationale.md` 第一节）。
- **`block` 之后聚合门禁会变红**：`run_products` 会复验到该失败 run 并报 FAIL，属预期。跑完 `block` 立刻 `cleanup`，再跑 `python -m engine verify` 确认恢复全绿。
