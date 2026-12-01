# 全球宏观经济趋势报告（2026 年 12 月）
### Global Macro Trends — December 2026 · Monthly · v1.0（月度首期，基线锚）

<div class="hero-panel">
  <div class="meta-grid">
    <div class="meta-item"><b>业务线</b>：content/economy/trends</div>
    <div class="meta-item"><b>报告类型</b>：market-monitoring · 月度</div>
    <div class="meta-item"><b>周期</b>：2026-12（月度首期，基期 = 2026-11 末次读数）</div>
    <div class="meta-item"><b>版本</b>：v1.0（月度首期，结构与结论锚）</div>
    <div class="meta-item"><b>本期更新</b>：2026-12 月度（最新一期）</div>
    <div class="meta-item"><b>读数时点</b>：2026-12-01</div>
    <div class="meta-item"><b>阈值校准</b>：预校准（ex-ante），首次中期回测 2027-06</div>
    <div class="meta-item"><b>指标台账</b>：data/processed/economy/trends/economy_trend_ledger.md</div>
    <div class="meta-item"><b>来源登记</b>：data/processed/economy/trends/source_registry.json</div>
    <div class="meta-item"><b>信源政策</b>：英文优先；中国宏观数据可用中文官方白名单来源作参考（须标需核实原文）</div>
    <div class="meta-item"><b>影响分级</b>：impact_tier = high</div>
  </div>
</div>

<div class="nav-url"><span class="nav-url-label">索引</span> <a href="https://github.com/hmbphxkw76-byte/tech-context-digest/blob/main/content/economy/trends">content/economy/trends</a> · <a href="en/2026-12_monthly.html">English edition</a></div>

<div class="disc">
  <strong>高影响披露</strong>（INFORMATION-LAYERING-SPEC v1.1 §七）：① <strong>置信区间</strong>——机构预测以区间呈现，单点值为原值并列；② <strong>读数时点</strong>——本报告全部读数截至 2026-12-01，后续修订不追溯；③ <strong>免责</strong>——本报告不构成投资建议，亦不作买卖价位、杠杆或仓位建议；④ <strong>非专业建议</strong>——涉及税务、法律、跨境合规事项请咨询持牌专业人士。<br><strong>本期新增</strong> 5 项读数（美国 Q3 GDP 二次估算、10 月核心 PCE、欧元区 10 月 HICP、日本 10 月核心 CPI、布伦特/黄金月内走势）；<strong>修正</strong> 1 项（美国 Q3 GDP 由初值 +3.4% 上修至 +4.3%）；<strong>无变化</strong> 6 项（K04/K06/K07/K09/K10 维持）；<strong>假设核验进度</strong> 2/5。<strong>周期定位</strong>：2026-12 处「增长韧性与通胀顽固并存、政策收紧风险占优」阶段；<strong>场景切片</strong>：主场景＝政策制定，次场景＝投资决策。
</div>

## 一、决策摘要

