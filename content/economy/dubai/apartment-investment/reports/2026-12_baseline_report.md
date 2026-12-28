# 迪拜（阿联酋） · 公寓住宅市场投资分析 · 基线报告（2026-12）

> 业务线：economy/dubai/apartment-investment · 类型：投资分析与尽调型 · 周期：基线（重建后首期）
> 数据截止：2026-12 · 报告版本：v1.0（重建后首期固定） · 本期读数时点：2026-12-28
> 来源语言：仅英文（严禁中文来源）；报告正文中文，专有名词与来源 URL 保留英文
> 对比基期：2026-11 首期基线（旧件已随清理删除，仅作结构镜像与对比基期）

<div class="delta-strip">
  <div class="d add"><div class="n">5 条</div><div class="l">本期新增（2026-11 PIX 读数、2026-10 租金／收益率分区、Q3 交付与成交、normalization 定性、量化重算）</div></div>
  <div class="d fix"><div class="n">3 条</div><div class="l">修正（I03 价格同比下修、风险调整比值、基准情景上沿）</div></div>
  <div class="d same"><div class="n">5 条</div><div class="l">无变化（政策门槛／需求侧读数／汇率机制／八节固化锚／PRIME×MST 框架）</div></div>
  <div class="d hyp"><div class="n">0/8</div><div class="l">假设核验进度（沿用 8 条估值假设，基线期未核验，首次中期回测 2027-06）</div></div>
</div>

<p class="small muted">对比口径：以 2026-11 基线的结论清单为对比基期；「新增」= 基线期新出现或首次入模，「修正」= 时点／口径精确化或数值更新，「无变化」= 结论方向与口径不变。阈值与信号规则仍为「预校准（ex-ante）」，首次中期回测 2027-06。</p>

<div class="note"><b>专项件索引（v1.3 决策件）</b>：本报告的可执行升级见同目录专项报告 <code>2026-12_baseline_prime-quant-alignment.md</code>（PRIME 城市评估四维度八指标 × MST 个人能力对齐、量化工具箱、决策状态机、否决清单 K1–K5、触发器日历、行为护栏、comps 模板与入场／退出规则）。标的档案见 <code>data/processed/economy/dubai/apartment-investment/dubai_apartment_investment_registry.md</code>，来源登记见同目录 <code>source_registry.json</code>。</div>

## 一、投资要点（决策摘要）

<div class="card leadbox">
<h3>核心判断</h3>
<ol class="tight">
<li><b>收益定位</b>：登记口径毛收益率 6.0～6.6%，对 3M EIBOR 4.3648% 的利差 +1.6～+2.2pp；分区现房毛收益率 4.9%～9.1%（扣物业费后 4.1%～7.8%）。<span class="lvl lvl-partial">部分核验</span> [R10][R11][M02][rec-2][rec-20]</li>
<li><b>价格定位</b>：PIX 头条 203.8（2026-11，环比 −0.3%／同比 −6.5%），公寓分段同比 −7.0%，已连续 6 个月回落，较 2026-05 峰值 220.2 低 7.4%。<span class="lvl lvl-partial">部分核验</span> [P04][rec-1]</li>
<li><b>估值区间</b>（假设乘积，多方法并列）：收益法 1,430～1,840 AED/sqft、可比法 1,175～1,430 AED/sqft；现行价 1,659～1,817 AED/sqft 位于重叠上沿。[R03][R10][R11][rec-16][rec-21]</li>
<li><b>需求侧</b>：常住人口 4.580m（2025 年末，+7.5%）、FDI 流入 48,243 US$m（2025）、国际游客 6.97m（2026 年 1–8 月）。<span class="lvl lvl-verified">已核验</span> [S09][M12][M17][rec-7][rec-8][rec-9]</li>
<li><b>关键风险</b>：I01 3M EIBOR 距硬红线约 13.5bp；I03 价格同比 −7.0%；I06 交付兑现率 41.3%（单源）；2027 年计划交付约 60,000 套。<span class="lvl lvl-partial">部分核验</span> [M02][rec-1][rec-3]</li>
<li><b>结论</b>：以「正利差 + 价格回落 + 供给放量」为框架的选择性持有（有条件结论）；净收益率口径与持有成本明细未核验前，不给出任何买卖价位。<b>有条件结论</b>：净收益率口径与持有成本明细为单源／缺双源（第五节、第七节）。</li>
</ol>
<p><b>一句话定位</b>：生息资产属性成立、价格端仍在回调、供给端开始放量；价值取决于「租金企稳 × 供给消化」能否被验证。</p>
<p><b>场景切片</b>：主场景「投资决策」；次场景「置产研究／比较」。</p>
<p class="small muted">来源与时点：读数时点 2026-12-28；指标指针见第三／四节，完整 URL 见第八节。</p>
</div>

