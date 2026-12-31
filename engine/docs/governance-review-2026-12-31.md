# 平台治理评审报告（2026-12-31 · 必治闭环）

## 0. 评估口径

- **方案侧**：`AGENTS.md`（硬约束）＋ `engine/docs/rebuild-blueprint.md`（v3.2 唯一设计基线）＋ `design-rationale.md`。
- **执行侧**：`engine/**`、`themes/**`、`content/**`、`data/{raw,processed}`、`engine/run_log/**`、git 历史。
- **本次重点**：对 2026-12-30 以来的三批变更（来源引用统一、汇总页组织栏、独立性收口）做闭环审计，并自动修复到完成。
- **证据分级**：已核验 / 部分核验 / 推断 / 待核实。
- **工作区**：分支 `main`，开评时 HEAD `1a0aa88` 且工作区干净；执行期改动见 §8。

## 1. 总体结论

**底座全绿，本轮修复真实落地**：`python -m engine verify` 修复前后均 EXIT 0；e2e 全 mode（含此前漏跑的 `gap`）退出码均 0；台账备份→恢复 sha256 两侧一致。十维度主体「已核验」，发现 3 项 P1（冲突声明校验未接生产链路、G1 禁用域缺失、汇总页陈旧且无门禁）、3 项 P2（文档口径漂移、特性地图漏项、骨架锚缺失）、1 项 P3（遗留发布物逃逸引用门禁），均已处置或显式登记。

## 2. 运行证据（本次实测）

### 2.1 聚合门禁

```
python -m engine verify   → EXIT 0
[OK 已是最新（23 国家 / 2 行业 / 26 报告）] summary            汇总页生成一致性
[OK 审计 23 份（另有 4 份无渲染标记产物不纳入本门禁…）] reference_links  来源引用链接完整性
[OK 复验 44 个 run] run_products       运行产物跨契约复验
[OK 薄弱项合计 181…真无据 0] evidence_audit     证据强度对抗审计
[OK 扫描内容层 61 份＋归档 42 份] independence       发布物外部独立性
== 全部通过 ==
```

### 2.2 端到端驱动（退出码均 0）

| mode | 判据要点 |
|---|---|
| doctor | gates exit=0；脏文件数=1（临时文件，非门禁失败） |
| happy | 八阶段全 accepted；publish.synthesized=true |
| resume | 八阶段全 skipped；stopped_at=None |
| tamper | verify 与直接下游 analyze 重跑，其余复用 |
| lineage | 上游变更触发血缘重跑，回执指纹同步刷新 |
| crash | 畸形产物 → failed，状态与证据齐全 |
| block | 停在 verify；含禁用域、定级不符与 `weo_gdp_growth[yoy] 平级不可分…转人工` |
| **gap** | **四子场景 PASS**：签发 / 获批放行 / 未批拦截 / 越域拦截 |
| theme japan | 八阶段全 accepted，零代码接入 |
| cleanup | 删除 23＋12 个演示文件（两段累计） |

### 2.3 台账完整性

跑前备份 `engine/run_log/ledger.jsonl` → 全 mode（含 gap）跑完覆盖恢复 → `sha256sum` 三处一致（`e8732e72…a9e66`）。**演示事件未留存库内。**

### 2.4 修复后的新增机器判据

- `runner.self_test` D6：C1 命中 `example-gossip.com`（禁用域）→ G1 拦下（已核验）。
- `runner.self_test` D7：C4.conflicts 声明 `rule_version` 篡改 → G2 报「规则版本过期」（已核验）。
- `verify` 新增 `summary` 项：`content/index.html` 与生成器扫描不一致即 FAIL（已核验，修复前实为 FAIL）。

## 3. 十维度结论

| 维度 | 状态 | 依据 |
|---|---|---|
| 契约 C0–C8 | 已核验 | `contracts.py` schema 齐；`conflict_declaration_problems` 已接进 runner/verify（`runner.py:158-161`、`verify.py:108`） |
| 阶段门 G1–G5 | 已核验 | G1 补齐禁用域（`runner.py:151-158`）；G2 三类拦截齐（禁用域／定级／平级冲突）＋conflicts 声明校验 |
| 定级规则 | 已核验 | `recompute_level` 唯一裁决；封顶与独立性不变量正确 |
| 引用与呈现 | 部分核验 | 20/21 日本报告合规；logistics 遗留件登记豁免（§6-5） |
| 来源政策 | 已核验 | `policy.resolve_domain` 四序唯一裁决；`check_items` 现被采集结构校验与 G1 复用 |
| CrewAI 约束 | 已核验 | `roles.py` 恰七单元、无 `llm=`；`crew.py` sequential、前置 `require_llm()` |
| LLM 通道 | 已核验 | `llm_gate` 硬门禁在；仅验宿主 marker 属接受边界 |
| 验证资产 | 部分核验 | e2e 全 mode（含 gap）PASS；theme/cleanup 判据偏弱（已知坑，接受边界） |
| 主题零代码 | 已核验 | `policy.py` 以 `glob("*/profile.json")` 遍历；三主题 profile 同构 |
| 内容层与数据 | 已核验 | §14 路径规范与单份制生效；汇总页已接门禁；文档口径已对齐 |

## 4. 缺口清单与处置

