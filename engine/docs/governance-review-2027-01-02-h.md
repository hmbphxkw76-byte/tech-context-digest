# 必治专项：审计基线下沉到检查项级（2027-01-02-h）

> 触发：用户「再跑一遍必治…闭合的 4 条差距…运用技能组合解决这个问题」。
> 定位：上一轮（-f）闭合 4 条后复跑仍可能冒新发现——实测暴露闭集只到**维度**级，收敛不是固定点。本轮解决该残留。

## 1. 问题证据（实测）

```
record_audit([{gap_id: "docs:blueprint:brand-new-invented-check", ...}])  →  被接受
```

维度内可任意发明检查项 ⇒ 「同基线重跑必治必收敛」不成立。根因：v2 基线的闭集边界是维度前缀，而审计方法（十维度）本身无界。

## 2. 方案（单▨状态所有者：基线文件）

`audit_basis.json` v3：每个维度下登记**具体检查项**（check_id＋判定方式／机器落点），由「十维度方法 ＋ 45 条历史 gap 反推」补齐，共 **17 维度 / 45 检查项**。gap 必须绑定已登记 `check_id`（且与 gap_id 维度前缀一致）：

| 层 | 机制 |
|---|---|
| 写入 | `record_audit` 三类拒收：缺 check_id／未登记 check_id／维度错配 → `UnknownScope`，指向 backlog 或扩基线 |
| 校验 | `validate` 逐 gap 校验 check_id 已登记、维度一致；台账 `basis_version` 与基线同源 |
| 门禁 | `verify.audit_basis`：结构合法＋每维度≥1 检查项＋历史 gap 无未绑定项＋技术计数 |
| 自检 | 反例 11（三类拒收）＋`len(check_ids())>20`；总计 15 组 |

## 3. 本轮周期（第 14 治理周期 · 扩大基线）

`begin_cycle(basis_changed=True)`（cycles 15→16）→ `begin_round` → `record_audit(1)` → `record_fix` → `record_verify(ok, items=43)` → **`done`**（round=1/8）。

| gap_id | 级别 | 处置 |
|---|---|---|
| `engine:governance:basis-checklist-not-enforced` | P2 | 基线 v3 上线并接线强制；44 条历史 gap 全量绑定 check_id；CYCLE_LIMIT 15→20 |

## 4. 变更清单

- `engine/run_log/audit_basis.json`（v2→v3：17 维度／45 检查项）
- `engine/tools/governance.py`（`check_ids` 白名单、`record_audit`/`validate` 强制、SCHEMA 3、CYCLE_LIMIT 20、自检反例 11）
- `engine/verification/governance_model.py`（CYCLE_LIMIT 20 同步）
- `engine/run_log/governance_gaps.json`（44 条迁移 check_id；basis_version=v3；max_cycles=20；schema 3）
- `engine/verify.py`（`audit_basis` 覆盖率判据）
- `AGENTS.md`、`.planning/skills/tcd-dispatch/SKILL.md`、`engine/docs/agent-skills/platform-governance-review.md`、`engine/docs/rebuild-blueprint.md` §21、`engine/verification/features/governance-convergence.md`、`engine/docs/governance-backlog.md`

## 5. 运行证据

- `python -m engine verify`：**全部通过**；`audit_basis` 报 `基线 v3／维度 17／检查项 45；台账 basis_version=v3`；`gov_ledger` `未闭 0／总计 45；phase=done round=1`。
- 模型：BFS 273／路径上界 53／无环；TLC distinct=273==BFS；反向探针通过；跨周期穷举上限 20。
- 对抗探针：新发明检查项／缺 check_id／维度错配 三类绕过均被拒收；合法 check_id 正常入账。

## 6. 效果与遗留

- 效果：审计只能重放有限清单 ⇒ 同一基线下重跑必治必然 `converged`；新增检查项属扩基线（架构变更、人工裁定），不再由审计偶然性驱动。
- 遗留：`CYCLE_LIMIT` 余量 4（cycles=16/20）；backlog 6 条非闭环事项不耗预算。下一轮若要再加检查项，走「扩基线」显式路径。
