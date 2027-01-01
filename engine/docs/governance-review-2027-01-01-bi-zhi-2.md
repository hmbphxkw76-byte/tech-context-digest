# 平台治理评审报告（2027-01-01 · 必治闭环 · 第 2 轮）

## 一、评估口径

- 方法本体：`engine/docs/agent-skills/platform-governance-review.md`（五步法）；分级：已核验／部分核验／推断／待核实。
- 本轮范围：① 第 1 轮修复（F1–F5）是否回归；② 并发会话新增产物（提交 `fc1aca9`，10 文件 +289/−2）是否符合蓝图与门禁；③ 门禁与台账本身的运行真实性。
- 取证方式：只读检查 + 真实门禁/e2e 运行 + 哈希与 seq 对账；不采信自述。

## 二、运行证据（原文摘录）

### 2.1 起飞前门禁（`tcd-dispatch` 第 0 步）

```
python -m engine verify → rc=0；无 FAIL/SKIP；末行「== 全部通过 ==」
git status --short → 空；HEAD=fc1aca9（feat(japan): 新增升学方向選択主题报告）
```

### 2.2 端到端驱动（`engine/verification/scripts/drive_e2e.py`，逐 mode 取真实退出码）

| mode | rc | mode | rc |
|---|---|---|---|
| doctor | 0 | crash | 0 |
| happy | 0 | block | 0 |
| resume | 0 | theme economy | 0 |
| tamper | 0 | theme japan | 0 |
| lineage | 0 | theme technology | 0 |
| gap | 0 | cleanup | 0 |

> 首轮 theme 三 mode 因 shell 变量含空格导致重定向失败（误报 rc=1），已用引号重跑修正；最终以本表为准。

### 2.3 台账并发安全复核（新规程首次实战）

- 跑 e2e 前备份 `engine/run_log/ledger.jsonl` 并记录基准：284 行、链尾 `seq=284`、尾哈希 `d0211ff1…`。
- 跑完比对：**前 284 行逐行一致**（无并发写入）；追加 `seq 285–291`，全部为本轮自测事件（`verify-e2e`/`verify-economy|japan|technology`）。
- 依 `AGENTS.md`「台账只做追加、不删改」，**保留**追加事件，不恢复备份；备份留在 `runtime/`（不入库）。

### 2.4 上轮修复回归复核

| 上轮项 | 复核点 | 结果 |
|---|---|---|
| F1 冷启动守卫 | `engine/verify.py:393-395` `RUNS_DIR.is_dir()` 判空返回 SKIP | 在 |
| F2 TLC 版本化 | `tlc.py:31` URL=`…/download/v1.8.0/tla2tools.jar`；`:35` 哈希 `31fe0a81…` | 在 |
| F3 蓝图回写 | §5.3 含 `real-estate-investment` 行；§14「六类骨架」 | 在 |
| F4 审计规程 | 「基准 seq＋`ledger_merge` 缝合」已写入本体（第 47 行段） | 在 |
| F5 缓存口径 | `verification/SKILL.md` 已登记快照缓存失效边界 | 在 |

### 2.5 并发会话新增产物核验（run `f9b850017687801b`）

- 契约 C0–C8 齐全；G5 先拦截一次（呈现句不在 C6 语料、决策件未上屏，seq 282）后修复，`RUN_ACCEPTED`（seq 283）＋`RECEIPT`（seq 284）——门禁不是橡皮章的实证。
- C4 七条 claim 的 `archive_hash` 全部可解析：5 份新快照（`edu-10..13`、`itech-12`）＋2 份既有（`itech-04`、`econf-07`）；定级 `official_verified`/`single_source` 与来源类型上限一致（`ipa.go.jp` 白名单 type=organization → single_source）。
- 证据强度审计（EA）：薄弱项 7（W3×5、W4×2、W2×1；真无据 0），属口径内计数，非硬失败。
- 结构形态：尾部指标卡／对照表／决策件与既有 `2026-12-30-decision-hub.html` 同构，属 presenter 固定舞台追加，非骨架增删。

## 三、十维度比对（本轮聚焦）