| 编号 | 现象（证据） | 处置 | 状态 |
|---|---|---|---|
| P1-1 | `conflict_declaration_problems` 未接生产链路：`runner.py:158-160` G2 未传 conflicts、`verify.py:105-111` payload 缺该键 | 两处补 `conflicts=`；`runner.self_test` 增 D7 篡改拦截 | 已核验关闭 |
| P1-2 | G1 未判禁用域（`gates.py:48-63` 不查 policy；C2 无 domain 字段） | runner G1 分支用 `policy.check_items(C1.items)` 补判；self_test 增 D6 | 已核验关闭 |
| P1-3 | `content/index.html` 陈旧（含 2 个已删条目，count 23 vs 21）且 verify 无该项 | `build_summary.check()` 抽出并接入 verify（`summary` 项）；重跑生成器 | 已核验关闭 |
| P2-1 | `region-industry-matrix.md:111` 称「84 份 md+html＋EXTERNAL_REFERENCE.md」与现状不符 | 更新为 21 份 HTML-only ＋ README，md 仅 runtime 留档 | 已核验关闭 |
| P2-2 | `features/README.md` 缺 source-links、gap-driven-retrieval；lineage/crash 无映射 | 补 2 行并扩 incremental-resume 行 mode | 已核验关闭 |
| P2-3 | `report_structures.yaml` 仅 japan，违 §5.3「逐主题登记」 | 新建 economy（据发布产物）与 technology（据 `tech-2026-12` C6）两锚 | 已核验关闭 |
| P3-1 | logistics html 无 `engine-render`／上标，逃逸引用门禁；源 run（`clm-lg-*`）全仓未留存 | 登记于 `verification/SKILL.md` 接受边界第 5 条；`reference_links` 显式计数公开 | 部分核验（登记关闭；重渲待源 run） |
| P3-2 | `drive_e2e cleanup` 恒返 0 不断言；theme mode 仅断言终态 | 未改，维持已知坑登记 | 接受边界 |

## 5. 蓝图自身可疑处

1. **§7 G1 条件「无禁用源命中」缺少数据载体**：C2 Candidate 无 `domain` 字段，条件只能通过回查 C1 实现——本轮已按此落地（`runner.py` G1 读 C1＋policy）。建议后续在 §7 注明「G1 禁用域经 C1.domain 判定」。
2. **§14 `.{md,html}` 配对与日本区 HTML-only 冲突**：日本区 README 已声明例外，`content_render` 对无 md 配对 SKIP；建议在 §14 增补「HTML-first 主题的例外须在该目录 README 显式声明」条款（架构变更，待确认）。
3. **`engine/templates/baseline.md` 不在 §5.3 五类类型内**：economy/technology 基线以其为模板；`report_structures.yaml` 已按事实登记，建议 §5.3 补「baseline」类型或注明归属。
4. **§12.1 为摘要式列举**：已注明全量以实测输出为准，无实质冲突。

## 6. 接受边界（显式保留，非欠账）

沿用 `engine/verification/SKILL.md` 第 1–4 条（提示词层、未持久化冲突不放大、未留存 C4 的旧产物图例不臆造、语义等价冲突不自动判），本轮新增第 5 条：**无渲染标记的遗留发布物**（logistics；源 run 未留存，不臆造改造，由门禁计数公开）。

## 7. 待核实

- logistics 的源 run（`jp-logi-align-2026-12`）与 economy baseline 的 run（`verify-economy` 为空）均未留存；若日后找回，可按留存 C4/C6 重渲并复核骨架锚。
- `_conflict_score` 使用原始 `independent_count`（未按 `source_count` 封顶），与 `recompute_level` 的封顶口径是否需统一，属规则细节，未发现误判实例。

## 8. 本轮变更清单

| 路径 | 动作 |
|---|---|
| `engine/scheduler/runner.py` | G2 传 conflicts；G1 增禁用域判定；self_test 增 D6/D7 |
| `engine/verify.py` | 复验 payload 加 conflicts；新增 `summary` 门禁；`reference_links` 计数公开 |
| `engine/tools/build_summary.py` | 抽出 `check()` 供门禁复用 |
| `content/index.html` | 重跑生成器刷新（21 份） |
| `engine/docs/region-industry-matrix.md` | §8 口径更新 |
| `engine/verification/features/README.md` | 补 2 特性与 mode 映射 |
| `engine/verification/SKILL.md` | 接受边界新增第 5 条 |
| `themes/economy/report_structures.yaml`、`themes/technology/report_structures.yaml` | 新建 |
| `engine/docs/governance-review-2026-12-31.md` | 本报告 |

## 9. 收尾判定

**本会话不可安全关闭。**

1. 本会话改动已全部提交并推送到远端：**否**——上述 9 项仍在工作区（7 改 2 新），未暂存/未提交。
2. 工作区无任何本会话未提交/未暂存残留：**否**——同上（临时文件已清理，见下）。
3. 并发会话改动与数据完整未受影响：**是**——`data/**`、`content/**`（除 index.html 刷新）、`engine/templates/**` 未被本会话改写；台账 sha256 全程一致；HEAD 仍为 `1a0aa88`，与 `origin/main` 相同。

提交与推送另需确认，归并列的 **必清**；本报告不做提交。

---

*本报告只新建治理文档；修复项均在本仓库既有门禁框架内，未改数据层与内容层语义、未 force-push。*
