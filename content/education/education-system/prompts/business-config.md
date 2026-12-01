# 教育体系与政策 · 业务专属配置（business-config）

> **定位**：本文件是 `content/education/education-system` 业务线的**单一业务事实源**：运行变量固定值、来源优先级实例化、术语口径、受众定位、信号阈值（K 系 / RL 系）、政策框架、仓库链接基址全部集中于此。周期提示词（基线 / 事件解读 / 年度台账）引用本文件，业务参数只在这里维护一份。
>
> **继承声明（四层体系）**：周期提示词 = [通用基座](../../../../engine/templates/prompt-generic-base.md) × [监测报告通用规范](../../../../engine/templates/monitoring-common-spec.md) × [类型模板（政策法规解读型 policy-analysis）](../../../../engine/templates/policy-analysis/) × 本文件。通用层修改自动对本业务线生效；本文件修改只影响本业务线。冲突时以周期提示词 ＞ 本文件 ＞ 类型模板 ＞ 通用基座 ＞ 通用规范。

---

## 一、运行变量固定值

```
{{REGION}}               = 全球（多国对照，非单一地区业务线）
{{TOPIC}}                = 教育体系与政策
{{TOPIC_EN}}             = Education Systems & Policy
{{REPORT_TYPE}}          = policy-analysis
{{CADENCE}}              = 事件触发单份解读 + 年度台账复盘
{{BASELINE_DATE}}        = 2026-11（首期基线报告落款周期）
{{REGISTRY_PATH}}        = data/processed/education/education-system/education_policy_ledger.md
{{REGISTRY_FORMAT}}      = md-ledger
{{SOURCE_REGISTRY_PATH}} = data/processed/education/education-system/source_registry.json
{{BASELINE_REPORT_PATH}} = reports/2026-11_baseline_report.html
{{FRESHNESS_PRIORITY}}   = 官方原文 > 立法记录 > 国际组织统计快照 > 媒体转述
{{SOURCE_LANGUAGE_RULE}} = 仅英文（严禁中文来源）
{{REPO_RAW_URL_BASE}}    = https://github.com/hmbphxkw76-byte/tech-context-digest/blob/main/content/education/education-system
```

**各周期落盘规则**（通用规范第 1 节的实例化）：

| 周期 | 输出路径 | 版本号 | 上期报告 |
|---|---|---|---|
| 基线 | `reports/{{YYYY-MM}}_baseline_report.html` | v1.0（首期固定） | 无 |
| 事件解读 | `reports/{{YYYY-MM-DD}}-<主题>.html` | vYYYY.MM.DD | 直接相关的已发布解读 / 基线 |
| 年度台账 | `reports/{{YEAR}}_annual.html` + 台账刷新 | vYYYY.MM.DD | 最近一期基线 / 事件解读 |

**输出格式**：md 源稿 + 同目录自包含 HTML（`python engine/tools/md2html.py`），HTML 须过 `lint_reports.py`。

---

## 二、受众定位

- **受众**：教育政策研究者、国际比较教育研究者、教育机构与政府事务团队。
- **视角**：以官方制度文本与可核验统计为主线，做跨国 / 跨制度对照与政策影响解读。
- **结论边界**：只给框架性说明与可核验信息，**不构成升学、留学、资格认证、法律个案意见**；排名与认证须用官方口径，不引用商业排名作为结论。

---

## 三、术语口径区分（表格与正文中不得混用）

- **学历 ≠ 学位**：学历（education level attained）与学位（degree awarded）分列，不得互相替代。
- **毛入学率 ≠ 净入学率**：高等教育毛入学率（GER，含超龄 / 低龄人口）与净入学率（NER）口径不同，禁止合并或互相折算。
- **义务教育年限**：区分「学年口径」（如 9 年）与「年龄口径」（如 6–15 岁），须注明来源国定义。
- **学历互认 ≠ 学位互认**：协议名称与覆盖层级须逐条核对原文。
- **认证 ≠ 质量**：官方认证状态不等同于教育质量评价。
- **ISCED 等级**：跨国对照统一标注 ISCED 2011 等级，版本变更时并列新旧对照。

---

## 四、来源优先级（通用基座第四节的实例化，冲突时报双份并标注）

