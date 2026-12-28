# 迪拜（阿联酋） · 公寓住宅市场投资分析 · PRIME 城市评估 × MST 个人对齐专项报告（2026-12）

> 业务线：economy/dubai/apartment-investment · 类型：框架专项（基线家族） · 周期：基线（重建后首期）
> 数据截止：2026-12 · 报告版本：v1.0（重建后首期固定，继承旧专项 v1.3 框架） · 本期读数时点：2026-12-28
> 来源语言：仅英文（严禁中文来源）；对比基期：2026-11 首期基线及其专项件（旧件已删除，仅作结构镜像与对比基期）

<div class="delta-strip">
  <div class="d add"><div class="n">6 条</div><div class="l">本期新增（PRIME 八指标 2026-12 分档、MST 准备度、量化工具箱实算、入场判据现状、退出路径、触发器状态）</div></div>
  <div class="d fix"><div class="n">3 条</div><div class="l">修正（价格同比、风险调整比值、基准情景区间）</div></div>
  <div class="d same"><div class="n">20 条</div><div class="l">无变化（基线市场序列、阈值定义、K1–K5、comps 字段、护栏等）</div></div>
  <div class="d hyp"><div class="n">0/8</div><div class="l">假设核验进度（新增假设并入台账，等待 2027-06 回测）</div></div>
</div>

<p class="small muted">本文为<strong>框架专项报告</strong>（PRIME 城市评估四维度八指标 × MST 个人能力），与同目录基线报告 <code>2026-12_baseline_report.md</code> 配套使用；结论、区间与阈值定义以两文件并集为准。PRIME 原设计用于商业地产城市评估，此处应用于公寓（住宅）资产，属跨资产类别应用，口径差异在正文披露。</p>

<div class="card">
<h3>PRIME 八指标总表（城市层评估）</h3>
<table>
<thead><tr><th>维度</th><th>二级指标</th><th>本期分档</th><th>证据指针</th></tr></thead>
<tbody>
<tr><td rowspan="2"><b>P 公共服务潜力 Public Service</b></td><td>财经运转效率度</td><td>待核实</td><td>缺同口径财政效率数据</td></tr>
<tr><td>基础设施完善度</td><td>中</td><td>旅游复苏与酒店入住率 66% [M17][M18]；基建排名待核实</td></tr>
<tr><td rowspan="2"><b>R 资源利用潜力 Resource</b></td><td>金融资本充实度</td><td>强</td><td>FDI 48,243 US$m [M12]；EIBOR 体系 [M02]</td></tr>
<tr><td>人力空间拓展度</td><td>中</td><td>人口 4.58m（+7.5%）[S09]；劳动参与读数待核实</td></tr>
<tr><td rowspan="2"><b>M 市场发展潜力 Market</b></td><td>商业地产活跃度</td><td>中</td><td>成交 [P07][P08]、新推盘 [S07]、价格 [P04][rec-1]</td></tr>
<tr><td>居民消费水平度</td><td>待核实</td><td>CPI [M14]／GDP [M15] 代理；收入读数缺</td></tr>
<tr><td rowspan="2"><b>E 环境吸引潜力 Environment</b></td><td>宏观环境适宜度</td><td>中</td><td>GDP 2026F 3.1% [M15]；油价 Brent 96/84 [M16]</td></tr>
<tr><td>生态环境宜居度</td><td>待核实</td><td>缺气候／水资源／空气数据</td></tr>
</tbody>
</table>
<p class="small muted">方法：强／中／弱三档定性 + 证据指针；无同口径权威数据时标「待核实」，不打分、不外推。读数时点 2026-12-28。<span class="lvl lvl-partial">部分核验</span></p>

<h3 style="margin-top:1em">MST 自评结论（投资者层）</h3>
<p><b>心态 Mindset</b>：USD 计价资产、正利差窗口可持有，但价格已连续 6 个月回落，须接受买入后浮动亏损为常态；<b>技能 Skillset</b>：本报告提供 cap rate／可比销售／尽调清单全工具包，可独立执行；<b>工具 Toolset</b>：registry + 指标台账 + 来源登记册 + 生成器链已就位。<b>错配判定</b>：2.1 自评清单任一项触红线 → 整体结论降级为「暂不参与」。</p>

<h3 style="margin-top:1em">决策状态机（v1.3）</h3>
<table>
<thead><tr><th>状态</th><th>定义</th><th>当前判定</th></tr></thead>
<tbody>
<tr><td><b>Observe 观察</b></td><td>只跟踪与核验，不动作；最小数据集：I 系读数／可比销售／净收益率口径／供给指标</td><td><b>← 当前</b></td></tr>
<tr><td>Decide 决策</td><td>单笔决策窗口（≤24h），形成决策日志或回退</td><td>未进入</td></tr>
<tr><td>Act 执行</td><td>执行／放弃并记录理由</td><td>未进入</td></tr>
</tbody>
</table>
<p class="small muted">否决清单 K1–K5 见 5.1；关键假设边际影响排序见 4.7；触发器日历见 6.4；规范见 business-config 第十一节。</p>
</div>

