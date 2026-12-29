# 增量续跑

## Sub-features

- 每阶段验收时登记**产物哈希**与**上游输入血缘哈希**（`state.history`）。
- 重跑时：任一哈希未登记、或产物/上游内容已变 → 重新判定；全部一致才 `skipped`。
- 回执只描述当前事实：产物一变，publish 阶段即重新合成 C8。
- 状态机：`planned → running → accepted / failed`，另留 `escalated` 人工升级位。

## How to get to it (user POV)

「跑到一半中断了，重跑会不会白跑一遍？」「我改了某份产物，会只重跑该重跑的吗？」→ `resume` 看全量复用，`tamper` 看单点重跑。

## Driving it with drive_e2e.py

```
python .../drive_e2e.py resume    # 期望八阶段全 skipped，stopped_at=null
python .../drive_e2e.py tamper    # 改 C4 后期望 verify+analyze 重跑，其余 skipped
python .../drive_e2e.py lineage   # 改 C2 后期望 screen/organize 重跑 + 回执刷新
python .../drive_e2e.py crash     # 畸形 C4 应落 failed 且不崩溃
```

## Gotchas

- `state.status != accepted` 时一律不复用（失败现场必须重判）。
- 旧格式 state 没有 `history`（或缺 `inputs_hash`）：此时全部重跑，不会误跳——安全优先。
- 编排器只做“判定重跑”，不重新生成内容；上游单元若重产导致产物变化，血缘哈希会自然触发下游重跑。
- 续跑复用只针对本 attempt；换 attempt 会新建目录从头判定。