① **官方一手**：UNESCO UIS、OECD（Education at a Glance / Data）、各国教育部与主管机关（中国教育部、日本 MEXT、韩国教育部、英国 DfE / OfS、美国 ED / NCES、德国 KMK）、EU Eurydice、Eurostat、ISCED 分类文件
＞ ② **行业机构**：IEA（PISA / TIMSS / PIRLS）测评报告、OECD 教育研究与创新中心（CERI）
＞ ③ **挂牌门户 / 数据库**：UIS.stat、OECD Data、World Bank EdStats、e-Stat
＞ ④ **媒体转述**：Reuters、Bloomberg、各国教育专业媒体（须标「需核实原文」，不得与官方一手同等处理）

> **商业排名（QS / THE / ARWU 等）不列入采信层级**，仅可作线索，且必须回官方页核验后再使用。

**机构获取优先级 P0–P5**：

| 层级 | 渠道 | 使用规则 |
|---|---|---|
| P0 | 官方公报 / 法规数据库 / 教育部原文 | 唯一可直接采信层，标「已核验」 |
| P1 | 官方 PDF / 统计年鉴 / 测评报告 | 记录发布日期、版本、页码 |
| P2 | 国际组织统计门户 | 用于跨国对照快照，须注提取日期 |
| P3 | 英文媒体与专业媒体 | 只用于发现线索；数值标「需核实原文」 |
| P4 | 其他行业机构 | 交叉验证方向；不替代 P0 |
| P5 | 官方条文 / 认证机构名录 | 最终裁决学历互认、认证状态口径 |

**最小可替代集**（官方原文暂缺时）：UIS.stat + OECD Data + 该国教育部新闻稿；结论置信度降为「方向高、幅度中、时点低」。

---

## 五、信号规则阈值（K01–K08，ex-ante 预校准）

> 阈值为本项目自设（非官方），属阈值预校准；首次中期回测窗口 2027-06，回测前不升级为实证阈值，标注口径见 `engine/templates/decision-delivery-spec.md` 第六节。运行前以 `{{REGISTRY_PATH}}`「信号规则」表为准。

| 编号 | 监测对象 | 等级 | 绿灯 | 黄灯 | 预警红线 | 硬红线 | 升级条件 |
|---|---|---|---|---|---|---|---|
| K01 | 义务教育年限调整 | 一级 | 无变更 | 政策征求意见 | 草案审议 | 正式修法落地 | 原文发布即升级复核 |
| K02 | 高等教育毛入学率同比 | 二级 | >+1pp | −1～+1pp | <−1pp | <−2pp 连续 2 年 | 并列 GER / NER 双口径 |
| K03 | 教育支出占 GDP 比 | 二级 | ≥4% | 3–4% | <3% | <2.5% 连续 2 年 | 并列公共 / 私人支出 |
| K04 | 学历 / 学位互认协议 | 一级 | 无变更 | 谈判启动 | 签署待生效 | 正式生效或退出 | 逐条核对原文条款 |
| K05 | 国家认证机构名单变更 | 一级 | 无变更 | 新增机构 | 机构资质撤销 | 认证体系重组 | 影响既有学历效力即升级 |
| K06 | 重大教改政策发布 | 一级 | 无 | 征求意见稿 | 正式发布 | 涉及学制 / 考试制度 | 触发对应专题预警 |
| K07 | 国际学生流动同比 | 三级 | >+5% | 0～+5% | <−5% | <−15% 连续 2 年 | 并列来源国 / 目的国口径 |
| K08 | IEA / PISA 类测评结果发布 | 三级 | 正常周期 | 延期 | 口径变更 | 样本不达标 | 结果仅作线索，不单独下结论 |

---

## 六、结构红线登记簿（RL-01–RL-05）

> 硬阈值本项目自设；运行前从 `{{REGISTRY_PATH}}`「信号规则」表读取。

| 编号 | 监测对象 | 硬阈值 | 触发后动作 |
|---|---|---|---|
| RL-01 | 学制 / 义务教育年限 | 正式修法变更学制年限或入学年龄 | 重算学龄人口与资源需求；升级复核既有对照结论 |
| RL-02 | 学历互认机制 | 正式生效 / 退出互认协议，或认证机构资质撤销 | 重算跨境学历效力判断；并列原文条款 |
| RL-03 | 国家认证体系 | 认证机构重组或认证范围变更 | 重算受影响院校与学历清单 |
| RL-04 | 教育投入 | 教育支出占 GDP 比 <2.5% 连续 2 年 | 下修长期供给假设；并列公共 / 私人口径 |
| RL-05 | 国际学生流动 | 同比 <−15% 连续 2 年 | 重算国际教育收入与院校财政假设 |

