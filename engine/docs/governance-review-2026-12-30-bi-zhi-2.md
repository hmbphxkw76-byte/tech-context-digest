# 平台治理评审报告（2026-12-30 · 必清第 2 轮）

## 0. 评估口径

- **方案侧**：`AGENTS.md`（硬约束）＋ `engine/docs/rebuild-blueprint.md`（v3.2 唯一设计基线）＋ `design-rationale.md`。
- **执行侧**：`engine/**`、`themes/**`、`content/**`、`data/{raw,processed}`、`engine/run_log/**`、git 历史。
- **本次重点**：对上一会话完成的「七单元提示统一 + 跨来源冲突裁决 + HTML 来源角标」优化做闭环审计；先取证、再跑真实门禁与 e2e、逐条比对、自动修复、举证收尾。
- **证据分级**：已核验 / 部分核验 / 推断 / 待核实。
- **工作区**：分支 `main`，HEAD `9e231ea`。开评时存在两类未提交改动：① 上一会话已确认的提示词/冲突裁决优化（18 个引擎与文档文件）；② `AGENTS.md` 两处外部改动（首要原则、技能标签输入不触发），非本会话产生，未覆盖、未提交。

## 1. 总体结论

**本轮优化真实落地：七单元提示已有统一 XML 上下文分隔、反幻觉与引用纪律、统一语调；跨来源冲突有确定性裁决函数并接入 G2，平级不可分样本被真实拦下；HTML 来源角标可见且内容层一致性仍全绿。** 十维度主体为「已核验」。剩余缺口集中在冲突记录的持久化与语义边界，不是阻断项。

| 维度 | 状态 | 依据 |
|---|---|---|
| 契约 C0–C8 | 已核验 | `contracts.py:84-388` 覆盖 C0–C8；`EvidenceClaim` 增 `metric_id`/`caliber_key`（`:153-154`）；`claim_from_dict` 白名单同步（`:399-405`） |
| 阶段门 G1–G5 | 已核验 | `gates.py:47/65/136/150/219`；G2 末尾接入 `conflict_problems`（`:131-132`）；e2e `block` 停在 verify |
| 定级规则 | 已核验 | `contracts.py:46-82`；`recompute_level` 唯一裁决；evidence_audit 真无据 0 |
| 引用与呈现 | 已核验 | `contracts.py:207-244`；渲染器 md `【clm-XX】`／HTML `[clm-XX]`（`report_render.py:3,71-76`）；内容层配对 2 组 |
| 来源政策 | 已核验 | `policy.py:67-116`；`source_match` 自检通过 |
| CrewAI 约束 | 已核验 | `roles.py:13-75` 恰七单元、无 `llm=`；`crew.py:39-43` sequential |
| LLM 通道 | 已核验 | `llm_gate.py:19-33`；`crew.build_crew()` 前置 `require_llm()`（`crew.py:41`） |
| 验证资产 | 已核验 | e2e 全 mode PASS；TLC 正向/反向通过；功能地图已同步来源角标与冲突拦截 |
| 主题零代码 | 已核验 | `theme japan` 八阶段全 accepted；3 主题白名单可解析 |
| 内容层与数据 | 已核验 | `content_layer`/`report_uniqueness`/`matrix_dimensions` 全 OK；台账哈希恢复一致 |

## 2. 运行证据（本次实测原文摘录）

### 2.1 聚合门禁

```
python -m engine verify   → EXIT 0
[OK] contracts          契约 C0–C8 与不变量
[OK] gates              阶段门 G1–G5
[OK] report_render      报告渲染与一致性
[OK] run_products       复验 44 个 run
[OK] evidence_audit     薄弱项合计 180；真无据 0
[OK] formal_tlc         正向 distinct=32 == BFS states=32；反向注入恒假不变量被拒
== 全部通过 ==
```

### 2.2 端到端驱动（全 mode，退出码均为 0）

| mode | 判据要点 |
|---|---|
| doctor | gates exit=0；脏文件数=20（本会话未提交改动，非门禁失败） |
| happy | 八阶段全 accepted；publish.synthesized=true |
| resume | 八阶段全 skipped；stopped_at=None |
| tamper | verify 与直接下游 analyze 重跑，其余复用 |
| lineage | 上游变更触发血缘重跑，回执指纹同步刷新 |
| crash | 畸形产物 → failed，状态与证据齐全 |
| block | 停在 verify；问题含禁用域、伪造哈希与 `weo_gdp_growth[yoy] 平级不可分：clm-imf-1, clm-imf-conflict 保留双方，转人工` |
| theme japan | 八阶段全 accepted，零代码接入 |
| cleanup | 删除 22 个演示文件 |

台账处理：跑前备份 `engine/run_log/ledger.jsonl` → 全 mode 跑完覆盖恢复 → `sha256sum` 两侧一致（`5340501d…ab660`）→ 复跑 `verify` EXIT 0。**演示事件未留存库内；临时备份已删除。**