## 一、投资要点（决策摘要）

<p class="small muted">PRIME 维度：M（市场发展潜力）｜执行层：MST</p>

<div class="card leadbox">
<h3>核心判断</h3>
<ol class="tight">
<li><b>城市层（PRIME）</b>：八指标 1 强／4 中／3 待核实，城市吸引力「中等偏上、数据缺口明显」；最强项为金融资本充实度（FDI 48,243 US$m [M12]），证据最弱项为财政效率与生态宜居。<span class="lvl lvl-partial">部分核验</span></li>
<li><b>收益定位</b>：登记口径毛收益率 6.0～6.6% 对 3M EIBOR 4.3648% 利差 +1.6～+2.2pp；分区现房 4.9%～9.1%。<span class="lvl lvl-partial">部分核验</span> [R10][M02][rec-2][rec-20]</li>
<li><b>估值区间</b>（假设乘积，多方法并列）：收益法 1,430～1,840、可比法 1,175～1,430 AED/sqft；现行价 1,659～1,817 位于重叠上沿。[R03][R10][rec-16][rec-21]</li>
<li><b>风险信号</b>：I01 距硬红线约 13.5bp、I03 公寓同比 −7.0%、I06 兑现率 41.3%——以黄灯／红灯为主，防御优先。<span class="lvl lvl-partial">部分核验</span> [M02][rec-1][rec-3]</li>
<li><b>执行结论</b>：三条入场组合判据均未满足 → <b>Observe</b>；判据满足前不启动收购动作。</li>
</ol>
<p><b>一句话定位</b>：城市有价值、资产有收益、纪律优先——个人参与者以「准备充分、研究驱动、纪律收购」的姿态等待触发。</p>
<p><b>场景切片</b>：主场景「投资决策」；次场景「置产研究／比较」。</p>
</div>

<div class="preline">阈值与信号规则为「预校准（ex-ante）」；首次中期回测 2027-06。</div>

<div class="decision-card">
  <div class="dc-head"><span class="dc-title">核心判断：PRIME 城市中上 × MST 能力齐备 → 有条件参与</span><span class="suff need">信息充分度：中</span></div>
  <div class="dc-grid">
    <div><span class="k">结论：</span>机会在收益侧而非价格侧；4.6 入场规则满足前，默认观察。</div>
    <div><span class="k">证据强度：</span><span class="ev-strong">强</span>（DLD／CBUAE／UNCTAD／Savills／Peak Trust／PropertyIndex）</div>
    <div><span class="k">触发条件：</span>I03 企稳 + I02 升破 7.0% 或估值落至基准区间下沿 + I01 回落（组合判据）。</div>
    <div><span class="k">反向证据：</span>2027–2030 管道 &gt;525,000 套；期房成交同比 −71%；3 项 PRIME 指标待核实。</div>
    <div><span class="k">信息充分度：</span>价格与收益率充分；财政效率、消费、生态、波动序列不足。</div>
    <div><span class="k">置信度：</span>0.65（中）</div>
    <div><span class="k">行动：</span>见 6.1 行动协议卡。</div>
  </div>
</div>

## 二、标的概况

<p class="small muted">PRIME 维度：R（资源利用潜力）｜执行层：MST</p>

<p>标的为<strong>迪拜公寓资产类别（市场级标的）</strong>。产权、交易机制与政策门槛见基线报告第二节；本节补充个人投资者的资金与资格准备。</p>

### 2.1 个人投资者准备度（执行层：MST）

<table>
<thead><tr><th>自评项</th><th>自答问题（自我作答，非外部）</th><th>红线（触发即暂停）</th></tr></thead>
<tbody>
<tr><td>流动性</td><td>计划持有期内是否会动用该笔资金？</td><td>持有期短于 5 年且无应急储备</td></tr>
<tr><td>汇率暴露</td><td>本币收入与美元计价按揭／租金是否错配？</td><td>USD/CNY 暴露无对冲安排且收入全为本币</td></tr>
<tr><td>杠杆观</td><td>把杠杆当工具还是陷阱？</td><td>用杠杆博价格涨幅（而非服务租金收入）</td></tr>
<tr><td>波动容忍</td><td>多大浮动亏损会影响睡眠？</td><td>无法容忍 −20% 级别回撤仍参与</td></tr>
<tr><td>技能自评</td><td>能否独立完成 cap rate／可比销售测算？</td><td>不能且无专业协助</td></tr>
</tbody>
</table>

