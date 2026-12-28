# 教育体系与政策 · 指标台账（md-ledger）

> **定位**：`content/education/education-system` 业务线的活值登记载体（业务配置 `{{REGISTRY_PATH}}`）。运行前读 → 核验 → 运行后回写；prompt 模板内严禁预填活值。
> **格式**：md-ledger。台账修改采用增量方式：报告层补充与台账更新严格区分。
> **状态**：已更新（2026-12 基线重建首期）；信号基线状态中 K01 / K04 / K07 / K08 已有读数，其余仍为「未触发」，阈值为 ex-ante 预校准。

---

## 一、数据看板追踪表（年报 / 事件解读联动）

| 指标 | 上期值 | 本期值 | 变化 | 来源 | 口径 | 是否更新 |
| --- | --- | --- | --- | --- | --- | --- |
| K01 | 未触发 | 日本 6-3-3（6–15 岁）已核验；其他国家待核验 → 绿灯（无变更） | 新增 | MEXT（rec-9 / clm-6） | 学年口径 + 年龄口径分列 | 是 |
| K02 | 未触发 | 全球高校在校生约 2.69 亿、总体 enrollment ratio 43% → 黄灯（GER / NER 未并列） | 新增 | UNESCO（rec-3 / clm-5） | UNESCO 读数，GER / NER 不可合并 | 是 |
| K03 | 未触发 | 本轮未取得官方新值 → 灰灯（盲区） | 无变化 | 业务配置 | ex-ante 预校准 | 否 |
| K04 | 未触发 | 全球公约生效（2023-03-05）+ 阿拉伯国家修订公约生效（2026-04-18）→ 预警红（正式生效） | 新增 | UNESCO（rec-1 / rec-2 / rec-4 / clm-2、clm-4） | 逐条核对原文条款 | 是 |
| K05 | 未触发 | 本轮未取得认证机构名录变更 → 灰灯（盲区） | 无变化 | 业务配置 | ex-ante 预校准 | 否 |
| K06 | 未触发 | 基线期无涉及学制 / 考试制度的修法落地 → 绿灯（无） | 无变化 | clm-1、clm-6；事件触发器未命中 | ex-ante 预校准 | 否 |
| K07 | 未触发 | 留学生约 730 万（UNESCO 2026 读数）→ 绿灯（方向）；同比未取得 → 幅度低置信 | 新增 | UNESCO（rec-3 / clm-5） | 来源国 / 目的国口径待并列 | 是 |
| K08 | 未触发 | PISA 2025 第一卷 2026-09-08 发布（90+ 国，科学主测），后续卷 2027 → 绿灯（正常周期） | 新增 | OECD（rec-10 / rec-11 / clm-7） | 结果仅作线索 | 是 |
| RL-01 | 未触发 | 未触发（日本口径已核验，无修法信号） | 无变化 | clm-6 | ex-ante 预校准 | 否 |
| RL-02 | 未触发 | 已触发（全球公约生效 + 阿拉伯修订公约生效）→ 需重算跨境学历效力判断 | 新增 | clm-2、clm-4、clm-11 | ex-ante 预校准 | 是 |
| RL-03 | 未触发 | 未触发 | 无变化 | 业务配置 | ex-ante 预校准 | 否 |
| RL-04 | 未触发 | 未触发 | 无变化 | 业务配置 | ex-ante 预校准 | 否 |
| RL-05 | 未触发 | 未触发 | 无变化 | 业务配置 | ex-ante 预校准 | 否 |
| G01 | 未触发 | 日本 MEXT 学制口径已核验并登记 | 更新 | mext.go.jp（rec-9） | 法规修订即复核 | 是 |
| G02 | 未触发 | 高等教育规模读数入模（UNESCO） | 更新 | uis.unesco.org、unesco.org（rec-3 / rec-5） | 年度统计快照 | 是 |
| G03 | 未触发 | 阿拉伯国家修订公约生效，区域互认渠道事件登记 | 更新 | unesco.org（rec-4） | 批准 / 生效即复核 | 是 |
| G04 | 未触发 | 未取得支出类官方新值 | 无变化 | 业务配置 | ex-ante 预校准 | 否 |
| G05 | 未触发 | 未取得认证机构名录变更 | 无变化 | 业务配置 | ex-ante 预校准 | 否 |

> K01–K08、RL-01–RL-05、G01–G05 的活值与阈值状态在此维护；阈值为 ex-ante 预校准，回测窗口 2027-06。

## 二、已修正事实清单（产生修正后逐条补记）

```
【已修正事实清单 — 首期为空，产生修正后逐条补记，格式如下】
- ❌ 不得再称"…"——正确结论为…。[Source: URL, 年份]
```

