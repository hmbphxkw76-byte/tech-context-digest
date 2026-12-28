# 跨研究线决策仪表盘 · 基线报告（2026-12）
### Cross-Research-Line Decision Hub — December 2026 · Baseline · v1.0

<div class="hero-panel">
  <div class="meta-grid">
    <div class="meta-item"><b>业务线</b>：content/economy/insight（category=insight，region 缺省，综合层）</div>
    <div class="meta-item"><b>报告类型</b>：decision-dashboard · 基线（重建后首期）</div>
    <div class="meta-item"><b>周期</b>：2026-12（baseline）｜ <b>版本</b>：v1.0（仅核心事实修正时升级）</div>
    <div class="meta-item"><b>本期读数时点</b>：2026-12-28 ｜ <b>节拍</b>：季（事件触发可插刷）</div>
    <div class="meta-item"><b>来源策略</b>：synthesis_only（无外部来源的综合层：不出现外部 URL，追溯走 [FC-…] 事实卡片与仓库内指针）</div>
    <div class="meta-item"><b>对比基期</b>：2026-11 基线（content/economy/insight/reports/2026-11_baseline_report.html）</div>
    <div class="meta-item"><b>决策卡</b>：7 张（跨 6 条研究线）｜ <b>盲区</b>：15 项（closed 1 / open 12 / in_progress 2）</div>
    <div class="meta-item"><b>阈值状态</b>：预校准（ex-ante），首次中期回测 2027-06</div>
    <div class="meta-item"><b>决策卡台账</b>：data/processed/economy/insight/decision_cards.json</div>
    <div class="meta-item"><b>场景切片</b>：data/processed/economy/insight/scenario_slices.md</div>
    <div class="meta-item"><b>信源政策</b>：来源仅英文；本线为综合层，不新采外部数据</div>
    <div class="meta-item"><b>影响分级</b>：impact_tier = high（投资 / 就业均为主场景）</div>
  </div>
</div>

<div class="nav-url"><span class="nav-url-label">索引</span> content/economy/insight（仓库内路径，不外链）· <a href="en/2026-12_baseline_report.html">English edition</a></div>

<div class="disc">
  <strong>影响披露（高影响业务线强制）：</strong>
  <ul>
    <li><b>置信区间：</b>关键数值以区间 + 假设编号表述（见正文「假设乘积」标注），禁止确定点值。</li>
    <li><b>时效声明：</b>本期读数时点 2026-12-28；各研究线上游最新读数时点为 2026-12-01（详见第九节）。</li>
    <li><b>免责：</b>本报告为信息整理，不构成投资建议 / 法律建议，亦不作为就业、签证或置业决定依据。</li>
    <li><b>非专业建议：</b>重大决策请咨询持牌专业人士。</li>
  </ul>
</div>

## 一、决策摘要

<div class="delta-strip">
  <div class="d add"><div class="n">7 条</div><div class="l">本期新增（新决策卡 DC-INT-VISA-01 1 张 + 本期新登记上游事实 6 条：K01 11 月月均读数 / BEA Q3 GDP 二次估算 / Fed 10 月纪要转鹰 / OWASP GenAI LLM Top 10（2026）/ MITRE ATLAS 计数 / FedAI 战略批准）</div></div>
  <div class="d fix"><div class="n">3 条</div><div class="l">修正（① 美国 2026Q3 GDP +3.4%→+4.3%；② K01 读数口径与阈值距离 4.394390%/10.56bp→4.357426%/14.26bp；③ DC-AI-TRD-01 证据重锚：原周报线撤销，投毒 ASR 数值不再作已核验引用）</div></div>
  <div class="d same"><div class="n">6 张</div><div class="l">无变化（DC-ECO-APT-01 / DC-ECO-TRD-01 / DC-AI-SEC-01 / DC-AI-IND-01 / DC-AI-CI-01 / DC-AI-TRD-01 结论主体沿用，读数更新见修正项）</div></div>
  <div class="d hyp"><div class="n">1/15</div><div class="l">假设核验进度（分子 = 盲区 closed 1；分母 = 盲区总数 15 = open 12 + in_progress 2）</div></div>
</div>

<ol class="tight">
  <li><b>迪拜公寓市场处于「高位钝化 → 供给延迟型再平衡」，信号结构未翻转；融资成本处预警红（K01 距硬红线 14.26bp）是当前最主要边际约束。</b>（DC-ECO-APT-01，证据强度 中，需补充就业 / 收入 / 空置 / 竣工四类 P0 信息才可决策）<span class="lvl lvl-partial">部分核验</span></li>
  <li><b>全球宏观处于「过热—滞胀过渡带」：核心 CPI 环比连续 3 个月 +0.3%，Q3 GDP 二次估算上修至 +4.3%，主要央行集体转鹰。</b>（DC-ECO-TRD-01，证据强度 中，需补充 PMI / 薪资增速 / 期限利差信息才可决策）<span class="lvl lvl-partial">部分核验</span></li>
  <li><b>AI 网安就业为卖方市场，人才供给是最紧约束；长期居留呈黄金 / 绿卡 / 蓝色三线门槛分化，均为可续期许可。</b>（DC-AI-SEC-01 中 / DC-INT-VISA-01 强，后者可直接决策）<span class="lvl lvl-verified">已核验</span></li>
  <li><b>AI 安全攻击面持续扩张：OWASP GenAI LLM Top 10（2026）升位与新增条目、MITRE ATLAS 扩至 235 项技术，红队与 Agent 安全为技术主线。</b>（DC-AI-TRD-01，证据强度 中，需补充上游来源重锚才可决策）<span class="lvl lvl-verified">已核验</span></li>
  <li><b>信息充分度分布：可直接决策 3 张 / 需补充 4 张；盲区 15 项（closed 1），P0 四类（就业 / 收入 / 空置 / 竣工）责任周期 2027-03。</b>（decision_cards.json、盲区台账最后可读版本，读数时点 2026-12-28）<span class="lvl lvl-partial">部分核验</span></li>
</ol>

<div class="note">口径提示：本节仅引用「已核验 + 部分核验」等级信息；market-sizing 类数值（如行业规模 33 亿 / 8.2→15.1 亿 / 34 亿美元）为<b>多口径并列的假设乘积</b>，不进入决策摘要点值。阈值校准首次中期回测 2027-06，当前信号灯一律为<span class="lvl lvl-assumption">预校准（ex-ante）</span>。本线为 synthesis_only 综合层：不出现外部 URL，全部数字经 [FC-…] 事实卡片与仓库内台账指针回溯。</div>

## 二、决策卡总表

<p>决策卡台账单一事实源：<code>data/processed/economy/insight/decision_cards.json</code>（schema_version 1.1，读数时点 2026-12-28）。证据强度：强 = 关键事实全部已核验且双源；中 = 主体已核验、个别部分核验；弱 = 含推断 / 假设支撑。置信度取支撑事实核验覆盖的最低对应区间。</p>