<div class="note correct"><b>MST 错配警示（用户情境，必须披露）</b>：有投资理论（心态）但无交易分析能力（技能）→ 盲目买入；有好工具（工具）但风险承受力不匹配（心态）→ 市场下行时恐慌卖出。任一成立，本报告结论降级为「暂不参与」。</div>

<p><b>资金门槛参考</b>（假设乘积，区间）：按 [P03] 中位价 1,659 AED/sqft，75 m²（约 807 sqft）一居对应总价约 1.34m AED（约 US$365k）；120 m² 两居约 2.13m AED（约 US$580k）。<span class="lvl lvl-assumption">假设</span> [P03][R10]</p>

## 三、行业与市场输入

<p class="small muted">PRIME 维度：R / M（资源与市场）｜执行层：MST</p>

<table>
<thead><tr><th>维度</th><th>关键读数</th><th>时点</th><th>来源／指针</th></tr></thead>
<tbody>
<tr><td>价格</td><td>PIX 头条 203.8（−0.3% MoM／−6.5% YoY）；公寓 195.5（−7.0% YoY）；全体中位 1,681 AED/sqft</td><td>2026-11</td><td>PropertyIndex [P04][rec-1]</td></tr>
<tr><td>可比销售</td><td>同区同类型成交比对至少含：近 6 个月成交、分户型去化天数、带租成交价</td><td>滚动</td><td>DLD [S-053]；工具：标的档案比对表</td></tr>
<tr><td>租金</td><td>Ejari 新签中位 65,000 AED/年；同区同面积环比 0.0%、较 2026-04 +0.9%</td><td>2026-10</td><td>Peak Trust [R01][rec-2]</td></tr>
<tr><td>收益率</td><td>分区现房毛 4.9%～9.1%、净 4.1%～7.8%；登记口径毛 6.0～6.6%</td><td>2026-08～10 / TTM</td><td>[rec-2]；[R10][rec-20]</td></tr>
<tr><td>供给</td><td>9M 交付 40,400 套；FY2026 预计 50,900 套；2027 计划约 60,000 套；2027–2030 &gt;525,000 套</td><td>2026Q3 / 2027 / 2027–2030</td><td>[rec-3]；[S01][S03][S05][rec-16]</td></tr>
<tr><td>成交</td><td>期房 −71% YoY、二手 −33% YoY；新推盘 −67%</td><td>2026Q3</td><td>[rec-3]</td></tr>
<tr><td>融资成本</td><td>3M EIBOR 4.3648%（沿用 2026-11-10）；CBUAE 基准 3.900%</td><td>2026-11-10</td><td>[M02][M01][rec-5]</td></tr>
<tr><td>需求侧</td><td>人口 4.58m（+7.5%）；FDI 48,243 US$m；游客 6.97m（1–8 月）</td><td>2025 / 2026</td><td>[S09][M12][M17][rec-7][rec-8][rec-9]</td></tr>
</tbody>
</table>

<h3>3.1 PRIME 城市吸引力评估（八指标）</h3>

<table>
<thead><tr><th>维度</th><th>二级指标</th><th>分档依据</th><th>状态</th></tr></thead>
<tbody>
<tr><td rowspan="2"><b>P</b></td><td>财经运转效率度</td><td>无同口径财政效率数据（预算执行／透明度指数）</td><td>待核实</td></tr>
<tr><td>基础设施完善度</td><td>旅游与酒店复苏（游客 6.97m、入住率 66% [M17][M18]）佐证交通／通信承载力；基建排名待核实</td><td>中</td></tr>
<tr><td rowspan="2"><b>R</b></td><td>金融资本充实度</td><td>FDI 48,243 US$m（[M12]）；EIBOR 体系与银行间深度 [M02]；本地资本市场读数待补</td><td>强</td></tr>
<tr><td>人力空间拓展度</td><td>人口 4.58m（+7.5%）[S09]；劳动参与／收入结构待核实</td><td>中</td></tr>
<tr><td rowspan="2"><b>M</b></td><td>商业地产活跃度</td><td>2026Q3 成交 34,500 笔 / 70.8 bn AED [P07]；新推盘 ≈50,000 [S07]；期房占比 72.2% [P08]；价格负增长 [P04][rec-1] → 量稳价弱</td><td>中</td></tr>
<tr><td>居民消费水平度</td><td>宏观代理 CPI 1.8% [M14]、GDP 3.1% [M15]；收入／零售读数缺</td><td>待核实</td></tr>
<tr><td rowspan="2"><b>E</b></td><td>宏观环境适宜度</td><td>GDP 2026F 3.1% [M15]；油价依赖 Brent 96/84 [M16]；多元化进展待核实</td><td>中</td></tr>
<tr><td>生态环境宜居度</td><td>无同口径气候／水／空气数据</td><td>待核实</td></tr>
</tbody>
</table>

