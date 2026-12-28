# 国际关系与外交 · 业务专属配置（business-config）

> **定位**：本文件是 `content/international/international-relations` 业务线的**单一业务事实源**：运行变量固定值、来源优先级实例化、术语口径、受众定位、信号阈值（K 系 / RL 系）、政策框架、仓库链接基址全部集中于此。周期提示词（基线 / 事件解读 / 年度台账）引用本文件，业务参数只在这里维护一份。
>
> **继承声明（四层体系）**：周期提示词 = [通用基座](../../../../engine/templates/prompt-generic-base.md) × [监测报告通用规范](../../../../engine/templates/monitoring-common-spec.md) × [类型模板（政策法规解读型 policy-analysis）](../../../../engine/templates/policy-analysis/) × 本文件。冲突时以周期提示词 ＞ 本文件 ＞ 类型模板 ＞ 通用基座 ＞ 通用规范。

---

## 一、运行变量固定值

```
{{REGION}}               = 全球（多国 / 多机制对照，非单一地区业务线）
{{TOPIC}}                = 国际关系与外交
{{TOPIC_EN}}             = International Relations & Diplomacy
{{REPORT_TYPE}}          = policy-analysis
{{CADENCE}}              = 事件触发单份解读 + 年度台账复盘
{{BASELINE_DATE}}        = 2026-12-28（读数时点；period=2026-12）
{{REGISTRY_PATH}}        = data/processed/international/international-relations/international_relations_ledger.md
{{REGISTRY_FORMAT}}      = md-ledger
{{SOURCE_REGISTRY_PATH}} = data/processed/international/international-relations/source_registry.json
{{BASELINE_REPORT_PATH}} = reports/2026-12_baseline_report.html
{{FRESHNESS_PRIORITY}}   = 官方原文 / 条约文本 > 官方声明 > 国际组织文件 > 媒体转述
{{SOURCE_LANGUAGE_RULE}} = 仅英文（严禁中文来源）
{{REPO_RAW_URL_BASE}}    = https://github.com/hmbphxkw76-byte/tech-context-digest/blob/main/content/international/international-relations
```

**各周期落盘规则**：

| 周期 | 输出路径 | 版本号 | 上期报告 |
|---|---|---|---|
| 基线 | `reports/{{YYYY-MM}}_baseline_report.html` | v1.0（首期固定） | 无 |
| 事件解读 | `reports/{{YYYY-MM-DD}}-<主题>.html` | vYYYY.MM.DD | 直接相关的已发布解读 / 基线 |
| 年度台账 | `reports/{{YEAR}}_annual.html` + 台账刷新 | vYYYY.MM.DD | 最近一期基线 / 事件解读 |

**输出格式**：md 源稿 + 同目录自包含 HTML（`python engine/tools/md2html.py`），HTML 须过 `lint_reports.py`。

---

## 二、受众定位

- **受众**：国际关系研究者、涉外事务与合规团队、政策分析者。
- **视角**：以官方声明、条约文本与多边机制文件为主线，做事件—机制—影响解读。
- **结论边界**：只给框架性说明与可核验信息，**不构成外交、法律或安全建议**；不预测他国政策意图，不引用匿名消息。

---

## 三、术语口径区分（表格与正文中不得混用）

- **外交关系级别 ≠ 外交承认**：建交 / 代办级 / 大使级 / 断交须逐条核对官方表述。
- **制裁 ≠ 出口管制 ≠ 投资限制**：法律工具与适用对象不同，分列。
- **条约签署 ≠ 批准 ≠ 生效**：三阶段分列，附各自日期。
- **国际组织成员 ≠ 观察员 ≠ 对话伙伴**：地位与权利不同。
- **停火 ≠ 和平协议 ≠ 终战宣言**：法律效力不同。
- **声明 ≠ 联合公报 ≠ 行动计划**：约束力不同。

---

## 四、来源优先级（通用基座第四节的实例化，冲突时报双份并标注）