<div class="tblwrap">
<table class="fixed">
  <thead>
    <tr>
      <th style="width:118px">编号</th>
      <th style="width:150px">研究线</th>
      <th style="width:230px">结论</th>
      <th style="width:56px">证据强度</th>
      <th style="width:52px">置信度</th>
      <th style="width:200px">触发条件</th>
      <th style="width:200px">反向证据</th>
      <th style="width:130px">信息充分度</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td>DC-ECO-APT-01</td><td>content/economy/dubai/apartment</td>
      <td>高位钝化 → 供给延迟型再平衡，信号结构未翻转；融资成本处预警红（K01 距硬红线 14.26bp）为最主要边际约束。</td>
      <td>中</td><td>0.55</td>
      <td>K01 破 4.50%（月均连续 2 期确认；当前 4.357426%，距 14.26bp）；K07 价格同比连续 3 月 &lt;−5%（已连续 2 期）</td>
      <td>成交量 −38% 有基数 / 结构效应；新推盘 9M 约 50,000 套（−64%）供给收缩支撑价格；单日破线不计入月均确认。</td>
      <td>需补充 P0 四类才可决策</td>
    </tr>
    <tr>
      <td>DC-ECO-TRD-01</td><td>content/economy/trends</td>
      <td>全球宏观处「过热—滞胀过渡带」；核心 CPI 环比连续 3 月 +0.3%，Q3 GDP 上修至 +4.3%，央行集体转鹰。</td>
      <td>中</td><td>0.55</td>
      <td>核心 CPI 环比连续 ≥0.3%（已 3 月）；12-08/09 FOMC 加息落地；欧元区 HICP &gt;4.0%</td>
      <td>增长仍为正（Q3 GDP 年化 +4.3%）；能源冲击退潮（Brent 月内自 110+ 回落至约 90.7 美元）。</td>
      <td>需补充 PMI / 薪资 / 利差才可决策</td>
    </tr>
    <tr>
      <td>DC-AI-SEC-01</td><td>content/tech/ai-security/dubai</td>
      <td>AI 网安就业为卖方市场，AI 安全是结构性增量主线；人才供给是最紧约束。</td>
      <td>中</td><td>0.55</td>
      <td>87% 企业招聘困难；填补周期 3–6 个月；AI 为最缺技能 41%</td>
      <td>阿化配额影响私企招聘；L1 SOC 或受 AI 自动化挤压（需求上移）；专项证未成硬性门槛。</td>
      <td>可直接决策</td>
    </tr>
    <tr>
      <td>DC-AI-IND-01</td><td>content/tech/ai-security/industry-research/dubai</td>
      <td>主权 AI 基建 + 强制合规 + 威胁国家化三重驱动，交付以托管安全服务与主权云安全为主；FedAI / Mira 升级政策一极。</td>
      <td>中</td><td>0.55</td>
      <td>ISR v3.1 强制（13 控制域）；Stargate UAE 首批 200MW（在建）；FedAI 两年 50% 政府运营转智能体支持</td>
      <td>规模口径差异大（8.2 亿 vs 34 亿美元）；无可核实份额，集中度未知；G42 系未披露网安收入份额。</td>
      <td>需补充份额 / 价值链才可决策</td>
    </tr>
    <tr>
      <td>DC-AI-CI-01</td><td>content/tech/ai-security/competitive-intelligence/dubai</td>
      <td>模型层高度集中（Anthropic + OpenAI 合计 86%），经 API 与产品能力向本地交付层传导；Mythos 5.2 分级开放。</td>
      <td>中</td><td>0.55</td>
      <td>Menlo 份额 86%；企业 AI 部署支出 5.4x；Mythos 5.2 仅向验证计划机构开放</td>
      <td>开源模型提供替代路径；IPO 定价媒体转述值待核实原文（S-049）；份额为单一机构估算。</td>
      <td>需补充选型与成本结构才可决策</td>
    </tr>
    <tr>
      <td>DC-AI-TRD-01</td><td>content/tech/ai-security/dubai（攻击面 / 红队板块；原周报线已撤销）</td>
      <td>攻击面持续扩张：OWASP GenAI LLM Top 10（2026）升位 / 新增条目，MITRE ATLAS 技术条目扩至 235；红队与 Agent 安全为技术主线。</td>
      <td>中</td><td>0.55</td>
      <td>OWASP 升位 / 新增条目；ATLAS 条目扩容；Agent 工具链与供应链攻击面扩散</td>
      <td>框架性枚举，无地区化频率统计；原周报线投毒 ASR 数值已无仓库内锚，不作已核验引用。</td>
      <td>需补充上游重锚与一手复现记录</td>
    </tr>
    <tr>
      <td>DC-INT-VISA-01</td><td>content/international/immigration/dubai</td>
      <td>长期居留黄金 / 绿卡 / 蓝色三线门槛分化；均为可续期许可，联邦无 PR 类别。</td>
      <td>强</td><td>0.80</td>
      <td>ICP 指南门槛矩阵（已核验）；UAE 无「永久居留」类别（口径边界）</td>
      <td>u.ae 与 ICP 年限口径冲突未消号（U-01）；处理时长与费用未明列（U-03）。</td>
      <td>可直接决策</td>
    </tr>
  </tbody>
</table>
</div>

<div class="note gap">证据链变更：DC-AI-SEC-01 / DC-AI-IND-01 / DC-AI-CI-01 的上游指针由旧路径（<code>content/tech/security/dubai</code> 等）归位到现行目录；DC-AI-TRD-01 的上游周报线 <code>content/tech/ai-security/weekly-roundup</code> 已在科技主题月度化中撤销（见 <code>engine/tools/layout.json</code> 变更说明），其攻击面结论改由 <code>content/tech/ai-security/dubai</code> 月报的 OWASP / MITRE 板块承接并标注重锚需求。</div>

## 三、证据强度与反向证据

<div class="decision-card">
  <div class="dc-head"><span class="dc-title">DC-ECO-APT-01 · 迪拜公寓</span><span class="ev-mid">证据强度：中</span><span class="suff need">需补充 P0 四类信息才可决策</span></div>
  <div class="dc-grid">
    <div><span class="k">结论：</span>高位钝化 → 供给延迟型再平衡，信号结构未翻转；融资成本处预警红（K01 距硬红线 14.26bp）。</div>
    <div><span class="k">置信度：</span>0.55（中）</div>
    <div><span class="k">证据来源：</span>K01 3M EIBOR 11 月月均 4.357426%（21 个定盘日），距 4.50% 硬红线 14.26bp、越预警红 0.74bp <span class="fact-ref">[FC-APT-004]</span>；PIX© 203.7（2026-10，−5.5% YoY，连续 2 月负增）<span class="fact-ref">[FC-APT-003]</span>；成交中位价 1,659 AED/sqft（−5.5% YoY）<span class="fact-ref">[FC-APT-002]</span>。</div>
    <div><span class="k">反向证据：</span>成交量同比 −38% 有基数与结构效应；新推盘 9M 约 50,000 套（−64%）供给收缩支撑价格；11-24 单日 4.512970% 曾破线但月均口径不计入确认。</div>
    <div><span class="k">冲突读数：</span>价格（同比负增）与供给（大幅收缩）方向相反，暂并列呈现、不合并；月均与单日极值口径分列。</div>
  </div>