<p><b>定性输入</b>：CBRE Q3 2026 判迪拜住宅进入「normalization」——成交量、价格与租金增速随供给上升而放缓。[Source: <a href="https://www.cbre.ae/insights/figures/uae-real-estate-market-review-q3-2026" target="_blank" rel="noopener">cbre.ae</a>, 2026]</</p>

<p><b>周期定位与传导</b>：处于「early normalization」（价格负增长、收益率维持高位）；利率→估值弹性为负（±50bp ≈ ∓7%～8%，假设乘积）；供给→价格传导滞后（规划→交付约 2–4 年，[S01][S03]）。政策建模：LTV 与签证门槛作方向性参数（G01／G02），乘数未量化（待核实）。<span class="lvl lvl-partial">部分核验</span></p>

<h3>3.2 可比销售比对表模板（comps，执行层工具）</h3>

<table>
<thead><tr><th>字段</th><th>说明</th></tr></thead>
<tbody>
<tr><td>社区／楼龄／面积／户型</td><td>可比锚（优先同社区）</td></tr>
<tr><td>成交日期／成交价／单价</td><td>近 6 个月，DLD 登记口径 [S-053]</td></tr>
<tr><td>去化天数／月租金／挂牌来源</td><td>去化与租金交叉验证</td></tr>
</tbody>
</table>

<p class="small muted">规则：样本少于 3 组不得用于出价（否决项 K5）；每个候选标的须刷新并归档本表。</p>

## 四、财务分析与估值模型

<p class="small muted">PRIME 维度：M（市场发展潜力）｜执行层：MST（协同）</p>

### 4.1 收益法（简化 NOI）

<p><b>模型</b>：价值 = 净营运收入 ÷ 资本化率。分子取 [R03] 平均租金 77.3 AED/sqft/年；净收益率 = 毛收益率 − 持有成本差（[I05] 代理）。<span class="lvl lvl-partial">部分核验</span> [R03][R10][R11][rec-21][rec-2]</p>

<table>
<thead><tr><th>参数</th><th>取值</th><th>依据</th></tr></thead>
<tbody>
<tr><td>毛收益率</td><td>6.0～6.6%</td><td>[R10][rec-20]</td></tr>
<tr><td>持有成本差</td><td>0.5～1.8pp</td><td>[I05]；Peak Trust 实测 0.5～1.4pp [rec-2]</td></tr>
<tr><td>净收益率</td><td>4.2～5.4%</td><td>假设（ex-ante）</td></tr>
<tr><td>估值</td><td>1,430～1,840 AED/sqft</td><td>假设乘积（区间）</td></tr>
</tbody>
</table>

<p><b>实算示例</b>（<code>valuation.cap_rate</code>）：JVC NOI 92.4、价值 1,265、物业费 14 → 毛 7.31%／净 6.20%。<span class="lvl lvl-assumption">假设</span> [rec-2]</p>

### 4.2 可比法与价格租金比矩阵

<p>价格租金比取毛收益率倒数（15.2～18.5x），按「租金水平 × 收益率档」布网格（假设乘积，区间；[R03][R10]）：</p>

<table>
<thead><tr><th>租金（AED/sqft/年）＼毛收益率</th><th>5.4%</th><th>6.0%</th><th>6.6%</th></tr></thead>
<tbody>
<tr><td>70（压力档）</td><td>1,296</td><td>1,167</td><td>1,061</td></tr>
<tr><td>77.3（[R03] 现行）</td><td>1,431</td><td>1,288</td><td>1,171</td></tr>
<tr><td>85（修复档）</td><td>1,574</td><td>1,417</td><td>1,288</td></tr>
</tbody>
</table>

<p><b>解读</b>：现行价 1,659～1,817 落在「修复档 × 低收益率」一侧；若租金仅维持现行档，隐含估值下限 1,061～1,171。<span class="lvl lvl-assumption">假设</span> [P01][P03][R03]</p>

### 4.3 利差定位（交叉核对）

<ul class="tight">
<li>毛收益率 − 3M EIBOR = <b>+1.6～+2.2pp</b>；对 CPI 2026F 1.8% 的实际利差约 +4.2～+4.8pp（自算，假设乘积，区间）；对基准 3.90% 溢价 2.1～2.7pp（<code>valuation.relative_valuation</code> 实算 2.3pp 示例）。[R10][M02][M14][rec-2][rec-5]</li>
<li>AED 钉住 USD（1 USD = 3.6725 AED，[S-057]）：利差是美元资产对美元负债；人民币投资者的汇率风险实质为 USD/CNY，正文不作换算结论。</li>
</ul>

### 4.4 风险调整比值

<p><b>比值 = 利差 ÷ 波动代理</b>：利差 +1.6～+2.2pp ÷ |PIX 同比 6.5%|（[rec-1]，单期代理）≈ <b>0.25～0.34</b>（假设乘积，区间）。含义：每单位价格波动换得约 0.25～0.34 倍收益溢价——溢价偏薄，支持收益侧机会、不支持激进出价。滚动波动序列缺失，待核实。<span class="lvl lvl-assumption">假设</span></p>

