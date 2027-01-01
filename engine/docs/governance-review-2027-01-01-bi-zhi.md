# 平台治理评审报告（2027-01-01 · 必治闭环）

## 一、评估口径

- **基线**：`AGENTS.md` 硬约束 ＋ `engine/docs/rebuild-blueprint.md` v3.2（`contracts.SCHEMA_VERSION=3.2`）＋ `engine/docs/design-rationale.md` ＋ `engine/docs/engineering-runbook.md`。
- **方法**：`.planning/skills/platform-governance/` 五步法（取证只读 → 真实门禁与 e2e → 十维度逐条比对 → 四级分级 → 落盘交叉校验），由 `.planning/skills/tcd-dispatch/` 闭环模式串行接管（审计 → 优化 → 举证 → 收尾）。
- **时点状态**：`HEAD=d195ce4`（`feat(regions): 迪拜房地产报告升级 real-estate-investment 类型`）。**存在并发会话**：另一会话正在产 Japan 进学报告（run `f9b850017687801b`、新增 5 份 `data/raw/japan/2026-12/*.html`、改 `content/index.html`／`themes/japan/report_structures.yaml`／`content/regions/japan/README.md`）。本次评审全程只读，未触碰其路径（见 P3-2）。
- **取证范围**：`engine/{skills,tools,scheduler,agents,verification,docs}/`、`themes/`、`content/**`、`data/{raw,processed}`、`engine/run_log/`、`.github/workflows/ci.yml`；关键结论均主线程复核。
- **环境基线差异（重要）**：本机为**冷启动工作区**——`runtime/` 不存在（`.gitignore:53` 忽略），`crewai` 未安装。故起飞前 `verify` 退出码 1，与「底座不绿」有关，需分清「环境缺装」与「代码缺陷」（见 P1-1／P1-2／P4）。

## 二、运行证据（原文摘录）

### 2.1 起飞前 `python -m engine verify`（冷启动，rc=1）

```
FileNotFoundError: [WinError 3] 系统找不到指定的路径。:
 'D:\文档\GitHub\tech-context-digest\runtime\agent'
  File "engine\verify.py", line 392, in check_evidence_audit
    for base in sorted(ea.RUNS_DIR.iterdir()):
```

同一次运行另有（安装前快照）：`[FAIL 缺少 tla2tools.jar…] formal_tlc`、`[FAIL ModuleNotFoundError: No module named 'crewai'] agents／crew`。

### 2.2 依赖补齐（环境动作，非代码改动）

- `pip install -r requirements.txt -i https://pypi.tuna.tsinghua.edu.cn/simple` → `crewai-1.15.55` 装成，`agents`／`crew` 转 `[OK]`（`requirements.txt:3` 本已声明）。

### 2.3 端到端驱动（`engine/verification/scripts/drive_e2e.py`，合成样本）

```
doctor rc=0（gates exit=0）
happy rc=0 ｜ resume rc=0 ｜ tamper rc=0 ｜ lineage rc=0 ｜ crash rc=0 ｜ block rc=0
theme economy rc=0 ｜ theme japan rc=0 ｜ theme technology rc=0（八阶段全 accepted）
gap rc=0（签发／获批放行／未批拦截／越域拦截 PASS）
gap 后复跑 verify：rc=1，[FAIL 复验 5 个 run；verify-e2e/1 G2：clm-imf-1 的来源域 worldbank.org
  超出工单 economy:...#e2e 的定向范围 ['imf.org']] run_products  ← 复验在起作用
cleanup：删除 45 个演示文件（verify-*）；台账覆盖恢复 90,345 字节
```

台账链连续性核验：`seq 1..284 连续无缺号`（含并发会话 run 的 282–284）。

### 2.4 收尾前 `python -m engine verify`（rc=1，仅 1 项 FAIL）