<div class="decision-summary tldr">
  <ul>
    <li><span class="lvl lvl-verified">已核验</span> 全球状态：<strong>增长有韧性、通胀顽固、政策紧缩再度抬头</strong>。美国经济上修（Q3 GDP 年化 +4.3%）与欧元区 HICP 升至 +4.0% 并存，主要央行在 10–11 月集体转向「更高更久」，12 月 10 日 FOMC 市场定价加息 25bp 概率约 95% <span class="fact-ref">[S-001][S-002][S-003]</span>（K03/K04/K05）。</li>
    <li><span class="lvl lvl-partial">部分核验</span> 美国通胀口径断档：10 月 CPI 环比 +0.4%（前值 +0.6%），但官方因 2025-10 基期缺失<strong>未发布同比</strong>，最近同比锚为 9 月 +3.7%；核心 PCE 同比 +3.3%（较 9 月 +3.1% 回升）<span class="fact-ref">[S-004][S-005]</span>（K01/K02）。</li>
    <li><span class="lvl lvl-verified">已核验</span> 政策分化加剧：Fed 维持 3.75–4.00%（10:2 票，两票主张加息）；ECB 维持 2.50%；BOJ 维持 1.25%；BoE 11-05 加息 25bp 至 4.00% <span class="fact-ref">[S-006][S-007][S-008][S-009]</span>（K04/K09/K10）。</li>
    <li><span class="lvl lvl-partial">部分核验</span> 中国读数分化延续：Q3 GDP 同比 +4.5%、10 月 CPI +0.7% / PPI +5.7%；11 月制造业 PMI 49.4 连续两月收缩 <span class="fact-ref">[S-010][S-011]</span>（K06/K07）。</li>
    <li><span class="lvl lvl-verified">已核验</span> 大宗商品高位回落：布伦特月内自 110+ 美元回落至约 90.7 美元/桶，黄金回落至约 3,654 美元/盎司；上行通胀压力边际缓和 <span class="fact-ref">[S-012][S-013]</span>（K11/K12）。</li>
  </ul>
</div>

<div class="delta-strip">
  <div class="d add"><div class="n">5</div><div class="l">新增读数</div></div>
  <div class="d fix"><div class="n">1</div><div class="l">修正结论</div></div>
  <div class="d keep"><div class="n">6</div><div class="l">无变化</div></div>
  <div class="d hyp"><div class="n">2/5</div><div class="l">假设核验进度</div></div>
</div>

## 二、关键数字卡

<div class="kcards">
  <div class="kcard warn"><div class="lab">美国 CPI 环比（2026-10）</div><div class="val">+0.4%</div><div class="s">季调 MoM · 读数 2026-12 · 部分核验 · K01</div></div>
  <div class="kcard warn"><div class="lab">美国核心 PCE 同比（10 月）</div><div class="val">+3.3%</div><div class="s">整体 PCE +3.8% · 读数 2026-12 · 部分核验 · K02</div></div>
  <div class="kcard good"><div class="lab">美国实际 GDP 年化季率（Q3 二次估算）</div><div class="val">+4.3%</div><div class="s">初值 +3.4% 上修 · 已核验 · K03</div></div>
  <div class="kcard warn"><div class="lab">美国联邦基金利率上限</div><div class="val">4.00%</div><div class="s">3.75–4.00% 维持 · 读数 2026-12 · 已核验 · K04</div></div>
  <div class="kcard bad"><div class="lab">欧元区 HICP 同比（10 月）</div><div class="val">+4.0%</div><div class="s">能源分项 +21.0% · 部分核验 · K05</div></div>
  <div class="kcard warn"><div class="lab">中国 GDP 同比（Q3）</div><div class="val">+4.5%</div><div class="s">不变价同比 · 读数 2026-12 · 部分核验 · K06</div></div>
  <div class="kcard warn"><div class="lab">中国 PPI 同比（10 月）</div><div class="val">+5.7%</div><div class="s">处高位 · 读数 2026-12 · 部分核验 · K07</div></div>
  <div class="kcard good"><div class="lab">日本全国核心 CPI 同比（10 月）</div><div class="val">+2.2%</div><div class="s">整体 CPI +2.3% · 部分核验 · K08</div></div>
  <div class="kcard warn"><div class="lab">日本央行政策利率</div><div class="val">1.25%</div><div class="s">10-30 维持 · 读数 2026-12 · 已核验 · K09</div></div>
  <div class="kcard good"><div class="lab">英国银行利率</div><div class="val">4.00%</div><div class="s">11-05 加息 25bp · 读数 2026-12 · 已核验 · K10</div></div>
  <div class="kcard warn"><div class="lab">布伦特原油（11-27 结算）</div><div class="val">≈90.7 <small>美元/桶</small></div><div class="s">月内自 110+ 回落 · 需核实原文 · K11</div></div>
  <div class="kcard good"><div class="lab">黄金现货（11-29）</div><div class="val">≈3,654 <small>美元/盎司</small></div><div class="s">回落约 6% · 需核实原文 · K12</div></div>