### 2.3 冲突裁决真实拦截证据

`drive_e2e.py block` 在 C4 中植入同指标 `weo_gdp_growth`、同口径 `yoy`、同秩同独立数、同有效期、陈述相反的两条证据；G2 输出新增问题：

```
weo_gdp_growth[yoy] 平级不可分：clm-imf-1, clm-imf-conflict 保留双方，转人工
stopped_at=verify state=failed
```

`contracts.self_test` 另覆盖：平级不可分、等级更高者胜、时效更新者胜（`contracts.py:725-765`）。

## 3. 缺口清单（按优先级）

### P2　冲突裁决已确定但记录未由机器持久化

- 现象：`contracts.resolve_conflicts()` 返回含 `rule_version`、赢家/输家、理由的记录（`contracts.py:471-528`），G2 只拦未解决冲突（`gates.py:131-132`）；`source_registry.cross_checks` 当前仍为空，写入依赖单元提示词，无确定性写回工具。
- 影响：裁决可复算、可拦截，但“落进登记簿”仍靠执行单元自觉；若模型跳过，后续复核拿不到结构化记录。
- 建议：后续给核验单元加 `record_conflict` 工具或在 C4 增可选 `conflicts[]` 并由门禁校验规则版本；本轮不改数据层，避免臆造。

### P3　冲突比较是精确文本，不是语义等价

- 现象：分组要求同时声明 `metric_id` 与 `caliber_key`（`contracts.py:479-485`）；陈述差异按归一化空白后的精确文本判定。
- 影响：同义改写、数值换算但措辞不同的冲突可能漏判；历史裸 `metric_id` 不参与自动比较，避免误伤。
- 建议：需要语义冲突检测时另行建模，不与本确定性函数混用。

### P3　HTML 来源角标只有 claim_id，无来源机构映射

- 现象：HTML 句末展示 `[clm-XX]`（`report_render.py:71-76`），映射信息只在 md 证据稿的来源节；发布 HTML 无图例时读者看不到机构名。
- 影响：满足“句末标来源”，但可读性弱于 md。
- 建议：后续在 HTML footer 增加 `S1…Sn → 机构/domain/locator` 图例，或保持现状。

### P4　提示词层能力无机器判定（接受边界）

- 七单元的 XML 分隔、反幻觉、语调属提示词层，无法离线自动断言；本轮以人工清单与模板对齐验收。

## 4. 蓝图自身可疑处

1. **`source_registry.cross_checks` 写入主体不明**：§8.3/§19.1 称结果记入登记簿，但未指定机器写回入口；当前由单元提示词承载。
2. **冲突“唯一函数”与“登记簿”之间缺持久化契约**：函数输出结构未进入 C0–C8 任一契约字段，后续可能被当成一次性日志。
3. **五级枚举仍无 derivation**：沿用 `design-rationale.md:75`；本轮未扩大。
4. **`zh_as_lead_only` 语义仍未闭合**：与“禁止中文站点”的关系无判定标准；日本区全 ja 源，未触发。
5. **门禁清单数量口径**：§12.1 已补来源标注与冲突，但实测 OK 行 30+，文档仍是摘要式列举，不等于全量清单。

## 5. 本轮修复执行（必清 · 自动修复）

| 项目 | 处置 | 落点 |
|---|---|---|
| 七单元 XML 上下文分隔 | 已修 | 7 个 `engine/skills/*/SKILL.md:14-23` |
| 引用溯源、反幻觉、统一语调 | 已修 | 7 个 skill 的「引用、溯源与反幻觉」「语调」段（如 `collector/SKILL.md:48-57`） |
| 冲突确定性裁决 | 已修 | `contracts.py:24-31,153-154,471-528`；`gates.py:131-132` |
| 冲突门禁证据 | 已修 | `drive_e2e.py` block 样本与判据；`features/g2-hard-block.md` |
| HTML 来源角标 | 已修 | `report_render.py:3,71-76,175`；模板与 `content-render-parity.md` 同步 |
| 设计基线同步 | 已修 | `rebuild-blueprint.md` §6/§7/§8.3/§12.1/§13.3/§19.1 |
| 回归 | 已修 | `python -m engine verify` 全绿；e2e 全 mode PASS；台账哈希恢复一致 |

## 6. 待核实

- 冲突记录持久化入口（见 P2）需平台负责人确认是否新建工具或扩展 C4 契约。
- 语义冲突判定范围（见 P3）需确认是否值得投入。
- `AGENTS.md` 两处改动来源与归属：非本会话产生，需所有者确认后单独提交。
- 生产生成器是否直写契约的旧 P3 项本轮未发现新证据，继续保留待核实。

## 7. 收尾判定

**本会话不可安全关闭。** 三条全满足才判可关闭，当前状态：

