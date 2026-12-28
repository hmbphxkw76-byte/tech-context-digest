# 社会结构与分层 · 指标台账（md-ledger）

> **定位**：`content/society/social-structure` 业务线的活值登记载体（业务配置 `{{REGISTRY_PATH}}`）。运行前读 → 核验 → 运行后回写；prompt 模板内严禁预填活值。
> **格式**：md-ledger。台账修改采用增量方式：报告层补充与台账更新严格区分。
> **状态**：首期基线已播种（2026-11 基线运行）。

---

## 一、数据看板追踪表（年报 / 事件解读联动）

| 指标 | 上期值 | 本期值 | 变化 | 来源 | 口径 | 是否更新 |
| --- | --- | --- | --- | --- | --- | --- |
| K01 人口自然增长 | — | 黄灯（世界 82 亿，2024；63 国已达峰；预计 2080s 中期达峰约 103 亿） | 更新 | UN WPP 2024 https://www.un.org/sustainabledevelopment/blog/2024/07/press-release-wpp2024/ | 出生 / 死亡 / 迁移口径并列 | 是 |
| K02 家庭户数与结构 | — | 灰灯（本轮英文来源未覆盖点值；沿用韩国单人家庭 42.27%） | 无变化 | 韓国行政安全部 https://www.mois.go.kr/ | 家庭户 ≠ 人口；常住 / 户籍分列 | 否 |
| K03 收入不平等（基尼） | — | 黄灯（美国 0–100 口径 41.8，2024；OECD 可支配收入口径待核） | 无变化 | World Bank PIP https://data.worldbank.org/indicator/SI.POV.GINI | 可支配收入口径；0–1 / 0–100 量表并列；基尼 ≠ 五等分比 | 否 |
| K04 老龄化率 | — | 黄灯（欧盟 22%，2025；日本旧值约 29.3% 待裁决；韩国旧值 21.21%） | 更新 | Eurostat Demography 2026 https://ec.europa.eu/eurostat/web/interactive-publications/demography-2026 ；ONS https://www.ons.gov.uk/peoplepopulationandcommunity/birthsdeathsandmarriages/ageing | 65+ 占比 ≠ 总抚养比；口径分列 | 是 |
| K05 城镇化率 | — | 绿灯（世界城市人口 45%，2025；巨型城市 33 个） | 更新 | UN WUP 2025 https://www.un.org/sustainabledevelopment/blog/2025/11/media-advisory-wup2025/ | 城乡定义须注明；WUP 2025 首用统一城市化程度方法 | 是 |
| K06 社会保障覆盖率 | — | 黄灯（约 46 亿人缺基本卫生服务；20 亿人严重财务困难；分险种待补） | 更新 | World Bank UHC https://www.worldbank.org/en/topic/universalhealthcoverage | 覆盖率 ≠ 支出占比；分险种并列 | 是 |
| K07 失业率 / 劳动参与 | — | 绿灯（日本 2.5% 2026-11；韩国 2.0% 2026-11；欧盟 6.2% 2026-10） | 更新 | stat.go.jp https://www.stat.go.jp/english/ ；KOSIS https://kosis.kr/eng/ ；Eurostat https://ec.europa.eu/eurostat/web/main/home | ILO 口径 ≠ 自报口径；ILOSTAT 入口待核 | 是 |
| K08 教育获得与流动 | — | 灰灯（本轮未取得 UNESCO / OECD 英文点值） | 无变化 | UNESCO / OECD | 测量方法须注明 | 否 |
| RL-01 人口结构 | — | 未触发 | 基线 | UN WPP 2024 | 人口连续 2 年负增长 | 是 |
| RL-02 收入分配 | — | 未触发 | 基线 | OECD | 基尼 >0.45 连续 2 年 | 是 |
| RL-03 老龄化 | — | 待裁决（日本旧值约 29.3% 高于 28% 阈值） | 更新 | 国家统计 / UN WPP | 65+ 占比 >28% 或总抚养比 >60% | 是 |
| RL-04 社会保障 | — | 未触发 | 基线 | ILO / 各国主管机关 | 主要险种覆盖率 <50% | 是 |
| RL-05 就业 | — | 未触发 | 基线 | ILOSTAT / 自报口径 | 失业率高企且参与率持续下降 | 是 |
| G01 人口与家庭政策 | — | 已登记 | 基线 | stat.go.jp / KOSIS | 事件触发 + 年度 | 是 |
| G02 收入分配与税收 | — | 已登记 | 基线 | OECD / 各国统计局 | 年度 | 是 |
| G03 社会保障与福利 | — | 已登记 | 基线 | ILO / 各国主管机关 | 事件触发 + 年度 | 是 |
| G04 城市化与社区 | — | 已登记 | 基线 | UN-Habitat / UN WUP | 年度 | 是 |
| G05 风险与公共危机 | — | 已登记 | 基线 | WHO / 各国应急主管机关 | 事件触发 + 年度 | 是 |
| UN WPP 2024 | — | 世界人口 82 亿（2024），2080s 中期达峰约 103 亿 | 基线 | https://population.un.org/wpp/ | 第 28 版；中位估计 | 是 |

> K01–K08、RL-01–RL-05、G01–G05 的活值与阈值状态在此维护；阈值为 ex-ante 预校准，回测窗口 2027-06。

## 二、已修正事实清单（首期为空，产生修正后逐条补记）