### 4.5 估值区间（多方法并列）

<table>
<thead><tr><th>方法</th><th>区间（AED/sqft）</th><th>口径说明</th></tr></thead>
<tbody>
<tr><td>收益法（净收益率 4.2～5.4%）</td><td>1,430～1,840</td><td>假设乘积；净口径仅扣物业费</td></tr>
<tr><td>可比法（价格租金比 15.2～18.5x）</td><td>1,175～1,430</td><td>假设乘积；毛口径未扣持有成本</td></tr>
<tr><td>市场现行价（参考）</td><td>1,659～1,817</td><td>[P03] 中位／[P01] 均价；PIX 2026-11 全体中位 1,681 [rec-1]</td></tr>
</tbody>
</table>

<p><b>结论</b>：三口径在 1,430～1,840 重叠，现行价位于重叠上沿——不显著高估，安全边际亦未明显加宽。情景区间见第六节。</p>

### 4.6 入场规则与尽调清单（执行层：MST）

<div class="note correct"><b>入场触发规则（组合判据；全部满足才启动执行）</b>：① [I03] 价格同比由负转正（连续两个月）；② [I02] 标的毛收益率升破 7.0%，或估值落至基准区间下沿（≤1,500 AED/sqft）；③ [I01] 3M EIBOR 回落至 4.00% 下方。当前状态：三项均不满足 → <b>Observe</b>。阈值预校准（ex-ante）；定义见 business-config 第五节。</div>

<table>
<thead><tr><th>尽调项</th><th>核验内容</th><th>工具／来源</th></tr></thead>
<tbody>
<tr><td>产权与面积</td><td>freehold／leasehold 权属、抵押与受限登记</td><td>DLD [S-072][S-083]</td></tr>
<tr><td>资金托管</td><td>期房 Oqood／托管账户条款，与工程进度挂钩</td><td>DLD [S-065]</td></tr>
<tr><td>持有成本</td><td>物业费单价、押金、维修基金</td><td>开发商／物业文件（待核实）</td></tr>
<tr><td>租赁状态</td><td>存量租约、欠租、腾退限制</td><td>Ejari [R01]；RERA／DLD 规则</td></tr>
<tr><td>开发商信用</td><td>交付记录、诉讼、股权结构</td><td>DLD／媒体线索（须标「需核实原文」）</td></tr>
</tbody>
</table>

<h3>4.7 关键假设边际影响排序（资源分配依据）</h3>

<table>
<thead><tr><th>排序</th><th>假设</th><th>单位变动</th><th>对估值影响</th><th>核验优先级</th></tr></thead>
<tbody>
<tr><td>1</td><td>净收益率</td><td>±0.5pp</td><td>约 ∓7%～8%</td><td>最高（消号）</td></tr>
<tr><td>2</td><td>租金水平</td><td>±5%</td><td>±5%</td><td>高</td></tr>
<tr><td>3</td><td>利率传导</td><td>+50bp 完全传导</td><td>利差收窄约 0.5pp，区间下移</td><td>中（被动跟随）</td></tr>
</tbody>
</table>

<p class="small muted">含义：核验资源优先投向净收益率口径（当前单源），其次租金样本；利率项保持被动跟踪。</p>

## 五、风险清单

<p class="small muted">PRIME 维度：E（环境吸引潜力）｜执行层：MST</p>

<table>
<thead><tr><th>风险</th><th>触发条件</th><th>影响量级</th><th>缓解依赖</th></tr></thead>
<tbody>
<tr><td>融资成本上行</td><td>I01 硬红线（见 business-config 第五节）</td><td>利差收窄、月供恶化</td><td>Fed 路径 [S-002]；CBUAE [S-001]</td></tr>
<tr><td>租金下行</td><td>同区同面积同比转负（现为 0.0% 环比）</td><td>收益率下修</td><td>人口／就业 [S09]；旅游 [M17]</td></tr>
<tr><td>供给集中兑现</td><td>2027 计划约 60,000 套（[rec-3]）</td><td>空置与去化压力</td><td>兑现率 [S06]</td></tr>
<tr><td>期房交付／开发商信用</td><td>I06 低于红线且计划量高</td><td>资本利得推迟</td><td>DLD／Oqood [S-065]</td></tr>
<tr><td>房东定价权弱化</td><td>降租续约占比 &gt;25%（RL-02，现为 21.4%）</td><td>租金下修</td><td>Ejari 结构 [R06]</td></tr>
<tr><td>MST 错配</td><td>技能缺位或心态与波动不匹配</td><td>盲目买入／恐慌卖出</td><td>2.1 自评清单</td></tr>
<tr><td>PRIME 数据缺口</td><td>财政效率／消费／生态／波动序列缺双源</td><td>城市评分不确定性</td><td>盲区台账（待核实清单）</td></tr>
</tbody>
</table>