```
[FAIL AssertionError: jar 哈希与官方锁定值不符] formal_tlc  TLC 形式化背书（正/反两例）
== 存在失败 ==
（其余全部 OK：contracts／gates／snapshots／report_render／reference_links 审计 41 份／run_products 复验 1 个 run／evidence_audit 薄弱项 7 真无据 0／independence 扫描 80 份）
```

### 2.5 TLC 工具链不可复现（P1-2 实证）

```
$ python -m engine.verification.tlc fetch
[..] 下载 https://github.com/tlaplus/tlaplus/releases/latest/download/tla2tools.jar
下载内容哈希 31fe0a81bb10c68f42b1a3fbfb9b3134122e866bfe6191869291b4d41a55191c 与官方锁定值不符，拒绝落位

GitHub API（2027-01-01 查）：latest tag=v1.8.0「The Clarke release」，published_at=2026-12-31T14:54:24Z
上一稳定版 v1.7.4（2024-08-05）；rolling 现与 v1.8.0 同字节（4,516,775B / 31fe0a81…）
旧锁定值 660e7b33…c8 已无任何官方现售 asset 命中（v1.7.4=936a2620…、rolling/v1.8.0=31fe0a81…）
```

以 v1.8.0 jar 实跑（未改码，直接调 `tlc.check`／`negative_probe`）：

```
[OK] positive distinct=32 bfs=32 generated=49
[OK] negative probe intercepted（注入恒假不变量被 TLC 拒绝）
```

## 三、十维度比对（声明 vs 实现）

| 维度 | 结论 | 证据 |
|---|---|---|
| 契约 C0–C8 | **已核验**：dataclass 与不变量齐备；C3「不设契约类」已订正（BP §6） | 沿用 2026-12-31 结论，本次复核未回归 |
| 阶段门 G1–G5 | **已核验**：`block`／`gap` 反向断言通过，未过即停 | e2e rc=0 |
| 定级规则 | **已核验**：自报≠重算即失败（`block` 命中） | e2e block |
| 引用与呈现 | **已核验**：`reference_links` 审计 41 份（4 份按设计豁免） | verify 输出 |
| 来源政策 | **已核验**：禁用域／conflicts 实测生效（`gap` 越域拦截、`block` 平级冲突） | e2e gap/block |
| CrewAI 约束 | **已核验**：装回 crewai 后 `agents`／`crew` 装配自检 OK，无 `llm=` 注入 | verify 输出 |
| LLM 通道 | **部分核验**：判据仅环境变量存在性（沿用登记薄弱项，未改码） | llm_gate.py:12,22 |
| 验证资产 | **部分核验**：drive_e2e 全 mode rc=0；**新增 snapshots 进程内缓存无回归测试** | 见 P3-1 |
| 主题零代码 | **部分核验**：三主题 theme mode 全 accepted；新类型 `real-estate-investment` 未进 e2e 覆盖 | 见 P2-1 |
| 内容层与数据 | **部分核验**：§14 路径／报告唯一性 OK；**蓝图类型清单未同步新类型** | 见 P2-1 |

## 四、缺口清单（按优先级）

### P1-1 · 高｜冷启动（无 `runtime/`）时聚合门禁崩溃，退出码 1 【已核验·实证】

- **现象**：`runtime/` 被忽略（`.gitignore:52-53`），全新检出后 `python -m engine verify` 在 `check_evidence_audit` 抛 `FileNotFoundError`，`run_all` 未捕获 → rc=1，**不是门禁判定而是异常**（§2.1）。
- **根因**：`engine/verify.py:392` 直接 `ea.RUNS_DIR.iterdir()`；对照 `verify.py:73-75` `run_dirs()` 已有 `if base.exists() else []` 守卫——同一文件内两种口径，后者是既有约定。
- **影响**：`AGENTS.md` 规定「交付前必过 verify」、起飞前检查以 verify 为准；冷启动环境无法给出可信判据，且「存在失败」与「崩了」不可区分。
- **修复**：`check_evidence_audit` 复用同一存在性守卫，缺失时返回 `SKIP`（与 `check_run_products` 的「运行期目录为空（runtime 不入库）」口径一致）；建议抽出共用的 run 枚举，避免第三处再漂移。