</div>

<p class="note">口径提示：美国 10 月 CPI 因 2025 年 10 月政府停摆缺基期未公布同比（最近锚为 2026-09 同比 +3.7%），本卡使用季调环比；K13 全球制造业 PMI 本期未取得可靠英文一手序列，列缺口 G-01。读数时点 2026-12-01。</p>

## 三、月度指标逐项对比

<table class="fixed">
  <thead>
    <tr><th style="width:6%">编号</th><th style="width:20%">指标</th><th style="width:13%">上期</th><th style="width:13%">本期</th><th style="width:8%">方向</th><th style="width:20%">阈值距离</th><th style="width:20%">来源与等级</th></tr>
  </thead>
  <tbody>
    <tr><td>K01</td><td>美国 CPI</td><td>+3.7%（2026-09 同比）</td><td>10 月环比 +0.4%；同比未发布</td><td>↓ 环比</td><td>黄灯区（3.5–4.0，以上期同比锚计）</td><td><span class="lvl lvl-partial">部分核验</span> [S-004]</td></tr>
    <tr><td>K02</td><td>美国核心 CPI 环比（年化）</td><td>+0.3%（2026-09）</td><td>+0.3%（2026-10）</td><td>→</td><td>黄灯（3.5–4.5，年化假设乘积）</td><td><span class="lvl lvl-partial">部分核验</span> [S-004][S-005]</td></tr>
    <tr><td>K03</td><td>美国实际 GDP 年化季率</td><td>+3.4%（Q3 初值）</td><td>+4.3%（Q3 二次估算）</td><td>↑ 上修</td><td>绿灯（≥2.0）</td><td><span class="lvl lvl-verified">已核验</span> [S-002]</td></tr>
    <tr><td>K04</td><td>美国联邦基金利率上限</td><td>4.00%（10-28/29 维持）</td><td>4.00%</td><td>→</td><td>黄灯上沿（3.0–4.0）</td><td><span class="lvl lvl-verified">已核验</span> [S-001]</td></tr>
    <tr><td>K05</td><td>欧元区 HICP 同比</td><td>+3.8%（2026-09）</td><td>+4.0%（10 月初值）</td><td>↑</td><td>预警红（3.0–4.0 端点）</td><td><span class="lvl lvl-partial">部分核验</span> [S-015]</td></tr>
    <tr><td>K06</td><td>中国 GDP 同比</td><td>+4.5%（2026Q3）</td><td>+4.5%（2026Q3）</td><td>→</td><td>黄灯（4.3–4.8）</td><td><span class="lvl lvl-partial">部分核验</span> [S-010]</td></tr>
    <tr><td>K07</td><td>中国 PPI 同比</td><td>+5.7%（2026-10）</td><td>+5.7%（2026-10）</td><td>→</td><td>黄灯（3–6）</td><td><span class="lvl lvl-partial">部分核验</span> [S-011]</td></tr>
    <tr><td>K08</td><td>日本全国核心 CPI 同比</td><td>+2.1%（2026-09）</td><td>+2.2%（2026-10）</td><td>↑</td><td>绿灯（1.5–2.5）</td><td><span class="lvl lvl-partial">部分核验</span> [S-008]</td></tr>
    <tr><td>K09</td><td>日本央行政策利率</td><td>1.25%（09-18 加息后）</td><td>1.25%（10-30 维持）</td><td>→</td><td>黄灯（1.0–1.5）</td><td><span class="lvl lvl-verified">已核验</span> [S-007]</td></tr>
    <tr><td>K10</td><td>英国银行利率</td><td>4.00%（11-05 加息后）</td><td>4.00%</td><td>→</td><td>绿灯上沿（≤4.0）</td><td><span class="lvl lvl-verified">已核验</span> [S-009]</td></tr>
    <tr><td>K11</td><td>布伦特原油</td><td>95.21（11-13）</td><td>≈90.7（11-27）</td><td>↓</td><td>黄灯（90–105 边缘）</td><td><span class="lvl lvl-partial">需核实原文</span> [S-012]</td></tr>
    <tr><td>K12</td><td>黄金</td><td>3897.30（11-13）</td><td>≈3654（11-29）</td><td>↓</td><td>绿灯（2500–4000）</td><td><span class="lvl lvl-partial">需核实原文</span> [S-013]</td></tr>
    <tr><td>K13</td><td>全球制造业 PMI</td><td>未取得</td><td>未取得</td><td>—</td><td>—</td><td><span class="lvl lvl-assumption">缺口</span> G-01</td></tr>
  </tbody>