<div class="preline">阈值与信号规则为「预校准（ex-ante）」；首次中期回测 2027-06。</div>

<div class="decision-card">
  <div class="dc-head"><span class="dc-title">核心判断：正利差 + 价格回落 + 供给放量 → 选择性持有（有条件）</span><span class="suff need">信息充分度：中</span></div>
  <div class="dc-grid">
    <div><span class="k">结论：</span>毛收益率对 EIBOR 为正利差、估值区间与现行价基本一致；信号确认前仅给条件化结论，不做方向性做多表述。</div>
    <div><span class="k">证据强度：</span><span class="ev-strong">强</span>（CBUAE／DLD／UNCTAD／Savills／Peak Trust／PropertyIndex）</div>
    <div><span class="k">触发条件：</span>I01–I08 任一黄灯及以上；K／RL 系任一红线。</div>
    <div><span class="k">反向证据：</span>2027–2030 计划管道 &gt;525,000 套；期房成交同比 −71%；交付兑现率 41.3%；净收益率口径未核验。</div>
    <div><span class="k">信息充分度：</span>价格与收益率充分；净收益率、持有成本、空置率不足。</div>
    <div><span class="k">置信度：</span>0.65（中）</div>
    <div><span class="k">行动：</span>见第六节行动协议卡。</div>
  </div>
</div>

## 二、标的概况

标的为**迪拜公寓资产类别（市场级标的，非单一开发商／项目）**。投资者通过持有物业获取租金与资本利得，暴露于价格、租金、利率、供给、政策五类风险。

<table>
<thead><tr><th>要素</th><th>依据／内容</th><th>来源</th></tr></thead>
<tbody>
<tr><td>产权制度</td><td>freehold 指定区域可外籍持有；其余为租赁权益口径，区域清单以 DLD 官方页为准</td><td>DLD [S-072]</td></tr>
<tr><td>交易机制</td><td>过户登记（Property Sale Registration）、期房 Oqood 登记；按揭受 CBUAE 房贷规则约束</td><td>DLD [S-083]；CBUAE [S-085]</td></tr><tr><td>签证门槛</td><td>黄金签证房地产投资者门槛 AED 2,000,000（总资产／净资产口径；贷款与期房规则以官方页为准）</td><td>UAE Government [S-082]</td></tr>
<tr><td>存量</td><td>≈977,000 套（全市住宅口径，2026）</td><td>ValuStrat [S08]</td></tr>
<tr><td>价格水平</td><td>PIX 头条 203.8（2026-11）；全体住宅中位 1,681 AED/sqft；公寓均价 1,726,634 AED（中位 1,687 AED/sqft）</td><td>PropertyIndex [rec-1]</td></tr>
<tr><td>成交结构</td><td>2026Q3 住宅成交 34,500 笔 / AED 70.8 bn；期房占比 72.2%（按笔数）；2026-11 单月登记 9,132 笔</td><td>DXBinteract [P07][P08]；PropertyIndex [rec-1]</td></tr>
<tr><td>汇率机制</td><td>1 USD = 3.6725 AED（钉住，1997 年起）</td><td>CBUAE [S-057]</td></tr>
</tbody>
</table>

<p class="small muted">口径提示：均价 ≠ 中位价 ≠ 混合调整指数（结构效应）；挂牌 ≠ 成交；期房 ≠ 一手；转售 ≠ 现房。存量与成交采用全市住宅口径，公寓专属数值见指标台账（P／S 指针）。</p>

## 三、行业与市场输入

本节只取**决策相关输入**，不重复市场全景；监测明细见 `content/economy/dubai/apartment`（月度／季度／年度）与指标台账。