<div class="note correct"><b>重大未决事项</b>：① 净收益率单源（Peak Trust 5.4%）；② 交付兑现率 41.3% 为二手转载单源；③ 2027 供给区间上下限差 2.7 倍，口径未对齐；④ 波动代理仅用单期 PIX 同比；⑤ 3 项 PRIME 指标（财政效率／居民消费／生态宜居）缺同口径数据。</div>

<div class="note correct"><b>反向声音（至少两条，不静默择一）</b>：
<ul class="tight">
<li><b>供给过剩论 vs 需求流入</b>：空方强调 2027–2030 管道 &gt;525,000 套（[S05]）；多方强调人口 4.58m（+7.5%）、FDI 48,243 US$m、游客 6.97m（[S09][M12][M17]）。倾向「供给压力真实、需求弹性未知」。</li>
<li><b>租金口径分裂</b>：Peak Trust 同区同面积环比 0.0%（2026-10），C&amp;W 平均口径同比 −7%（2026Q3）。以登记口径为锚、要价口径作先行信号。</li>
</ul></div>

<h3>5.1 否决清单（Kill Criteria，一票否决）</h3>

<table>
<thead><tr><th>#</th><th>否决项</th><th>判定依据</th><th>触发后动作</th></tr></thead>
<tbody>
<tr><td>K1</td><td>净收益率同口径证实低于 5%</td><td>双源核验后的净口径</td><td>估值区间整体下修，冻结收购动作</td></tr>
<tr><td>K2</td><td>供给计划上修超区间上限</td><td>[S03]/[S05] 同口径复核</td><td>供给压力情景升级为基准</td></tr>
<tr><td>K3</td><td>汇率机制或签证门槛实质变化</td><td>CBUAE / u.ae 官方页</td><td>重算汇率与需求假设，结论降级</td></tr>
<tr><td>K4</td><td>MST 自评任一红线</td><td>2.1 自评清单</td><td>整体降级为「暂不参与」</td></tr>
<tr><td>K5</td><td>可比销售样本不足</td><td>comps 模板字段缺失过半</td><td>暂停出价，仅观察</td></tr>
</tbody>
</table>

<p class="small muted">规则：任一否决项触发即终止该笔流程（单一决策否决权），无需多数同意。</p>

## 六、情景与敏感性

<p class="small muted">PRIME 维度：M / E｜执行层：MST（协同）</p>

<table>
<thead><tr><th>情景</th><th>假设组合</th><th>估值区间（AED/sqft）</th><th>触发条件</th></tr></thead>
<tbody>
<tr><td>乐观</td><td>租金 +3～+5%；净收益率压缩至 4.0～4.5%</td><td>1,770～2,030（假设乘积，区间）</td><td>人口／就业持续净流入；I01 下行</td></tr>
<tr><td>基准</td><td>租金 0～+2%；净收益率 4.2～5.4%</td><td>1,430～1,880（假设乘积，区间）</td><td>normalization 延续</td></tr>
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

<p><b>蒙特卡洛交叉验证</b>（<code>monte_carlo.simulate</code>，种子 42，n=20000）：驱动 = 租金 ±3%、净收益率 ±0.3pp，弹性推导 ΔV/V ≈ ΔR/R − Δy/y（基准净收益率 5.4%，隐含对 Δy 弹性 −18.5）→ P10／P50／P90 ≈ −8.0%／−0.03%／+8.0%，VaR95 −10.4%、ES95 −13.2%。<span class="lvl lvl-assumption">假设</span></p>

<h3>6.1 行动协议卡</h3>

<div class="action-card immediate">
  <div class="a-head"><span class="prio immediate">立即行动</span><span class="a-title">入场规则预核验</span></div>
  <div class="a-meta"><b>触发条件：</b>任一入场判据出现松动。<b>阈值：</b>按 business-config 第五节与 4.6（预校准 ex-ante）。<b>责任角色：</b>投资者本人（技能项）+ 持牌顾问（合规项）。<b>时限：</b>条件触发后 24 小时内复核。<b>验证指标：</b>I01 / I02 / I03 读数登记入 registry。</div>
</div>

<div class="action-card watch">
  <div class="a-head"><span class="prio watch">持续观察</span><span class="a-title">I 系信号与可比销售跟踪</span></div>
  <div class="a-meta"><b>触发条件：</b>进入候选清单。<b>阈值：</b>I 系黄灯及以上；同社区近 6 个月成交比对。<b>责任角色：</b>投资者本人。<b>时限：</b>月度窗口内。<b>验证指标：</b>registry 追踪表 + 可比销售比对记录。</div>