```
【已修正事实清单 — 首期为空，产生修正后逐条补记，格式如下】
- ❌ 不得再称"…"——正确结论为…。[Source: URL, 年份]
```

- 防回退规则：每次运行前必须完整继承本清单；与清单冲突的旧结论不得复活。
- 首期（2026-11）：无修正条目。
- 2026-12（重建后首期基线）：无修正条目。

## 三、来源清单（持续维护）

| # | 来源 | 层级 | 官方 URL | 状态 |
|---|---|---|---|---|
| 2 | 日本総務省統計局 | P0 | https://www.stat.go.jp/ | 已核验（入口） |
| 3 | 韓国 統計庁 KOSIS | P0 | https://kosis.kr/ | 已核验（入口） |
| 4 | 韓国 行政安全部 | P0 | https://www.mois.go.kr/ | 已核验（入口） |
| 5 | UN World Population Prospects 2024 | P1 | https://population.un.org/wpp/ | 已核验 |
| 6 | UN World Urbanization Prospects 2025 | P1 | https://population.un.org/wup/ | 已核验 |
| 7 | OECD Income Distribution Database | P2 | https://data.oecd.org/inequality/income-inequality.htm | 已核验（入口） |
| 8 | OECD Data | P2 | https://data.oecd.org/ | 已核验（入口） |
| 9 | World Bank WDI | P2 | https://data.worldbank.org/ | 未核验（入口） |
| 10 | ILOSTAT | P2 | https://ilostat.ilo.org/ | 已核验（入口） |
| 11 | UN Data | P2 | http://data.un.org/ | 未核验 |
| 12 | 国立社会保障・人口問題研究所 | P2 | https://www.ipss.go.jp/ | 未核验 |
| 13 | UN DESA | P4 | https://www.un.org/en/desa/ | 未核验 |
| 14 | WHO | P4 | https://www.who.int/ | 未核验 |
| 15 | UN-Habitat | P4 | https://unhabitat.org/ | 未核验 |
| 16 | Eurostat | P2 | https://ec.europa.eu/eurostat/web/main/home | 已核验（入口） |
| 17 | ONS（英国国家统计署） | P2 | https://www.ons.gov.uk/ | 已核验（入口） |
| 18 | World Bank PIP / UHC | P2 | https://data.worldbank.org/indicator/SI.POV.GINI | 部分核验（入口） |
| 19 | UN WPP 2024 新闻稿 | P1 | https://www.un.org/sustainabledevelopment/blog/2024/07/press-release-wpp2024/ | 已核验 |
| 20 | UN WUP 2025 摘要发布预告 | P1 | https://www.un.org/sustainabledevelopment/blog/2025/11/media-advisory-wup2025/ | 已核验 |

---

## 四、2026-12 重建基线论断登记（run_id 3c5ab4fbbe86）

> 本轮契约链 P1–P7；本表为报告层补充，与台账活值分离。每条含 claim_id、信息等级与证据指针。

| 编号 | 论断（摘要） | 信息等级 | 证据 | 对应报告节 |
|---|---|---|---|---|
| 0001 | 世界人口 82 亿（2024），2080s 中期达峰约 103 亿；63 国已达峰 | verified | rec-1 / rec-2 | 一、三、四 |
| 0002 | 超低生育率扩散；韩国 2025 TFR 0.799 | verified | rec-1 / rec-11 | 一、二 |
| 0003 | 欧盟 65+ 占比 22%（2025）；中位年龄 44.9 岁 | verified | rec-5 / rec-8 | 一、三、四 |
| 0004 | 日本 2026-11 失业率 2.5%；2026-12-01 人口 1.2239 亿 | media_unverified | rec-10 | 一、四、八 |
| 0005 | 韩国 2026 人口推计 5185 万；TFR 0.799；失业率 2.0% | media_unverified | rec-11 | 一、四、八 |
| 0006 | 欧盟人口 451,990,314；2026-10 失业率 6.2% | media_unverified | rec-6 | 一、八 |
| 0007 | 欧盟临时保护 438 万（2026-10-31） | media_unverified | rec-7 | 一、八 |
| 0008 | 世界城市人口 45%（2025）；巨型城市 33 个 | verified | rec-3 / rec-4 | 一、三、四 |
| 0009 | 世界银行 PIP 美国 2024 基尼 41.8（0–100 口径） | media_unverified | rec-12 | 一、六、八 |
| 0010 | 约 46 亿人缺基本卫生服务；覆盖率 2015 年起停滞 | media_unverified | rec-13 | 一、五、八 |
| 0011 | 英国 90+ 人口 64.5 万；老年抚养比 285 | verified | rec-8 / rec-9 | 三、四 |

### 假设核验进度（2026-12）

| 假设 | 状态 |
|---|---|
| H1 日本 65+ 最新官方点值 | 待核实 |
| H2 韩国居民登记 / KOSIS 口径映射 | 待核实 |
| H3 OECD IDD 可支配收入基尼表值 | 待核实（入口拦截） |
| H4 各国社保分险种覆盖率与支出占比 | 待核实 |
| H5 ILOSTAT ILO 口径序列 | 待核实（入口拦截） |
| H6 媒体转述数值 | **已消号**（本期全部回溯官方来源） |

统计：新增 5 条 / 修正 0 条 / 无变化 3 条 / 假设核验进度 1/6。