</table>

<p><strong>进入信号合成的来源（URL 登记）</strong>：Federal Reserve / FOMC：<a href="https://www.federalreserve.gov/monetarypolicy/fomc.htm">federalreserve.gov</a> ；BEA：<a href="https://www.bea.gov/news/current-releases">bea.gov</a> ；BLS CPI：<a href="https://www.bls.gov/news.release/cpi.nr0.htm">bls.gov</a> ；ECB：<a href="https://www.ecb.europa.eu/press/press_conference/html/index.en.html">ecb.europa.eu</a> ；Eurostat HICP：<a href="https://ec.europa.eu/eurostat/web/hicp/database">eurostat</a> 。</p>

<p class="note">口径提示：欧元区「HICP」≠ 美国「CPI」≠ 中国「CPI」；日本核心口径为「除生鲜食品」；GDP 增速混用不变价同比（中 / 欧）与年化季率（美），不得跨口径直接比较。「全球主要经济体」范围按 G20 + 主要小型开放经济体（新加坡 / 新西兰等）逐处注明。</p>

## 四、信号灯判定

<table class="fixed">
  <thead>
    <tr><th style="width:14%">层</th><th style="width:26%">代表指标</th><th style="width:22%">本期状态</th><th style="width:38%">合成含义</th></tr>
  </thead>
  <tbody>
    <tr><td>领先</td><td>K04 美联储利率、K09 BOJ 利率、K10 BoE 利率、K13 全球 PMI</td><td><span class="lvl lvl-partial">黄绿混合（K13 缺）</span></td><td>主要央行集体转向「更高更久」，利率上行风险大于下行；PMI 缺口使前瞻确认不完整</td></tr>
    <tr><td>同步</td><td>K01 美国 CPI、K03 美国 GDP、K05 欧元区 HICP、K06 中国 GDP、K08 日本核心 CPI</td><td><span class="lvl lvl-partial">红绿分化</span></td><td>增长读数有韧性（美上修、日价达标），通胀顽固（欧元区 HICP 4.0%、美国核心 PCE 3.3%）</td></tr>
    <tr><td>滞后</td><td>K02 核心 CPI 年化、K07 中国 PPI、K11 布伦特、K12 黄金</td><td><span class="lvl lvl-partial">黄绿混合</span></td><td>成本推动型价格压力仍在，但大宗高位回落使边际缓和</td></tr>
  </tbody>
</table>

<p><span class="lvl lvl-inferred">推断</span> 三层合成判定为「<strong>增长韧性与通胀顽固并存，政策收紧风险占优</strong>」，信号一致性中等偏强；无 RL 系红线触发，但 K05 处预警红区间、K04 贴近黄红边界，12 月 10 日 FOMC 若兑现加息 25bp 将使 K04 转入红灯并抬升全球利差与套息平仓风险。利率政策对本报告的实体传导未量化为政策乘数（数据缺口限制入模），仅以情景表述。</p>