① **官方一手**：联合国（Digital Library / Treaty Collection / UN News / 各机构发布）、各国外交部与政府（中国外交部、美国务院、英国 FCDO、日本外务省、韩国外交部、欧盟 EEAS）、东盟 / 非盟 / 阿盟等区域组织官方站
＞ ② **行业机构**：国际危机组织（ICG）、Chatham House、IISS、CFR（仅作分析线索，不替代官方）
＞ ③ **挂牌门户 / 数据库**：UN Treaty Collection、World Bank WDI、各国官方统计
＞ ④ **媒体转述**：Reuters、Bloomberg、AP、各国主流媒体（须标「需核实原文」）

**机构获取优先级 P0–P5**：

| 层级 | 渠道 | 使用规则 |
|---|---|---|
| P0 | 官方声明 / 条约文本 / 官方公报 | 唯一可直接采信层，标「已核验」 |
| P1 | 官方 PDF / 会议纪要 / 决议文本 | 记录文件号、发布日期、页码 |
| P2 | 国际组织数据库 | 用于条约与席位状态快照 |
| P3 | 英文媒体 | 只用于发现线索；数值与措辞标「需核实原文」 |
| P4 | 智库与行业机构 | 交叉验证方向；不替代 P0 |
| P5 | 官方条约集 / 法律文本 | 最终裁决条约状态与效力口径 |

**最小可替代集**：UN Digital Library + 当事国外交部原文；结论置信度降为「方向高、幅度中、时点低」。

---

## 五、信号规则阈值（K01–K08，ex-ante 预校准）

> 本项目自设（非官方），属阈值预校准；首次中期回测 2027-06，标注口径见 `engine/templates/decision-delivery-spec.md` 第六节。运行前以 `{{REGISTRY_PATH}}`「信号规则」表为准。

| 编号 | 监测对象 | 等级 | 绿灯 | 黄灯 | 预警红线 | 硬红线 | 升级条件 |
|---|---|---|---|---|---|---|---|
| K01 | 外交关系级别变动 | 一级 | 无变更 | 领导人表态 | 召回大使 / 降级 | 断交 | 官方原文即升级复核 |
| K02 | 制裁 / 出口管制 | 一级 | 无新增 | 名单扩充讨论 | 新增单边制裁 | 全面制裁 / 二级制裁 | 逐条核对法律文本 |
| K03 | 条约签署 / 退出 | 一级 | 无 | 谈判启动 | 签署待批准 | 批准生效或正式退出 | 并列条约文本条款 |
| K04 | 国际组织席位 / 投票 | 二级 | 正常 | 成员资格争议 | 暂停权利 | 退出组织 | 并列组织章程条款 |
| K05 | 使领馆与外交机构变动 | 二级 | 无变更 | 临时关闭 | 撤馆 | 大规模闭馆 | 影响公民服务即升级 |
| K06 | 重大峰会 / 联合声明 | 二级 | 例行 | 议题争议 | 无联合公报 | 公开分歧 | 仅作线索，不单独下结论 |
| K07 | 冲突 / 停火 | 一级 | 无升级 | 局部摩擦 | 全面冲突 | 停火破裂 | 并列多方口径，不采信单方 |
| K08 | 国际司法 / 仲裁裁决 | 三级 | 无 | 程序启动 | 临时措施 | 实体裁决 | 并列当事方回应 |

---

## 六、结构红线登记簿（RL-01–RL-05）

| 编号 | 监测对象 | 硬阈值 | 触发后动作 |
|---|---|---|---|
| RL-01 | 外交关系 | 断交或外交关系降级至代办级 | 重算双边合作与人员往来假设 |
| RL-02 | 制裁合规 | 全面制裁 / 二级制裁生效 | 重算贸易、金融与供应链合规边界 |
| RL-03 | 条约效力 | 正式退出已生效多边条约 | 重算相关权利义务与替代机制 |
| RL-04 | 冲突状态 | 全面冲突或停火破裂 | 重算人员安全与运营连续性 |
| RL-05 | 国际司法 | 不利实体裁决且无上诉救济 | 重算法律风险与合规应对 |

---

## 七、重大事件触发器

**事件触发（主节拍）**：

```
- 各国外交部声明 / 发言人表态 → 外交关系专题
- 制裁、出口管制、投资限制新规 → 制裁合规专题
- 条约签署 / 批准 / 退出 → 条约专题
- 国际组织峰会、决议、席位变动 → 多边机制专题
- 冲突升级 / 停火谈判 → 冲突专题（并列多方口径）
```

