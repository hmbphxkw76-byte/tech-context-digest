# 国际关系与外交 · 指标台账（md-ledger）

> **定位**：`content/international/international-relations` 业务线的活值登记载体（业务配置 `{{REGISTRY_PATH}}`）。运行前读 → 核验 → 运行后回写；prompt 模板内严禁预填活值。
> **格式**：md-ledger。台账修改采用增量方式：报告层补充与台账更新严格区分。
> **状态**：已播种（2026-11 首期基线）；2026-12 重建后首期基线已运行（run_id=5dca73faa86b，读数时点 2026-12-28）。信号基线状态以本轮登记为准，阈值为 ex-ante 预校准。

---

## 一、数据看板追踪表（年报 / 事件解读联动）

| 指标 | 上期值 | 本期值 | 变化 | 来源 | 口径 | 是否更新 |
| --- | --- | --- | --- | --- | --- | --- |
| K01 外交关系级别变动 | 未触发 | 未触发（无断交或降级至代办级事件登记） | 无变化 | un.org / mfa.gov.cn | 外交关系级别 ≠ 外交承认 | 是 |
| K02 制裁 / 出口管制 | 未触发 | 未触发（英方 2026-12 两轮个案制裁指定登记为线索） | 无变化 | gov.uk FCDO | 制裁 ≠ 出口管制 ≠ 投资限制 | 是 |
| K03 条约签署 / 退出 | 未触发 | 未触发（BBNJ / 北京 / 阿克拉节点已登记） | 无变化 | treaties.un.org | 签署 / 批准 / 生效分列 | 是 |
| K04 国际组织席位 / 投票 | 未触发 | 灰灯（盲区） | 状态延续 | 各组织官方站 | 成员 ≠ 观察员 ≠ 对话伙伴 | 是 |
| K05 使领馆与外交机构变动 | 未触发 | 灰灯（盲区） | 状态延续 | 各国外交部 | 临时关闭 / 撤馆 / 大规模闭馆分列 | 是 |
| K06 重大峰会 / 联合声明 | 未触发 | 未触发（G20 元首会晤仅作线索） | 无变化 | mfa.gov.cn（中国外交部英文站） | 声明 ≠ 联合公报 ≠ 行动计划 | 是 |
| K07 冲突 / 停火 | 未触发 | 灰灯（盲区） | 状态延续 | 并列多方口径 | 停火 ≠ 和平协议 ≠ 终战宣言 | 是 |
| K08 国际司法 / 仲裁裁决 | 未触发 | 灰灯（盲区；ICJ / ICC 官网拦截） | 状态延续 | icj-cij.org / icc-cpi.int | 程序启动 / 临时措施 / 实体裁决分列 | 是 |
| RL-01 外交关系 | 未触发 | 未触发 | 无变化 | un.org / 各国外交部 | 断交或降级至代办级 | 是 |
| RL-02 制裁合规 | 未触发 | 未触发（个案指定未达全面 / 二级制裁） | 无变化 | gov.uk FCDO / ofac.treasury.gov | 全面制裁 / 二级制裁生效 | 是 |
| RL-03 条约效力 | 未触发 | 未触发（本期无正式退出已生效多边条约） | 无变化 | treaties.un.org | 正式退出已生效多边条约 | 是 |
| RL-04 冲突状态 | 未触发 | 未触发（未取得全面冲突或停火破裂口径） | 无变化 | 并列多方口径 | 全面冲突或停火破裂 | 是 |
| RL-05 国际司法 | 未触发 | 未触发（未取得不利终局裁决） | 无变化 | icj-cij.org / icc-cpi.int | 不利实体裁决且无上诉救济 | 是 |
| G01 外交关系与使领馆 | 已登记 | 已登记 | 无变化 | 各国外交部 | 事件触发 + 年度 | 是 |
| G02 制裁与出口管制 | 已登记 | 已登记（OFAC / EEAS 入口未核验） | 无变化 | OFAC / EU 官方清单 | 事件触发 + 年度 | 是 |
| G03 条约与多边机制 | 已登记 | 已登记（状态页未抓取） | 无变化 | UN Treaty Collection | 年度 | 是 |
| G04 国际组织与席位 | 已登记 | 已登记（部分组织入口受限） | 无变化 | 各组织官方站 | 事件触发 + 年度 | 是 |
| G05 国际法与仲裁 | 已登记 | 已登记（ICJ / ICC 官网拦截） | 无变化 | ICJ / 仲裁庭官方文本 | 事件触发 + 年度 | 是 |

> K01–K08、RL-01–RL-05、G01–G05 的活值与阈值状态在此维护；阈值为 ex-ante 预校准，回测窗口 2027-06。

## 二、已修正事实清单（首期为空，产生修正后逐条补记）

```
【已修正事实清单 — 首期为空，产生修正后逐条补记，格式如下】
- ❌ 不得再称"…"——正确结论为…。[Source: URL, 年份]
```

