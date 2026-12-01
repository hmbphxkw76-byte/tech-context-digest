# 迪拜经济观察 · 基线报告（2026 年 12 月）
### Dubai Economic Observation — December 2026 · Baseline · v1.0

<div class="hero-panel">
  <div class="meta-grid">
    <div class="meta-item"><b>业务线</b>：content/economy/dubai/economy-observation</div>
    <div class="meta-item"><b>报告类型</b>：market-monitoring · 基线</div>
    <div class="meta-item"><b>周期</b>：2026-12（基线锚，无上期）</div>
    <div class="meta-item"><b>版本</b>：v1.0（基线首期，结构与结论锚）</div>
    <div class="meta-item"><b>本期更新</b>：2026-12 基线（最新一期）</div>
    <div class="meta-item"><b>读数时点</b>：2026-12-01</div>
    <div class="meta-item"><b>阈值校准</b>：预校准（ex-ante），首次中期回测 2027-06</div>
    <div class="meta-item"><b>指标台账</b>：data/processed/economy/dubai/economy-observation/dubai_econ_ledger.md</div>
    <div class="meta-item"><b>来源登记</b>：data/processed/economy/dubai/economy-observation/source_registry.json</div>
    <div class="meta-item"><b>信源政策</b>：仅英文（非中国宏观例外线；中文来源一律排除）</div>
    <div class="meta-item"><b>影响分级</b>：impact_tier = medium</div>
  </div>
</div>

<div class="nav-url"><span class="nav-url-label">索引</span> <a href="https://github.com/hmbphxkw76-byte/tech-context-digest/blob/main/content/economy/dubai/economy-observation">content/economy/dubai/economy-observation</a> · <a href="en/2026-12_baseline_report.html">English edition</a></div>

<div class="disc">
  <strong>高影响披露</strong>（INFORMATION-LAYERING-SPEC v1.1 §七）：① <strong>置信区间</strong>——IMF / 世界银行等机构预测以区间或原值并列呈现；② <strong>读数时点</strong>——全部读数截至 2026-12-01，后续修订不追溯；③ <strong>免责</strong>——本报告不构成投资建议，亦不作买卖价位与仓位建议；④ <strong>非专业建议</strong>——涉及税务、法律、跨境合规事项请咨询持牌专业人士。<br><strong>本期新增</strong> 10 项指标登记；<strong>修正</strong> 0 项；<strong>无变化</strong> 0 项；<strong>假设核验进度</strong> 1/5；另有 4 项残余缺口（K06 同比基数、K07 官方 Q2/Q3、K08 分区指数、K09 迪拜市级，见第八节）。<strong>周期定位</strong>：2026-12 处「宏观稳健、旅游枢纽深度承压」阶段；<strong>场景切片</strong>：主场景＝政策制定，次场景＝投资决策。
</div>

## 一、执行摘要：结论先行

<p>核心判断（方向性，证据与判读见第四、五节）：<strong>迪拜 / 阿联酋处于「宏观增长稳健、旅游枢纽深度承压、房地产高位盘整」的分化状态</strong>。2024–2025 年非石油经济与财政盈余保持强劲，但 2026 年地区冲突使航空客流大幅收缩（DXB 前九月 -28.1%），旅游链条的修复节奏成为本期最关键变量 <span class="fact-ref">[S-003]</span>。</p>

<ol>
  <li><span class="lvl lvl-verified">已核验</span> UAE 2024 年实际 GDP +4.0%，2025 年 IMF 预测 +4.8%、2026 年 +5.0%；非石油部门 2025Q1 +5.3% <span class="fact-ref">[S-001]</span>（K01）。</li>
  <li><span class="lvl lvl-verified">已核验</span> DXB 机场 2026 年 1–9 月旅客 5,040 万人次，同比 -28.1%（Q3 单季 1,880 万，-22.1%）；2025 全年 9,520 万为历史纪录 <span class="fact-ref">[S-003]</span>（K05）。</li>
  <li><span class="lvl lvl-partial">部分核验</span> UAE PMI 2026 年 6 月降至 50.8（五年多最弱）、7 月回升至 52.7，制造业景气仍扩张但动能偏弱 <span class="fact-ref">[S-004]</span>（K04）。</li>