**年度**：

```
- UN Treaty Collection 年度更新 → 条约状态基线
- 各国外交政策白皮书 / 战略文件 → 政策基线
- 国际组织年度报告 → 机制运行基线
- 台账年度复核 → 口径冲突与已修正事实清单更新
```

---

## 八、先行信号标准矩阵

① 官方声明与公报；② 条约与决议文本；③ 制裁与合规清单；④ 组织席位与投票记录；⑤ 使领馆与人员往来；⑥ 冲突与停火动态。

**失真信号清单**：匿名消息、单一媒体爆料、把表态当政策、把签署当生效、把智库报告当官方立场。

---

## 九、专题预警配置

**制裁与合规专题**（默认注册专题）：出现新增制裁、出口管制或投资限制时触发。

- 工具识别：逐条给出法律依据、适用对象、生效日与例外条款。
- 影响矩阵：按主体类型 / 行业 / 地域三维展开。
- 反向证据：并列豁免、许可与既有合规安排。
- 结论边界：不构成法律意见，建议咨询执业法律专业人士。

---

## 十、政策框架复核清单（年度，G01–G05）

| 编号 | 政策项 | 官方入口 |
|---|---|---|
| G01 | 外交关系与使领馆 | 各国外交部 |
| G02 | 制裁与出口管制 | 各国政府 + OFAC / EU 官方清单 |
| G03 | 条约与多边机制 | UN Treaty Collection |
| G04 | 国际组织与席位 | 各组织官方站 |
| G05 | 国际法与仲裁 | 国际法院 / 仲裁庭官方文本 |

规则：未取得官方原文的标「未核验」；入口页 ≠ 条款页；任一变更 → 立即重算受影响结论。

---

## 十一、口径冲突并列清单

- 条约状态：签署 / 批准 / 生效 / 保留条款
- 制裁范围：单边 / 多边 / 二级制裁
- 外交关系：建交级别 / 实际往来
- 冲突强度：官方表述 / 第三方监测
- 组织地位：成员 / 观察员 / 对话伙伴

---

## 十二、渲染差异（相对通用规范的实例化）

- **导航基址**：`.nav-url` 链接 = `{{REPO_RAW_URL_BASE}}` + `/reports/{本期文件名}`。
- **基线骨架**：沿用 `policy-analysis` 类型模板九节骨架。
- **事件解读**：单份解读以「事件—机制—影响—反向证据—信息缺口」五段展开，不套九节。
- **未核验清单下限**：年度第 7 节至少 5 项。

---

## 十三、信息分层与决策交付（强制项）

- **分层交付**：决策摘要（≤1 屏，仅结论）/ 证据层 / 原始层；共享 boilerplate 上移通用基座第十节（规范：`engine/templates/information-layering-spec.md`）。
- **信息等级**：四级标注与摘要引用约束见 `engine/templates/information-layering-spec.md` 第二 / 四节。
- **指针引用**：正文用「指标编号 + 指针」（K01–K08、RL-01–RL-05、G01–G05）。
- **决策卡与行动协议**：见 `engine/templates/decision-delivery-spec.md` 第一 / 三节。
- **阈值校准**：首次中期回测 2027-06；校准前标注口径见 `engine/templates/decision-delivery-spec.md` 第六节。
- **场景切片**：主场景 **政策制定**；次场景 **合规应对**。
- **版本治理**：核验 / 收敛型运行不升级版本号，标注「本期读数时点」。
- **盲区**：优先补齐非英语官方原文与条约保留条款。

---

<!-- VOCAB-SYNC:BEGIN topic=international do-not-edit -->
## 词汇速览（词汇库自动同步）

> 由 `engine/vocabulary/script/sync_vocab.py` 自动维护：词汇库 international v1.1，共 68 条（同步于 2026-11-21T16:53:17）。标记区间内请勿手工编辑；词条变更走词汇库导入流程（engine/vocabulary/README.md 第三节），同步机制见第九节。