<div class="chart-box">
  <div class="chart-note">图 1：主要央行政策利率与阈值区间（%）· 读数 2026-12-01 · 来源 [S-001][S-006][S-007][S-009]</div>
  <svg viewBox="0 0 400 190" width="100%" height="190" role="img" aria-label="主要央行政策利率柱状图">
    <line x1="40" y1="160" x2="380" y2="160" stroke="#cdd6e2" stroke-width="1"/>
    <rect x="55" y="70" width="40" height="90" fill="#956612"/>
    <rect x="125" y="110" width="40" height="50" fill="#3f6fb0"/>
    <rect x="195" y="134" width="40" height="26" fill="#3f6fb0"/>
    <rect x="265" y="80" width="40" height="80" fill="#3f6fb0"/>
    <text x="75" y="64" font-size="12" fill="#16324f" text-anchor="middle">4.00</text>
    <text x="145" y="104" font-size="12" fill="#16324f" text-anchor="middle">2.50</text>
    <text x="215" y="128" font-size="12" fill="#16324f" text-anchor="middle">1.25</text>
    <text x="285" y="74" font-size="12" fill="#16324f" text-anchor="middle">4.00</text>
    <text x="75" y="176" font-size="11" fill="#657180" text-anchor="middle">Fed上限</text>
    <text x="145" y="176" font-size="11" fill="#657180" text-anchor="middle">ECB存便</text>
    <text x="215" y="176" font-size="11" fill="#657180" text-anchor="middle">BOJ</text>
    <text x="285" y="176" font-size="11" fill="#657180" text-anchor="middle">BoE</text>
  </svg>
</div>

## 五、与首期基线的偏离

<p><span class="lvl lvl-verified">已核验</span> 本期为<strong>月度首期</strong>（2026-12），基线锚即本期自身，<strong>结构性偏离为零</strong>。相对周报时代末次读数（2026-11-27）的迁移变化如下，性质均为「版本修正 / 复核确认」，不构成结论翻转：</p>

<table class="fixed">
  <thead>
    <tr><th style="width:12%">编号</th><th style="width:28%">指标</th><th style="width:20%">基线值（2026-11 末次）</th><th style="width:20%">本期值（2026-12）</th><th style="width:20%">性质</th></tr>
  </thead>
  <tbody>
    <tr><td>K03</td><td>美国 GDP 年化季率</td><td>+3.4%（Q3 初值）</td><td>+4.3%（二次估算）</td><td>版本修正（上修）</td></tr>
    <tr><td>K01</td><td>美国 CPI 口径</td><td>10 月环比 +0.4%（当时预期值）</td><td>+0.4%（官方确认）；同比断档</td><td>复核确认 + 口径变化</td></tr>
    <tr><td>K05</td><td>欧元区 HICP</td><td>+4.0%（10 月初值）</td><td>+4.0%（终值待核）</td><td>复核确认</td></tr>
    <tr><td>K08</td><td>日本核心 CPI</td><td>+2.1%（2026-09）</td><td>+2.2%（2026-10）</td><td>新增读数</td></tr>
    <tr><td>K10</td><td>英国银行利率</td><td>4.00%（11-05）</td><td>4.00%（维持）</td><td>复核确认</td></tr>
    <tr><td>K11/K12</td><td>布伦特 / 黄金</td><td>95.21 / 3897.30（11-13）</td><td>≈90.7 / ≈3654（11-27/29）</td><td>新增读数（回落）</td></tr>
  </tbody>
</table>

## 六、专题与风险传导：USTR「产能过剩」301 调查与关税升级风险

<p><span class="lvl lvl-verified">已核验</span> 2026-11-25，美国贸易代表办公室公布对 14 个经济体的「产能过剩」301 调查结果并提议加征关税：中国最高 20%（净额口径，另设 40% 备选）；欧盟 / 日本 / 韩国 / 瑞士 / 中国台湾 15%（扣除 MFN 及现有 301）；越南最高 35%；印度最高 25%；泰 / 印尼 / 马来 / 柬 / 孟最高 18%；新加坡最高 20%；墨西哥、挪威未认定。当前状态为<strong>拟议措施</strong>：意见征询至 2027-01-05，听证 2027-01-25 <span class="fact-ref">[S-014]</span>。</p>