</ol>

<p><strong>先行信号综述</strong>：绿灯 4（K01、K02、K09、K10）；黄灯 3（K03、K04、K07 视口径）；灰灯 2（K06、K08，缺同比基数）；预警红 1（K05 年度累计口径）。方向：领先层待同比确认；同步层稳健、地产口径分化；财政稳健。</p>

<div class="kcards">
  <div class="kcard good"><div class="lab">UAE 实际 GDP（2024）</div><div class="val">+4.0%</div><div class="s">全年 · 已核验 · K01</div></div>
  <div class="kcard good"><div class="lab">UAE 非石油增速（2025Q1）</div><div class="val">+5.3%</div><div class="s">IMF 引 · 已核验 · K01</div></div>
  <div class="kcard good"><div class="lab">UAE CPI（2024 / 2025E）</div><div class="val">+1.7% / +1.6%</div><div class="s">联邦同比 · 已核验 · K02</div></div>
  <div class="kcard warn"><div class="lab">UAE PMI（2026-07）</div><div class="val">52.7</div><div class="s">扩张区间 · 需核实原文 · K04</div></div>
  <div class="kcard bad"><div class="lab">DXB 客运同比（2026 年 1–9 月）</div><div class="val">-28.1%</div><div class="s">累计 · 已核验 · K05</div></div>
  <div class="kcard warn"><div class="lab">CBUAE 基准利率</div><div class="val">3.90%</div><div class="s">2026-10-28 维持 · 已核验 · K03</div></div>
  <div class="kcard warn"><div class="lab">迪拜国际过夜游客（2026 1–8 月）</div><div class="val">697 万</div><div class="s">累计 · 部分核验 · K06</div></div>
  <div class="kcard bad"><div class="lab">DLD 注册租约（2026Q1）</div><div class="val">11.8 万新签</div><div class="s">续租 13.6 万 · 额 AED 32.2bn · 部分核验 · K07</div></div>
  <div class="kcard warn"><div class="lab">新签公寓租金中位（2026Q3）</div><div class="val">AED 68,000<small>/年</small></div><div class="s">92 AED/sqft · 需核实原文 · K08</div></div>
  <div class="kcard good"><div class="lab">UAE FDI 流入（联邦，2025）</div><div class="val">$48.2bn</div><div class="s">+5.7% · 需核实原文 · K09</div></div>
  <div class="kcard good"><div class="lab">UAE 财政盈余 / GDP（2025E）</div><div class="val">+5.1%</div><div class="s">IMF 口径 · 已核验 · K10</div></div>
</div>

## 二、持续监测机制设计

<p><strong>数据流四层</strong>：来源层（CBUAE / DSC / FCSC / DLD / Dubai Airports / DED / IMF / fDi / 机构季报）→ 指标台账层（<code>dubai_econ_ledger.md</code>，活值唯一登记处）→ 信号规则层（K01–K10 阈值 + RL-01–RL-04 红线）→ 决策输出层（月报十节 + 台账更新编号）。</p>

<table class="fixed">
  <thead>
    <tr><th style="width:12%">节拍</th><th style="width:34%">目的</th><th style="width:30%">核心指标</th><th style="width:24%">输出物</th></tr>
  </thead>
  <tbody>
    <tr><td>月度</td><td>跟踪价格、利率与景气脉冲</td><td>K02 / K03 / K04 / K05</td><td>月报</td></tr>
    <tr><td>季度</td><td>校准增长与地产</td><td>K01 / K07 / K08</td><td>月报（重点组）</td></tr>
    <tr><td>年度</td><td>校准预测与财政基线</td><td>K06 / K09 / K10</td><td>基线复核</td></tr>
  </tbody>
</table>