- **国际关系与外交**（12）：外交关系级别（外交关系、Diplomatic Relations Level）；外交承认（Diplomatic Recognition）；建交（建立外交关系、Establishment of Diplomatic Relations）；断交（断绝外交关系、Severance of Diplomatic Relations）；代办级（外交关系代办级、Charge d'Affaires Level）；大使级（大使级外交关系、Ambassadorial Level）；制裁（Sanctions）；单边制裁（Unilateral Sanctions）；二级制裁（Secondary Sanctions、次级制裁）；领事职务（Consular Functions）；领事通知与探视（领事通知、Consular Notification and Access）；使领馆（使领馆与外交机构、Diplomatic and Consular Missions）
- **国际组织与机制**（15）：联合国（UN、United Nations）；安全理事会（安理会、UN Security Council）；联合国大会（联大、UN General Assembly）；国际法院（ICJ、International Court of Justice）；国际刑事法院（ICC、International Criminal Court）；国际海洋法法庭（ITLOS、International Tribunal for the Law of the Sea）；联合国气候变化框架公约（UNFCCC、United Nations Framework Convention on Climate Change）；国际原子能机构（IAEA、International Atomic Energy Agency）；红十字国际委员会（ICRC、International Committee of the Red Cross）；非洲联盟（非盟、AU、African Union）；阿拉伯国家联盟（阿盟、League of Arab States）；欧盟对外行动署（EEAS、European External Action Service）；国际组织成员（Member of International Organization）；观察员（Observer）；对话伙伴（Dialogue Partner）
- **国际法与条约**（26）：条约（Treaty）；条约签署（签署条约、Signature of Treaty）；条约批准（批准、Ratification）；条约生效（生效、Entry into Force）；保留条款（保留、Treaty Reservation）；联合国宪章（UN Charter）；维也纳外交关系公约（Vienna Convention on Diplomatic Relations）；维也纳领事关系公约（Vienna Convention on Consular Relations）；联合国海洋法公约（UNCLOS、United Nations Convention on the Law of the Sea、海洋法公约）；不扩散核武器条约（NPT、Nuclear Non-Proliferation Treaty）；巴黎协定（Paris Agreement）；日内瓦四公约（Geneva Conventions）；罗马规约（Rome Statute）；BBNJ 协定（国家管辖范围以外区域海洋生物多样性养护与可持续利用协定、BBNJ Agreement）；东盟宪章（ASEAN Charter）；人道法（国际人道法、International Humanitarian Law）；专属经济区（EEZ、Exclusive Economic Zone）；大陆架（Continental Shelf）；公海（High Seas）；领海（Territorial Sea）；不干涉内政（Non-Interference in Internal Affairs）；集体自卫权（单独或集体自卫、Collective Self-Defense）；区域办法（Regional Arrangements）；禁止使用武力（Prohibition of the Use of Force）；核裁军（Nuclear Disarmament）；和平利用核能（Peaceful Use of Nuclear Energy）
- **地区热点与冲突**（5）：停火（Ceasefire）；和平协议（Peace Agreement）；终战宣言（Declaration of War Termination）；全面冲突（Full-Scale Conflict）；局部摩擦（Localized Friction）
- **国际合作与全球治理**（5）：峰会（Summit）；联合公报（Joint Communiqué）；行动计划（Action Plan）；全球盘点（Global Stocktake）；国家自主贡献（NDC、Nationally Determined Contribution）
- **国际经贸规则**（5）：出口管制（Export Control）；投资限制（Investment Restrictions）；制裁合规（Sanctions Compliance）；争端解决机制（Dispute Settlement Mechanism）；碳边境调节机制（CBAM、Carbon Border Adjustment Mechanism）
<!-- VOCAB-SYNC:END -->

## 十四、版本记录

| 版本 | 日期 | 变更 | 说明 |
|---|---|---|---|
| v1.0 | 2026-11-18 | 初始版本 | 四主题接入就绪化（P1-9）：建立业务线目录、14 节业务配置、基线提示词、台账与来源登记骨架；K / RL / G 阈值为 ex-ante 预校准 |
| v1.1 | 2026-12-28 | 基线锚回写 | 2026-12 基线重建（run_id=5dca73faa86b）：回写 {{BASELINE_DATE}}=2026-12-28 与 {{BASELINE_REPORT_PATH}}=reports/2026-12_baseline_report.html；采信层实例化为「本轮实际抓取的英文官方一手」 |