</div>

<div class="decision-card">
  <div class="dc-head"><span class="dc-title">DC-ECO-TRD-01 · 全球宏观趋势</span><span class="ev-mid">证据强度：中</span><span class="suff need">需补充 PMI / 薪资 / 期限利差才可决策</span></div>
  <div class="dc-grid">
    <div><span class="k">结论：</span>全球宏观处「过热—滞胀过渡带」，主要央行集体转鹰、再通胀固化。</div>
    <div><span class="k">置信度：</span>0.55（中）</div>
    <div><span class="k">证据来源：</span>美国核心 CPI 环比连续第 3 个月 +0.3%（10 月，BLS）；2026Q3 GDP 第二次估算 +4.3%（BEA）；Fed 维持 3.75–4.00%（10–2 票）、10 月纪要转鹰；欧元区 HICP +4.0%（Eurostat）；BoE 升至 4.00%。</div>
    <div><span class="k">反向证据：</span>美国 Q3 GDP 年化 +4.3% 仍为正，未进入衰退；Brent 月内自 110+ 回落至约 90.7 美元，能源冲击高位退潮。</div>
    <div><span class="k">冲突读数：</span>「滞胀」定性与正增长并存，标注为过渡带而非终态；CPI 同比因基期缺失断档，须用环比口径并注明。</div>
  </div>
</div>

<div class="decision-card">
  <div class="dc-head"><span class="dc-title">DC-AI-SEC-01 · AI 网安就业</span><span class="ev-mid">证据强度：中</span><span class="suff ok">可直接决策</span></div>
  <div class="dc-grid">
    <div><span class="k">结论：</span>AI 网安就业为卖方市场，AI 安全是结构性增量主线；人才供给是最紧约束。</div>
    <div><span class="k">置信度：</span>0.55（中）</div>
    <div><span class="k">证据来源：</span>87% 企业招聘困难、填补周期 3–6 个月、AI 为最缺技能 41% <span class="fact-ref">[FC-SEC-005]</span> <span class="fact-ref">[FC-SEC-004]</span>；资深 AI 安全工程师 55,000–75,000 AED/月 <span class="fact-ref">[FC-SEC-006]</span>；黄金签证基本月薪门槛 ≥30,000 AED <span class="fact-ref">[FC-SEC-007]</span>。</div>
    <div><span class="k">反向证据：</span>阿化配额影响私企招聘；Gartner 预计 2028 年 AI 自动化部分 L1 SOC 工作，需求向价值链上移；抽样岗位尚无一条将 AI 专项证列为硬性门槛 <span class="fact-ref">[FC-SEC-012]</span>。</div>
    <div><span class="k">检索范围：</span>Mordor / ISC2 / 招聘机构抽样（2025–2026）+ ICP 条款页；无官方失业率序列交叉。</div>
  </div>
</div>

<div class="decision-card">
  <div class="dc-head"><span class="dc-title">DC-AI-IND-01 · AI 网安行业深度</span><span class="ev-mid">证据强度：中</span><span class="suff need">需补充份额 / 价值链分布才可决策</span></div>
  <div class="dc-grid">
    <div><span class="k">结论：</span>主权 AI 基建 + 强制合规 + 威胁国家化三重驱动，交付以托管安全服务与主权云安全为主；FedAI / Mira 把政策一极升级为平台化拉动 <span class="fact-ref">[FC-IND-001]</span>。</div>
    <div><span class="k">置信度：</span>0.55（中）</div>
    <div><span class="k">证据来源：</span>ISR v3.1（13 控制域）强制适用 <span class="fact-ref">[FC-SEC-009]</span> <span class="fact-ref">[FC-CI-005]</span>；Stargate UAE 首批 200MW 计划 2026 上线（在建）<span class="fact-ref">[FC-SEC-010]</span>；FedAI 两年内 50% 政府运营转智能体支持 <span class="fact-ref">[FC-CI-010]</span>。</div>
    <div><span class="k">反向证据：</span>市场规模口径差异大（8.2 亿 vs 34 亿美元）<span class="fact-ref">[FC-SEC-003]</span> <span class="fact-ref">[FC-IND-006]</span>；缺少可核实份额数值，集中度未知 <span class="fact-ref">[FC-IND-008]</span>；G42 系未披露网安收入份额。</div>
    <div><span class="k">冲突读数：</span>规模口径并列（终端支出 vs 含服务总收入），不合并；「50% 转智能体支持」为计划值，不与实绩混算。</div>
  </div>
</div>

<div class="decision-card">
  <div class="dc-head"><span class="dc-title">DC-AI-CI-01 · 竞争情报</span><span class="ev-mid">证据强度：中</span><span class="suff need">需补充本地模型选型与成本结构才可决策</span></div>
  <div class="dc-grid">
    <div><span class="k">结论：</span>模型层高度集中（Anthropic + OpenAI 合计 86% 企业 LLM API 支出），向本地交付层传导；Mythos 5.2 分级开放影响网安能力可得性 <span class="fact-ref">[FC-CI-001]</span> <span class="fact-ref">[FC-CI-007]</span>。</div>
    <div><span class="k">置信度：</span>0.55（中）</div>
    <div><span class="k">证据来源：</span>Menlo 2026-11 份额估算（55% + 31% = 86%）<span class="fact-ref">[FC-CI-001]</span>；企业 AI 部署支出 5.4x（330 亿 → 1768 亿美元）<span class="fact-ref">[FC-CI-002]</span>。</div>
    <div><span class="k">反向证据：</span>Mythos 5.2 分级开放可能限制网安能力可得性 <span class="fact-ref">[FC-CI-007]</span>；Anthropic IPO 定价的媒体转述值（83 美元）待核实原文（S-049）；开源模型提供替代路径。</div>
    <div><span class="k">检索范围：</span>Menlo Ventures 2026-11 报告 + 厂商公告 + SEC S-1（待核）；单一机构份额估算，无第二来源交叉。</div>
  </div>
</div>

<div class="decision-card">
  <div class="dc-head"><span class="dc-title">DC-AI-TRD-01 · AI 安全红队（证据已重锚）</span><span class="ev-mid">证据强度：中</span><span class="suff need">需补充上游重锚与一手复现记录</span></div>
  <div class="dc-grid">
    <div><span class="k">结论：</span>攻击面持续扩张：OWASP GenAI LLM Top 10（2026）升位 / 新增条目，MITRE ATLAS 技术条目扩至 235；红队与 Agent 安全为技术主线。</div>
    <div><span class="k">置信度：</span>0.55（中）</div>
    <div><span class="k">证据来源：</span>OWASP GenAI LLM Top 10（2026-08-04）：Excessive Agency 第 6→3、Unbounded Consumption 第 10→6、新增 Hidden Context Exposure（第 8）；MITRE ATLAS 技术 221→235、85 案例 / 50 实体 / 39 软件（经 <code>content/tech/ai-security/dubai/reports/2026-12_monthly.html</code> §二核验）。</div>
    <div><span class="k">反向证据：</span>清单为框架性枚举，不含地区化频率统计；原周报线的投毒 ASR（78% / 94.8%→1.0%）已无仓库内锚，不作已核验引用。</div>
    <div><span class="k">证据链变更：</span>原上游 <code>content/tech/ai-security/weekly-roundup</code> 已撤销（<code>engine/tools/layout.json</code>），本卡证据强度由「强」下调为「中」，缺失项列入重锚清单。</div>
  </div>