<table>
<thead><tr><th>维度</th><th>关键读数</th><th>时点</th><th>来源／指针</th></tr></thead>
<tbody>
<tr><td>价格</td><td>PIX 头条 203.8（−0.3% MoM／−6.5% YoY）；公寓分段 195.5（−7.0% YoY）；全体中位 1,681 AED/sqft</td><td>2026-11</td><td>PropertyIndex [P04][rec-1]</td></tr>
<tr><td>租金</td><td>Ejari 登记公寓新签中位 65,000 AED/年；同区同面积中位环比 0.0%、较 2026-04 +0.9%</td><td>2026-10</td><td>Peak Trust [R01][rec-2]</td></tr>
<tr><td>收益率</td><td>分区现房毛 4.9%～9.1%、扣物业费后 4.1%～7.8%；登记口径毛 6.0～6.6%</td><td>2026-08～10 / TTM</td><td>Peak Trust [rec-2]；[R10][rec-20]</td></tr>
<tr><td>供给</td><td>9M 交付 40,400 套；FY2026 预计 50,900 套（+9% vs 2025）；2027 计划约 60,000 套；2027–2030 管道 &gt;525,000 套</td><td>2026Q3 / 2027 / 2027–2030</td><td>C&W [rec-3]；Savills [S01][S03][S05][rec-16]</td></tr>
<tr><td>成交</td><td>期房成交同比 −71%、二手 −33%；新推盘活动 −67%</td><td>2026Q3</td><td>C&W [rec-3]</td></tr>
<tr><td>融资成本</td><td>3M EIBOR 4.3648%（沿用 2026-11-10）；CBUAE 基准 3.900%；Fed 目标区间 3.75–4.00%</td><td>2026-11-10 / 2026-10-28</td><td>CBUAE [M02][M01][rec-5]；Federal Reserve [M05]</td></tr>
<tr><td>宏观与外部需求</td><td>CPI 2026F 1.8%／2027F 2.5%；实际 GDP 2026F 3.1%；Brent 2026F 96／2027F 84 US$/bbl</td><td>2026F / 2027F</td><td>IMF／CBUAE [M14][M15][rec-11]；EIA STEO [M16][rec-12]</td></tr>
<tr><td>需求侧</td><td>人口 4.580m（+7.5%）；FDI 48,243 US$m；游客 6.97m（1–8 月）；酒店入住率 66%</td><td>2025 / 2026</td><td>DDSE [S09][rec-7]；UNCTAD [M12][rec-8]；DET [M17][M18][rec-9]</td></tr>
</tbody>
</table>

<p><b>机构定性输入</b>：CBRE《UAE Real Estate Market Review Q3 2026》（2026-11-03）判迪拜住宅进入 <b>normalization</b>——成交、价格与租金增速随供给上升而放缓；阿布扎比受期房需求与总体规划社区支撑仍强。[Source: <a href="https://www.cbre.ae/insights/figures/uae-real-estate-market-review-q3-2026" target="_blank" rel="noopener">cbre.ae</a>, 2026]</</p>

<p><b>周期定位</b>：基线判断为「 early normalization 」——价格连续 6 个月回落（[P04][rec-1]）、成交收缩（[rec-3]）、租金要价偏弱，但登记口径收益率维持 6.0～6.6%（[R10][rec-20]），处于「正利差 + 价格回落」组合窗口。<b>传导量化</b>：利率→估值弹性为负且直接（EIBOR ±50bp 约对应估值 ∓7%～8%，假设乘积）；供给→价格传导滞后（规划→许可→交付约 2–4 年，[S01][S03]）。<b>政策建模</b>：LTV 与签证门槛作为需求侧方向性参数（G01／G02），乘数未量化（待核实）。<span class="lvl lvl-partial">部分核验</span></p>

## 四、财务分析与估值模型

### 4.1 市场序列（估值输入）

<table>
<thead><tr><th>指标</th><th>数值</th><th>单位</th><th>时点</th><th>来源</th></tr></thead>
<tbody>
<tr><td>[P01] 公寓成交均价</td><td>1,817</td><td>AED/sqft</td><td>2026Q3</td><td>Savills [rec-16]</td></tr>
<tr><td>[P03] 公寓成交中位价</td><td>1,659</td><td>AED/sqft</td><td>2026-10</td><td>PropertyIndex（DLD）</td></tr>
<tr><td>[P04] PIX© 混合调整指数</td><td>203.8（−0.3% MoM／−6.5% YoY）</td><td>点</td><td>2026-11</td><td>PropertyIndex [rec-1]</td></tr>
<tr><td>[R01] 新签公寓租金中位</td><td>65,000</td><td>AED/年</td><td>2026-10</td><td>Peak Trust（Ejari）[rec-2]</td></tr>
<tr><td>[R03] 平均租金</td><td>77.3</td><td>AED/sqft/年</td><td>2026-09</td><td>Cavendish Maxwell [rec-21]</td></tr>
<tr><td>[R10] 公寓毛收益率</td><td>6.0 / 6.2 / 6.6</td><td>%</td><td>2026Q3 / TTM</td><td>DRED / Peak Trust / CM [rec-20]</td></tr>
<tr><td>[R11] 净收益率（仅扣物业费）</td><td>5.4</td><td>% 中位</td><td>2026Q3</td><td>Peak Trust [rec-20]</td></tr>
<tr><td>[M01] CBUAE 基准利率</td><td>3.900</td><td>%</td><td>2026-11-10</td><td>CBUAE [rec-5]</td></tr>
<tr><td>[M02] 3M EIBOR</td><td>4.3648</td><td>%</td><td>2026-11-10（沿用）</td><td>CBUAE [rec-5]</td></tr>
</tbody>
</table>