---

## 七、重大事件触发器

**事件触发（主节拍）**：

```
- 各国教育部 / 主管机关政策发布与征求意见 → 对应专题解读
- 立法机关教育相关修法 → 学制与互认专题
- UNESCO / OECD 教育统计与测评报告发布 → 年度台账与跨国对照
- 学历互认协议签署 / 生效 / 退出 → 互认专题
- 认证机构名单或资质变更 → 认证专题
```

**年度**：

```
- UNESCO UIS 年度统计更新 → 跨国基线
- OECD Education at a Glance 发布 → 支出与结构基线
- IEA 测评结果发布 → 仅作线索，不单独下结论
- 台账年度复核 → 口径冲突与已修正事实清单更新
```

---

## 八、先行信号标准矩阵

① 政策文本（修法 / 规制 / 指南）；② 立法与预算信号（教育支出占比）；③ 统计门户快照（GER / NER / 师生比）；④ 互认与认证状态；⑤ 国际测评结果；⑥ 国际学生流动。

基线首期矩阵计数为对比锚；重算不得机械沿用。

**失真信号清单**：商业排名波动、单个学校公告、把单一年份测评波动当趋势、把「认证」当「质量」、把征求意见当正式制度。

---

## 九、专题预警配置

**互认与认证专题**（默认注册专题）：当出现学历 / 学位互认协议签署、生效、退出，或认证机构资质撤销时触发。

- 原文条款定位：逐条给出条款、生效日、适用对象、过渡期。
- 影响对象矩阵：按国别 / 学历层级 / 认证机构三维展开。
- 反向证据：并列该国学制差异、既有的双边协议与例外条款。
- 结论边界：不构成认证个案意见，建议读者查官方认证渠道。

---

## 十、政策框架复核清单（年度，G01–G05）

| 编号 | 政策项 | 官方入口 |
|---|---|---|
| G01 | 义务教育与学制 | 各国教育部 / 主管机关法规库 |
| G02 | 高等教育结构与入学 | UNESCO UIS / OECD Data |
| G03 | 学历学位互认协议 | 各国教育部 + UNESCO 公约页 |
| G04 | 教育支出与投入 | UNESCO UIS / World Bank EdStats |
| G05 | 质量保障与认证机构 | 各国官方认证机构名录 |

规则：未取得官方原文的标「未核验」，禁止引用商业中介网站数值；入口页 ≠ 条款页；任一变更 → 立即重算受影响结论。

---

## 十一、口径冲突并列清单

- 入学率：GER / NER / 分年龄净入学率
- 支出：公共 / 私人 / GDP 占比 / 人均
- 学业完成：毕业率 / 完成率 / 辍学率（各国定义不同）
- 学历层次：ISCED 2011 与旧版对照
- 互认状态：协议文本 / 实际执行口径

---

## 十二、渲染差异（相对通用规范的实例化）

- **导航基址**：`.nav-url` 链接 = `{{REPO_RAW_URL_BASE}}` + `/reports/{本期文件名}`。
- **基线骨架**：沿用 `policy-analysis` 类型模板的九节骨架（框架地图 / 重点政策逐条解读 / 影响对象矩阵 / 合规应对建议 / 生效时间线）。
- **对照表**：跨国对照须并列口径列（定义 / 来源国 / ISCED 等级 / 年份），不设单一「排名」列。
- **未核验清单下限**：年度第 7 节至少 5 项。

---

## 十三、信息分层与决策交付（强制项）