</div>

<div class="decision-card">
  <div class="dc-head"><span class="dc-title">DC-INT-VISA-01 · 迪拜长期居留路径</span><span class="ev-strong">证据强度：强</span><span class="suff ok">可直接决策</span></div>
  <div class="dc-grid">
    <div><span class="k">结论：</span>黄金 / 绿卡 / 蓝色三线门槛分化；均为可续期许可，联邦无 PR 类别。</div>
    <div><span class="k">置信度：</span>0.80（高）</div>
    <div><span class="k">证据来源：</span>ICP 黄金居留指南：专家月薪 ≥30,000 AED、房地产投资者房产总价值 ≥2,000,000 AED；ICP 绿色居留指南：技术工人 ≥15,000 AED/月、自雇前两年年收入 ≥360,000 AED；ICP 蓝色居留指南：财务支持 ≥1,000,000 / 全资资本 ≥2,000,000 AED（经 <code>dubai_visa_ledger.md</code> §二 / §三核验）。</div>
    <div><span class="k">反向证据：</span>u.ae 与 ICP 年限口径冲突未消号（U-01：房地产 / 企业家 5 年 vs 10 年）；处理时长与费用官方未明列（U-03）；迪拜本地执行细则无英文权威来源（U-05）。</div>
    <div><span class="k">检索范围：</span>ICP / u.ae / GDRFA / MOCCAE 官方英文页（2026-12-01 复核）+ 台账未核验清单 U-01–U-06。</div>
  </div>
</div>

## 四、触发条件与阈值距离

<p>阈值校准首次中期回测 2027-06、全期回测 2027-12；当前所有信号灯为<span class="lvl lvl-assumption">预校准（ex-ante）</span>。距离计算：K01 4.500000% − 4.357426% = 14.26bp（自算，台账口径）。</p>

<div class="tblwrap">
<table class="fixed">
  <thead>
    <tr>
      <th style="width:130px">编号</th>
      <th style="width:290px">触发条件</th>
      <th style="width:190px">当前读数</th>
      <th style="width:150px">阈值距离</th>
      <th style="width:180px">信号灯</th>
    </tr>
  </thead>
  <tbody>
    <tr><td>DC-ECO-APT-01</td><td>K01 3M EIBOR 破 4.50% 硬红线（月均连续 2 期确认）</td><td>4.357426%（11 月月均）</td><td>14.26bp（趋近）</td><td><span class="lamp y"></span>黄（预校准 ex-ante）</td></tr>
    <tr><td>DC-ECO-APT-01</td><td>K07 价格同比连续 3 月 &lt;−5%</td><td>连续 2 期 &lt;−5%</td><td>差 1 期</td><td><span class="lamp y"></span>黄（预校准 ex-ante）</td></tr>
    <tr><td>DC-ECO-TRD-01</td><td>核心 CPI 环比连续 ≥0.3%</td><td>连续 3 个月 +0.3%</td><td>已触及</td><td><span class="lamp r"></span>红（预校准 ex-ante）</td></tr>
    <tr><td>DC-ECO-TRD-01</td><td>Fed 12-08/09 加息落地</td><td>市场定价待核实</td><td>不可核验</td><td><span class="lamp k"></span>灰（预校准 ex-ante）</td></tr>
    <tr><td>DC-AI-SEC-01</td><td>87% 招聘困难 / 填补 3–6 个月 / AI 最缺技能 41%</td><td>已满足</td><td>已触发</td><td><span class="lamp r"></span>红（预校准 ex-ante）</td></tr>
    <tr><td>DC-AI-IND-01</td><td>ISR 强制 / Stargate 200MW / FedAI 50%</td><td>ISR 已适用；200MW 在建；FedAI 已批准</td><td>部分触发</td><td><span class="lamp y"></span>黄（预校准 ex-ante）</td></tr>
    <tr><td>DC-AI-CI-01</td><td>Menlo 份额 86% / 企业 AI 部署支出 5.4x</td><td>已满足</td><td>已触发</td><td><span class="lamp r"></span>红（预校准 ex-ante）</td></tr>
    <tr><td>DC-AI-TRD-01</td><td>OWASP 升位 / ATLAS 扩容</td><td>已发布</td><td>已触发</td><td><span class="lamp r"></span>红（预校准 ex-ante）</td></tr>
    <tr><td>DC-INT-VISA-01</td><td>黄金 / 绿卡门槛矩阵（专家 30,000 / 技术工 15,000 AED 月）</td><td>已满足</td><td>已触发（准入门槛已明确）</td><td><span class="lamp g"></span>绿（预校准 ex-ante）</td></tr>
  </tbody>
</table>
</div>

<div class="note gap">阈值距离为「预校准（ex-ante）」读数，非经回测校准的触发线；历史阈值与变更留痕以仓库内台账为准（本线 <code>threshold_calibration.py</code> 尚未入库，列入遗留待核实项）。</div>

<h3>传导量化（预校准 ex-ante）</h3>
<p><span class="lvl lvl-assumption">假设</span> 利率 → 租金 → 资本化的传导弹性取 −0.25（区间 −0.15 ~ −0.40，假设值），时滞 6–9 个月：以 K01 3M EIBOR 破 4.50% 为冲击起点，租金与资本化率的响应存在 6–9 个月时滞，故 DC-ECO-APT-01 的触发判定窗口设为「月均连续 2 期」而非单月。该弹性与时滞为机制首年的假设值，非经回测校准；首次中期回测 2027-06、全期回测 2027-12，校准前所有信号灯维持「预校准（ex-ante）」。</p>

## 五、信息充分度与缺失清单

<div class="stat-strip">
  <div class="stat grn"><div class="n">3</div><div class="l">可直接决策</div></div>
  <div class="stat yel"><div class="n">4</div><div class="l">需补充信息才可决策</div></div>
  <div class="stat"><div class="n">7</div><div class="l">决策卡总数</div></div>
  <div class="stat pre"><div class="n">4</div><div class="l">P0 盲区类别</div></div>
  <div class="stat gry"><div class="n">15</div><div class="l">盲区总数（closed 1）</div></div>
</div>

