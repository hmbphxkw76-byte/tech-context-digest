# 平台治理评审报告（2026-12-31）

## 一、评估口径

- **基线**：`AGENTS.md` 硬约束 ＋ `engine/docs/rebuild-blueprint.md` v3.2（`contracts.SCHEMA_VERSION=3.2`）＋ `engine/docs/design-rationale.md`。
- **方法**：`.planning/skills/platform-governance/` 五步法（取证 → 真实证据 → 十维度比对 → 四级分级 → 落盘交叉校验）。
- **取证范围**：`engine/{skills,tools,scheduler,agents,verification,docs}/`、`themes/`（3 个）、`content/`、`data/{raw,processed}`、`engine/run_log/`；git 历史与 reflog。
- **时点状态**：`HEAD=a30548f`＝`origin/main`（第 2 次闭环修复提交之后；§八/§九为同日滚动复审），工作区干净，无并发会话脏改动（worktree `japan-align-all-2026-12` 干净独立）。

## 二、运行证据（原文摘录）

**聚合门禁**（台账恢复后复跑）：

```
[OK  ] report_render      报告渲染与一致性
[OK 审计 23 份…] reference_links    来源引用链接完整性
[OK 受保护 3 目录 + 1 文件] protected_assets   核心资产存在性
== 全部通过 ==
```

**端到端驱动**（`engine/verification/scripts/drive_e2e.py`，合成样本）：

```
### doctor -> rc=0        ### resume  -> rc=0      ### lineage -> rc=0
### happy  -> rc=0        ### tamper  -> rc=0      ### crash   -> rc=0
### block  -> rc=0        ### theme japan -> rc=0（八阶段全 accepted，零代码接入）
### cleanup：已删除 23 个演示文件（verify-*）
```

**台账完整性**：演示前备份 `engine/run_log/ledger.jsonl`（238 行）→ `runtime/ledger.backup-governance-20261231-114620.jsonl`；演示后覆盖恢复，复跑 verify 全绿，哈希链未受损。

## 三、十维度比对结论（四级分级）

| 维度 | 分级 | 关键证据 |
|---|---|---|
| 契约 C0–C8 | 已核验 | `contracts.py:18` SCHEMA_VERSION；`:86-392` 八契约齐备；`:587-690` 跨契约不变量 |
| 阶段门 G1–G5 | 已核验 | `gates.py:48/66/145/159/230` 五门；`runner.py:337-353` 未过即停；`gates.py:99-112` G2 官方证据必须命中真实快照＋locator＋anchor 回查（`block` mode 实测拦截） |
| 定级规则 | 已核验 | `contracts.py:61-80` `recompute_level`：`independent=min(independent,source)`、official＋snapshot→`official_verified`、≥2 独立→`multi_confirmed`、否则 `single_source`；`:169-178` 自报必须等于重算 |
| 引用与呈现 | 已核验 | `gates.py:169-174` 无 ref 句即拦；`contracts.py:626-634` 呈现句逐字；`report_render.py:149-154` 无 URL 拒渲染；`report_render.py` 文献块默认折叠已纳管（本报告前置提交） |
| 来源政策 | 已核验 | `policy.py:16` `source_policy.json` 唯一入口；`:67-95` 禁用→全局白→主题白裁决链；`gates.py:91-93` G2 复用同一 `check_domain` |
| CrewAI 约束 | 已核验 | 全仓无 `llm=` 注入；`roles.py:13-56` 七单元；`crew.py:43` `Process.sequential`；`build_crew` 仅自检，生产走 `runner.orchestrate` |
| LLM 通道 | 已核验 | `llm_gate.py:12-26` 宿主会话标记探测，缺失即 `LlmUnavailable`；无 `CREWAI_LLM_*` 读取点 |
| 验证资产 | 已核验（含设计自认边界） | `features/README.md` 10 特性↔mode 映射齐；`drive_e2e.py` happy/resume/tamper/block/gap 退出码判据；`tlc.py:105-136` 正反例。**边界**：TLC 对象为 `Pipeline.tla` 及其 Python 穷举副本，不直接驱动 runner——已由 `design-rationale.md:124` 明示（工单一致性由 `model_check` 与 e2e 承担） |
| 主题零代码 | 已核验 | economy/japan/technology 的 `profile.json` 键同构、`methods.yaml` 同构；`drive_e2e.py theme japan` 八阶段全 accepted |
| 内容层与数据 | **部分核验** | 路径规范见 §四 G1；快照登记 `snapshots.py:18-28` 正常（raw 341 件／processed 7 件） |

## 四、缺口清单（按优先级）