<table class="fixed">
  <thead>
    <tr><th style="width:22%">传导链</th><th style="width:26%">先行变量</th><th style="width:22%">中间变量</th><th style="width:14%">典型时滞</th><th style="width:16%">验证指标</th></tr>
  </thead>
  <tbody>
    <tr><td>油价 → 财政 → 利率</td><td>布伦特、OPEC+ 决议</td><td>财政盈余、主权支出</td><td>1–2 季</td><td>K10 / K03</td></tr>
    <tr><td>客流 → 旅游地产</td><td>DXB 客运、酒店入住</td><td>零售 / 短租需求</td><td>0–1 季</td><td>K05 / K08</td></tr>
    <tr><td>利率 → 杠杆</td><td>CBUAE 基准利率</td><td>再融资成本、偿债率</td><td>1–3 季</td><td>K03 / K07</td></tr>
  </tbody>
</table>

## 三、多维指标体系与来源

<table class="fixed">
  <thead>
    <tr><th style="width:14%">维度</th><th style="width:30%">核心指标</th><th style="width:14%">时序属性</th><th style="width:24%">主要发布方</th><th style="width:18%">口径警示</th></tr>
  </thead>
  <tbody>
    <tr><td>G1 宏观与政策</td><td>GDP（石油 / 非石油）、CPI、基准利率、PMI</td><td>季 / 月</td><td>IMF、DSC、FCSC、CBUAE、S&amp;P Global</td><td>联邦 vs 迪拜市口径并列</td></tr>
    <tr><td>G2 航空与旅游</td><td>DXB 客运、国际过夜游客、酒店收益</td><td>月 / 年</td><td>Dubai Airports、DED、JLL</td><td>客运 vs 过夜游客范围不同</td></tr>
    <tr><td>G3 房地产与交易</td><td>DLD 交易 / 租赁、租金指数、新增供应</td><td>月 / 季</td><td>DLD、JLL、CBRE、Knight Frank</td><td>注册口径 vs 中介成交</td></tr>
    <tr><td>G4 外资与财政</td><td>FDI 流入、财政余额、政府债务</td><td>季 / 年</td><td>fDi Intelligence、IMF、CBUAE</td><td>项目数与资本不可混用</td></tr>
  </tbody>
</table>

<table class="fixed">
  <thead>
    <tr><th style="width:26%">官方权威来源</th><th style="width:20%">发布节奏</th><th style="width:22%">唯一采信口径</th><th style="width:32%">备用</th></tr>
  </thead>
  <tbody>
    <tr><td>IMF（Article IV / WEO）</td><td>年度 / 半年</td><td>UAE 宏观总量、财政</td><td>World Bank</td></tr>
    <tr><td>FCSC / DSC</td><td>月 / 季</td><td>CPI、GDP</td><td>—</td></tr>
    <tr><td>CBUAE</td><td>议息会后</td><td>基准利率</td><td>Fed 政策利率跟随</td></tr>
    <tr><td>Dubai Airports / DED</td><td>月 / 年</td><td>客运、国际游客</td><td>—</td></tr>
    <tr><td>DLD</td><td>月 / 季</td><td>交易与租赁登记</td><td>机构季报交叉核对</td></tr>
  </tbody>
</table>

<div class="note">
  <strong>口径冲突标注</strong>：① UAE GDP 存在联邦口径与 DSC 迪拜市口径，不可跨口径比较；② 通胀存在联邦 CPI 与 DSC 分区 CPI；③ 旅游存在机场客运与 DED 国际过夜游客两套统计；④ 房地产存在 DLD 注册数据与中介机构成交数据，现房与期房不可混用；⑤ 利率上 CBUAE 基准利率跟随美联储但传导时滞须注明。冲突时并列呈现，不静默择一。
</div>

## 四、首期基线数据（2026-12）