<div class="tblwrap">
<table class="fixed">
  <thead>
    <tr>
      <th style="width:140px">编号</th>
      <th style="width:190px">信息充分度</th>
      <th style="width:300px">缺失信息类</th>
      <th style="width:300px">指向</th>
    </tr>
  </thead>
  <tbody>
    <tr><td>DC-ECO-APT-01</td><td>需补充 X 类信息才可决策</td><td>B02 就业 / 失业率；B15 收入 / 薪资；B01 空置率；B03 竣工登记</td><td>盲区台账 P0 四类（责任周期 2027-03）</td></tr>
    <tr><td>DC-ECO-TRD-01</td><td>需补充 X 类信息才可决策</td><td>PMI（缺口 G-01）；薪资增速；3M / 6M / 1Y 期限利差</td><td>trends 台账缺口 / 盲区台账</td></tr>
    <tr><td>DC-AI-SEC-01</td><td>可直接决策</td><td>—</td><td>—</td></tr>
    <tr><td>DC-AI-IND-01</td><td>需补充 X 类信息才可决策</td><td>CR3 / CR5 份额；价值链利润池分布</td><td>年度刷新补数（2027-02-28）</td></tr>
    <tr><td>DC-AI-CI-01</td><td>需补充 X 类信息才可决策</td><td>本地企业模型选型分布；模型成本占交付成本比</td><td>季度刷新记录（2027-01-31）</td></tr>
    <tr><td>DC-AI-TRD-01</td><td>需补充 X 类信息才可决策</td><td>原周报线上游来源（已撤销）；微软投毒研究一手论文 / 复现记录</td><td>重锚清单（2027-02-28）</td></tr>
    <tr><td>DC-INT-VISA-01</td><td>可直接决策</td><td>处理时长与费用（U-03，仅影响时间线）</td><td>移民台账未核验清单</td></tr>
  </tbody>
</table>
</div>

## 六、行动协议

<p>行动项按「触发条件 + 阈值 + 责任角色 + 时限 + 可观测验证指标」五要素协议化，三档优先级：立即行动 / 持续观察 / 仅记录存档。台账来源：<code>decision_cards.json</code> 各卡 actions 字段。</p>

<h3>立即行动</h3>

<div class="action-card immediate">
  <div class="a-head"><span class="prio immediate">立即行动</span><span class="a-title">维持融资成本专题六件套监测（DC-ECO-APT-01）</span></div>
  <div class="a-meta">
    <b>触发条件：</b>3M EIBOR 逼近 K01 硬红线。<br>
    <b>阈值：</b>3M EIBOR 距 K01 硬红线 ≤25bp（当前 14.26bp）。<br>
    <b>责任角色：</b>研究负责人。<br>
    <b>时限：</b>2027-01-31。<br>
    <b>可观测验证指标：</b>K01 阈值距离（bp，方向：扩大为改善）。
  </div>
</div>

<div class="action-card immediate">
  <div class="a-head"><span class="prio immediate">立即行动</span><span class="a-title">按黄金签证门槛锁定目标（DC-AI-SEC-01）</span></div>
  <div class="a-meta">
    <b>触发条件：</b>AI 网安就业卖方市场格局延续。<br>
    <b>阈值：</b>基本月薪 ≥30,000 AED。<br>
    <b>责任角色：</b>研究负责人。<br>
    <b>时限：</b>2027-01-31。<br>
    <b>可观测验证指标：</b>offer 基本工资（AED / 月）。
  </div>
</div>

<div class="action-card immediate">
  <div class="a-head"><span class="prio immediate">立即行动</span><span class="a-title">将 OWASP 2026 升位项纳入 RedTeam_AI 测试集（DC-AI-TRD-01）</span></div>
  <div class="a-meta">
    <b>触发条件：</b>OWASP GenAI LLM Top 10（2026）升位 / 新增条目经上游月报核验。<br>
    <b>阈值：</b>2027-01-31 前完成 ≥1 轮复现（用例数 ≥3）。<br>
    <b>责任角色：</b>模型负责人。<br>
    <b>时限：</b>2027-01-31。<br>
    <b>可观测验证指标：</b>PyRIT / garak 用例数与复现记录。
  </div>
</div>

<div class="action-card immediate">
  <div class="a-head"><span class="prio immediate">立即行动</span><span class="a-title">按黄金 / 绿卡门槛矩阵锁定主路径（DC-INT-VISA-01）</span></div>
  <div class="a-meta">
    <b>触发条件：</b>长期居留路径选择（专家 / 技术工）。<br>
    <b>阈值：</b>基本月薪 ≥30,000 AED（黄金）或 ≥15,000 AED（绿卡）。<br>
    <b>责任角色：</b>研究负责人。<br>
    <b>时限：</b>2027-01-31。<br>
    <b>可观测验证指标：</b>offer 基本工资与职业级别（MOHRE 1–3 级）。
  </div>
</div>

<h3>持续观察</h3>

<div class="action-card watch">
  <div class="a-head"><span class="prio watch">持续观察</span><span class="a-title">P0 四类盲区取数消号（DC-ECO-APT-01）</span></div>
  <div class="a-meta">
    <b>触发条件：</b>盲区台账 P0 四类责任周期到期。<br>
    <b>阈值：</b>每月 1 次（次月 5 日前），盲区 closed ≥1。<br>
    <b>责任角色：</b>数据采集。<br>
    <b>时限：</b>2027-03-31。<br>
    <b>可观测验证指标：</b>盲区台账 closed 数（期望：≥1）。
  </div>
</div>

<div class="action-card watch">
  <div class="a-head"><span class="prio watch">持续观察</span><span class="a-title">周报 s2.0 周期定位节滚动更新（DC-ECO-TRD-01）</span></div>
  <div class="a-meta">
    <b>触发条件：</b>每期周报发布。<br>
    <b>阈值：</b>每周 1 期（数据截止日后 3 日内）。<br>
    <b>责任角色：</b>研究负责人。<br>
    <b>时限：</b>2027-01-31。<br>
    <b>可观测验证指标：</b>cycle_clock 阶段判定（四阶段 + 过渡带）。
  </div>
</div>

<div class="action-card watch">
  <div class="a-head"><span class="prio watch">持续观察</span><span class="a-title">12-08/09 FOMC 声明与 SEP 跟踪入库（DC-ECO-TRD-01）</span></div>
  <div class="a-meta">
    <b>触发条件：</b>FOMC 会议。<br>
    <b>阈值：</b>会议后 3 日内完成利率路径台账更新。<br>
    <b>责任角色：</b>数据采集。<br>
    <b>时限：</b>2027-01-15。<br>
    <b>可观测验证指标：</b>K04 联邦基金目标上限与点阵图。
  </div>
</div>

<div class="action-card watch">
  <div class="a-head"><span class="prio watch">持续观察</span><span class="a-title">跟踪 2026 阿布扎比黄金签证通函的 ICP 最终确认（DC-AI-SEC-01）</span></div>
  <div class="a-meta">
    <b>触发条件：</b>ICP 页面更新。<br>
    <b>阈值：</b>2027-01-31 前取得官方英文条款页。<br>
    <b>责任角色：</b>数据采集。<br>
    <b>时限：</b>2027-01-31。<br>
    <b>可观测验证指标：</b>icp.gov.ae 条款页（官方英文页）。
  </div>