- **G1【中】蓝图 §14 存储布局与实现不符（文档层漂移）**
  - 现象：§14 写 `content/**/reports/[<lang>/]<file>.{md,html}`（md/html 双份），但实际实现为**发布物仅 HTML**——`engine/templates/*.md` 均声明「md 仅作 runtime 证据留档（`runtime/agent/<run_id>/<attempt>/rendered-<stem>.md`），不进内容层」；实测内容层 27 份 HTML 中仅 2 份有 md 配对（`macro-outlook/reports/baseline.md`、`technology/reports/baseline.md`），与门禁 `content_render 配对 2 组` 一致。
  - 影响：基线文档误导新读者；`content_render` 名为「双份一致性」，实际多数产物无 md 可配对，判据长期近似空转。
  - 处置建议：修订 §14（见下方修复清单 F1）；`content_render` 判定逻辑可保持现状（有 md 才配对），仅其名在蓝图中同步澄清。

- **G2【低】`runtime/agent/` 空目录残留**
  - `verify-e2e/`、`verify-economy/`、`verify-japan/`、`verify-technology/`（含各自 `/1`）为 2026-12-29 演示遗留空壳（git 不可见、无文件）；e2e `cleanup` 只删文件不删目录。
  - 影响：无功能影响，仅整洁性问题。
  - 处置建议：清理（F2，需确认）。

- **O1【观察】`content_render` 判据空转倾向**：仅当同目录存在同名 md 才配对；当前 2/27。建议后续考虑以「HTML 必配 runtime md 证据」迁移到 run 级校验，本轮不改判定以免误伤。（观察项，不动手）

- **O2【观察】已知边界**：`theme` mode 只断言终态 accepted（技能「已知坑」已登记）；TLC 不覆盖工单向量（`design-rationale.md:124` 待办）。均属设计自认，不列为缺口。

## 五、蓝图自身可疑处

- §14 `{md,html}` 双份制与 §5.3 类型模板及 `engine/templates/*.md` 的「发布物只有 HTML」表述互相矛盾——以 G1 为准修复，修复后矛盾消除。
- 其余抽查未发现不可执行、自相矛盾或缺判定标准的声明。

## 六、待核实项

- 无。全部条目均为「已核验」或「部分核验」（G1 边界清楚、证据充分）。

## 七、结论

方案设计（AGENTS.md ＋ v3.2 基线）与实际执行总体一致，七单元串行、契约/门禁/定级/政策/CrewAI/LLM 通道/验证资产/零代码主题均落到代码且经真实门禁与 e2e 复现。唯一实质性差距是 §14 文档滞后于「发布物仅 HTML」的实现演进（G1，文档层，不影响门禁与产物），另有 1 项低优先级的运行时整洁性残留（G2）。修复后本报告与仓库门禁重新对齐。

## 八、滚动复审（第 2 次，同日 2026-12-31）

- **触发**：第 2 次「必治」，处于提交 `66430fa` 之后；代码基线与第 1 次审计相同（期间仅文档提交），本轮做全量证据刷新与同类残留排查。
- **证据刷新**：`python -m engine verify` 全部通过；`drive_e2e` doctor/happy/resume/tamper/lineage/crash/block/theme japan 全 rc=0；台账备份恢复一致（238 行）；演示产物与空壳清理后复跑 verify 全绿。
- **上轮缺口复核**：G1（§14 双份制）✅ 修复生效并经本轮逐字核对；G2（空壳）✅ 未复现；O1/O2 维持观察。
- **新增缺口 G3【低】**：`region-industry-matrix.md:47,53` 入口路径仍写 `{md,html}`，与蓝图 §14 及该文 §8「发布物仅 HTML」自相矛盾——判定为 G1 的同类漏改残留，已由 F3 修复。
- **结论**：F3 落地后全文口径一致；除 O1/O2 观察项外无残留缺口。

## 九、滚动复审（第 3 次，同日 2026-12-31）

- **触发**：第 3 次「必治」，处于 `a30548f` 之后；代码/文档基线与前两次相同。
- **证据刷新**：verify 全绿；e2e 全 mode（含 theme japan）rc=0；台账恢复一致（238 行）；空壳零残留。
- **口径排查**：主库全文已无 `{md,html}` 旧口径；G1/G2/G3 均确认闭环。
- **新增观察项 O3【低·并发边界】**：`.worktrees/japan-align-all`（分支 `japan-align-all-2026-12`，未合并 main）仍含旧口径；不影响主库门禁与产物，留待该分支对齐 main 时收敛，本会话不代为改动。
- **结论**：主库除 O1/O2/O3 观察项外无缺口；连续两轮滚动复审未再发现新的实质缺口。