| 维度 | 结论 |
|---|---|
| 门禁真实性 | 全绿且经独立复算（2.1/2.2）；G5 拦截→修复→放行链路完整 |
| 证据可追溯 | 新 run 的 claim↔archive 全解析；台账哈希链连续（seq 1..291） |
| 文档一致性 | **发现缺口**：README 计数过期（F6）、类型清单与蓝图口径不一（F8）、注册表与发布物措辞不一（F7） |
| 术语规范 | **观察**：新发布物残留日式汉字（O1） |
| 并发安全 | 新规程（基准＋缝合）首次实战通过；台账无覆写 |
| 架构符合度 | 新主题登记于 `decision_hub` 变体，节序与必选节集合未变，符合 §5.3 |
| 数据完整 | 新增 5 份快照入库且被 claim 引用；`data/processed` 审计产物未越权改动 |
| 资产保护 | `content/**`、`data/**`、`ledger.jsonl`、模板均未被删改；变更经确认后执行 |
| 幂等可复用 | e2e/gap/cleanup 全 mode 可重复运行并复原 |
| 独立性 | 发布物外部独立性扫描 80 份通过（verify `independence` OK） |

## 四、缺口清单（第 2 轮）

### F6 · 中｜README 计数过期【已核验】

`content/regions/japan/README.md` L6 写「已发布 21 份 HTML（21 主题，更新日期 2026-12-30）」，实际 22 份、最新更新 2027-01-01；L3 同段已写 22，自相矛盾。

### F7 · 中｜变体骨架与发布物措辞不逐字一致【已核验】

`themes/japan/report_structures.yaml` 新增变体（`gradschool-selection`）骨架写「値不值」「两方向就业价值比较」，实际 C6/HTML 为「值不值」「两方向的价值比较」；蓝图 §7 要求 `C6.sections` 节序与必选节须与注册表逐字一致。另混入日式汉字（選択／資格／門槛）。

### F8 · 低｜README 类型括注与蓝图类型数口径不一【推断】

README L3 把「升学方向選択」与六类并列；蓝图 §5.3/§14 只有六个类型 id，该主题实为 `decision_hub` 的变体（YAML 如此登记），并列会误导为第七类。

### O1 · 观察｜新发布物残留日式汉字【已核验·局部】

标题/正文/表格残留「選択・門槛・讀数・値・升學・決策・進学」「二方向の定位対照」及标题分隔符「・」。已按确认做纯术语替换（不改语义、不动 refs），日式句式表达仍多，属文风事项。

### E2 · 观察｜新 run 证据薄弱项 7 条【已核验】

EA 计数内（W3 单源官方×5、W4 非官方类型×2、W2 锚点过短×1；真无据 0）。升级需补独立来源，属内容生产事项，不在本轮工程修复范围。

## 五、蓝图自身可疑处

- B4（低）：§7「节序与必选节须与之逐字一致」未区分「节序与必选节集合」和「标题字面措辞」；变体允许改写模块措辞（§5.3）时易生歧义。本轮以「注册表对齐实际发布物的简体中文字面」消解；建议后续把两个判定分列。

## 六、待核实项

- U1：`decision-hub` 类型下新增变体的做法是否应上升为独立类型（内容架构决策，人权）。
- U2：发布物正文日式句式是否纳入统一文风治理（内容生产决策，人权）。

## 七、分级统计

- 已核验：F6、F7、O1、E2、2.1–2.5 全部运行证据；
- 推断：F8；
- 待核实：U1、U2；
- 无「部分核验」遗留。

## 八、处置记录（经变更清单 1–4 确认后执行）

| # | 变更 | 结果 |
|---|---|---|
| 1 | `themes/japan/report_structures.yaml`：变体 usage/骨架简体化并对齐 C6 字面 | 完成 |
| 2 | `content/regions/japan/README.md`：L6 计数 22/2027-01-01；L3 类型括注改「六类＋升学方向选择变体」 | 完成 |
| 3 | 新发布物＋`content/index.html`（`build_summary.py` 重生成）：术语统一（選択→选择、門槛→门槛、讀数→读数、値→值、升學/進学→升学、決策→决策、の定位→定位、分隔符规范）；refs 与上标未动 | 完成 |
| 4 | 本报告落盘 | 完成 |
| — | 台账 `ledger.jsonl`：保留 e2e 追加 seq 285–291，未删改 | 完成 |
| 收尾 | `python -m engine verify` → **rc=0**（0 FAIL/SKIP；evidence_audit 薄弱项 7、真无据 0） | 通过 |

> 提交与推送另走「必清」，本报告不为提交动作。