<h3>G1 宏观与政策</h3>
<ul>
  <li>K01 UAE 实际 GDP +4.0%（2024）；非石油 +5.3%（2025Q1，IMF 引）<span class="fact-ref">[S-001]</span>；IMF 2025 年预测 +4.8%、2026 年 +5.0% <span class="fact-ref">[S-001]</span>。</li>
  <li>K02 CPI 通胀 +1.7%（2024）、+1.6%（2025E），中期约 2.0% <span class="fact-ref">[S-001]</span>。</li>
  <li>K03 CBUAE 基准利率 3.90%（2026-10-28 议息维持，官方新闻稿）；最近一次变动（+25bp，2026-09-17 生效）仅见媒体转述，标「需核实原文」<span class="fact-ref">[S-011]</span>。</li>
  <li>K04 S&amp;P Global UAE PMI 52.7（2026-07）；6 月曾降至 50.8 <span class="fact-ref">[S-004]</span>。</li>
</ul>

<h3>G2 航空与旅游</h3>
<ul>
  <li>K05 DXB 2026 年 1–9 月旅客 5,040 万人次（同比 -28.1%）；Q3 单季 1,880 万（-22.1%）；2025 全年 9,520 万 <span class="fact-ref">[S-003]</span>。</li>
  <li>K06 迪拜国际过夜游客 697 万（2026 年 1–8 月累计；政府媒体办公室引 DET 发布）；同比基数（2025 年同期）暂缺，见残余缺口 <span class="fact-ref">[S-012]</span>。</li>
</ul>

<h3>G3 房地产与交易</h3>
<ul>
  <li>K07 DLD 2026Q1：新签租约 118,385 份、续租 135,607 份、合同额 AED 32.2bn，取消同比 -25% <span class="fact-ref">[S-013]</span>；代理口径 Q3 成交 29,912 笔 / AED 73.07bn（量 -49.6%、额 -57.2% YoY）<span class="fact-ref">[S-014]</span>——官方与代理口径并列，不静默择一。</li>
  <li>K08 新签公寓租金中位 AED 68,000/年（2026Q3，37,715 份，92 AED/sqft）；续租中位 AED 59,000 <span class="fact-ref">[S-014]</span>；口径由「新签租约租金指数」调整为「中位年租」。</li>
</ul>

<h3>G4 外资与财政</h3>
<ul>
  <li>K09 降为 UAE 联邦口径：FDI 流入 US$48,243m（2025，+5.7%，UNCTAD WIR 2026）<span class="fact-ref">[S-015]</span>；<strong>联邦≠迪拜</strong>，迪拜市级待 DET FDI Monitor 英文原文（残余缺口）。</li>
  <li>K10 财政盈余 / GDP：2024 实际 +6.4%、2025E +5.1%、2026E +4.7%；一般政府债务约 GDP 35%（2024）<span class="fact-ref">[S-001]</span>；人口 1,146.5 万 <span class="fact-ref">[S-002]</span>。</li>
</ul>

<p class="note">本节只呈现读数与口径，不做信号判定与预测；信号规则判定见第 6 节，月报逐期判读见后续月报。</p>

<div class="chart-box">
  <div class="chart-note">图 1：DXB 旅客吞吐：2025 全年 vs 2026 年 1–9 月累计（百万人次）· 来源 [S-003] · 读数 2026-12</div>
  <svg viewBox="0 0 400 190" width="100%" height="190" role="img" aria-label="DXB 旅客吞吐量柱状对比">
    <line x1="40" y1="160" x2="380" y2="160" stroke="#cdd6e2" stroke-width="1"/>
    <rect x="80" y="66" width="90" height="94" fill="#3f6fb0"/>
    <rect x="230" y="110" width="90" height="50" fill="#a83224"/>
    <text x="125" y="58" font-size="13" fill="#16324f" text-anchor="middle">95.2</text>
    <text x="275" y="102" font-size="13" fill="#a83224" text-anchor="middle">50.4</text>
    <text x="125" y="176" font-size="11" fill="#657180" text-anchor="middle">2025 全年</text>
    <text x="275" y="176" font-size="11" fill="#657180" text-anchor="middle">2026 1–9 月</text>
  </svg>
</div>

## 五、先行指标判读