</div>

<div class="action-card watch">
  <div class="a-head"><span class="prio watch">持续观察</span><span class="a-title">年度刷新时补份额与价值链数据（DC-AI-IND-01）</span></div>
  <div class="a-meta">
    <b>触发条件：</b>年度刷新窗口开启。<br>
    <b>阈值：</b>2027-02-28 前完成年度刷新。<br>
    <b>责任角色：</b>数据采集。<br>
    <b>时限：</b>2027-02-28。<br>
    <b>可观测验证指标：</b>财报 / Menlo / Gartner 份额序列。
  </div>
</div>

<div class="action-card watch">
  <div class="a-head"><span class="prio watch">持续观察</span><span class="a-title">重锚已撤销周报线的攻击面结论（DC-AI-TRD-01）</span></div>
  <div class="a-meta">
    <b>触发条件：</b>原周报线证据链断开。<br>
    <b>阈值：</b>2027-02-28 前取得一手来源或明确降级标注。<br>
    <b>责任角色：</b>数据采集。<br>
    <b>时限：</b>2027-02-28。<br>
    <b>可观测验证指标：</b>一手论文 / 官方仓库链接。
  </div>
</div>

<div class="action-card watch">
  <div class="a-head"><span class="prio watch">持续观察</span><span class="a-title">U-01 口径冲突与 U-04 迪拜适用性复核（DC-INT-VISA-01）</span></div>
  <div class="a-meta">
    <b>触发条件：</b>ICP / GDRFA 页面更新。<br>
    <b>阈值：</b>2027-02-28 前取得 ICP / GDRFA 对齐页。<br>
    <b>责任角色：</b>数据采集。<br>
    <b>时限：</b>2027-02-28。<br>
    <b>可观测验证指标：</b>icp.gov.ae / gdrfad.gov.ae 条款页。
  </div>
</div>

<h3>仅记录存档</h3>

<div class="action-card archive">
  <div class="a-head"><span class="prio archive">仅记录存档</span><span class="a-title">记录模型层集中度与分级开放动态（DC-AI-CI-01）</span></div>
  <div class="a-meta">
    <b>触发条件：</b>季度刷新。<br>
    <b>阈值：</b>2027-01-31 前完成季度刷新。<br>
    <b>责任角色：</b>研究负责人。<br>
    <b>时限：</b>2027-01-31。<br>
    <b>可观测验证指标：</b>Menlo / 厂商公告 / SEC S-1 原文。
  </div>
</div>

## 七、场景切片

<p>切片单一事实源：<code>data/processed/economy/insight/scenario_slices.md</code>（读数时点 2026-12-28）。每类场景只输出该场景所需信息，跨切片共享事实走 <span class="fact-ref">[FC-…]</span> 与台账指针。</p>

<div class="slice">
  <div class="slice-head">场景一：投资决策（主场景）｜决策问题：值不值得进 / 投 / 持</div>
  <table class="fixed">
    <thead>
      <tr><th style="width:18%">项</th><th style="width:82%">内容</th></tr>
    </thead>
    <tbody>
      <tr><td>结论</td><td>市场「高位钝化 → 供给延迟型再平衡」，信号结构未翻转；融资成本处预警红（DC-ECO-APT-01）</td></tr>
      <tr><td>证据强度</td><td>中（部分核验）</td></tr>
      <tr><td>触发条件</td><td>K01 3M EIBOR 破 4.50%（月均连续 2 期确认；当前 4.357426%，距 14.26bp）；K07 价格同比连续 3 月 &lt;−5%（已连续 2 期）</td></tr>
      <tr><td>反向证据</td><td>成交量 −38% 有基数 / 结构效应；新推盘 9M 约 50,000 套（−64%）供给收缩支撑价格；单日破线不计入确认</td></tr>
      <tr><td>估值锚</td><td>cap rate / DCF 由 <code>valuation.py</code> 输出区间；多情景损失由 <code>monte_carlo.py</code> 模拟（<code>stress_test.py</code> 未落地，列入缺口）；Fed 路径为外生输入（三档折现率假设）</td></tr>
      <tr><td>尾部损失</td><td><code>monte_carlo.py</code> 多情景模拟区间（油价突破 / 霍尔木兹关闭 / 资本外流 / LTV 收紧 / 兑现率塌陷；参数为假设值，标「假设乘积」）</td></tr>
      <tr><td>信息充分度</td><td>需补充就业、收入、空置、竣工四类 P0 信息才可决策</td></tr>
      <tr><td>立即行动</td><td>维持融资成本专题六件套监测（责任：研究负责人；时限 2027-01-31；阈值 ≤25bp）</td></tr>
    </tbody>
  </table>
</div>

<div class="slice">
  <div class="slice-head">场景二：就业决策（主场景）｜决策问题：能不能去 / 怎么去</div>
  <table class="fixed">
    <thead>
      <tr><th style="width:18%">项</th><th style="width:82%">内容</th></tr>
    </thead>
    <tbody>
      <tr><td>结论</td><td>AI 网安就业为卖方市场，AI 安全是结构性增量主线（DC-AI-SEC-01）；长期居留路径门槛分化、均可续期（DC-INT-VISA-01）</td></tr>
      <tr><td>证据强度</td><td>中（就业）/ 强（签证门槛）</td></tr>
      <tr><td>触发条件</td><td>87% 企业招聘困难；填补周期 3–6 个月；AI 为最缺技能 41% <span class="fact-ref">[FC-SEC-005]</span>；黄金专家月薪 ≥30,000 AED、绿卡技术工 ≥15,000 AED/月</td></tr>
      <tr><td>反向证据</td><td>阿化配额影响私企招聘；L1 SOC 或受 AI 自动化挤压（需求上移而非消失）；专项证未成硬性门槛</td></tr>
      <tr><td>关键门槛</td><td>黄金签证基本月薪 ≥30,000 AED <span class="fact-ref">[FC-SEC-007]</span>；绿卡 ≥15,000 AED/月、自雇 ≥360,000 AED/年；蓝色居留财务支持 ≥1,000,000 / 全资资本 ≥2,000,000 AED（DC-INT-VISA-01）；UAE 联邦无 PR 类别</td></tr>
      <tr><td>薪酬锚</td><td>资深 AI 安全工程师 55,000–75,000 AED/月（招聘抽样，部分核验）<span class="fact-ref">[FC-SEC-006]</span></td></tr>
      <tr><td>信息充分度</td><td>可直接决策（路径与门槛）；处理时长与费用待补（U-03）后才可做时间线决策</td></tr>
      <tr><td>立即行动</td><td>按黄金 / 绿卡门槛矩阵锁定主路径（责任：研究负责人；时限 2027-01-31；验证：offer 基本工资 + MOHRE 职业级别）</td></tr>
    </tbody>
  </table>
</div>

