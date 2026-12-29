# 端到端放行（C0–C8）

## Sub-features

- 造 C0–C7 合成 run（引用真实快照与其 anchor）。
- publish 阶段由调度器合成 C8 回执（artifact_paths / fingerprints / manual_checklist_path）。
- `run_products` 对落盘产物重放 G1–G5 并核对回执指纹。

## How to get to it (user POV)

「这次 run 真的走通到发布、并且留下了可复验的证据吗？」→ `drive_e2e.py happy`，然后读 `runtime/agent/verify-e2e/1/orchestrate.json` 与 `state.json`。

## Driving it with drive_e2e.py

```
python engine/verification/scripts/drive_e2e.py happy
```

脚本自行设置 `PYTHONPATH`，可从任意目录调用。判据：八阶段全 `accepted`、`publish.synthesized=true`、终态 `accepted`。

## Gotchas

- C0–C7 是**合成样本**，证据里必须标注，不得当成真实统计（见 `decisions.tsv:6`）。
- `happy` 会向 `engine/run_log/ledger.jsonl` 追加 `RUN_ACCEPTED` 与 `RECEIPT`，这是 append-only 审计流的设计行为，不要删改。
- 造货会逐文件清空 `runtime/agent/verify-e2e/` 下已有文件；同名 run_id 不会保留旧产物。