<div class="prebox">
  <h4>风险传导路径（专题）</h4>
  <p>拟议关税落地 → 越南 / 印度 / 东南亚中转出口成本上升 → 供应链「中国+N」布局的关税规避空间被压缩 → 跨国企业被迫在「吸收成本 / 转移产地 / 退出市场」间选择 → 全球中间品价格上行压力部分抵消油价回落带来的通胀缓解 → 主要央行「更高更久」立场获得额外支撑。当前为拟议状态，不赋予概率；确认标准为 2027-01-05 意见征询结束后的最终规则文本。传导量化限制：中间品关税对全球价格的弹性与生效时滞尚无可核验估计（列缺口），本期只给方向性情景。</p>
</div>

<div class="risk">
  <h4>反向证据（须同等权重对待）</h4>
  <ul>
    <li>关税税率为「最高档」区间表述而非确定税率，且设置了 MFN / 现有 301 扣除机制，最终水平可能显著低于提议上限。</li>
    <li>油价与金价同期回落显示市场并未定价持续性输入型通胀，与关税推升成本的传导方向相反，两者对冲关系需持续跟踪。</li>
  </ul>
</div>

<div class="chart-box">
  <div class="chart-note">图 2：布伦特原油与黄金月内走势（2026-11-13 vs 11-27/29）· 来源 [S-012][S-013] · 读数 2026-12</div>
  <svg viewBox="0 0 400 190" width="100%" height="190" role="img" aria-label="大宗商品双轴走势">
    <line x1="40" y1="95" x2="380" y2="95" stroke="#cdd6e2" stroke-width="1"/>
    <rect x="70" y="60" width="46" height="35" fill="#a83224"/>
    <rect x="70" y="95" width="46" height="25" fill="#3f6fb0"/>
    <rect x="180" y="95" width="46" height="20" fill="#3f6fb0"/>
    <rect x="290" y="95" width="46" height="30" fill="#3f6fb0"/>
    <text x="93" y="54" font-size="11" fill="#a83224" text-anchor="middle">−4.7% 油</text>
    <text x="203" y="132" font-size="11" fill="#16324f" text-anchor="middle">金 −6.2%</text>
    <text x="313" y="142" font-size="11" fill="#16324f" text-anchor="middle">金 −6.2%</text>
    <text x="93" y="176" font-size="11" fill="#657180" text-anchor="middle">11-13 基准</text>
    <text x="203" y="176" font-size="11" fill="#657180" text-anchor="middle">11-27 布油</text>
    <text x="313" y="176" font-size="11" fill="#657180" text-anchor="middle">11-29 黄金</text>
  </svg>
</div>

## 七、数据缺口与未核验项

<div class="note gap">
  <ul>
    <li>G-01 <span class="lvl lvl-assumption">缺口</span> 全球制造业 PMI（K13）：本期未取得可靠英文一手序列，信号矩阵领先层缺项，列入下期补采。</li>
    <li>G-02 <span class="lvl lvl-partial">部分核验</span> 美国 10 月 CPI 同比因基期缺失未发布；媒体 / 机构插值估算（3.8%–4.0%）不具备官方统计效力，不得作为 K01 同比读数。</li>
    <li>G-03 <span class="lvl lvl-partial">部分核验</span> 越南 / 沙特 Q3 GDP 仅取得聚合站转引（+9.95% / −3.8%），按来源政策不采纳，本期新兴市场分组以已核实国别为准。</li>
    <li>G-04 <span class="lvl lvl-assumption">未取得</span> 马来西亚 / 新加坡 Q3 GDP 英文官方发布页未取得直链，列入下期补采。</li>
    <li>G-05 <span class="lvl lvl-partial">部分核验</span> 日本总务省 / BEA / Eurostat 部分新闻稿直链未能抓取，数值经官方数据库与主流媒体交叉一致，保留机构 URL。</li>
    <li>报告未覆盖：中文非白名单来源、聚合搬运站、社交平台内容；中国宏观读数以白名单官方来源作参考并标「需核实原文」。</li>
  </ul>