<p><span class="lvl lvl-inferred">推断</span> 沿第 2 节传导链合成：<strong>宏观基本面（财政与增长）稳健，旅游枢纽链条深度承压，地产与外资证据不足</strong>。领先层（K05/K06/K09）中可得的 K05 显著为负，指向外需受损情景；同步层（K01/K02/K04/K07）以稳健为主但 PMI 动能偏弱；滞后层（K03/K08/K10）仅财政端证据完整。</p>

<table class="fixed">
  <thead>
    <tr><th style="width:14%">层</th><th style="width:30%">指标</th><th style="width:16%">灯色</th><th style="width:40%">依据</th></tr>
  </thead>
  <tbody>
    <tr><td>领先</td><td>K05 DXB 客运同比</td><td><span class="lvl lvl-partial">预警红</span></td><td>累计 -28.1%，深度收缩 [S-003]</td></tr>
    <tr><td>领先</td><td>K06 国际过夜游客</td><td><span class="lvl lvl-assumption">灰灯</span></td><td>仅累计水平，同比基数缺 [S-012]</td></tr>
    <tr><td>领先</td><td>K09 UAE FDI（联邦）</td><td><span class="lvl lvl-verified">绿灯</span></td><td>+5.7%，联邦口径≠迪拜 [S-015]</td></tr>
    <tr><td>同步</td><td>K01 / K02</td><td><span class="lvl lvl-verified">绿灯</span></td><td>IMF：增长 +4.0%/+5.3%，通胀 +1.7% [S-001]</td></tr>
    <tr><td>同步</td><td>K04 PMI</td><td><span class="lvl lvl-partial">黄灯</span></td><td>52.7 扩张但 6 月曾近临界 [S-004]</td></tr>
    <tr><td>同步</td><td>K03 基准利率 / K07 DLD / K08 租金</td><td><span class="lvl lvl-partial">黄灯混合</span></td><td>利率 3.90% 上沿；官方与代理口径分化；租金缺同比</td></tr>
    <tr><td>滞后</td><td>K10 财政</td><td><span class="lvl lvl-verified">绿灯</span></td><td>盈余/GDP 5.1% [S-001]</td></tr>
  </tbody>
</table>

<div class="risk">
  <h4>反向声音（须同等权重对待）</h4>
  <ul>
    <li>IMF 2026 年增长路径存在重大分歧：2026 年 10 月 WEO 曾给出 -3.9%，而 2026-11-17 第四条磋商代表团声明被转述为上调至 +0.2%、2027 年 +7.3%——两版差异极大且后者未取得原文，<strong>不得作为本期判据</strong>（列缺口）。</li>
    <li>机场客流收缩集中于特定时段与航线结构，未必等比例传导至旅游收入与地产需求；酒店入住率「回暖」说法亦仅有二手转述支撑。</li>
  </ul>
</div>

## 六、信号规则与决策框架

<table class="fixed">
  <thead>
    <tr><th style="width:8%">编号</th><th style="width:22%">监测对象</th><th style="width:14%">绿灯</th><th style="width:18%">黄灯</th><th style="width:18%">预警红</th><th style="width:20%">硬红</th></tr>
  </thead>
  <tbody>
    <tr><td>K01</td><td>UAE 非石油 GDP 增速</td><td>≥4.0%</td><td>3.0–4.0%</td><td>2.0–3.0%</td><td>&lt;2.0% 连续 2 期</td></tr>
    <tr><td>K02</td><td>UAE CPI 通胀同比</td><td>1.5–2.5%</td><td>1.0–1.5% 或 2.5–3.0%</td><td>0.5–1.0% 或 3.0–4.0%</td><td>&lt;0.5% 或 &gt;4.0%</td></tr>
    <tr><td>K03</td><td>CBUAE 基准利率</td><td>≤3.0%</td><td>3.0–3.9%</td><td>3.9–4.5%</td><td>&gt;4.5% 或 12 个月变动 &gt;200bp</td></tr>
    <tr><td>K04</td><td>UAE PMI</td><td>≥51</td><td>50–51</td><td>49–50</td><td>&lt;49 连续 2 月</td></tr>
    <tr><td>K05</td><td>DXB 客运同比</td><td>≥+5%</td><td>-5–+5%</td><td>-15–-5%</td><td>&lt;-15% 连续 2 季</td></tr>
    <tr><td>K06</td><td>国际过夜游客同比</td><td>≥+5%</td><td>-5–+5%</td><td>-15–-5%</td><td>&lt;-15% 连续 2 年</td></tr>
    <tr><td>K07</td><td>DLD 租赁注册额同比</td><td>≥+5%</td><td>-5–+5%</td><td>-15–-5%</td><td>&lt;-15% 连续 2 年</td></tr>
    <tr><td>K08</td><td>新签租约租金同比</td><td>≥-5%</td><td>-15–-5%</td><td>-25–-15%</td><td>&lt;-25% 连续 2 季</td></tr>
    <tr><td>K09</td><td>迪拜 FDI 流入</td><td>同比 ≥0%</td><td>-10–0%</td><td>-25–-10%</td><td>&lt;-25% 连续 2 年</td></tr>
    <tr><td>K10</td><td>UAE 财政盈余 / GDP</td><td>≥4%</td><td>2–4%</td><td>0–2%</td><td>&lt;0% 连续 2 年</td></tr>
  </tbody>