<div class="slice">
  <div class="slice-head">场景三：政策制定（主场景）｜决策问题：政策含义与合规应对</div>
  <table class="fixed">
    <thead>
      <tr><th style="width:18%">项</th><th style="width:82%">内容</th></tr>
    </thead>
    <tbody>
      <tr><td>结论</td><td>强制合规构成本地市场制度底座，合规能力成为准入放大器；政务智能体化把政策一极升级为平台化拉动（DC-AI-CI-01 / DC-AI-IND-01）</td></tr>
      <tr><td>证据强度</td><td>中（部分核验）</td></tr>
      <tr><td>触发条件</td><td>ISR v3.1（13 控制域）强制适用 <span class="fact-ref">[FC-SEC-009]</span>；NCAP 限制未认证 MSSP <span class="fact-ref">[FC-CI-005]</span>；FedAI 两年内 50% 政府运营转智能体支持 <span class="fact-ref">[FC-CI-010]</span></td></tr>
      <tr><td>反向证据</td><td>政策原文核验率 1/5（G05 已核验；G01–G04 未取得官方条款页），乘数不可估；u.ae 与 ICP 年限口径冲突未消号（U-01）</td></tr>
      <tr><td>政策乘数</td><td><code>policy_multiplier.py</code>：未核验政策只给 reference_range，不给数值（G01–G05 中仅 G05 可给规则型说明）</td></tr>
      <tr><td>影响对象矩阵</td><td>DESC ISR 适用政府实体及处理政府数据的第三方；NCAP 适用关键基础设施 MSSP；蓝色居留适用环保与可持续发展领域贡献者</td></tr>
      <tr><td>信息充分度</td><td>需补充政策原文核验（G01–G04）与 U-01 口径对齐才可决策</td></tr>
      <tr><td>持续观察</td><td>取得官方英文条款页 / PDF 哈希后重算需求情景（责任：数据采集；时限 2027-02-28）</td></tr>
    </tbody>
  </table>
</div>

## 八、盲区与消号进度

<p>盲区台账：<code>engine/report-audits/blind-spot-ledger.md</code>（最后可读版本 2026-11-20，取自仓库历史；该文件当前不在仓库树内，见本节末遗留项）。消号条件（任一）：①官方一手 + 双源确认；②确认永远无官方序列并以高频代理替代（记录代理与校准）；③证明对结论无实质影响（敏感性证明）。</p>

<div class="stat-strip">
  <div class="stat gry"><div class="n">12</div><div class="l">open</div></div>
  <div class="stat yel"><div class="n">2</div><div class="l">in_progress（B02 / B05）</div></div>
  <div class="stat grn"><div class="n">1</div><div class="l">closed（B12）</div></div>
  <div class="stat hard"><div class="n">4</div><div class="l">P0 四类（B01 / B02 / B03 / B15）</div></div>
  <div class="stat"><div class="n">15</div><div class="l">盲区总数（目标 ≤6 未消号）</div></div>
</div>

<div class="tblwrap">
<table class="fixed">
  <thead>
    <tr>
      <th style="width:48px">ID</th>
      <th style="width:200px">项目</th>
      <th style="width:52px">优先级</th>
      <th style="width:170px">影响</th>
      <th style="width:80px">责任周期</th>
      <th style="width:190px">消号条件</th>
      <th style="width:96px">状态</th>
      <th style="width:96px">关联 KPI</th>
    </tr>
  </thead>
  <tbody>
    <tr><td>B01</td><td>官方住宅空置率序列</td><td>P0</td><td>供给—租金传导核心中间变量缺失</td><td>2027-03</td><td>②代理替代（ValuStrat / REIDIN + DLD 单元数据集自建）</td><td>open</td><td>KPI-5</td></tr>
    <tr><td>B02</td><td>就业 / 失业率数值</td><td>P0</td><td>需求侧判断滞后（K13 灰灯）</td><td>2027-03</td><td>①2026 劳动力调查结果发布后双源入库</td><td>in_progress</td><td>KPI-5 / KPI-2</td></tr>
    <tr><td>B03</td><td>迪拜官方竣工登记</td><td>P0</td><td>供给兑现无法官方锚定</td><td>2027-03</td><td>②代理替代（DM 竣工证书 + 机构三口径并列）</td><td>open</td><td>KPI-5</td></tr>
    <tr><td>B04</td><td>DLD Smart Rental Index 可下载时间序列</td><td>P1</td><td>租金周期无法官方锚定</td><td>2027-01</td><td>①取得可下载序列；或②代理替代</td><td>open</td><td>KPI-5</td></tr>
    <tr><td>B05</td><td>签证门槛 / LTV / 过户费 / 托管法条</td><td>P1</td><td>政策不可量化（G01–G04）</td><td>2026-12</td><td>①官方英文条款页 / PDF 哈希存档</td><td>in_progress</td><td>KPI-2 / KPI-5</td></tr>
    <tr><td>B06</td><td>FCSC 官方 CPI / GDP 英文序列 URL</td><td>P1</td><td>宏观口径核验</td><td>2027-01</td><td>①取得官方序列</td><td>open</td><td>KPI-5</td></tr>
    <tr><td>B07</td><td>2026-09 加息生效日（3.65%→3.90%）</td><td>P1</td><td>利率路径时点</td><td>2026-12</td><td>①CBUAE 官方页面核验</td><td>open</td><td>KPI-2</td></tr>
    <tr><td>B08</td><td>2026-09 迪拜人口「约 4.8m」</td><td>P1</td><td>需求分母</td><td>2027-01</td><td>①DDSE 官方英文页核验</td><td>open</td><td>KPI-5</td></tr>
    <tr><td>B09</td><td>家庭户数 858,000</td><td>P1</td><td>户均需求分母</td><td>2027-01</td><td>①DSC 官方英文页核验</td><td>open</td><td>KPI-5</td></tr>
    <tr><td>B10</td><td>迪拜 2026H1 GDP 细项（AED473bn 标题）</td><td>P2</td><td>增长结构判断</td><td>2027-02</td><td>①取得细项；或②标注标题口径</td><td>open</td><td>KPI-5</td></tr>
    <tr><td>B11</td><td>UNCTAD WIR 2026 PDF 直连</td><td>P2</td><td>FDI 长期基线可复核性</td><td>2027-01</td><td>①官方 PDF 直连；或②保留索引文本核验记录</td><td>open</td><td>KPI-5</td></tr>
    <tr><td>B12</td><td>利率期限结构（3M / 6M / 1Y 利差）</td><td>P1</td><td>融资条件与衰退预期</td><td>2026-12</td><td>①CBUAE / 定盘日度序列入库</td><td>closed（2026-11-20）</td><td>KPI-5 / KPI-3</td></tr>
    <tr><td>B13</td><td>信贷结构（按揭余额 / 不良率 / LTV 分布）</td><td>P1</td><td>杠杆风险不可测</td><td>2027-02</td><td>①CBUAE 货币与信贷统计入库</td><td>open</td><td>KPI-5</td></tr>
    <tr><td>B14</td><td>汇率 / 资本流动序列</td><td>P2</td><td>跨境资金对楼市边际影响</td><td>2027-02</td><td>①CBUAE / UNCTAD 序列入库</td><td>open</td><td>KPI-5</td></tr>
    <tr><td>B15</td><td>收入 / 薪资序列（迪拜 LFS / 薪酬指南）</td><td>P0</td><td>可负担性只能算月供，不能算月供 / 收入比</td><td>2027-03</td><td>①LFS / 薪酬指南官方英文页双源入库</td><td>open</td><td>KPI-5 / KPI-2</td></tr>
  </tbody>