- **分层交付**：决策摘要（≤1 屏，仅结论）/ 证据层（逻辑）/ 原始层（台账与来源）；共享 boilerplate 上移通用基座第十节，不复制（规范：`engine/templates/information-layering-spec.md`）。
- **信息等级**：四级标注与摘要引用约束见 `engine/templates/information-layering-spec.md` 第二 / 四节；新增信息统计模块见第四节。
- **指针引用**：事实唯一定义于台账 / 事实卡片（`[FC-…]`），正文用「指标编号 + 指针」（K01–K08、RL-01–RL-05、G01–G05）。
- **决策卡与行动协议**：决策卡字段与行动项五要素见 `engine/templates/decision-delivery-spec.md` 第一 / 三节。
- **阈值校准**：首次中期回测 2027-06；校准前标注口径见 `engine/templates/decision-delivery-spec.md` 第六节。
- **场景切片**：主场景 **政策制定**；次场景 **研究参考**。
- **版本治理**：核验 / 收敛型运行不升级版本号，标注「本期读数时点」；仅核心事实修正才升级版本号。
- **盲区**：优先补齐非英语官方原文与 ISCED 版本对照。

---

<!-- VOCAB-SYNC:BEGIN topic=education do-not-edit -->
## 词汇速览（词汇库自动同步）

> 由 `engine/vocabulary/script/sync_vocab.py` 自动维护：词汇库 education v1.1，共 45 条（同步于 2026-11-21T16:53:17）。标记区间内请勿手工编辑；词条变更走词汇库导入流程（engine/vocabulary/README.md 第三节），同步机制见第九节。

- **教育体系与制度**（6）：学历（Education Level Attained）；学位（Degree Awarded）；高等教育（Higher Education）；义务教育年限（Compulsory Education Duration）；学制（School System）；6-3-3 学制（6-3-3 School System）
- **院校与机构**（8）：国际教育成就评价协会（IEA（教育测评）、International Association for the Evaluation of Educational Achievement）；MEXT（文部科学省、日本文部科学省、Ministry of Education, Culture, Sports, Science and Technology）；DfE（英国教育部、Department for Education）；OfS（英国学生事务办公室、Office for Students）；NCES（美国国家教育统计中心、National Center for Education Statistics）；KMK（德国各州文教部长联席会议、Standing Conference of the Ministers of Education and Cultural Affairs）；Eurydice（欧洲教育信息网络、EU Eurydice）；CERI（OECD 教育研究与创新中心、Centre for Educational Research and Innovation）
- **专业与课程**（1）：课程（Curriculum）
- **教育政策与法规**（3）：义务教育（Compulsory Education、九年义务教育）；义务教育法（中华人民共和国义务教育法、Compulsory Education Law）；教育政策（Education Policy）
- **教育评价与认证**（19）：毛入学率（GER、Gross Enrolment Ratio）；高等教育毛入学率（Higher Education GER）；净入学率（NER、Net Enrolment Rate）；入园率（Early Childhood Enrolment Rate）；毕业率（Graduation Rate）；辍学率（Dropout Rate）；师生比（Pupil-Teacher Ratio、Student-Teacher Ratio）；教育支出占 GDP 比（Education Expenditure as Share of GDP）；教育支出（Education Expenditure）；教育统计（Educational Statistics）；ISCED 2011（ISCED、国际教育标准分类 2011、International Standard Classification of Education 2011）；PISA（Programme for International Student Assessment、国际学生评估项目）；TIMSS（Trends in International Mathematics and Science Study、国际数学与科学趋势研究）；PIRLS（Progress in International Reading Literacy Study、国际阅读素养进展研究）；ICILS（International Computer and Information Literacy Study）；学历互认（学历资格互认、Recognition of Education Level）；学位互认（Recognition of Degree）；认证（Accreditation）；质量保障（Quality Assurance）
- **国际教育**（7）：UNESCO（联合国教科文组织、United Nations Educational, Scientific and Cultural Organization）；UNESCO UIS（联合国教科文组织统计研究所、UNESCO Institute for Statistics）；OECD（经济合作与发展组织、Organisation for Economic Co-operation and Development）；Education at a Glance（EAG、OECD 教育概览）；全球高等教育学历资格认可公约（UNESCO Global Convention on the Recognition of Qualifications concerning Higher Education、全球公约）；里斯本区域公约（里斯本公约、Lisbon Recognition Convention）；国际学生流动（International Student Mobility）
- **终身学习**（1）：终身学习（Lifelong Learning）
<!-- VOCAB-SYNC:END -->

## 十四、版本记录

| 版本 | 日期 | 变更 | 说明 |
|---|---|---|---|
| v1.0 | 2026-11-18 | 初始版本 | 四主题接入就绪化（P1-9）：建立业务线目录、14 节业务配置、基线提示词、台账与来源登记骨架；K / RL / G 阈值为 ex-ante 预校准 |
