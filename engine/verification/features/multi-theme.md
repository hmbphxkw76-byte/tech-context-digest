# 多主题零代码接入

## Sub-features

- `themes/<theme>/profile.json` 声明来源白名单、指标、节拍、呈现；新增主题不改底座代码。
- `policy.check_themes()` 遍历全部主题，要求白名单可被同一套来源政策解析（门禁项 `themes`）。
- `drive_e2e.py theme <theme> [scope]` 按该主题的 profile 与 `data/raw/<theme>/` 快照，一键构造并跑通一条 run。

## How to get to it (user POV)

「我加了一个新主题，底座还认它吗？」→ 放好 `themes/<theme>/profile.json`（可选 `methods.yaml`）
与至少一份官方快照，然后跑：

```powershell
python engine/verification/scripts/drive_e2e.py theme <theme> <scope>
```

期望八阶段全 `accepted`。首个实证主题见 `themes/technology/`（NIST SI RMF 快照）。

## Driving it with drive_e2e.py

脚本读取 profile 白名单的首条 `domain`，取 `data/raw/<theme>/` 下第一份快照，用其正文
首句同时作为句子与 anchor，走完整 G1–G5 与发布合成。

## Gotchas

- 快照必须落在 `data/raw/<theme>/` 下，后缀限于 `.md/.html/.json/.txt/.csv/.pdf`（`snapshots.SNAPSHOT_SUFFIXES`）。
- 单一官方来源时结论会被封顶在 `single_source`，这是设计而非故障；要升级需第二家独立来源。
- 演示 run 会写台账事件（run_id 前缀 `verify-`）；用 `cleanup` 统一清理 `runtime/agent/verify-*/`。