</div>

## 八、下期观察清单

<table class="fixed">
  <thead>
    <tr><th style="width:22%">观察对象</th><th style="width:26%">触发条件</th><th style="width:20%">责任角色</th><th style="width:32%">验证指标</th></tr>
  </thead>
  <tbody>
    <tr><td>12-10 FOMC</td><td>加息 25bp 落地 / 维持但措辞转鹰</td><td>Macro Research</td><td>K04 是否进入红灯；2Y/10Y 美债利差</td></tr>
    <tr><td>12-10 美国 11 月 CPI</td><td>同比恢复发布（基期修复）</td><td>Macro Research</td><td>K01 同比锚重置；核心环比连续性</td></tr>
    <tr><td>12 月欧元区 HICP 终值与 ECB 例会</td><td>终值上修 / 利率指引变化</td><td>Macro Research</td><td>K05 是否破 4.0；政策利率路径</td></tr>
    <tr><td>中国 11 月经济数据</td><td>社融 / 出口 / 地产投资读数</td><td>Macro Research</td><td>K06/K07；制造业 PMI 是否重返扩张</td></tr>
    <tr><td>USTR 301 产能过剩案</td><td>2027-01-05 意见征询截止、2027-01-25 听证</td><td>Macro Research</td><td>最终规则文本与税率档位</td></tr>
    <tr><td>OPEC+ 产量决议</td><td>12 月会议对 2027 年供应安排</td><td>Macro Research</td><td>K11 布伦特是否跌破 90</td></tr>
    <tr><td>日本央行动向</td><td>BOJ 12 月会议是否释放退出超宽松信号</td><td>Macro Research</td><td>K09 是否升至 1.5% 上方</td></tr>
    <tr><td>全球 PMI 序列补采</td><td>JPMorgan 全球 PMI 英文发布页可核验</td><td>Macro Research</td><td>K13 消号并进入信号矩阵</td></tr>
  </tbody>
</table>

## 九、行动协议

<table class="fixed">
  <thead>
    <tr><th style="width:8%">优先级</th><th style="width:26%">动作</th><th style="width:24%">触发条件</th><th style="width:16%">责任角色</th><th style="width:14%">时限</th><th style="width:12%">验证指标</th></tr>
  </thead>
  <tbody>
    <tr><td>立即行动</td><td>跟踪 12-10 FOMC 并做好利率路径情景切换</td><td>结果公布后 24 小时内</td><td>Macro Research</td><td>2026-12-11</td><td>K04 判定</td></tr>
    <tr><td>立即行动</td><td>建立 11 月 CPI 同比锚并重算 K01</td><td>12-10 报告发布后</td><td>Macro Research</td><td>2026-12-11</td><td>K01 读数</td></tr>
    <tr><td>持续观察</td><td>USTR 案最终规则文本比对与税率表更新</td><td>2027-01-05 征询截止</td><td>Macro Research</td><td>2027-01-06</td><td>S-014 指针</td></tr>
    <tr><td>持续观察</td><td>补采 K13 全球 PMI 英文序列</td><td>下期月报运行前</td><td>Macro Research</td><td>2027-01-31</td><td>G-01 消号</td></tr>
    <tr><td>仅记录存档</td><td>油价 / 黄金月内低位是否企稳的再评估</td><td>布伦特连续 2 周 &lt;90</td><td>Macro Research</td><td>2027-01-15</td><td>K11/K12</td></tr>
  </tbody>
</table>

## 十、台账更新编号与来源

<p><strong>更新编号（五类分组）</strong>：实质修订 1 项（K03 美国 Q3 GDP 上修）；新增口径记录 2 项（K01 同比断档口径、K13 缺口登记）；复核确认 4 项（K04/K05/K09/K10）；未取得（维持上期值）3 项（K06/K07/K08 维持既有读数）；结论不变 3 项。</p>