</table>

<p><strong>条件化决策框架</strong>（只给规则不给本期判定结论）：</p>
<ul>
  <li>若 K05 连续 2 季硬红且 K04 转入黄灯 → 外需受损情景：下修旅游、零售地产与短租需求假设，上修财政缓冲使用概率。</li>
  <li>若 K03 触发 RL-04（&gt;4.5% 或 12 个月变动 &gt;200bp）→ 重算杠杆与再融资假设，下修高负债板块评级。</li>
  <li>若 K10 连续 2 年为负 → 切换财政可持续性情景，重估主权信用溢价。</li>
</ul>

<div class="note">
  <strong>边界说明</strong>：阈值为首期默认参数（ex-ante），须经年度回测校准（首次 2027-06）；同一指标多口径时以唯一采信口径判定，冲突口径在月报中并列展示；本机制只覆盖公开来源，不覆盖非公开交易与传闻。
</div>

## 七、月 / 季 / 年监测日历

<table class="fixed">
  <thead>
    <tr><th style="width:12%">周期</th><th style="width:24%">时点</th><th style="width:28%">任务</th><th style="width:24%">主要来源</th><th style="width:12%">输出</th></tr>
  </thead>
  <tbody>
    <tr><td>月度</td><td>每月 5–10 日</td><td>刷新 CPI / PMI / 利率</td><td>FCSC / DSC / S&amp;P Global / CBUAE</td><td>月报</td></tr>
    <tr><td>月度</td><td>每月 15–25 日</td><td>刷新航空客流与旅游</td><td>Dubai Airports / DED</td><td>月报（G2）</td></tr>
    <tr><td>季度</td><td>季后 45 日内</td><td>刷新 GDP / 地产季报 / FDI</td><td>DSC / DLD / 机构 / fDi</td><td>月报（重点组）</td></tr>
    <tr><td>年度</td><td>WEO / Article IV 发布</td><td>校准预测与财政基线</td><td>IMF / World Bank</td><td>基线复核</td></tr>
  </tbody>
</table>

## 八、数据治理：来源分级、口径优先与核验状态

来源分级的四层体系与采信规则、本线实例清单见 [business-config 第四节](../prompts/business-config.md)（共享层正文不复制）；台账「来源清单」为逐条登记载体。