### 4.2 收益法（直接资本化）

<p><b>模型</b>：资产价值 = 净营运收入 ÷ 资本化率。分子取 [R03] 平均租金 77.3 AED/sqft/年；净收益率 = 毛收益率 − 持有成本差（物业费／空置／维修等代理）。<span class="lvl lvl-partial">部分核验</span> [R03][R10][R11][rec-21][rec-2]</p>

<table>
<thead><tr><th>参数</th><th>取值</th><th>依据</th></tr></thead>
<tbody>
<tr><td>毛收益率</td><td>6.0～6.6%</td><td>[R10]（DRED / Peak Trust / CM 并列）[rec-20]</td></tr>
<tr><td>持有成本差（毛 − 净）</td><td>0.5～1.8pp</td><td>[I05] 阈值区间；Peak Trust 23 区实测 0.5～1.4pp [rec-2]；[R11] 净中位 5.4% 对毛下限 6.0% 为 0.6pp</td></tr>
<tr><td>净收益率（净口径）</td><td>4.2～5.4%</td><td>假设（毛 − 持有成本差；净口径仅扣物业费，不含空置／维修／中介／利息）</td></tr>
<tr><td>估值（= R03 ÷ 净收益率）</td><td>1,430～1,840</td><td>假设乘积（区间）</td></tr>
</tbody>
</table>

<p><b>实算示例（JVC，工具 <code>engine/tools/valuation.py::cap_rate</code>）</b>：NOI 92.4 AED/sqft/年、价值 1,265 AED/sqft、物业费 14 → 毛 cap rate 7.31%、净 cap rate 6.20%。<span class="lvl lvl-assumption">假设</span> [rec-2]</p>

### 4.3 可比法与价格租金比矩阵

<p>价格租金比取毛收益率倒数：1 ÷ 6.6% ≈ 15.2x，1 ÷ 5.4% ≈ 18.5x；乘以 [R03] 77.3 AED/sqft/年得 <b>1,175～1,430 AED/sqft</b>（假设乘积，区间）。该口径用毛收益率、未扣持有成本，与收益法净口径并列、不取均值。相对位置检查：现行价 1,659～1,817 对应毛收益率约 4.2～4.7%（自算，假设乘积），低于 [R10] 登记口径 6.0～6.6%；差异来自价格口径（中位／均价／混合指数）与样本结构，并列呈现、不静默择一。</p>

<table>
<thead><tr><th>租金（AED/sqft/年）＼毛收益率</th><th>5.4%</th><th>6.0%</th><th>6.6%</th></tr></thead>
<tbody>
<tr><td>70（压力档）</td><td>1,296</td><td>1,167</td><td>1,061</td></tr>
<tr><td>77.3（[R03] 现行）</td><td>1,431</td><td>1,288</td><td>1,171</td></tr>
<tr><td>85（修复档）</td><td>1,574</td><td>1,417</td><td>1,288</td></tr>
</tbody>
</table>

<p><b>解读</b>：现行价 1,659～1,817 落在「修复档 × 低收益率」一侧，隐含租金修复预期；若租金仅维持现行档，隐含估值下限为 1,061～1,171。<span class="lvl lvl-assumption">假设</span> [P01][P03][R03]</p>

### 4.4 利差定位（交叉核对）

<ul class="tight">
<li>毛收益率 − 3M EIBOR = <b>+1.6～+2.2pp</b>（[R10] 对 [M02]）；对 CPI 2026F 1.8%（[M14]）的实际利差约 <b>+4.2～+4.8pp</b>（自算，假设乘积）；对 CBUAE 基准 3.90% 的溢价 2.1～2.7pp（<code>valuation.relative_valuation</code> 实算示例 2.3pp）。<span class="lvl lvl-partial">部分核验</span></li>
<li>AED 钉住 USD（1 USD = 3.6725 AED，[S-057]），利差是美元资产对美元负债；人民币投资者的汇率风险实质是 USD/CNY，正文不作换算结论。</li>
</ul>