- 防回退规则：每次运行前必须完整继承本清单；与清单冲突的旧结论不得复活。
- 首期（2026-11）：无修正条目。
- 2026-12（run 5dca73faa86b）：❌ 不得再以中文 UN 页面（un.org/zh/ 路径）作为《维也纳外交关系公约》《维也纳领事关系公约》的核验依据——该做法违反「仅英文来源」规则；正确结论为「两公约日期沿用旧基线但核验状态改标『待核实』，须以英文官方面页 / 条约文本回溯」。[Source: https://www.un.org/zh/documents/treaty/UNCITRAL-1961（中文路径，仅作反例留痕）, 2026-12-28]

## 三、来源清单（持续维护）

| # | 来源 | 层级 | 官方 URL | 状态 |
|---|---|---|---|---|
| rec-1 | United Nations · UN Charter | P0 | https://www.un.org/en/about-us/un-charter | 已核验 |
| rec-2 | United Nations · ICJ Statute | P0 | https://www.un.org/en/about-us/un-charter/statute-of-the-international-court-of-justice | 已核验 |
| rec-3 | UN DOALOS · UNCLOS Overview | P0 | https://www.un.org/depts/los/convention_agreements/convention_overview_convention.htm | 已核验 |
| rec-4 | UN Treaty Collection | P0 | https://treaties.un.org/ | 已核验（首页；状态页未抓取） |
| rec-5 | UNODA · NPT | P0 | https://www.un.org/disarmament/wmd/nuclear/npt/ | 已核验 |
| rec-6 | UNFCCC · Paris Agreement | P0 | https://unfccc.int/process-and-meetings/the-paris-agreement | 已核验 |
| rec-7 | UNFCCC · Status of Ratification | P0 | https://unfccc.int/process/the-paris-agreement/status-of-ratification | 已核验 |
| rec-8 | WTO legal texts | P2 | https://www.wto.org/english/docs_e/legal_e/legal_e.htm | 已核验 |
| rec-9 | ICRC · Geneva Conventions | P2 | https://www.icrc.org/en/war-and-law/treaties-customary-law/geneva-conventions | 已核验 |
| rec-10 | 中国外交部（英文） | P0 | https://www.mfa.gov.cn/eng/ | 已核验（入口） |
| rec-11 | UK FCDO | P0 | https://www.gov.uk/government/organisations/foreign-commonwealth-development-office | 已核验 |
| rec-12 | UN OLA Treaty Section | P0 | https://www.un.org/ola/en/content/div-treaty | 已核验 |
| rec-13 | African Union · Constitutive Act | P2 | https://au.int/en/constitutive-act | 已核验 |

## 四、本轮核验论断（run 5dca73faa86b，2026-12）

| ledger_ref | claim_id | 论断（摘要） | 证据 record | 核验等级 |
|---|---|---|---|---|
| ledger:international-relations-2026-12-01 | clm-1 | 联合国宪章 1945-06-26 签署 / 1945-10-24 生效，三次修正；主要机关与 ICJ 规约地位 | rec-1 / rec-2 | verified |
| ledger:international-relations-2026-12-02 | clm-2 | ICJ 为主要司法机关，15 名法官、院址海牙、仅国家为当事方 | rec-2 / rec-1 | verified |
| ledger:international-relations-2026-12-03 | clm-3 | UNCLOS 1982 开放签署 / 1994 生效（320 条 + 9 附件）；ITLOS 深海采矿专属管辖；BBNJ 2026-01-17 生效 | rec-3 / rec-4 | verified |
| ledger:international-relations-2026-12-04 | clm-4 | 保管人 600 余项多边条约；阿克拉 / 北京 / 网络犯罪公约实践节点 | rec-4 / rec-12 | verified |
| ledger:international-relations-2026-12-05 | clm-5 | NPT 1968 / 1970 / 1995 无限期延长，191 国，IAEA 保障监督；2026 审议大会 | rec-5 | verified |
| ledger:international-relations-2026-12-06 | clm-6 | 巴黎协定 195 方 2015-12-12 通过、2016-11-04 生效、194 缔约方（截至 2026-01-27） | rec-6 / rec-7 | verified |
| ledger:international-relations-2026-12-07 | clm-7 | WTO 法律文本以 Marrakesh 协定（1994-04）为框架，四附件约两打协定 | rec-8 | verified |
| ledger:international-relations-2026-12-08 | clm-8 | 日内瓦四公约及其附加议定书构成国际人道法核心；普遍批准 | rec-9 | verified |
| ledger:international-relations-2026-12-09 | clm-9 | 非盟组织法（2002）确立团结、凝聚与合作宗旨 | rec-13 | verified |
| ledger:international-relations-2026-12-10 | clm-10 | 英国 FCDO 2026-12 两轮个案制裁指定（2026-12-02、2026-12-15） | rec-11 | verified |
| ledger:international-relations-2026-12-11 | clm-11 | 条约实时状态须以 UN TC 状态页为准；本轮状态页未抓取，两公约状态待核实 | rec-12 / rec-4 | media_unverified |
| ledger:international-relations-2026-12-12 | clm-12 | 中国外交部英文站 2026-12 持续发布元首外交与例行记者会信息（政策信号线索） | rec-10 | media_unverified |

## 五、本轮采集与访问受限说明（run 5dca73faa86b）

- 采集时间：2026-12-28（UTC ISO8601 见 P2.json fetched_at）；共入库 RawItem 13 条、SourceRecord 13 条。
- 已取得正文：UN 宪章 / ICJ 规约、UN Treaty Collection 首页公告、UNCLOS 概览、NPT、巴黎协定与批准状态页、WTO 法律文本、ICRC 日内瓦四公约、中国外交部英文站、UK FCDO、UN OLA Treaty Section、AU 组织法。
- 访问受限 / 未取得正文：UN Treaty Collection 状态页（动态页）、ICJ（Cloudflare）、ICC（拦截）、美国国务院（403）、日本外务省（403）、韩国外交部（SSL）、EEAS（服务器不可用）、东盟（307）、阿盟（连接拒绝）、UN Digital Library（空响应）。相关数值一律未作为已核验结论使用。
- 假设核验进度：U-01–U-07 中 2 项部分消解（U-04 ICJ 机构基础经 UN 规约页核验、U-05 非盟组织法页已核验），k=2/7。