<p><strong>进入信号合成的来源（URL 登记）</strong>：IMF Article IV：<a href="https://www.imf.org/en/publications/cr/issues/2025/12/08/united-arab-emirates-2025-article-iv-consultation-press-release-staff-report-and-statement-572397">imf.org</a> ；IMF 国家页：<a href="https://www.imf.org/en/Countries/ARE">imf.org</a> ；Dubai Airports 新闻稿：<a href="https://media.dubaiairports.ae/">dubaiairports.ae</a> CBUAE：<a href="https://centralbank.ae/media/yi2pmbii/cbuae-maintains-the-base-rate-at-39-en.pdf">centralbank.ae</a> ；Dubai Media Office：<a href="https://mediaoffice.ae/en/news/2026/september/13-09/dubai-tourism-records-highest-visitor-numbers-since-february-as-atm-2026-opens">mediaoffice.ae</a> ；DLD：<a href="https://dubailand.gov.ae/en/news-media/dubai-s-rental-market-charts-stable-trajectory-reflecting-integrated-regulatory-environment-and-sustained-public-confidence">dubailand.gov.ae</a> ；fäm Properties：<a href="https://famproperties.com/real-estate-reports/2026/q3">famproperties.com</a> ；UNCTAD：<a href="https://unctad.org/">unctad.org</a> 。</p>

<p><strong>口径优先级裁决规则</strong>：官方一手 &gt; 行业机构 &gt; 挂牌门户 &gt; 媒体转述；同一层级内以最新发布为准；统计修订以最新发布为准并在台账留痕，不覆盖历史。</p>

<div class="note gap">
  <strong>残余缺口（补采后仍存）</strong>：
  <ul>
    <li>G-02R 国际过夜游客同比基数（2025 年 1–8 月）缺，K06 暂无法判红绿。</li>
    <li>G-03R DLD 2026 Q2/Q3 全物业租赁注册额及同比（官方最新为 Q1）。</li>
    <li>G-04R 区域级新签租金指数英文原文（JLL/CBRE/Knight Frank/fäm 分区同比序列）。</li>
    <li>G-05R 迪拜市级 FDI（DET FDI Monitor 英文原文；fDi Markets 付费墙）。</li>
    <li>G-06 IMF 2026-11-17 第四条磋商声明原文（仅见中文转述，按来源政策不采纳）。</li>
  </ul>
</div>

<p><span class="lvl lvl-verified">已核验</span> 来源约束执行结果：本报告全部引用为英文来源；中文转述内容一律未采用，仅作缺口登记。</p>

## 九、风险、局限与监测盲区

<ul>
  <li><span class="lvl lvl-verified">已核验</span> 市场与资产风险：航空客流深度收缩对旅游、零售地产与短租需求的传导仍在演化；地产读数缺失使估值判断证据不足。</li>
  <li><span class="lvl lvl-inferred">推断</span> 机制局限：发布时滞（月度数据滞后 4–8 周）、口径不可比（联邦 vs 迪拜市）、阈值未回测、非实时报价（黄金 / 原油未取得合规英文行情原文）。</li>
  <li>监测盲区：就业、收入、空置、竣工四类数据本期均无可靠英文来源，列入下期补采清单。</li>
  <li><span class="lvl lvl-inferred">推断</span> 传导量化限制：机场客流对旅游地产需求的弹性与生效时滞暂无可核验估计；利率政策的实体传导亦未量化为政策乘数（入模受限于数据缺口），本期只给方向性情景。</li>
</ul>

## 十、交付物与后续运行方式

<table class="fixed">
  <thead>
    <tr><th style="width:30%">交付物</th><th style="width:28%">路径形式</th><th style="width:42%">内容</th></tr>
  </thead>
  <tbody>
    <tr><td>基线报告</td><td>reports/2026-12_baseline_report.html（md 同名）</td><td>十节 + 台账联动</td></tr>
    <tr><td>英文单语版</td><td>reports/en/2026-12_baseline_report.html</td><td>同结构翻译</td></tr>
    <tr><td>指标台账</td><td>data/processed/economy/dubai/economy-observation/dubai_econ_ledger.md</td><td>追踪表 / 信号规则 / 来源 / 日历</td></tr>
    <tr><td>来源登记</td><td>data/processed/economy/dubai/economy-observation/source_registry.json</td><td>分层与核验状态</td></tr>
  </tbody>
</table>

<p><strong>运行方式</strong>：后续月报从 <code>prompts/prompt-monthly-monitor.md</code> 启动；基线为对比锚，除非结构 / 规则变更否则不改动；每次运行后回写台账并跑统一门禁。</p>