### P1-2 · 高｜`tlc fetch` 不可复现：可变 `latest` URL ＋ 上游发版 → CI 与冷启动 provisioning 全红 【已核验·实证】

- **现象**：`fetch` 报哈希不符并拒绝落位（§2.5）；`ci.yml:37` 该步骤会 `SystemExit`，`ci.yml:40` 的 `verify` 随即失败——**main 分支 CI 当前为红**。
- **根因**：`engine/verification/tlc.py:29-30` 用 `/releases/latest/download/`（**可变**），而 `KNOWN_SHA256`（tlc.py:32）锁定于 2026-12-29 的字节；上游 v1.8.0 于 2026-12-31 发布后 `latest` 指向改变，锁定值成孤儿（§2.5 三个候选 asset 均不匹配）。
- **规范矛盾**：`engineering-runbook.md:30` 明确写「官方源**固定 URL**」，实现并非固定——声明与实现不符。
- **影响**：任何新环境／CI 无法按 runbook §三「冷启动照做」完成 provisioning；`formal_tlc` 持续 FAIL，聚合门禁不可全绿。
- **修复**：URL 改**版本化** `.../download/v1.8.0/tla2tools.jar`，`KNOWN_SHA256` 更新为 `31fe0a81bb10c68f42b1a3fbfb9b3134122e866bfe6191869291b4d41a55191c`（v1.8.0，4,516,775B，正/反例已实证通过），注释补 provenance（tag／发布时间／探针结果）；同步订正 `engineering-runbook.md:64`「来源核验」行，并在 `decisions.tsv` 留痕（L4 决策留痕要求）。

### P2-1 · 中｜新报告类型 `real-estate-investment` 未回写蓝图 【已核验】

- **现象**：`engine/templates/real-estate-investment.md` 已投产（`themes/economy/report_structures.yaml` 注册，产出 `content/regions/uae/reports/2026-12-31-dubai-real-estate.html`，`report_uniqueness` OK）；但 `rebuild-blueprint.md` §5.3 类型表仍为 5 类（BP:160-169 无该类型），§14 目录注释仍写「五类骨架」（BP:410）。
- **违反**：AGENTS.md「新增表述须同步删除等量旧表述」；BP §5.3 自述「改模板 ＝ 改内容形态，属架构变更，须留痕并全量复验」。
- **修复**：§5.3 表补 `real-estate-investment` 行；§14 注释「五类」→「六类」并列全（含 `baseline.md` 口径）。

### P3-1 · 低｜`snapshots` 进程内缓存失效口径偏弱 【部分核验·推断】

- `engine/tools/snapshots.py:22-33,62-76,83-96`：索引按 `(相对路径, mtime_ns, size)`、正文按 `(mtime_ns, size)` 签名。同尺寸且 mtime 未变的内容替换不会触发失效；长驻进程（服务化）有陈旧风险。当前均为一次性 CLI 进程，**暂无实际误判实例**。
- **建议**：在 `verification/SKILL.md` 登记为已知边界；若日后长驻化再加内容哈希兜底。

### P3-2 · 中｜治理评审规程的「备份—覆盖」在台账并发下不安全 【已核验】

- `platform-governance-review.md:47` 要求「跑完用备份覆盖回去」。多会话并发时（本次即有一会话并行追加台账），整文件覆盖会吞掉他人并行写入的事件，与 AGENTS.md「共享热点 `ledger.jsonl` 用 `ledger_merge.py` 缝合、禁止整目录覆写」相悖。
- **本次侥幸未丢**：备份 90,345B（seq≤281）→ 覆盖恢复 → 并发会话在其后追加 seq 282–284，链连续（1..284）。若他人写入落在覆盖窗口内即造成事件丢失。
- **修复**：规程改为「先记录基准 `seq`／链尾哈希，跑完用 `ledger_merge` 缝合；仅在确认无并发时方可覆盖」，并写入 `platform-governance-review.md`。

