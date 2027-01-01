# 工程最佳实践 Runbook：从怀疑到确证

适用范围：本仓库及同类「agent 主导 + 多并发会话」工程。核心思想：**任何「已完成 / 已验证 / 已背书」的断言都必须有可重跑的证据链；每条证据链都要证明自己不是橡皮章。**

## 一、流程链路库

每条链路 = 适用场景 → 逐步动作 → 判据（怎么算过）→ 工具/落点 → 反例（不做的后果）。

### L1 真实链路实证 → 对抗破窗 → 决策留痕 → 形式化背书 → CI 兜底 → 复盘

主线链路，做任何「能力声明」时全套走一遍。本轮 TLC 落地即此链路的实例（见 §二）。

1. **真实链路实证**：让能力在用户真正会走的路径上跑一次，录下动作与结果两样（产物 + 日志），不信 stdout 单方面之词。
2. **对抗破窗**：故意破坏一次，证明防线会拦（每个门禁至少一个反向用例）。只证明「会通过」等于没证明。
3. **决策理由留痕**：取舍写入 `decisions.tsv`（决策 / 理由 / 证据 / 状态），事后可追溯「当时为什么这么定」。
4. **形式化背书**：能形式化的性质用模型检查穷举；无法形式化的，写明它只是测试覆盖而非形式证明。
5. **CI 兜底**：同口径门禁在 CI 重跑，防本地钩子被绕过；外部工具链缺失时**显式失败**而不是静默跳过。
6. **复盘**：结论回到知识库（本文件即载体），下次同类任务先抄链路再执行。

### L2 双实现交叉对账（防单实现自说自话）

适用：同一性质存在两个独立实现（如规格 vs 穷举、参考实现 vs 生产实现）。
- 动作：分别跑出结果，比对**强口径**（集合/数值相等），弱口径差异要给出语义解释。
- 判据：强口径必须相等；解释不了就不许上线。
- 实例：TLC `distinct=32` == BFS `states=32`；`generated=49` 与 BFS 边数的差异被精确归因（1 初始 + 32 边 + 16 终态 Stay 自环），而非硬凑或无视。

### L3 外部工具链固化（版本锁 + 哈希锁 + 一键 doctor）

适用：依赖仓库外二进制（jar、CLI、SDK）。
- 动作：① 官方源固定 URL；② 下载后 SHA-256 锁定（常量 + `SHA256SUMS` 双落）；③ `doctor` 一键报告环境状态；④ `fetch` 幂等拉取，哈希不符拒绝落位；⑤ 不入库大二进制（`runtime/` 已忽略），CI 每次按锁拉取。
- 反例：把「我机器上有」当环境就绪——换台机器就崩，且崩得无声。
- 已知坑（Windows 中文路径）：TLC/SANY 在「spec 相对目录 + 非 cwd」调用下报模块名与文件名不匹配；正解为 **cwd=spec 所在目录 + jar/cfg/metadir 全绝对路径**，并用 `-Dfile.encoding=UTF-8`。加入任何调用封装前先实跑一次踩坑记录。

### L4 反向用例纪律

适用：所有门禁 / 校验器 / 拦截器。
- 动作：每个正向断言旁配一个反向用例（构造违例输入，断言被拦），与正向一起进 `self_test`。
- 判据：反向用例失败 = 门禁失效，聚合门禁 FAIL。
- 实例：`tlc.py::negative_probe` 注入恒假不变量 `Bogus == travel > phase`，TLC 必须报 violated；`model_check.py` 的四条负向断言同理。

### L5 升级触发器

适用：外部工具 / 依赖 / 规格的版本变更。
- 动作：版本号或哈希变化即触发全链路重跑（fetch 校验失败 → 强制复核 KNOWN_SHA256；`Pipeline.tla` 或不变量改动 → TLC + BFS 双跑 + 数字对账）。
- 判据：任何一处数字变化都必须有决策留痕，否则视为漂移。

### L6 失效可观测（失败要响，不要静默降级）

适用：一切「缺 X 则跳过」的逻辑。
- 动作：区分 SKIP（尚无对象，骨架期合法）与 FAIL（有能力却没达标）。严格模式下环境缺失是 FAIL 并给出修复命令；输出里禁止出现无说明的通过。
- 反例：CI 注释写「可选」，实际从未跑过——背书沦为装饰。

### L7 知识沉淀闭环

适用：一次任务产出的方法论 / 坑。
- 动作：先改「功能地图 / Runbook」再改代码（本仓库 `features/` 与本文优先）；坑写进对应链路的「反例 / 已知坑」；跨项目通用部分上浮为个人技能或 agent-rules。
- 判据：下一个冷启动 agent 只看文档就能复现，不需要口口相传。

## 二、本轮实例：TLC 落地记录（L1 全链路）

| 步骤 | 证据 |
|---|---|
| 真实链路实证 | `java -cp tla2tools.jar tlc2.TLC -config Pipeline.cfg -metadir <scratch> -cleanup -nowarning Pipeline.tla` → `Model checking completed. No error has been found.`，`49 states generated, 32 distinct states found, depth 18` |
| 来源核验 | 官方**版本化** `releases/download/v1.8.0/tla2tools.jar`（v1.8.0「The Clarke release」，2026-12-31 发布，4,516,775B）SHA-256=`31fe0a81bb10c68f42b1a3fbfb9b3134122e866bfe6191869291b4d41a55191c`；正例 distinct=32==BFS 32、反例被拦 |
| 双实现对账 | TLC `distinct=32` == `model_check.explore()` `states=32`；`generated=49` 差异归因于 `.tla` 的 `Stay` 终态自环（16 个终态）+ 初始态计数 |
| 对抗破窗 | `negative_probe` 注入恒假不变量，TLC 非 0 退出并报 violated |
| 决策留痕 | `decisions.tsv` 2026-12-29／2027-01-01 toolchain 行 |
| 形式化背书 + CI 兜底 | 门禁项 `formal_tlc`（严格：缺 jar FAIL）；`.github/workflows/ci.yml` setup-java + fetch + verify 双矩阵 |
| 复盘 | 本文即复盘载体；坑（中文路径调用姿势）入 L3 |

## 三、复验清单（冷启动照做）

```powershell
python -m engine.verification.tlc fetch     # 官方源 + 哈希锁定（幂等）
python -m engine.verification.tlc doctor    # Java / jar 状态
python -m engine.verification.tlc selftest  # 正向 + 反向两例
python -m engine verify                      # 聚合门禁（含 formal_tlc）
```

改 `engine/docs/Pipeline.tla` 或不变量后：TLC 与 BFS 数字任一变 → 先解释差异（L2），再更新预期与 §二 表格，最后过聚合门禁。