</table>
</div>

<div class="note">本期消号进度：closed 1 / 15（B12，2026-11-20；与「假设核验进度 1/15」分子一致）；未消号 14 项，I-08 = 0.0667，距目标「未消号 ≤6」尚有 8 项。P0 四类（B01 空置 / B02 就业 / B03 竣工 / B15 收入）责任周期均由 2026-12 顺延至 2027-03；DDSE 劳动力调查 2026 已启动（样本 5,000 户）但结果未发布。<b>遗留待核实</b>：盲区台账文件本身已不在当前仓库树内（审计层清理时移除），本报告状态取自其最后可读版本（2026-11-20，仓库历史），恢复或重建该台账列为待办。</div>

## 九、参考来源与读数时点

<h3>仓库内指针（单一事实源）</h3>
<ul class="tight">
  <li>决策卡台账：<code>data/processed/economy/insight/decision_cards.json</code>（schema_version 1.1，读数时点 2026-12-28）</li>
  <li>场景切片：<code>data/processed/economy/insight/scenario_slices.md</code></li>
  <li>盲区台账：<code>engine/report-audits/blind-spot-ledger.md</code>（最后可读版本 2026-11-20；当前不在仓库树内）</li>
  <li>事实卡片库：<code>engine/fact_cards/apartment_fact_cards.json</code>、<code>security_fact_cards.json</code>、<code>industry_research_fact_cards.json</code>、<code>competitive_intelligence_fact_cards.json</code></li>
  <li>上游研究线来源登记：<code>data/processed/economy/dubai/apartment/source_registry.json</code>、<code>data/processed/economy/trends/source_registry.json</code>、<code>data/processed/tech/ai-security/dubai/source_registry.json</code>、<code>data/processed/international/immigration/dubai/source_registry.json</code></li>
  <li>上游活值台账：<code>data/processed/economy/dubai/apartment/quant_signal_status.csv</code>、<code>quant_policy_multipliers.csv</code>、<code>indicator_latest.json</code>；<code>data/processed/economy/trends/economy_trend_ledger.md</code>；<code>data/processed/international/immigration/dubai/dubai_visa_ledger.md</code></li>
  <li>决策支撑工具：<code>engine/tools/valuation.py</code>、<code>monte_carlo.py</code>、<code>policy_multiplier.py</code>、<code>signal_synth.py</code>、<code>market_sizing.py</code>（阈值校准工具 <code>threshold_calibration.py</code> 未入库，见遗留项）</li>
</ul>

<h3>本报告引用的事实卡片（[FC-…]）</h3>
<p><span class="fact-ref">[FC-APT-001]</span> <span class="fact-ref">[FC-APT-002]</span> <span class="fact-ref">[FC-APT-003]</span> <span class="fact-ref">[FC-APT-004]</span> <span class="fact-ref">[FC-APT-005]</span> <span class="fact-ref">[FC-APT-006]</span> <span class="fact-ref">[FC-APT-007]</span> <span class="fact-ref">[FC-APT-008]</span> <span class="fact-ref">[FC-SEC-002]</span> <span class="fact-ref">[FC-SEC-003]</span> <span class="fact-ref">[FC-SEC-004]</span> <span class="fact-ref">[FC-SEC-005]</span> <span class="fact-ref">[FC-SEC-006]</span> <span class="fact-ref">[FC-SEC-007]</span> <span class="fact-ref">[FC-SEC-009]</span> <span class="fact-ref">[FC-SEC-010]</span> <span class="fact-ref">[FC-SEC-011]</span> <span class="fact-ref">[FC-SEC-012]</span> <span class="fact-ref">[FC-IND-001]</span> <span class="fact-ref">[FC-IND-003]</span> <span class="fact-ref">[FC-IND-006]</span> <span class="fact-ref">[FC-IND-007]</span> <span class="fact-ref">[FC-IND-008]</span> <span class="fact-ref">[FC-CI-001]</span> <span class="fact-ref">[FC-CI-002]</span> <span class="fact-ref">[FC-CI-004]</span> <span class="fact-ref">[FC-CI-005]</span> <span class="fact-ref">[FC-CI-007]</span> <span class="fact-ref">[FC-CI-008]</span> <span class="fact-ref">[FC-CI-009]</span> <span class="fact-ref">[FC-CI-010]</span></p>

<h3>读数时点与版本治理</h3>
<ul class="tight">
  <li><b>本期读数时点：</b>2026-12-28；<b>报告版本：</b>v1.0（重建后首期基线，仅核心事实修正时升级）。上游最新读数时点 2026-12-01。</li>
  <li><b>新增信息统计模块：</b>本期新增 7 条 / 修正 3 条 / 无变化 6 张 / 假设核验进度 1/15（详见 s1 决策摘要）。</li>
  <li><b>来源策略：</b>synthesis_only——本报告不出现外部 URL，来源追溯经 <span class="fact-ref">[FC-…]</span> 事实卡片与仓库内指针完成。</li>
  <li><b>口径声明（本报告专属）：</b>决策卡字段以 <code>decision_cards.json</code> 为唯一事实源；场景切片以 <code>scenario_slices.md</code> 为唯一事实源；盲区状态以 <code>blind-spot-ledger.md</code> 为唯一事实源。</li>
  <li><b>研究局限（本报告专属）：</b>样本为 7 张决策卡 + 15 项盲区；覆盖 6 条研究线（经济 2 / 科技 3 / 国际 1）；方法为收敛 + 暴露 + 触发，不做新采外部数据；market-sizing 数值多口径并列，不合并、不进入决策摘要点值；DC-AI-TRD-01 上游锚已断开，相关数值降级为「待重锚」。</li>
  <li><b>遗留待核实项：</b>① 盲区台账文件不在当前仓库树内（取自最后可读版本）；② <code>threshold_calibration.py</code> 未入库；③ <code>stress_test.py</code> / <code>transmission.py</code> 未落地（决策交付规范第四节列为契约工具）；④ Anthropic IPO 定价媒体转述值（83 美元）待核实 S-1 原文；⑤ DC-AI-TRD-01 投毒 ASR 数值待一手来源重锚。</li>
</ul>

<div class="disc"><strong>结论边界：</strong>本报告为跨研究线决策综合层，不给出买卖价位、汇率点位、杠杆比例与仓位建议；行动项只给「触发条件 + 阈值 + 责任角色 + 时限 + 验证指标」。阈值校准完成前（至 2027-06），全部信号灯为<span class="lvl lvl-assumption">预校准（ex-ante）</span>。</div>
