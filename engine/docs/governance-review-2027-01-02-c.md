# E/F/G-B 专项闭环（2027-01-02·三）

> 触发：用户「A（建议）」——为 E/F/G-B 三条专项入账闭环提限；随后「确认」执行修复批次。
> 台账路径：常量提限（8→10）→ `reset_session`（人工续跑，cycles 8→9，留痕）→ `begin_round` → `record_audit`（3 条入账）→ `record_fix_many`（3 步）→ `record_verify(True)` → **done**。

## 1. 起飞前检查

| 项 | 结果 |
|---|---|
| `git status --porcelain` | 干净；`HEAD=05ff0d7`（与 `origin/main` 一致） |
| `python -m engine verify`（基线） | **EXIT 0**，全部通过 |
| 台账只读解析 | `phase=done, round=4, cycles=8/8, last_verify=ok, open=[]` |

## 2. 人工裁定与提限

- 阻塞：`cycles=8 == CYCLE_LIMIT=8`，三条专项无法入账（`reopen_gap` 不适用——均非冻结项）。
- 裁定：用户回复「A（建议）」——`CYCLE_LIMIT` 由 8 上调至 **10**。
- 同步 7 处镜像（`gov_model`/`gov_ledger`/`blueprint_parity` 机器对账）：`governance.py::CYCLE_LIMIT`、`governance_model.py::CYCLE_LIMIT`、台账 `max_cycles`、蓝图 §21 R1′、`AGENTS.md`、`.planning/skills/tcd-dispatch/SKILL.md`、`features/governance-convergence.md`。其中后 3 处仍停留在 6（6→8 时的漏跟漂移），本次一并对齐。

## 3. 本轮闭合差距（均已入账）

| gap_id | 级别 | 处置要点 |
|---|---|---|
| `engine:evidence-audit:runtime-not-persisted` | P2 | `evidence_audit` 新增 `archive_run_inputs()`／`load_run_inputs()`：审计时把 C0/C4 原文留档至 `data/processed/evidence_audit_inputs/<run_id>.json`，`audit_run` 在 runtime 缺失时回读归档（返回 `None` 时跳过，不伪造结论）。**历史 43 run 的原始契约已随 runtime 清理消失，不可复原**——机制保证「今后每个被审 run 都留可复算副本」，历史缺口如实登记，不伪装成已解决 |
| `engine:registry:tier-self-declared-no-gate` | P1 | `policy.registry_tier_problems()`／`registry_source_count()`：逐条比对 registry `tier` ↔ 主题白名单 `tier`（缺陒按 `type` 回退）；`verify` 增门禁 `registry_tier`。`independence._registry_domains()` 改为**仅采纳政策裁决认可的域**，破「自己登记即放行」的循环。实测 36 条中 3 条越级（详见 §4） |
| `engine:tools:ledger-compact-unimplemented` | P3 | `ledger.compact(path, drop)`：过滤事件 → 重算 `seq/prev_hash/hash` → 临时文件原子替换，附链完整性断言与「全滤除不制造空台账」保护；`self_test` 增裁剪往返、全滤除、篡改检出反例。真库清库两次执行（305→280；同日夹具重放再现 6 条后再 286→280）；根因（每跑一次门禁，`e2e_regression` 即经 `drive_e2e` 合成 run 写真库，而 `cleanup` 只删运行期产物）已修：`e2e_regression` 清理步骤补 `compact` 清污，复验后门禁自身不再留污染 |

## 4. 追加项披露（超出上轮清单的 3 处数据订正）

新门禁上线时必须不是红的。经核实 `registry.tier` **无任何下游消费者**（`contracts`/`gates`/`report_render` 用的是 `level_basis.tier`；`retrieval` 只读 registry 的 `gaps`），故按唯一裁决源（主题白名单）订正 3 个大域条目：

| 文件 | 域 | 变更 |
|---|---|---|
| `data/processed/japan/2026-11/source_registry.json` | `yamato-hd.co.jp` | `official` → `enterprise` |
| `data/processed/japan/2026-11/source_registry.json` | `jta.or.jp` | `official` → `industry` |
| `data/processed/japan/2026-12/source_registry.json` | `unkan.or.jp` | `official` → `industry` |

受影响 claim 定级未改动（其判据来自 `level_basis` 与 CEILING，不经 registry）；如后续需要回溯订正，另列清单取确认。

## 5. 变更清单

- `engine/tools/evidence_audit.py`（归档机制 + `audit_run` 回读）
- `engine/tools/policy.py`（`iter_registries`／`registry_source_count`／`registry_tier_problems` + 自检反例）
- `engine/tools/independence.py`（`_registry_domains` 解环 + 自检）
- `engine/tools/ledger.py`（`compact()` + 自检反例）
- `engine/verify.py`（`check_registry_tier` 入闸；`check_evidence_audit` 空值守卫；`e2e_regression` 清理补台账清污）
- `engine/tools/governance.py`、`engine/verification/governance_model.py`、`engine/run_log/governance_gaps.json`、`engine/docs/rebuild-blueprint.md`、`AGENTS.md`、`.planning/skills/tcd-dispatch/SKILL.md`、`engine/verification/features/governance-convergence.md`（CYCLE_LIMIT 8→10 及旧值清理）
- `data/processed/japan/2026-11/source_registry.json`、`data/processed/japan/2026-12/source_registry.json`（§4 三条）
- `data/processed/evidence_audit_inputs/f9b850017687801b.json`（首个留档副本）

## 6. 收敛证据

| 项 | 值 |
|---|---|
| 修复步数 | `round=3 / ROUND_LIMIT=8` |
| 跨周期 | `cycles=9 / CYCLE_LIMIT=10`（余 1） |
| 终态 | `phase=done, last_verify=ok, regressed=false, open=[]`，`next_action=converged` |
| 收尾门禁 | `python -m engine verify` **EXIT=0 全部通过**（含新增 `registry_tier`、`policy`/`independence`/`ledger` 自检） |

## 7. 遗留

- ~~`ledger.jsonl` 内 `verify-*` 合成事件未清除~~ **已闭环**：真库两次 compact 至 280 条、零残留；根因（门禁自污染）已修复，后续每次门禁后台账自动保持干净。
- 历史 43 run 的 W1–W8 复核不可复原（输入已不存在）；机制上已保证后续可复算。
- 下一轮若再现新 gap，按用户指示先停手，提请裁定「提限或 reopen」。