</div>

<div class="action-card archive">
  <div class="a-head"><span class="prio archive">仅记录存档</span><span class="a-title">季度复核</span></div>
  <div class="a-meta"><b>触发条件：</b>固定季度窗口。<b>阈值：</b>每季度一次。<b>责任角色：</b>投资者本人。<b>时限：</b>季度窗口内。<b>验证指标：</b>季度复核报告与 registry 更新记录。</div>
</div>

<h3>6.2 运营与再融资触发（执行层：MST）</h3>

<ul class="tight">
<li><b>监测节拍</b>：I 系信号月度复核；租金、空置与服务费明细季度复核；假设表年度复检。</li>
<li><b>租金运营</b>：以 Ejari 登记口径为锚（[R01]），要价口径作先行信号（[R09]）；降租续约占比（[R06]）超 25% 即启动续租策略复核。<span class="lvl lvl-partial">部分核验</span></li>
<li><b>再融资触发</b>：I01 累计下行超 50bp 且剩余贷款期限超 3 年时，评估置换成本与收益（定义待核实）。</li>
<li><b>持有成本消号</b>：净收益率单源状态列入待核实清单，优先级高于扩张动作。</li>
</ul>

<h3>6.3 规模化门槛与退出路径（执行层：MST）</h3>

<div class="note correct"><b>规模化触发规则（第二套／跨区移动须全部满足）</b>：① 首套已完整持有 3 年；② 组合层面净收益率不低于 5.4%（[R11] 中位）且现金流覆盖达 6 个月以上（假设基础，待核实）；③ 单一资产集中度自评通过（2.1 流动性项）。当前状态：均未验证 → <b>维持单一资产纪律</b>。</div>

<table>
<thead><tr><th>退出路径</th><th>触发判据</th><th>工具／来源</th></tr></thead>
<tbody>
<tr><td>转售</td><td>[I02] 毛收益率跌破红线，或价格修复至「修复档」上沿</td><td>DLD [S-083]</td></tr>
<tr><td>按揭置换</td><td>释放净值再投资收益率高于融资成本</td><td>CBUAE LTV [S-085]</td></tr>
<tr><td>持租</td><td>利差保持为正且租金同比企稳</td><td>[R10][M02]</td></tr>
</tbody>
</table>

<p class="small muted">继承与税务：阿联酋无个人所得税，但母国税务居民义务须单独核实（待核实，不作结论）。</p>

<h3>6.4 触发器日历</h3>

<table>
<thead><tr><th>触发器</th><th>节拍</th><th>监测渠道</th><th>触发动作</th><th>验证指标</th></tr></thead>
<tbody>
<tr><td>I01–I08</td><td>月度</td><td>CBUAE / DLD / Ejari 登记册</td><td>信号变化 → 状态机复判</td><td>registry 追踪表</td></tr>
<tr><td>G01 / G02 政策</td><td>事件驱动</td><td>u.ae / CBUAE 官方页</td><td>启动 K3 复核</td><td>官方原文归档</td></tr>
<tr><td>宏观（GDP／油价／汇率）</td><td>季度</td><td>IMF / EIA / CBUAE</td><td>假设表更新</td><td>registry 假设表</td></tr>
<tr><td>可比销售更新</td><td>每有候选标的</td><td>DLD / 门户</td><td>comps 模板刷新</td><td>比对记录</td></tr>
</tbody>
</table>

<h3>6.5 行为护栏</h3>

<ul class="tight">
<li><b>24 小时冷静期</b>：Decide → Act 强制间隔；涉杠杆决策延长至 72 小时。</li>
<li><b>决策日志</b>：每笔记录论点／证据／反对意见／结果／复盘日期。</li>
<li><b>单一决策否决权</b>：K1–K5 任一触发即终止该笔流程。</li>
<li><b>禁止杠杆博价差</b>：杠杆仅允许服务收租型持有（MST 错配警示的硬性化）。</li>
</ul>

## 七、合规与边界

<p class="small muted">PRIME 维度：E（环境吸引潜力）｜执行层：MST</p>

<div class="note"><b>信息来源合法性声明</b>：仅使用公开合法来源；媒体转述仅作线索并标「需核实原文」。</div>

<div class="note"><b>利益冲突声明</b>：作者未持有本报告覆盖头寸，不接受任何机构付费或定向委托。</p></div>

<div class="disc"><b>免责声明与非专业意见</b>：本报告不构成对不特定公众的投资邀约，亦不构成投资、法律、税务或持牌专业意见；读者须咨询持牌专业人士并独立决策。估值为模型输出（假设乘积，区间），非买卖报价；数据截止 2026-12，读数时点 2026-12-28。核心估值区间 1,430～1,840 AED/sqft；时效声明：读数时点 2026-12-28，复核节拍季度／年度。</div>