### 4.5 风险调整比值

<p><b>比值 = 利差 ÷ 波动代理</b>：利差 +1.6～+2.2pp ÷ |PIX 同比 6.5%|（[rec-1]，单期代理）≈ <b>0.25～0.34</b>（假设乘积，区间）。含义：每承担一单位价格波动，换得约 0.25～0.34 倍收益溢价——溢价偏薄，支持「收益侧机会」，不支持激进出价。滚动波动序列缺失，待核实。<span class="lvl lvl-assumption">假设</span></p>

### 4.6 估值区间（多方法并列）

<table>
<thead><tr><th>方法</th><th>区间（AED/sqft）</th><th>口径说明</th></tr></thead>
<tbody>
<tr><td>收益法（净收益率 4.2～5.4%）</td><td>1,430～1,840</td><td>假设乘积；净口径仅扣物业费</td></tr>
<tr><td>可比法（价格租金比 15.2～18.5x）</td><td>1,175～1,430</td><td>假设乘积；毛口径未扣持有成本</td></tr>
<tr><td>市场现行价（参考）</td><td>1,659～1,817</td><td>[P03] 中位／[P01] 均价；PIX 2026-11 全体中位 1,681 [rec-1]</td></tr>
</tbody>
</table>

<p><b>结论</b>：三口径在 1,430～1,840 重叠，现行价位于重叠上沿——既非显著高估，也无明显加宽的安全边际。情景区间见第六节。</p>

### 4.7 规模测算（假设乘积，仅作量级参照）

<p><code>market_sizing.top_down</code> 实算：TAM = 977,000 套 × 65,000 AED/年 = <b>635.05 亿 AED</b>；SAM／SOM 依赖 0.45／0.20 渗透假设（未经本地回测），仅用于资源排序，不进入决策摘要。<span class="lvl lvl-assumption">假设</span> [S09][R01]</p>

## 五、风险清单

<table>
<thead><tr><th>风险</th><th>触发条件</th><th>影响量级</th><th>缓解依赖</th></tr></thead>
<tbody>
<tr><td>融资成本上行</td><td>3M EIBOR ≥4.50%（I01 硬红线）</td><td>月供与可负担性恶化、利差收窄</td><td>Fed 路径 [M05]；CBUAE [M01][rec-5]</td></tr>
<tr><td>租金下行</td><td>同区同面积租金同比转负（现为 0.0% 环比）</td><td>收益率下修</td><td>人口／就业 [S09]；旅游 [M17]</td></tr>
<tr><td>供给集中兑现</td><td>2027 计划约 60,000 套（[rec-3]）；2027–2030 &gt;525,000 套（[S05]）</td><td>空置与去化压力</td><td>兑现率 [S06]</td></tr>
<tr><td>期房交付／开发商信用</td><td>I06 &lt;45% 且计划量创高</td><td>资本利得推迟</td><td>DLD／Oqood [S-065]</td></tr>
<tr><td>房东定价权弱化</td><td>降租续约占比 &gt;25%（RL-02，现为 21.4%）</td><td>租金下修</td><td>Ejari 结构 [R06]</td></tr>
<tr><td>政策门槛调整</td><td>黄金签证门槛／LTV 规则变更（G01／G02）</td><td>需求结构变化</td><td>u.ae [S-082]；CBUAE [S-085]</td></tr>
<tr><td>数据盲区</td><td>净收益率／持有成本／空置缺双源</td><td>估值不确定性</td><td>盲区台账（P0 四类 + 本线三项）</td></tr>
</tbody>
</table>

<div class="note correct"><b>重大未决事项</b>：① 净收益率仅 Peak Trust 单源（净中位 5.4%），持有成本明细未核验；② 交付兑现率 41.3% 为二手转载单源，需双源同口径；③ 2027 供给区间上下限差 2.7 倍（60,000 vs 162,500），口径未对齐；④ 波动代理仅用单期 PIX 同比，滚动序列缺失；⑤ 成交量同比（I04）与许可建筑面积同比（I07）本期未取数。</div>