### P4 · 环境事项（非代码缺陷）

- 本机运行时缺 `crewai==1.15.55`（`requirements.txt:3` 已声明），已用清华源装回；`agents`／`crew` 转 OK。提示：冷启动机器须先 `pip install -r requirements.txt` 再跑门禁。

## 五、蓝图自身可疑处（独立于实现）

- **B1**（=P2-1）：BP §5.3 与 §14 的类型清单未随新模板更新，属蓝图滞后于实现。
- **B2**（=P1-2）：runbook:30「官方源固定 URL」与 `tlc.py` 的可变 `latest` 实现不符。
- **B3**（=P1-2）：runbook:64 来源核验行仍持旧哈希与 `latest` 表述，须随锁定更新。
- 2026-12-31 报告的 B1–B9 历史疑点本次复核**均已闭合**，无回潮。

## 六、待核实项

1. `real-estate-investment` 是否正式列为第六类（决定 BP §5.3 补表范围，还是仅 themes 级锚点）——影响 P2-1 修法。
2. P3-1 取「登记已知边界」还是「加内容哈希兜底」——影响是否动 `snapshots.py`。
3. P3-2 规程修改是否只限 `platform-governance-review.md`（涉及审计技能本体，属架构性文档）。

## 七、分级统计

- **已核验**：P1-1、P1-2、P2-1、P3-2，及十维度中标注「已核验」项。
- **部分核验**：P3-1；十维度「LLM 通道」「验证资产」「主题零代码」「内容层与数据」。
- **推断**：P3-1 的实际影响面（无实例）。
- **待核实**：第六节 3 项。
- **环境事项**：P4（已处置，非缺陷）。

## 八、本次闭环处置记录（2027-01-01，经变更清单确认后执行）

| 项 | 处置 | 证据／落点 |
|---|---|---|
| F1 | **已修**：`verify.check_evidence_audit` 加 `RUNS_DIR.is_dir()` 守卫，缺失返回 SKIP | 探针实测：缺失路径→`('SKIP','运行期目录为空（runtime 不入库）')`；真实路径→`OK 薄弱项合计 7`（engine/verify.py:391-395） |
| F2 | **已修**：`OFFICIAL_URL` 改版本化 v1.8.0、`KNOWN_SHA256`→`31fe0a81…`、注释补 provenance；runbook §二「来源核验」行与决策留痕同步 | 清空 vendor 后 `tlc fetch` 端到端落位 rc=0（下载即锁定值）；`tlc doctor` OK；`tlc selftest` 正例 distinct=32==BFS 32、反例被拦；`verify` 的 `formal_tlc` 由 FAIL→OK |
| F3 | **已修**：BP §5.3 类型表补 `real-estate-investment` 行；§14 目录注释「五类」→「六类」并列全 | rebuild-blueprint.md:168、:410 |
| F4 | **已修**：审计规程改为「记录基准 seq／链尾哈希 + `ledger_merge` 缝合，禁止整文件覆盖」 | platform-governance-review.md:47 |
| F5 | **已登记**：快照缓存失效口径写入验证资产（不改码） | verification/SKILL.md「快照缓存失效口径」 |
| E1 | **已处置**：按 `requirements.txt` 用清华源装回 `crewai==1.15.55`（环境动作，非代码改动） | `agents`／`crew` 自检转 OK |
| 留痕 | `decisions.tsv` 追加 toolchain 升级行（L4 决策留痕） | decisions.tsv（2027-01-01T10:00:45Z） |

**收尾门禁**：`python -m engine verify` → **rc=0，全部通过**（含 `formal_tlc`、`evidence_audit`、`run_products`）；`drive_e2e doctor` rc=0。变更清单已于修复前展示并取得确认；提交与推送另走「必清」，不在本链内。