<p><b>影响分级披露</b>：<code>impact_tier = high</code>（四要素：置信区间／时效声明／免责声明／非专业意见——均已具备）。<b>盲区</b>：共享四类（就业／收入／空置／竣工）+ 本专项五项（财政效率、居民消费、生态宜居、净收益率口径、波动序列）。</p>

<div class="note gap"><b>待复核清单</b>：① 净收益率双源；② 持有成本明细；③ 交付兑现率双源；④ 2027 供给口径对齐；⑤ 3M EIBOR 本期数值；⑥ 成交量同比（I04）／许可建筑面积同比（I07）；⑦ 滚动波动序列；⑧ 2026 年租赁法规变更（第 25／31 号法律）英文权威原文。</div>

## 八、参考来源清单

<p class="small muted">分级：T1 官方一手；T2 行业机构；T3 挂牌门户；T4 媒体转述（须标「需核实原文」）。完整登记见 <code>data/processed/economy/dubai/apartment-investment/source_registry.json</code>。</p>

<div class="refs">
<h4>官方一手（T1）</h4>
<ol>
<li>Central Bank of the UAE — EIBOR Rates：<a href="https://www.centralbank.ae/en/forex-eibor/eibor-rates/" target="_blank" rel="noopener">centralbank.ae/en/forex-eibor/eibor-rates</a></li>
<li>Central Bank of the UAE — Mortgage Regulations：<a href="https://rulebook.centralbank.ae/en/rulebook/regulations-regarding-mortgage-loans" target="_blank" rel="noopener">rulebook.centralbank.ae</a></li>
<li>Dubai Land Department / Dubai Pulse — Indexes / Transactions / Rent Contracts：<a href="https://dubailand.gov.ae/en/open-data/indexes-home/" target="_blank" rel="noopener">dubailand.gov.ae</a>；<a href="https://www.dubaipulse.gov.ae/data/dld-transactions/dld_transactions-open" target="_blank" rel="noopener">Transactions</a>；<a href="https://www.dubaipulse.gov.ae/data/dld-registration/dld_rent_contracts-open" target="_blank" rel="noopener">Rent Contracts</a></li>
<li>Digital Dubai / DDSE — Population：<a href="https://www.digitaldubai.ae/" target="_blank" rel="noopener">digitaldubai.ae</a></li>
<li>Government of Dubai Media Office — Tourism；UAE Government — Golden Visa：<a href="https://u.ae/en/information-and-services/visa-and-emirates-id/Types-of-visas/golden-visa" target="_blank" rel="noopener">u.ae</a></li>
<li>UNCTAD / IMF / U.S. EIA — FDI、CPI、油价预测：<a href="https://unctad.org/" target="_blank" rel="noopener">unctad.org</a>；<a href="https://imf.org/external/country/are/index.htm" target="_blank" rel="noopener">imf.org</a>；<a href="https://www.eia.gov/outlooks/steo/" target="_blank" rel="noopener">eia.gov/outlooks/steo</a></li>
</ol>
<h4>行业机构（T2）</h4>
<ol>
<li>PropertyIndex.ae — Dubai Real Estate Price Index（2026-11）：<a href="https://www.propertyindex.ae/dubai-real-estate-price-index" target="_blank" rel="noopener">propertyindex.ae</a></li>
<li>Peak Trust — Rent &amp; Yield Monitor（2026-10）：<a href="https://peaktrust.ae/insights/rent-yield-monitor/2026-10" target="_blank" rel="noopener">peaktrust.ae</a></li>
<li>Cushman &amp; Wakefield — MarketBeat Residential Q3 2026：<a href="https://www.cushwake.ae/en/marketbeats/marketbeat-residential-q3-2026-dubai-uae" target="_blank" rel="noopener">cushwake.ae</a></li>
<li>CBRE UAE — UAE Real Estate Market Review Q3 2026：<a href="https://www.cbre.ae/insights/figures/uae-real-estate-market-review-q3-2026" target="_blank" rel="noopener">cbre.ae</a></li>
<li>Savills / JLL / Cavendish Maxwell / ValuStrat / DXBinteract / Knight Frank / Dubai Real Estate Data：详见来源登记册</li>
</ol>
<h4>媒体转述（T4，需核实原文）</h4>
<ol>
<li>无（本业务线仅采用英文来源；Reuters／FT 等英文媒体仅作线索，未作为数值依据）。</li>
</ol>
</div>

<div class="disc"><strong>口径与边界声明：</strong>本专项为 PRIME 城市评估 × MST 个人对齐框架件（2026-12 重建首期），与基线报告配套使用；估值与情景为假设乘积（区间），不构成买卖报价或投资建议。数据截止 2026-12，报告版本 v1.0，本期读数时点 2026-12-28。阈值与信号规则为「预校准（ex-ante）」，首次中期回测 2027-06。</div>