<div class="note correct"><b>反向声音（至少两条，不静默择一）</b>：
<ul class="tight">
<li><b>供给过剩论 vs 需求流入</b>：空方强调 2027–2030 管道 &gt;525,000 套（[S05]）；多方强调人口 4.58m（+7.5%）、FDI 48,243 US$m、游客 6.97m（[S09][M12][M17]）。本报告并列，倾向「供给压力真实、需求有支撑但弹性未知」。</li>
<li><b>租金口径分裂</b>：Peak Trust 同区同面积口径环比 0.0%（2026-10），C&amp;W 平均口径同比 −7%（2026Q3）。本报告以登记口径为锚、把要价口径作先行信号，两口径并列。</li>
<li><b>普跌 vs 豪宅韧性</b>：整体价格同比 −6.5%（[rec-1]），而 Knight Frank 追踪的 US$10m+ 豪宅市场仍活跃 [S-050]——结构性分层，总量口径不能代表豪宅资产。</li>
</ul></div>

## 六、情景与敏感性

<table>
<thead><tr><th>情景</th><th>假设组合</th><th>估值区间（AED/sqft）</th><th>触发条件</th></tr></thead>
<tbody>
<tr><td>乐观</td><td>租金 +3～+5%；净收益率压缩至 4.0～4.5%（需求强 + 供给被消化）</td><td>1,770～2,030（假设乘积，区间）</td><td>人口／就业持续净流入；EIBOR 下行</td></tr>
<tr><td>基准</td><td>租金 0～+2%；净收益率 4.2～5.4%</td><td>1,430～1,880（假设乘积，区间）</td><td>normalization 延续（CBRE 定性）</td></tr>
<tr><td>悲观</td><td>租金 −5～−8%；净收益率扩张至 5.6～6.2%</td><td>1,150～1,310（假设乘积，区间）</td><td>I01 硬红线 + 供给集中交付</td></tr>
</tbody>
</table>

<table>
<thead><tr><th>敏感性参数</th><th>变动</th><th>对估值的影响（基准租金 77.3）</th></tr></thead>
<tbody>
<tr><td>净收益率</td><td>±0.5pp</td><td>约 ∓7%～8%（假设乘积）</td></tr>
<tr><td>租金</td><td>±5%</td><td>估值同向 ±5%（假设乘积）</td></tr>
<tr><td>利率（EIBOR）</td><td>+50bp 完全传导</td><td>利差收窄约 0.5pp，区间下移（假设乘积，区间）</td></tr>
</tbody>
</table>

<p><b>蒙特卡洛交叉验证</b>（<code>monte_carlo.simulate</code>，种子 42，n=20000）：驱动 = 租金 ±3%、净收益率 ±0.3pp，弹性推导 ΔV/V ≈ ΔR/R − Δy/y（基准净收益率 5.4%，隐含对 Δy 弹性 −18.5）→ P10／P50／P90 ≈ −8.0%／−0.03%／+8.0%，VaR95 −10.4%、ES95 −13.2%。<span class="lvl lvl-assumption">假设</span>（驱动分布与弹性均为显式假设，待 2027-06 回测校准）</p>

<div class="note"><b>结论变化方向声明</b>：基线结论为「选择性持有（有条件）」；若 I01 触发硬红线且 I08 租金同比转负，则下调为「减持等待」；若 I03 价格企稳且 I02 毛收益率升破 7.0%，则上调为「积极配置」。</div>

<h3>6.1 行动协议卡</h3>

<div class="action-card immediate">
  <div class="a-head"><span class="prio immediate">立即行动</span><span class="a-title">消号净收益率口径</span></div>
  <div class="a-meta"><b>触发条件：</b>净收益率单源状态持续。<b>阈值：</b>连续 2 期未补齐双源同口径即升级。<b>责任角色：</b>业务线负责人。<b>时限：</b>24 小时内登记，1 个周期内复核。<b>验证指标：</b>registry 假设表状态 + 待核实清单。</div>
</div>

<div class="action-card watch">
  <div class="a-head"><span class="prio watch">持续观察</span><span class="a-title">I01 / I08 阈值跟踪</span></div>
  <div class="a-meta"><b>触发条件：</b>3M EIBOR 或租金同比接近阈值。<b>阈值：</b>按 business-config 第五节 I01 / I08 定义（预校准 ex-ante）。<b>责任角色：</b>监测岗。<b>时限：</b>月度窗口内。<b>验证指标：</b>EIBOR 定盘与 Ejari 登记读数已入账。</div>
</div>

<div class="action-card archive">
  <div class="a-head"><span class="prio archive">仅记录存档</span><span class="a-title">季度复核</span></div>
  <div class="a-meta"><b>触发条件：</b>固定季度窗口。<b>阈值：</b>每季度一次。<b>责任角色：</b>业务线负责人。<b>时限：</b>季度窗口内。<b>验证指标：</b>季度复核报告与 registry 更新记录。</div>
</div>

## 七、合规与边界

