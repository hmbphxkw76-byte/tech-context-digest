---
name: tcd-engineering
description: tech-context-digest 工程治理装配。架构设计、代码实施、评审、测试、形式化验证类请求先读这里，由它串起 architect → implement → tdd → code-review → verify 的仓库特定链路，并强制 AGENTS.md 硬约束。跨 IDE 通用。
---

# tcd-engineering（工程治理装配）

## 硬约束（先读 `AGENTS.md`，本节只是提醒）

- LLM **只用 IDE 子代理**（妙手 `Task` / `general-purpose`）；不可用即停，不降级、不注入外部端点。
- **不改造 CrewAI**：不改 `engine/agents/` 装配、不注入 `llm=`、不加提供器绕过子代理。
- 只 `git add` 自己改动的路径，禁 `git add .`；同步走 `git sync`。
- 交付前 `python -m engine verify` 必过；`.githooks/pre-commit` 与 `pre-push` 同一命令。
- 不可逆操作（删文件、force-push、改共享状态）执行前取得确认。

## 路由表

| 触发信号 | 装配链 | 收尾判据 |
|---|---|---|
| 架构／接口／模块边界 | `architect`（大型争议改用 `arena` 出多候选） | 每个状态一个所有者、每条路一个走法 |
| 已有 spec／ticket | `implement-spec` → `implement` | 每步是可验证单元 |
| 修 bug | `diagnosing-bugs` → `principle-fix-root-causes` | 修在根因，不是加守卫 |
| 性能／吞吐数字 | `benchmark-checklist` + `principle-explain-the-number` | 数字可复算、排除干扰 |
| 改码后 | `tdd`（先失败测试）→ `code-review`（双轴） | 测试随行为变，不随实现变 |
| 并发／状态机／重试 | `statechart`（TLC／Lean）；本仓 `Pipeline.tla` 已入 `verify` | 不变量穷举 + 反向拦截 |
| 影响面不清 | `blast-radius` | 用真实代码证明安全边界 |
| 方案要压力测试 | `grill-me` / `interrogate` | 结论经得起对抗 |
| 决策留痕 | `show-me-your-work` | TSV 一行一决策 |
| 文档／commit | `technical-writing` / `writing-for-agents` / `unslop` | 无 AI 腔、可照做 |

## 执行协议

1. **设计先行**：非平凡改动先出两种形状（类型、签名、模块边界），选「状态单一所有者」的那个；
   反复出现的补丁式绕行 = 重新设计，不是加分支。
2. **小步实施**：拆成每个单元都以可验证状态结束；跨单元合成用 `task` 代理并行，主线程只保留结论。
3. **测试行为**：断言用户可观察的行为；先写会在修复前失败的测试。
4. **双轴评审**：`code-review` 同时查「本仓规范」与「原始 spec」，两条线并列报告。
5. **平台门禁**：`python -m engine verify` 非 0 不交付；`engine/run_log/ledger.jsonl` 只做追加，不删改。
6. **更强证据**：需要「不止测试到达」的保证时，用 `create-formal-verification-skill` /
   `maintain-formal-verification-skill`；需要「像用户一样驱动平台」时用
   `create-verification-skill` / `maintain-verification-skill`（本仓对应 `engine/verification/`）。

## 原则库（按需加载，不整包引用）

边界纪律、幂等、根因修复、类型系统纪律、先减后加、迁移调用方再删旧 API、
共享状态先分离再序列化、上下文窗口守卫、最小读者负担、领域建模。
命中哪条加载哪条，避免把原则当口号。

## 禁止

平行 skill/工具；外部 LLM 与静默降级；改造 CrewAI；`git add .`、force-push、删 `main`；
用「编译通过」代替真实运行证据；把「已计划」写成「已完成」。