- 防回退规则：每次运行前必须完整继承本清单；与清单冲突的旧结论不得复活。
- 2026-12 基线（对比 2026-11）：修正 2 条（精确化，非结论推翻）：
  - ❌ 不得再称「全球公约 2023 年生效」（未给日期）——正确结论为 2023-03-05 依第十八条生效。[Source: https://www.unesco.org/en/legal-affairs/global-convention-recognition-qualifications-concerning-higher-education, 2026-12 核验]
  - ❌ 不得再称「PISA 2025 有 90+ 国参与」——正确结论为「超过 90 个国家和经济体」，首发 2026-09-08 09:30 CEST。[Source: https://www.pisa.oecd.org/, 2026-12 索引核验]

## 三、来源清单（持续维护）

| 登记编号 | 来源 | 层级 | 官方 URL | 状态 |
|---|---|---|---|---|
| S-001 | UNESCO Higher education | Tier1 | https://www.unesco.org/en/higher-education | 已核验（rec-3） |
| S-002 | UNESCO 全球公约里程碑（20 批准 / 2023 生效） | Tier1 | https://www.unesco.org/en/articles/milestone-global-convention-higher-education-will-enter-force-early-2023 | 已核验（rec-2） |
| S-003 | UNESCO Legal Affairs（公约批准 / 生效） | Tier1 | https://www.unesco.org/en/legal-affairs/global-convention-recognition-qualifications-concerning-higher-education | 已核验（rec-1） |
| S-004 / S-029 | UNESCO UIS · ISCED 分类门户 / 方法页 | Tier1 | https://www.uis.unesco.org/en/methods-and-tools/isced | 已核验（rec-5） |
| S-005 | UNESCO UIS · SDG 数据主题页 | Tier1 | https://uis.unesco.org/en/topic/international-standard-classification-of-education-isced | 已核验（rec-6） |
| S-020 | EU Eurydice | Tier1 | https://eurydice.eacea.ec.europa.eu/ | 已核验（rec-7） |
| S-013 | 日本文部科学省 MEXT（英文） | Tier1 | https://www.mext.go.jp/en/policy/education/overview/index.htm | 部分核验（rec-9，TLS 校验失败，索引摘录） |
| S-028 | OECD PISA 2025 Science Framework | Tier1 | https://pisa-framework.oecd.org/science-2025/ | 已核验（rec-10） |
| S-007 / S-008 | OECD PISA 项目门户 | Tier1 | https://www.pisa.oecd.org/ | 部分核验（rec-11，反爬，索引摘录） |
| S-027 | UNESCO 阿拉伯国家修订公约报道 | Tier1 | https://www.unesco.org/en/articles/unesco-advances-regional-recognition-qualifications | 部分核验（rec-4） |
| S-024 | IEA | Tier2 | https://www.iea.nl/ | 已核验（rec-8） |

> 采集说明：S-013（MEXT）与 S-007 / S-008（PISA 门户）因目标站点 TLS 或反爬限制无法直连正文，采用官方域名权威索引摘录，content_hash 为所录摘录的 sha256，核验等级下调为「部分核验」。

## 四、本轮论断登记（2026-12 基线）

| # | 论断 | 核验等级 | 证据 | 台账引用 |
|---|---|---|---|---|
| clm-1 | ISCED 2011 为跨国对照分类锚；UIS 另于 2021 年通过 ISCED-T 2021 增补教师培训分类 | 已核验 | rec-5 / rec-6 | ledger:edu-sys-2026-12-001 |
| clm-2 | 全球公约 2019-11-25 通过、2023-03-05 依第十八条生效 | 已核验 | rec-1 / rec-2 | ledger:edu-sys-2026-12-002 |
| clm-3 | 2022-12-05 达第 19、20 个批准（冰岛、安道尔），缔约方 20 个 | 部分核验 | rec-2 | ledger:edu-sys-2026-12-003 |
| clm-4 | 阿拉伯国家修订公约 2022 通过、2026-04-18 经五国批准生效 | 部分核验 | rec-4 | ledger:edu-sys-2026-12-004 |
| clm-5 | 全球高校在校生约 2.69 亿、总体入学率 43%、留学生约 730 万 | 部分核验 | rec-3 | ledger:edu-sys-2026-12-005 |
| clm-6 | 日本 6-3-3-4 学制；满 6 岁入小学 6 年、初中至 15 岁；宪法规定义务教育免费 | 部分核验 | rec-9 | ledger:edu-sys-2026-12-006 |
| clm-7 | PISA 2025 第一卷 2026-09-08 发布；90+ 国家经济体；科学主测；后续卷 2027 | 部分核验 | rec-10 / rec-11 | ledger:edu-sys-2026-12-007 |
| clm-8 | Eurydice 为 43 个欧洲国家单元组成的网络 | 部分核验 | rec-7 | ledger:edu-sys-2026-12-008 |
| clm-9 | IEA 为国家研究机构与政府测评机构组成的国际合作组织 | 部分核验 | rec-8 | ledger:edu-sys-2026-12-009 |
| clm-10 | UIS 为教育国际可比数据官方来源并维护 SDG 教育统计 | 部分核验 | rec-6 | ledger:edu-sys-2026-12-010 |
| clm-11 | 全球与区域公约并行，均要求公平、透明、非歧视的评估程序 | 已核验 | rec-1 / rec-4 | ledger:edu-sys-2026-12-011 |

## 五、假设登记（2026-12 基线，进度 0/6）

| # | 假设 | 状态 | 核验证据 |
|---|---|---|---|
| A1 | 支出对入学率的弹性取跨国面板方向性区间 | 未核验 | 需 UIS / OECD 面板数据回测 |
| A2 | 政策发布到年度统计落库时滞 12–18 个月 | 未核验 | 需历史发布—落库配对样本 |
| A3 | 互认覆盖扩大的政策乘数为方向性（幅度未知） | 未核验 | 需缔约方清单与执行数据 |
| A4 | EAG / UIS 的 GER-NER 映射差异幅度未知 | 未核验 | 需两端口径文档对照 |
| A5 | 各国义务教育年龄 / 年限口径可回原文核验 | 部分推进 | 日本已核验（clm-6），其余待补 |
| A6 | 单一年份测评波动不代表趋势 | 未核验 | 需多轮测评序列 |