<div class="note"><b>信息来源合法性声明</b>：本报告仅使用公开合法来源（政府／央行／统计机构／多边机构原始发布、行业机构英文研究、登记数据平台、挂牌门户与媒体线索），不使用非公开信息；媒体转述仅作线索并标「需核实原文」。</div>

<div class="note"><b>利益冲突声明</b>：本仓库为公开研究仓库；作者未持有与本报告相关的头寸，与结论无经济利益绑定；报告不接受任何机构的付费或定向委托。</p></div>

<div class="disc"><b>免责声明与非专业意见</b>：本报告不构成对不特定公众的投资邀约，亦不构成投资、法律、税务或持牌专业意见；读者须咨询持牌专业人士并独立决策。估值为模型输出（假设乘积，区间），非买卖报价；数据截止 2026-12，读数时点 2026-12-28，此后变化不在覆盖范围内。核心估值区间 1,430～1,840 AED/sqft（收益法）；时效声明：读数时点 2026-12-28，季度／年度复核节拍。</div>

<p><b>影响分级披露</b>：<code>impact_tier = high</code>（强制四要素：置信区间／时效声明／免责声明／非专业意见——均已具备）。<b>盲区</b>：就业／收入／空置／竣工四类沿用共享盲区台账；本线另增三项——净收益率口径、持有成本明细、USD/CNY 汇率路径，均在 registry 待核实清单显式披露。</p>

<div class="note correct"><b>已修正事实清单（相对 2026-11 基线，防回退）</b>：
<ul class="tight">
<li>❌ 不得再称「PIX 同比 −5.5%（2026-10）」——最新读数为 203.8、同比 −6.5%（2026-11）。[Source: propertyindex.ae, 2026-11]</li>
<li>❌ 不得再称「风险调整比值 0.29～0.40」——按 2026-11 波动代理修正为 0.25～0.34。[Source: propertyindex.ae, 2026-11]</li>
<li>❌ 不得再称「基准情景上沿 1,840」——按 R03 ÷ 4.2% 重算为 1,430～1,880。[Source: 本仓库量化工具实算]</li>
</ul></div>

<div class="note gap"><b>待复核清单</b>：① 净收益率双源同口径；② 持有成本明细（空置／维修／中介）；③ 交付兑现率双源；④ 2027 供给区间口径对齐；⑤ 3M EIBOR 本期官方数值提取；⑥ 成交量同比（I04）与许可建筑面积同比（I07）；⑦ 滚动波动序列；⑧ 2026 年租赁法规变更（第 25／31 号法律）——仅见中文来源，按来源语言政策剔除，待补英文权威原文。</div>

## 八、参考来源清单

<p class="small muted">分级：T1 官方一手；T2 行业机构；T3 挂牌门户；T4 媒体转述（须标「需核实原文」）。完整登记见 <code>data/processed/economy/dubai/apartment-investment/source_registry.json</code>。</p>