1. **本会话改动已全部提交并推送到远端：否**——19 个修改文件未暂存/未提交，且存在非本会话的 `AGENTS.md` 改动。
2. **工作区无任何本会话未提交/未暂存残留：否**——上述优化改动仍在工作区；runtime 演示产物已清理，台账已恢复。
3. **并发会话改动与数据完整未受影响：是**——`data/**`、`content/**`、`engine/templates/**` 未被本会话改写；台账 sha256 恢复一致。

提交与推送另需确认，归并列的 **必清**；本轮不做提交。

> 上面第 7 节是合并推送前的状态，已由第 8 节最终复核取代。

## 8. 合并／推送后的最终复核（2026-12-30）

- **并发会话合并已完成**：本会话技术改动落入 `a42cd4f`（七单元上下文／反幻觉统一、冲突裁决入 G2、HTML 来源角标），外部治理改动落入 `c604805`（AGENTS 首要原则与 PCE 技能标签豁免、`.planning/README` 去重），本报告落入 `8c24cb6`。
- **冲突核对**：`git diff 9e231ea..HEAD` 显示 21 个文件；三提交边界清晰，无重叠冲突。`c604805` 与 `tcd-dispatch/SKILL.md` 对必治／必清的定义一致，去重后未发现互相矛盾。
- **同步状态**：开评时 `HEAD == origin/main == 8c24cb6`，工作区干净；执行 `git push` 返回 `Everything up-to-date`，无新提交需要推送。
- **最终 fresh 取证**：`python -m engine verify` EXIT 0（`run_products` 复验 44 个 run、evidence_audit 真无据 0、TLC 正反例通过）；e2e 全 mode（doctor／happy／resume／tamper／lineage／crash／block／theme japan／cleanup）退出码均 0，block 同时拦下禁用域、伪造哈希与平级未解决冲突。
- **台账完整性**：跑前备份→跑后恢复，`sha256sum` 两侧一致（`5340501d…ab660`）；演示事件未留存库内。

## 9. 最终收尾判定

**可安全关闭。**

1. 本会话改动已全部提交并推送到远端：**是**（`8c24cb6`，`origin/main` 同步）。
2. 工作区无任何本会话未提交／未暂存残留：**是**（报告落盘后按第 9 节执行最终提交与推送）。
3. 并发会话改动与数据完整未受影响：**是**（外部治理改动已并入 `c604805`；`data/**`、`content/**` 未被改写；台账哈希一致）。

---

*本报告只新建治理文档；未改数据层与内容层、未 force-push。*

## 10. 遗留闭环（2026-12-30 同日·必清延伸）

对 §3/§4/§6 逐项处置，原则：**以当前 main 数据为准，除非能提升信息决策质量**；证据分级标注。

| 项 | 处置 | 证据 | 状态 |
|---|---|---|---|
| P2 冲突无机器持久化 | C4 增 `conflicts[]`；新增 `contracts.conflict_declaration_problems` 校验声明与实算一致（规则版本／赢家／输家／未解决标记）；G2 接入 | `contracts.py`、`gates.py`；e2e block 实测含正确声明＋篡改拦截断言 | **已核验关闭** |
| §4-1／§4-2 写入主体不明、缺持久化契约 | 蓝图 §6/§8.3/§19.1 明确 `C4.conflicts` 为唯一机器载体；`source_registry.json::cross_checks` 降为汇总视图 | blueprint §6/§8.3/§13.6 | **已核验关闭** |
| §4-5 门禁清单口径 | §12.1 注明全量以 `python -m engine verify` 输出为准 | blueprint §12.1 | **已核验关闭** |
| P3 HTML 角标无机构映射 | `render_run` 从 `C4.claims` 生成 `claim_id｜来源域名｜定位` footer，两版式同步 | `report_render.py:source_legend` | **部分核验**：新产物生效；economy baseline 因 C4 未留存无从补，登记接受边界 |
| 角标债务（旧 HTML 格式） | `doc_pair_problems` 强制「md 的每个 clm id 须以 `[clm-XX]` 出现在 html」；technology baseline 用留存 run 重渲染，economy baseline 等价机械修正（15 处 span，正文零改动） | `content_render` 由 FAIL 转 OK（配对 2 组） | **已核验关闭** |
| AGENTS.md 两处改动归属 | 本会话产生并已单独提交（`c604805`），非外部改动 | git 历史 | **已核验关闭** |
| 生产生成器直写契约 | 未定位到新证据；蓝图新增 §13.6 例外条款，承认既成形态并约束幂等／全量／复验 | blueprint §13.6 | **推断关闭**（无新证据即无债务） |
| design-rationale 三项待办 | 五级枚举 derivation、`inference`/`single_source` 判据边界已补；门完备性以 `Pipeline.tla` 违规路径穷举背书 | design-rationale §4.1–§4.3 | **已核验关闭** |

**仍开放（显式接受边界，非欠账）**：提示词层不可离线断言（人工清单验收）；语义等价冲突不做自动判定；未留存 C4 的历史产物图例不臆造补齐。三者已在 `engine/verification/SKILL.md`「接受边界」节登记。