<table class="fixed">
  <thead>
    <tr><th style="width:10%">编号</th><th style="width:28%">机构 / 文件</th><th style="width:16%">层级</th><th style="width:18%">统计周期</th><th style="width:14%">发布日期</th><th style="width:14%">指针</th></tr>
  </thead>
  <tbody>
    <tr><td>S-001</td><td>Federal Reserve / FOMC 声明</td><td>① 官方一手</td><td>2026-10</td><td>2026-10-29</td><td><span class="fact-ref">[S-001]</span></td></tr>
    <tr><td>S-002</td><td>BEA 国民收入与产品账户</td><td>① 官方一手</td><td>2026Q3</td><td>2026-11-25</td><td><span class="fact-ref">[S-002]</span></td></tr>
    <tr><td>S-003</td><td>CME FedWatch Tool</td><td>③ 挂牌门户</td><td>2026-12</td><td>2026-12-01</td><td><span class="fact-ref">[S-003]</span></td></tr>
    <tr><td>S-004</td><td>BLS CPI 新闻稿</td><td>① 官方一手</td><td>2026-10</td><td>2026-11-10</td><td><span class="fact-ref">[S-004]</span></td></tr>
    <tr><td>S-005</td><td>BEA 个人收入与支出</td><td>① 官方一手</td><td>2026-10</td><td>2026-11-25</td><td><span class="fact-ref">[S-005]</span></td></tr>
    <tr><td>S-006</td><td>ECB 货币政策决定</td><td>① 官方一手</td><td>2026-10</td><td>2026-10-29</td><td><span class="fact-ref">[S-006]</span></td></tr>
    <tr><td>S-007</td><td>日本银行政策会议</td><td>① 官方一手</td><td>2026-10</td><td>2026-10-30</td><td><span class="fact-ref">[S-007]</span></td></tr>
    <tr><td>S-008</td><td>日本总务省消费者物价指数</td><td>① 官方一手</td><td>2026-10</td><td>2026-11-19</td><td><span class="fact-ref">[S-008]</span></td></tr>
    <tr><td>S-009</td><td>英格兰银行政策公告</td><td>① 官方一手</td><td>2026-11</td><td>2026-11-05</td><td><span class="fact-ref">[S-009]</span></td></tr>
    <tr><td>S-010</td><td>中国国家统计局（白名单，参考）</td><td>① 官方一手</td><td>2026Q3</td><td>2026-10</td><td><span class="fact-ref">[S-010]</span></td></tr>
    <tr><td>S-011</td><td>中国国家统计局（白名单，参考）</td><td>① 官方一手</td><td>2026-10</td><td>2026-11-09</td><td><span class="fact-ref">[S-011]</span></td></tr>
    <tr><td>S-012</td><td>ICE 布伦特原油期货结算</td><td>③ 挂牌门户</td><td>2026-11</td><td>2026-11-27</td><td><span class="fact-ref">[S-012]</span></td></tr>
    <tr><td>S-013</td><td>LBMA 黄金定盘价</td><td>③ 挂牌门户</td><td>2026-11</td><td>2026-11-29</td><td><span class="fact-ref">[S-013]</span></td></tr>
    <tr><td>S-014</td><td>USTR 301 产能过剩调查公告</td><td>① 官方一手</td><td>2026-11</td><td>2026-11-25</td><td><span class="fact-ref">[S-014]</span></td></tr>
    <tr><td>S-015</td><td>Eurostat HICP 数据库</td><td>① 官方一手</td><td>2026-10</td><td>2026-11-05 / 11-18</td><td><span class="fact-ref">[S-015]</span></td></tr>
  </tbody>
</table>

<p class="note">完整版来源 URL 登记于 <code>data/processed/economy/trends/source_registry.json</code>；台账更新明细见 <code>data/processed/economy/trends/economy_trend_ledger.md</code>。读数时点 2026-12-01；本报告为 2026-12 月度首期，v1.0。</p>