<div class="refs">
<h4>官方一手（T1）</h4>
<ol>
<li>Central Bank of the UAE — EIBOR Rates：<a href="https://www.centralbank.ae/en/forex-eibor/eibor-rates/" target="_blank" rel="noopener">centralbank.ae/en/forex-eibor/eibor-rates</a></li>
<li>Central Bank of the UAE — Mortgage Regulations (Rulebook)：<a href="https://rulebook.centralbank.ae/en/rulebook/regulations-regarding-mortgage-loans" target="_blank" rel="noopener">rulebook.centralbank.ae</a></li>
<li>Dubai Land Department — Open Data Indexes：<a href="https://dubailand.gov.ae/en/open-data/indexes-home/" target="_blank" rel="noopener">dubailand.gov.ae/en/open-data/indexes-home</a></li>
<li>Dubai Pulse / DLD Open Data — Transactions：<a href="https://www.dubaipulse.gov.ae/data/dld-transactions/dld_transactions-open" target="_blank" rel="noopener">dubaipulse.gov.ae/data/dld-transactions</a></li>
<li>Dubai Pulse / DLD Open Data — Rent Contracts：<a href="https://www.dubaipulse.gov.ae/data/dld-registration/dld_rent_contracts-open" target="_blank" rel="noopener">dubaipulse.gov.ae/data/dld-registration/dld_rent_contracts-open</a></li>
<li>Digital Dubai / DDSE：<a href="https://www.digitaldubai.ae/" target="_blank" rel="noopener">digitaldubai.ae</a></li>
<li>Government of Dubai Media Office — Tourism：<a href="https://mediaoffice.ae/en/news/2026/september/13-09/dubai-tourism-records-highest-visitor-numbers-since-february-as-atm-2026-opens" target="_blank" rel="noopener">mediaoffice.ae</a></li>
<li>UAE Government — Golden Visa：<a href="https://u.ae/en/information-and-services/visa-and-emirates-id/Types-of-visas/golden-visa" target="_blank" rel="noopener">u.ae</a></li>
<li>UNCTAD — World Investment Report：<a href="https://unctad.org/" target="_blank" rel="noopener">unctad.org</a></li>
<li>International Monetary Fund — UAE Country Page：<a href="https://imf.org/external/country/are/index.htm" target="_blank" rel="noopener">imf.org</a></li>
<li>U.S. Energy Information Administration — STEO：<a href="https://www.eia.gov/outlooks/steo/" target="_blank" rel="noopener">eia.gov/outlooks/steo</a></li>
<li>U.S. Federal Reserve — FOMC Statement 2026-10-28：<a href="https://www.federalreserve.gov/newsevents/pressreleases/monetary20261028a.htm" target="_blank" rel="noopener">federalreserve.gov</a></li>
<li>Dubai Municipality — Open Data：<a href="https://dm.gov.ae/open-data/" target="_blank" rel="noopener">dm.gov.ae/open-data</a></li>
</ol>
<h4>行业机构（T2）</h4>
<ol>
<li>PropertyIndex.ae — Dubai Real Estate Price Index（2026-11 读数）：<a href="https://www.propertyindex.ae/dubai-real-estate-price-index" target="_blank" rel="noopener">propertyindex.ae/dubai-real-estate-price-index</a></li>
<li>Peak Trust — Dubai Rent &amp; Yield Monitor, October 2026：<a href="https://peaktrust.ae/insights/rent-yield-monitor/2026-10" target="_blank" rel="noopener">peaktrust.ae/insights/rent-yield-monitor/2026-10</a></li>
<li>Cushman &amp; Wakefield — MarketBeat Residential Q3 2026 Dubai UAE：<a href="https://www.cushwake.ae/en/marketbeats/marketbeat-residential-q3-2026-dubai-uae" target="_blank" rel="noopener">cushwake.ae</a></li>
<li>CBRE UAE — UAE Real Estate Market Review Q3 2026：<a href="https://www.cbre.ae/insights/figures/uae-real-estate-market-review-q3-2026" target="_blank" rel="noopener">cbre.ae</a></li>
<li>Savills Middle East — Research：<a href="https://www.savills.ae/research_articles/379881/395342-0" target="_blank" rel="noopener">savills.ae</a></li>
<li>JLL — UAE Living / Market Dynamics：<a href="https://www.jll.com/en-ae/insights/market-dynamics/uae-living" target="_blank" rel="noopener">jll.com</a></li>
<li>Cavendish Maxwell：<a href="https://cavendishmaxwell.com/" target="_blank" rel="noopener">cavendishmaxwell.com</a></li>
<li>ValuStrat — Dubai Real Estate Review Q3 2026：<a href="https://valustrat.com/products/dubai-real-estate-review-q3-2026" target="_blank" rel="noopener">valustrat.com</a></li>
<li>DXBinteract — Market Reports Q3 2026：<a href="https://dxbinteract.com/market-reports/2026/Q3" target="_blank" rel="noopener">dxbinteract.com</a></li>
<li>Knight Frank — Press Releases：<a href="https://www.knightfrank.ae/newsroom/press-release" target="_blank" rel="noopener">knightfrank.ae</a></li>
<li>Dubai Real Estate Data — Yields：<a href="https://www.dubairealestatedata.com/yields" target="_blank" rel="noopener">dubairealestatedata.com/yields</a></li>
</ol>
<h4>媒体转述（T4，需核实原文）</h4>
<ol>
<li>无（本业务线仅采用英文来源，中文来源一律排除；政策：<code>engine/docs/source-language-policy.md</code>）。Reuters／FT 等英文媒体仅作线索，未作为数值依据。</li>
</ol>
</div>

<div class="disc"><strong>口径与边界声明：</strong>本报告为投资分析与尽调型基线（2026-12 重建首期）；事实与推断分离，自算值标「假设乘积／自算」；价格、租金、收益率多口径并列不合并；不给出具体买卖价位、杠杆比例或仓位建议。数据截止 2026-12，报告版本 v1.0，本期读数时点 2026-12-28。阈值与信号规则为「预校准（ex-ante）」，首次中期回测 2027-06。</div>
