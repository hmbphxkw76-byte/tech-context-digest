# 方法论运行手册

> **定位**：把「怎样保证这个仓库产出的东西可信」从口头约定变成可执行链条。
> **边界**：设计基线仍是 [rebuild-blueprint.md](../rebuild-blueprint.md)；本目录只放**运行级方法论与技能组合**，不复述蓝图规则，也不首次记录事实（沿用 [design-rationale.md](../design-rationale.md) §五）。
> **维护**：新增链条先在此登记，再回写 `decisions.tsv` 或 `design-rationale.md` 的指针；禁止在本目录复刻蓝图条款。

---

## 1. 通用骨架（五段式）

任何一条保障链都是这五段的重排或加强，缺段即缺口：

| 段 | 作用 | 原链对应 |
|---|---|---|
| 正向实证 | 走真实用户路径，不拿内部返回值代替 | 真实链路实证 |
| 反向破窗 | 先证明它会拦，再证明它会放 | 对抗破窗 |
| 留痕 | 每个判定可回放、可归因 | 决策留痕 |
| 形式化 | 把「我认为完备」换成「穷举证明完备」 | 形式化背书 |
| 自动兜底＋学习 | 人不在场也成立；结果回写阈值 | CI 兜底 → 复盘 |

---

## 2. 六链速查

| 编号 | 名称 | 一句话 | 触发时机 | 主力技能 | 主要落点 |
|---|---|---|---|---|---|
| M1 | [反例先行](chains/red-first.md) | 先证明门会拦，再证明门会放 | 每次改门禁／改契约 | verify-tech-context-digest、interrogate | `engine/verification/scripts/drive_e2e.py` |
| M2 | [单点信任审计](chains/single-point-trust.md) | 列出单点信任，逐个问「失效时谁兜底」 | 新门上线、旧门被绕过后 | blast-radius、interrogate、no-comments | `engine/verify.py`、`engine/tools/gates.py` |
| M3 | [判据可操作化](chains/operational-criteria.md) | 无推导与边界判据的枚举视为未定义 | 新增等级／阈值／状态 | domain-modeling、correct、principle-type-system-discipline | `design-rationale.md` §四三个欠账 |
| M4 | [不变量穷举](chains/invariant-exhaustion.md) | 不变量写成谓词，穷举失败路径转回归 | 契约链改动、门禁组合改动 | statechart、create-/maintain-formal-verification-skill | `engine/docs/Pipeline.tla`、`engine/scheduler/model_check.py` |
| M5 | [崩溃安全／幂等收敛](chains/crash-safety.md) | 任意点崩溃重跑收敛到同一终态 | 续跑、台账写入、并发会话 | principle-make-operations-idempotent、ledger_merge | `state.json`、`engine/run_log/ledger.jsonl` |
| M6 | [脏状态隔离／基线对照](chains/dirty-state-isolation.md) | 开跑前先回答「这仓库值不值得跑」 | 每次端到端驱动前 | verify-tech-context-digest（Doctor）、show-me-your-work | `engine/tools/gates.py` 自检、worktree 基线 |

---

## 3. 优先级（按当前缺口）

| 优先级 | 链 | 理由 |
|---|---|---|
| 高 | M3 | 直接关闭 `design-rationale.md` §四自认的三个欠账（五级枚举无 derivation、`inference`/`single_source` 无判据、组合完备性未证） |
| 高 | M4 | `Pipeline.tla` 与 `model_check.py` 已就位，缺的是把可选变为主动 |
| 中 | M2 | 已有实践（`decisions.tsv:10` 四处堵漏），需制度化为每次改门的固定动作 |
| 低（已固化，保持即可） | M1、M5、M6 | drive_e2e、续跑、Doctor 均已在库内运转 |

---

## 4. 技能组合总表

| 技能 | 角色 | 服务于 |
|---|---|---|
| `verify-tech-context-digest`（仓库级） | 驱动真实端到端并取证 | M1、M6 |
| `interrogate` | 对抗评审；finding 必须由一次真实运行证明才成立 | M1、M2 |
| `blast-radius` | 找出变更的远端影响，并跑真实代码证明安全 | M2 |
| `no-comments` | 把口头约束编码成检查 | M2 |
| `domain-modeling` | 术语表／ADR，收敛概念 | M3 |
| `correct` | 把重复错误变成 lint／测试／类型 | M3 |
| `principle-type-system-discipline` | 让非法状态不可表示 | M3 |
| `statechart` | TLC／Lean 建模与穷举 | M4 |
| `create-formal-verification-skill` / `maintain-formal-verification-skill` | 生成／维护形式化验证技能 | M4 |
| `principle-make-operations-idempotent` | 幂等与崩溃安全 | M5 |
| `principle-separate-before-serializing-shared-state` | 消除共享写入 | M5 |
| `show-me-your-work` | TSV 决策轨迹 | M6 |
| `recall` / `retro` / `reflect` | 复盘与上下文恢复 | 各链收尾 |

---

## 5. 使用方式

1. **改门禁或契约**：先跑 M1（`block`/`crash`），再走 M2 的单点审计。
2. **新增枚举／阈值／状态**：先过 M3，判据落进 `themes/*/methods.yaml` 或契约 schema，再写实现。
3. **契约链或门组合变动**：过 M4，必要时更新 `Pipeline.tla` 并重跑 `model_check.py`。
4. **任何端到端驱动**：先过 M6 Doctor（`gates` 自检 ＋ 工作区干净），再跑 `drive_e2e.py`。
5. **收尾**：把本轮结论写入 `decisions.tsv`，再决定是否回写 `design-rationale.md` 指针。
