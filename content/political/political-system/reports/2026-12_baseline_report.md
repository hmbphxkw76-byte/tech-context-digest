# 全球 · 政治制度与治理 · 基线报告（2026-12）

> 业务线：political/political-system · 重建后首期基线 · 状态：**预校准（ex-ante）**
> 数据截止：2026-12（读数时点 2026-12-28）｜报告版本：v1.0（首期基线固定）
> 来源语言：仅英文（含非英语国家官方英文页）；禁止中文来源｜覆盖：全球多国对照（非单一地区业务线）
> 对比基期：2026-11 基线（已在仓库清理中删除，结构镜像与对比基期使用）

### 九节固化锚 · 重建后首期基线（v1.0）

<div class="delta-strip">
  <div class="d add"><div class="n">10 条</div><div class="l">本期新增（本轮入库并进入报告的核验论断）</div></div>
  <div class="d fix"><div class="n">1 条</div><div class="l">修正（CPI 数值状态降级，见第八节已修正事实清单）</div></div>
  <div class="d same"><div class="n">6 条</div><div class="l">无变化（K01/K02/K03/K05/K07/K08 状态延续）</div></div>
  <div class="d hyp"><div class="n">2/6</div><div class="l">假设核验进度（关键缺口 U-01–U-06 中 2 项部分消解）</div></div>
</div>
<p class="small muted">本报告为 2026-11 基线的重建版：结构骨架与九节固化锚保持同构，测量来源切换为可抓取的官方英文一手 / 行业机构口径；上期基线数值仅作对比锚，冲突时以本期可回溯证据为准。</p>

## 一、执行摘要

<div class="card leadbox">
  <h3>核心判断</h3>
  <ol class="tight">
    <li><b>测量基线</b>：跨国民主与治理测量为多套并行口径——V-Dem Dataset v16（2026-03 发布，531 项指标 / 251 项指数）、International IDEA GSoD Indices（30 个层级概念、多数国家自 1975 年起、年度更新）与 World Bank WGI 2026（六维、200+ 经济体）并列使用。<span class="lvl lvl-verified">已核验</span>（K01 / K02 / G02）</li>
    <li><b>可比性纪律</b>：跨数据集不得直接排名——V-Dem 明示不同版本指数绝对值不可比较，WGI 明示得分为感知估计、不应用于信用评级；引用须并列版本、年份与口径。<span class="lvl lvl-verified">已核验</span>（G04 / G05）</li>
    <li><b>议会构成</b>：德国联邦议院第 21 届议席定为 630 席（两票制、第二票决定席次分配、5% 门槛）；美国众议院有投票权议员 435 名（1913 年起）。法定定额与实际议席分列。<span class="lvl lvl-verified">已核验</span>（K02 / RL-02）</li>
    <li><b>日本两院制</b>：日本国宪法确立国会为唯一立法机关与最高权力机关，参众两院；众议院任期 4 年且可解散，参议院任期 6 年、每 3 年改选半数。<span class="lvl lvl-partial">部分核验</span>（K03 / G02）</li>
    <li><b>政府组建机制</b>：德国联邦总理由联邦议院无辩论秘密投票选出、须绝对多数，只能通过建设性不信任投票罢免并同时选出新任。<span class="lvl lvl-partial">部分核验</span>（K07 / RL-01）</li>
    <li><b>选举密度</b>：IPU Parline 记录 2025 年全球 66 场议会选举（49 国、62 个议院），全球议员约 44,961 人，女性议长占 20.7%。<span class="lvl lvl-partial">部分核验</span>（K01 / G01）</li>
    <li><b>测量方向警示</b>：V-Dem 2026-03-17 新闻稿称民主倒退波及西方民主国家、美国下滑「前所未有」（unprecedented），属机构判断而非官方统计。<span class="lvl lvl-partial">部分核验</span>（K01 / K05）</li>
    <li><b>数字治理盲区</b>：UN E-Government Survey 知识库读数时点处于计划维护状态，EGDI 数值缺，K08 维持灰灯。<span class="lvl lvl-partial">部分核验</span>（K08）</li>
  </ol>
  <p><b>一句话定位</b>：政治制度与治理监测以官方法律文本、选举公告与治理统计为唯一采信层；本期锁定测量口径与制度框架，事件解读待触发后在基线上滚动。</p>
  <p class="small muted">来源与时点：数据截止 2026-12；分级见第八节，URL 见第九节。</p>
</div>
<div class="note">解读说明：文本依据为官方法律文本 / 选举规则 / 官方统计与方法文件，逐条附 URL（第九节）；时效以 2026-12-28 读数时点为准；摘要仅含已核验与部分核验，推断与假设下沉证据层。阈值与信号规则为「预校准（ex-ante）」，首次中期回测 2027-06。</div>

## 二、政策台账与监测机制

<h3>2.1 台账结构（字段定义）</h3>
<p>台账为活值登记载体（<code>data/processed/political/political-system/political_system_ledger.md</code>），来源登记为 <code>source_registry.json</code>。字段如下：</p>
<table>
<thead><tr><th>字段</th><th>定义</th><th>口径 / 示例</th></tr></thead>
<tbody>
<tr><td>指标编号</td><td>K01–K08（信号）/ RL-01–RL-05（红线）/ G01–G05（政策框架）</td><td>一一对应，不混用</td></tr>
<tr><td>上期值 / 本期值 / 变化</td><td>滚动基线对比</td><td>重建首期：上期为 2026-11 基线</td></tr>
<tr><td>来源</td><td>官方原文 URL + 版本日期</td><td>媒体转述仅作线索，标「需核实原文」</td></tr>
<tr><td>口径</td><td>文本规定 / 实际运行分列；选举制度 / 政党制度分列</td><td>投票率 ≠ 得票率；廉政指数 ≠ 案件数</td></tr>
<tr><td>是否更新</td><td>是 / 否 + 更新时间</td><td>核验型运行不升级版本号</td></tr>
<tr><td>已修正事实清单</td><td>防回退：与清单冲突的旧结论不得复活</td><td>本期新增 1 条（CPI 状态）</td></tr>
</tbody>
</table>

<h3>2.2 监测节拍与触发器</h3>
<ul class="tight">
  <li><b>主节拍（事件触发单份解读）</b>：选举公告 / 结果 / 争议 → 选举专题；修宪 / 司法改革 → 制度专题；政府组建 / 不信任案 / 解散 → 政局专题；重大腐败判决 / 廉政指数发布 → 廉政专题；集会与结社规制变更 → 公民社会专题。</li>
  <li><b>年度台账复盘</b>：V-Dem Dataset 年度更新 → 跨国治理基线；OECD Government at a Glance 发布 → 治理结构基线；各国选举日历 → 政治周期基线；台账年度复核 → 口径冲突与已修正事实清单更新。</li>
  <li><b>先行信号标准矩阵</b>：① 法律与修宪文本；② 选举公告与结果；③ 议席与组阁动态；④ 廉政指数与案件；⑤ 公民社会规制；⑥ 数字治理制度。</li>
  <li><b>失真信号清单</b>：民调单期波动、匿名爆料、把表态当立法、把指数当案件、把文本规定当实际运行。</li>
</ul>

<h3>2.3 官方发布渠道清单（P0–P5）</h3>
<table>
<thead><tr><th>优先级</th><th>渠道</th><th>官方 URL</th><th>本期核验</th></tr></thead>
<tbody>
<tr><td>P0</td><td>世界银行 WGI</td><td><a href="https://www.worldbank.org/en/publication/worldwide-governance-indicators">worldbank.org/en/publication/worldwide-governance-indicators</a></td><td>已核验</td></tr>
<tr><td>P0</td><td>德国联邦议院（英文）</td><td><a href="https://www.bundestag.de/en">bundestag.de/en</a></td><td>已核验</td></tr>
<tr><td>P0</td><td>美国众议院</td><td><a href="https://www.house.gov/the-house-explained">house.gov/the-house-explained</a></td><td>已核验</td></tr>
<tr><td>P0</td><td>日本参議院（英文）</td><td><a href="https://www.sangiin.go.jp/eng/">sangiin.go.jp/eng/</a></td><td>已核验</td></tr>
<tr><td>P0</td><td>各国议会联盟 IPU</td><td><a href="https://data.ipu.org/">data.ipu.org</a></td><td>已核验</td></tr>
<tr><td>P1</td><td>V-Dem Institute</td><td><a href="https://www.v-dem.net/data/the-v-dem-dataset/">v-dem.net/data/the-v-dem-dataset</a></td><td>已核验</td></tr>
<tr><td>P2</td><td>International IDEA</td><td><a href="https://www.idea.int/gsod/">idea.int/gsod</a></td><td>已核验</td></tr>
<tr><td>P2</td><td>UN E-Government Survey</td><td><a href="https://publicadministration.un.org/egovkb/en-us/">publicadministration.un.org/egovkb</a></td><td>维护中，未取得正文</td></tr>
<tr><td>线索</td><td>Freedom House</td><td><a href="https://freedomhouse.org/">freedomhouse.org</a></td><td>连接失败，仅作线索</td></tr>
</tbody>
</table>
<div class="note">渠道分级按 business-config 第四节：P0 官方法律 / 选举公告 / 议会记录为唯一可直接采信层；P1 官方 PDF / 统计年鉴；P2 国际治理数据库（须注提取日期与版本）；P3 英文媒体（只作线索）；P4 智库与行业机构（交叉验证方向）；P5 官方法律数据库 / 宪法文本（最终裁决制度与程序口径）。</div>

<h3>2.4 信号规则阈值（K01–K08，ex-ante 预校准）</h3>
<table>
<thead><tr><th>编号</th><th>监测对象</th><th>等级</th><th>绿灯</th><th>黄灯</th><th>预警红线</th><th>硬红线</th><th>本期状态</th></tr></thead>
<tbody>
<tr><td>K01</td><td>选举与投票率</td><td>一级</td><td>正常周期</td><td>投票率显著下滑</td><td>选举延期 / 取消</td><td>选举制度变更</td><td>未触发（绿灯）</td></tr>
<tr><td>K02</td><td>议会构成与席位</td><td>二级</td><td>正常轮换</td><td>单一党派过半</td><td>联合政府破裂</td><td>提前大选</td><td>未触发（绿灯）</td></tr>
<tr><td>K03</td><td>宪法 / 司法改革</td><td>一级</td><td>无变更</td><td>修宪讨论</td><td>草案提交</td><td>修宪通过</td><td>未触发（绿灯）</td></tr>
<tr><td>K04</td><td>行政区划与地方分权</td><td>二级</td><td>无变更</td><td>调整讨论</td><td>撤并行政区</td><td>事权上收</td><td>灰灯（盲区）</td></tr>
<tr><td>K05</td><td>廉政与透明度</td><td>二级</td><td>指数稳定</td><td>指数下行</td><td>重大腐败判决</td><td>系统性廉政倒退</td><td>黄灯（口径待补）</td></tr>
<tr><td>K06</td><td>公民社会与集会</td><td>二级</td><td>正常</td><td>限制讨论</td><td>新增许可要求</td><td>事实上禁止</td><td>灰灯（盲区）</td></tr>
<tr><td>K07</td><td>政府组建与不信任案</td><td>一级</td><td>稳定</td><td>内阁改组</td><td>不信任案提出</td><td>政府解散</td><td>未触发（绿灯）</td></tr>
<tr><td>K08</td><td>数字治理与数据制度</td><td>三级</td><td>正常</td><td>立法讨论</td><td>新规生效</td><td>跨境数据限制</td><td>灰灯（盲区）</td></tr>
</tbody>
</table>

<h3>2.5 结构红线登记簿（RL-01–RL-05）</h3>
<table>
<thead><tr><th>编号</th><th>监测对象</th><th>硬阈值</th><th>触发后动作</th><th>本期状态</th></tr></thead>
<tbody>
<tr><td>RL-01</td><td>宪政体制</td><td>修宪变更权力结构或任期规则</td><td>重算制度稳定性与政策连续性假设</td><td>未触发</td></tr>
<tr><td>RL-02</td><td>选举制度</td><td>选举法实质变更或选举取消</td><td>重算政治周期与代表性假设</td><td>未触发</td></tr>
<tr><td>RL-03</td><td>廉政治理</td><td>系统性廉政倒退（指数与案件双证）</td><td>重算合规风险与透明度评分</td><td>未触发</td></tr>
<tr><td>RL-04</td><td>公民社会</td><td>结社 / 集会 / 媒体自由事实上受限</td><td>重算公民参与与舆情环境假设</td><td>未触发</td></tr>
<tr><td>RL-05</td><td>司法独立</td><td>宪法法院 / 司法机构重组或权限变更</td><td>重算法律确定性假设</td><td>未触发</td></tr>
</tbody>
</table>

<h3>2.6 政策框架复核清单（G01–G05）</h3>
<table>
<thead><tr><th>编号</th><th>政策项</th><th>官方入口</th><th>复核周期</th></tr></thead>
<tbody>
<tr><td>G01</td><td>选举制度与选举日历</td><td>各国选举委员会；IPU Parline 选举库</td><td>事件触发 + 年度</td></tr>
<tr><td>G02</td><td>议会与立法程序</td><td>各国议会官方站（Bundestag / house.gov / 参議院）</td><td>事件触发 + 年度</td></tr>
<tr><td>G03</td><td>行政区划与地方治理</td><td>各国政府官方站</td><td>事件触发 + 年度</td></tr>
<tr><td>G04</td><td>廉政与透明度</td><td>Transparency International 官方方法文件；World Bank WGI</td><td>年度</td></tr>
<tr><td>G05</td><td>司法与宪法</td><td>各国宪法法院 / 法律数据库（日本国宪法英文官方页等）</td><td>事件触发 + 年度</td></tr>
</tbody>
</table>
<p class="small muted">规则：未取得官方原文的标「未核验」；入口页 ≠ 条款页；任一变更 → 立即重算受影响结论。</p>

<h3>2.7 研究内核：周期定位与传导量化</h3>
<p><b>周期定位</b>：政治制度与治理监测处于「测量基线重建期」——以官方法律文本 / 选举规则 / 治理统计为采信层，事件解读待触发（推断，依据见第一节）。</p>
<p><b>传导量化（预校准 ex-ante）</b>：制度 / 选举信号 → 合规应对的传导时滞为分析性估计（推断，依据见第一节，非官方统计），事件触发后回填；本报告未给出经验弹性系数。</p>
<p><b>政策入模</b>：政策框架以 G01–G05 官方入口复核清单入模；政策乘数未取得可核验来源，未入模。</p>

## 三、制度框架总览

<h3>3.1 层级地图</h3>
<table>
<thead><tr><th>层级</th><th>代表文件</th><th>效力</th><th>监测要点</th></tr></thead>
<tbody>
<tr><td>L1 宪法 / 基本法</td><td>日本国宪法（1946 公布）；德国 Grundgesetz；美国宪法；英国不成文宪法</td><td>最高法律约束</td><td>条文规定与实际运行并列</td></tr>
<tr><td>L2 选举 / 议会法</td><td>日本国会法 / 公职选举法；德国联邦选举法；美国众议院规则</td><td>法律约束</td><td>选举制度 / 政党制度分列</td></tr>
<tr><td>L3 政党 / 政治资金法</td><td>日本政治资金规正法；德国政党法；美国 FECA</td><td>法律约束</td><td>政党门槛、资金与献金口径</td></tr>
<tr><td>L4 国际 / 区域机制</td><td>V-Dem Dataset；International IDEA GSoD；World Bank WGI</td><td>测量与比较框架</td><td>版本、提取日期与口径并列</td></tr>
</tbody>
</table>

<h3>3.2 体制地图（多国对照）</h3>
<table>
<thead><tr><th>国家</th><th>体制类型</th><th>议会 / 下院议席</th><th>选举制度</th><th>核验状态</th></tr></thead>
<tbody>
<tr><td>日本</td><td>议会内阁制（君主立宪）</td><td>众 / 参两院（名额由法律规定）</td><td>并立制（本轮未回日文原文逐条复核）</td><td>部分核验</td></tr>
<tr><td>德国</td><td>议会共和制（联邦）</td><td>联邦议院第 21 届 630 席</td><td>个人化比例代表制（两票）</td><td>已核验</td></tr>
<tr><td>美国</td><td>总统共和制（联邦）</td><td>众议院 435 席（有投票权）</td><td>单一小选区多数制（FPTP）</td><td>已核验</td></tr>
<tr><td>英国</td><td>议会君主制（单一制）</td><td>待核实</td><td>待核实</td><td>未核验</td></tr>
<tr><td>中国</td><td>人民代表大会制度</td><td>待核实</td><td>待核实</td><td>未核验</td></tr>
</tbody>
</table>
<div class="note">跨国对照不设单一「排名」列；议席数为法定 / 基本定额，实际议席可因选举结果与超额议席浮动，引用时须注明年份与口径（business-config 第十二节）。各国体制差异大，不同口径指标禁止直接排名而不标注口径。</div>

<h3>3.3 框架演变脉络</h3>
<div class="timeline">
  <div class="tl-item"><div class="tl-date">1911-08-08</div><div class="tl-body"><div class="t">美国众议院议席法定上限</div><div class="d">Public Law 62-5 将众议员有投票权名额固定为不超过 435，1913 年起生效。<span class="lvl lvl-verified">已核验</span></div></div></div>
  <div class="tl-item"><div class="tl-date">1946-11-03</div><div class="tl-body"><div class="t">日本国宪法公布</div><div class="d">确立国民主权、国会为最高权力机关与唯一立法机关、放弃战争（Art.9）。<span class="lvl lvl-partial">部分核验</span></div></div></div>
  <div class="tl-item"><div class="tl-date">1996</div><div class="tl-body"><div class="t">IPU Parline 上线</div><div class="d">各国议会数据权威库，1996 年创立、2026 年满 30 年。<span class="lvl lvl-partial">部分核验</span></div></div></div>
  <div class="tl-item"><div class="tl-date">1999</div><div class="tl-body"><div class="t">World Bank WGI 首次发布</div><div class="d">六维治理指标体系的起点，此后逐年更新。<span class="lvl lvl-partial">部分核验</span></div></div></div>
  <div class="tl-item"><div class="tl-date">2025</div><div class="tl-body"><div class="t">选举大年</div><div class="d">IPU 记录 49 国、62 个议院举行议会选举（全年 66 场）。<span class="lvl lvl-partial">部分核验</span></div></div></div>
  <div class="tl-item"><div class="tl-date">2026-02</div><div class="tl-body"><div class="t">IPU《Women in parliament in 2025》发布</div><div class="d">基于 2025 年议会选举数据评估女性代表进展与回落。<span class="lvl lvl-partial">部分核验</span></div></div></div>
  <div class="tl-item"><div class="tl-date">2026-03</div><div class="tl-body green"><div class="t">V-Dem Dataset v16 发布</div><div class="d">Full+Others 版 531 项指标 / 251 项指数；同期发布 Democracy Report 2026。<span class="lvl lvl-verified">已核验</span></div></div></div>
  <div class="tl-item"><div class="tl-date">2026-10-09</div><div class="tl-body green"><div class="t">World Bank WGI 2026 更新发布</div><div class="d">覆盖 200+ 经济体、1996–2025，基于 35 个跨国来源。<span class="lvl lvl-partial">部分核验</span></div></div></div>
</div>

<h3>3.4 术语口径区分（不得混用）</h3>
<div class="term"><b>选举制度 ≠ 政党制度</b>：多数制 / 比例代表制 / 混合制与一党 / 多党 / 两党分列。<br>
<b>投票率 ≠ 得票率</b>：登记选民口径与实际投票口径分列。<br>
<b>中央政府 ≠ 地方政府</b>：事权与财权划分须注明层级。<br>
<b>廉政指数 ≠ 腐败案件数</b>：感知类指数与司法案件统计口径不同。<br>
<b>公民社会 ≠ 非政府组织</b>：结社、集会、媒体自由度分列。<br>
<b>宪政体制 ≠ 实际运行</b>：文本规定与实际运作并列，不互相替代。</div>

## 四、重点制度逐条解读

<h3>4.1 日本国会与两院制（宪法文本）</h3>
<p><b>条款摘编</b>：日本国宪法（1946-11-03 公布）第 41 条规定国会为「国家最高权力机关」与「唯一立法机关」；第 42 条设众议院与参议院两院；第 45 条众议院任期 4 年、解散时提前终止；第 46 条参议院任期 6 年、每 3 年改选半数。<span class="lvl lvl-partial">部分核验</span></p>
<p><b>解读</b>：K02（议会构成与席位）与 K03（宪法 / 司法改革）的条款基准。席位定额「由法律规定」，本基线不直接引用定额数值，避免以旧值充新证。</p>
<p><b>官方答问 / 配套</b>：日本参議院英文站（宪法英译页）。<span class="src-inline">来源：<a href="https://www.sangiin.go.jp/eng/law/tcoj/index.htm">https://www.sangiin.go.jp/eng/law/tcoj/index.htm</a></span></p>

<h3>4.2 日本参议院的角色定位</h3>
<p><b>条款摘编</b>：参議院官方英文页声明：参议院「不受解散」，议员任期 6 年，致力成为「chamber of wisdom」与「chamber of reconsideration」。<span class="lvl lvl-partial">部分核验</span></p>
<p><b>解读</b>：与众议院的可解散性形成制度对照；K02 / K07 监测须区分两院的任期与解散逻辑。</p>
<p><b>官方答问 / 配套</b>：参議院 Greetings 页。<span class="src-inline">来源：<a href="https://www.sangiin.go.jp/eng/guide/index.htm">https://www.sangiin.go.jp/eng/guide/index.htm</a></span></p>

<h3>4.3 德国联邦议院选举制度</h3>
<p><b>条款摘编</b>：联邦议院第 21 届议席定为 630 席；选民投两票（第一票选区候选人、第二票政党），第二票决定席次分配；原则上全国第二票超过 5% 的政党方进入议院，例外为少数民族政党与赢得至少 3 个直选席位的政党。<span class="lvl lvl-verified">已核验</span></p>
<p><b>解读</b>：选举制度（比例代表 + 门槛）与政党制度（政党名单）须分列登记；议席定额与实际席次可因超额议席浮动，引用须注年份。</p>
<p><b>歧义并列</b>：「5% 门槛」与「3 个直选席位例外」为并列条款，不得合并为单一门槛表述。</p>
<p><b>官方答问 / 配套</b>：Bundestag Distribution of seats 页。<span class="src-inline">来源：<a href="https://www.bundestag.de/en/parliament/plenary/distributionofseats">https://www.bundestag.de/en/parliament/plenary/distributionofseats</a></span></p>

<h3>4.4 德国总理选举与建设性不信任</h3>
<p><b>条款摘编</b>：联邦总理由联邦总统提名，联邦议院以「无先前辩论、秘密投票」方式选举，须获议会绝对多数；只能通过建设性不信任投票罢免，且须同时以多数选出新任。<span class="lvl lvl-partial">部分核验</span></p>
<p><b>解读</b>：K07 的条款基准；「建设性不信任」与一般不信任案分列，不合并计数。</p>
<p><b>官方答问 / 配套</b>：Bundestag Election of the Federal Chancellor 页。<span class="src-inline">来源：<a href="https://www.bundestag.de/en/parliament/function/chancellor">https://www.bundestag.de/en/parliament/function/chancellor</a></span></p>

<h3>4.5 美国众议院议席与规则</h3>
<p><b>条款摘编</b>：有投票权众议员为 435 名，由 1911-08-08 Public Law 62-5 设定、1913 年起生效；按人口比例分配；另设 5 名无投票权代表与 1 名波多黎各驻地专员。<span class="lvl lvl-verified">已核验</span></p>
<p><b>解读</b>：K02 监测须区分「有投票权 435」与「无投票权代表」；选区重划属黄灯触发条件。</p>
<p><b>官方答问 / 配套</b>：house.gov The House Explained。<span class="src-inline">来源：<a href="https://www.house.gov/the-house-explained">https://www.house.gov/the-house-explained</a></span></p>

<h3>4.6 V-Dem 民主测量框架</h3>
<p><b>条款摘编</b>：V-Dem Dataset v16（2026-03 发布）：Full+Others 版 531 项指标 / 251 项指数（另含 62 项外部指标）；Core 版含五项高级民主指数、93 项子指数与 179 项构成指标。区分选举、自由、参与、审议、平等五原则。<span class="lvl lvl-verified">已核验</span></p>
<p><b>解读</b>：K01 / K02 的测量锚；官方明确不同版本指数绝对值不可直接比较，跨期比较须同版本内进行。</p>
<p><b>官方答问 / 配套</b>：V-Dem Dataset 页与 Democracy Reports 页。<span class="src-inline">来源：<a href="https://www.v-dem.net/data/the-v-dem-dataset/">https://www.v-dem.net/data/the-v-dem-dataset/</a>；<a href="https://www.v-dem.net/publications/democracy-reports">https://www.v-dem.net/publications/democracy-reports</a></span></p>

<h3>4.7 World Bank WGI 六维治理框架</h3>
<p><b>条款摘编</b>：WGI 2026 更新含六维——Voice and Accountability、Political Stability、Government Effectiveness、Regulatory Quality、Rule of Law、Control of Corruption；覆盖 200+ 经济体、1996–2025，基于 35 个跨国来源；官方声明其为感知类估计、不构成确定性评级。<span class="lvl lvl-partial">部分核验</span></p>
<p><b>解读</b>：K05 的替代测量口径之一；与 CPI（感知类）和案件数（司口径）并列，不互相替代。</p>
<p><b>官方答问 / 配套</b>：World Bank WGI 首页。<span class="src-inline">来源：<a href="https://www.worldbank.org/en/publication/worldwide-governance-indicators">https://www.worldbank.org/en/publication/worldwide-governance-indicators</a></span></p>

<h3>4.8 International IDEA 与可比性纪律</h3>
<p><b>条款摘编</b>：International IDEA 将民主界定为公众对公共决策与决策者的控制加公民行使该控制的平等，概念框架分四个主类与五个相关因素；GSoD Indices 覆盖 30 个层级概念、多数国家自 1975 年起、年度更新、得分 0–1。<span class="lvl lvl-partial">部分核验</span></p>
<p><b>解读</b>：V-Dem / IDEA / WGI 三套口径并行登记；任何跨国对照须并列体制类型、数据集版本与年份，不设单一「排名」列。</p>
<p><b>官方答问 / 配套</b>：IDEA GSoD 与 Indices 页。<span class="src-inline">来源：<a href="https://www.idea.int/gsod/">https://www.idea.int/gsod/</a>；<a href="https://www.idea.int/democracytracker/gsod-indices">https://www.idea.int/democracytracker/gsod-indices</a></span></p>

## 五、影响对象矩阵

<p>矩阵按「制度 / 机制 × 受影响主体 × 影响方向」展开，逐格附条款依据与指标指针；本期为基线，影响量级待事件触发后回填。</p>
<table>
<thead><tr><th>制度 / 机制</th><th>受影响主体</th><th>影响方向</th><th>依据 / 指针</th></tr></thead>
<tbody>
<tr><td>选举制度（K01 / RL-02）</td><td>政策制定者 / 政党</td><td>选举法实质变更 → 重算政治周期与代表性假设</td><td>IPU Parline 选举库；[G01]</td></tr>
<tr><td>议会构成与席位（K02）</td><td>政策制定者 / 研究者</td><td>单一党派过半 / 联合政府破裂 → 重算立法与组阁假设</td><td>Bundestag 630 席 / house.gov 435 席；[G02]</td></tr>
<tr><td>宪法 / 司法改革（K03 / RL-01 / RL-05）</td><td>法律合规团队</td><td>修宪或司法重组 → 重算制度稳定性与法律确定性</td><td>日本国宪法 Art.41/42/45/46；[G05]</td></tr>
<tr><td>廉政指数（K05 / RL-03）</td><td>合规 / 涉外团队</td><td>指数下行或重大腐败判决 → 重算合规风险</td><td>WGI Control of Corruption；[G04]</td></tr>
<tr><td>公民社会（K06 / RL-04）</td><td>研究者 / 社会组织</td><td>结社 / 集会 / 媒体受限 → 重算参与与舆情假设</td><td>UN OHCHR；[G03]</td></tr>
<tr><td>政府组建 / 不信任案（K07）</td><td>政策制定者</td><td>内阁改组 / 不信任案 / 解散 → 重算政策连续性</td><td>德国建设性不信任机制；[G02]</td></tr>
<tr><td>数字治理（K08）</td><td>合规 / 数据团队</td><td>新规生效 / 跨境数据限制 → 重算合规边界</td><td>UN E-Government Survey（维护中）；[G04]</td></tr>
</tbody>
</table>

<div class="decision-card">
  <div class="dc-head"><span class="dc-title">DC-1 测量口径已重建，事件解读待触发</span><span class="suff need">信息充分度：中</span></div>
  <div class="dc-grid">
    <div><span class="k">结论：</span>以官方法律文本与 V-Dem / IDEA / WGI 官方测量为基线，制度框架与口径已重建锁定；事件触发解读与年度台账在此之上滚动。</div>
    <div><span class="k">证据强度：</span><span class="ev-strong">强</span>（官方原文 / 官方测量方法）</div>
    <div><span class="k">置信度：</span>0.75（高）</div>
    <div><span class="k">触发条件：</span>K01–K08 任一黄灯及以上；RL-01–RL-05 任一红线。</div>
    <div><span class="k">反向证据：</span>OECD / CPI / Freedom House / UN E-Gov 本轮均未取得可回溯正文（U-04–U-08）。</div>
    <div><span class="k">信息充分度：</span>制度框架充分；国别实时状态与数字治理不足。</div>
  </div>
</div>
<div class="decision-card">
  <div class="dc-head"><span class="dc-title">DC-2 跨国对照必须并列口径</span><span class="suff ok">方向可决策</span></div>
  <div class="dc-grid">
    <div><span class="k">结论：</span>不同体制与不同数据集之间不得直接排名；V-Dem 版本间不可比、WGI 属感知估计，引用须带版本 / 年份 / 口径。</div>
    <div><span class="k">证据强度：</span><span class="ev-strong">强</span>（两家机构官方使用提示）</div>
    <div><span class="k">置信度：</span>0.85（高）</div>
    <div><span class="k">触发条件：</span>任何跨国排序需求出现即触发口径检查。</div>
    <div><span class="k">反向证据：</span>媒体转述常省略口径，须回原文核对。</div>
    <div><span class="k">信息充分度：</span>规则可直接决策；国别映射待补。</div>
  </div>
</div>

## 六、合规应对建议（建议章）

<div class="note correct"><b>结论边界</b>：本章为「建议」，与事实分离；不构成政治立场、法律或选举建议；重大合规决策须咨询执业法律专业人士。原文有歧义处并列多解，不静默择一。</div>

<h3>6.1 建议清单</h3>
<ul class="tight">
  <li><b>官方原文回溯 SOP</b>（建议）：制度与选举结论一律回溯官方法律文本 / 选举公告原文；入口页不等于条款页。</li>
  <li><b>制度口径分列</b>（建议）：选举制度、政党制度、投票率、得票率、廉政指数、案件数逐条分列，不得合并登记。</li>
  <li><b>测量版本标注</b>（建议）：V-Dem / IDEA / WGI 引用须注明版本与提取日期；跨国对照并列体制类型与年份，不设单一排名。</li>
  <li><b>议会席次口径</b>（建议）：法定定额与实际席次并列，注明超额议席 / 选区重划等变动因素。</li>
  <li><b>结论边界</b>（建议）：不预测选举结果，不构成政治立场；事件解读待触发后启动。</li>
</ul>

<h3>6.2 待明确事项清单</h3>
<ul class="tight">
  <li>透明国际 CPI 具体数值（本轮官网访问受限，见 U-04）。</li>
  <li>OECD Government at a Glance 具体数值（本轮 403 拦截，见 U-05）。</li>
  <li>日本众议院定额调整的立法进度（事件触发后解读）。</li>
  <li>非英语官方法律原文（日文 / 中文 / 德文）条款逐条对照。</li>
</ul>

<h3>6.3 场景切片</h3>
<div class="slice">
  <p class="slice-head">场景切片 · 政策制定</p>
  <p>以官方法律文本与官方测量为政策基线，优先跟踪选举制度变更（K01 / RL-02）、议会构成过半（K02）与廉政指数下行（K05）；阈值与信号规则为「预校准（ex-ante）」，首次中期回测 2027-06。（来源：business-config 第十三节，指针）</p>
</div>
<div class="slice">
  <p class="slice-head">场景切片 · 合规应对</p>
  <p>制度与选举口径并列登记，法律工具与政治信号分列；涉及跨境合规时以官方法律文本为最终裁决层（P5），媒体转述仅作线索。（来源：business-config 第三节 / 第四节，指针）</p>
</div>

<h3>6.4 行动协议卡</h3>
<div class="action-card immediate">
  <div class="a-head"><span class="prio immediate">立即行动</span><span class="a-title">A1 RL 红线触发</span></div>
  <div class="a-meta"><b>触发条件：</b>任一 RL-01–RL-05 红线触发。<b>阈值：</b>RL-01–RL-05 硬阈值（详见 2.5 节）。<b>动作：</b>24 小时内重算受影响结论并回写台账。<b>责任角色：</b>业务线负责人。<b>时限：</b>事件触发即启动。<b>验证指标：</b>台账更新记录 + 已修正事实清单。</div>
</div>
<div class="action-card watch">
  <div class="a-head"><span class="prio watch">持续观察</span><span class="a-title">A2 K01–K03 黄灯</span></div>
  <div class="a-meta"><b>触发条件：</b>选举延期 / 讨论、单一党派过半、修宪讨论、内阁改组。<b>阈值：</b>K01–K03 黄灯阈值（详见 2.4 节）。<b>动作：</b>48 小时内完成官方原文回溯，决定是否升级为事件解读。<b>责任角色：</b>监测岗。<b>时限：</b>事件触发即启动。<b>验证指标：</b>原文 URL 与核验状态登记。</div>
</div>
<div class="action-card archive">
  <div class="a-head"><span class="prio archive">仅记录存档</span><span class="a-title">A3 年度台账复核</span></div>
  <div class="a-meta"><b>触发条件：</b>年度复核节点 / V-Dem 年度更新。<b>阈值：</b>每年 1 次复核。<b>动作：</b>刷新测量基线与政策框架，更新已修正事实清单并归档。<b>责任角色：</b>年度复盘。<b>时限：</b>年度。<b>验证指标：</b>台账版本与归档记录。</div>
</div>

## 七、生效时间线

<table>
<thead><tr><th>政策 / 机制</th><th>关键节点</th><th>日期</th><th>依据</th></tr></thead>
<tbody>
<tr><td>美国众议院议席上限</td><td>Public Law 62-5 设定 435 席上限</td><td>1911-08-08</td><td>house.gov（rec-9）</td></tr>
<tr><td>美国众议院 435 席</td><td>生效</td><td>1913</td><td>house.gov（rec-9）</td></tr>
<tr><td>日本国宪法</td><td>公布</td><td>1946-11-03</td><td>sangiin.go.jp（rec-10）</td></tr>
<tr><td>IPU Parline</td><td>数据库上线</td><td>1996</td><td>data.ipu.org（rec-5）</td></tr>
<tr><td>World Bank WGI</td><td>首次发布</td><td>1999</td><td>worldbank.org（rec-4）</td></tr>
<tr><td>全球选举大年</td><td>49 国 / 62 议院选举</td><td>2025</td><td>ipu.org（rec-5 / rec-6）</td></tr>
<tr><td>IPU《Women in parliament in 2025》</td><td>发布</td><td>2026-02</td><td>ipu.org（rec-6）</td></tr>
<tr><td>V-Dem Dataset v16</td><td>发布</td><td>2026-03</td><td>v-dem.net（rec-1 / rec-2）</td></tr>
<tr><td>World Bank WGI 2026 更新</td><td>发布</td><td>2026-10-09</td><td>worldbank.org（rec-4）</td></tr>
</tbody>
</table>
<h3>7.1 待生效与待细则清单</h3>
<ul class="tight">
  <li>UN E-Government Survey 知识库维护结束时间与 EGDI 下一版发布节奏（待跟踪）。</li>
  <li>OECD Government at a Glance 发布与具体表值（待跟踪，本轮 403 拦截）。</li>
  <li>V-Dem Dataset 后续版本（v17）与 Democracy Report 2027 节奏（待跟踪）。</li>
  <li>日本众议院定额调整讨论的立法进度与生效安排（事件触发后解读）。</li>
</ul>

## 八、数据治理与局限

<h3>8.1 来源分级（指针）</h3>
<p>来源按 business-config 第四节四层分级与 P0–P5 获取优先级执行（指针，不复制正文）：<b>官方一手</b>（官方法律文本 / 选举公告 / 议会记录 / 官方统计）为唯一可直接采信层；<b>行业机构</b>（V-Dem / International IDEA / IPU）；<b>挂牌门户 / 数据库</b>（WGI / V-Dem Dataset，须注提取日期与版本）；<b>媒体转述</b>（须标「需核实原文」）。Freedom House / 商业评级机构仅作线索。</p>

<h3>8.2 文本时效与版本治理</h3>
<ul class="tight">
  <li><b>读数时点</b>：2026-12-28；法律与选举状态以官方页面为准，动态状态须回溯状态页。</li>
  <li><b>版本治理</b>：本报告 v1.0（重建后首期基线固定）；核验 / 收敛型运行不升级版本号，只标注「本期读数时点」。</li>
  <li><b>基线属性</b>：本报告为后续事件解读与年度台账的对比锚；基线永不重跑，结构变更只影响后续新基线。</li>
  <li><b>对比基期</b>：2026-11 基线已删除，仅作结构镜像与对比基期；其数值未经本轮复核者不作为已核验结论引用。</li>
</ul>

<h3>8.3 核验状态统计</h3>
<ul class="tight">
  <li><b>已核验（3 条）</b>：clm-1 多套测量口径并列、clm-4 德美议席与选举规则、clm-10 可比性纪律。</li>
  <li><b>部分核验（7 条）</b>：clm-2、clm-3、clm-5、clm-6、clm-7、clm-8、clm-9（单一机构来源或访问受限）。</li>
  <li><b>推断</b>：影响对象矩阵中的「方向 / 量级」为方向性判断。</li>
  <li><b>假设</b>：关键缺口 U-01–U-06 中 2 项部分消解（k=2/6）。</li>
</ul>

<h3>8.4 已修正事实清单（本期 1 条）</h3>
<div class="note correct">❌ 不得再称「透明国际 CPI 具体数值已核验」——本轮读数时点未能取得 transparency.org 正文，正确结论为「CPI 口径已登记、具体数值待核实」。[Source: https://www.transparency.org/en/cpi, 访问受限 2026-12-28]</div>

<h3>8.5 未核验清单（U-01–U-08）</h3>
<table>
<thead><tr><th>编号</th><th>未核验项</th><th>影响与处置</th></tr></thead>
<tbody>
<tr><td>U-01</td><td>非英语官方法律原文（日文 / 中文 / 德文）条款逐条对照</td><td>本轮仅用日本参議院英文宪法页；日文原文条款号待补</td></tr>
<tr><td>U-02</td><td>中国全国人大代表名额与选举程序官方原文</td><td>仅登记入口，未作事实引用</td></tr>
<tr><td>U-03</td><td>日本众议院定额调整讨论的立法进度</td><td>事件触发后逐条解读（K02 / RL-02）</td></tr>
<tr><td>U-04</td><td>透明国际 CPI 具体数值</td><td>官网访问受限，列入待核实</td></tr>
<tr><td>U-05</td><td>OECD Government at a Glance 具体数值</td><td>本轮 403 拦截，列入待核实</td></tr>
<tr><td>U-06</td><td>Freedom House / 商业评级机构数值</td><td>连接失败，仅作线索</td></tr>
<tr><td>U-07</td><td>英国下院议席与议事规则英文官方正文</td><td>parliament.uk 拦截，列入待核实</td></tr>
<tr><td>U-08</td><td>UN E-Government Survey EGDI 数值</td><td>知识库维护中，K08 维持盲区</td></tr>
</tbody>
</table>

<h3>8.6 解读局限</h3>
<ul class="tight">
  <li>本基线只处理官方文本与机制框架，不采集舆论反应；不做预测，不引用匿名消息。</li>
  <li>机制框架的「影响量级」需事件触发后回填，本期矩阵只给方向与条款依据。</li>
  <li>本主题暂无事实卡片库（engine/fact_cards/），正文以指标编号 + 指针（K / RL / G）引用；未编造 [FC-…] 指针。</li>
  <li>transparency.org / oecd.org / parliament.uk / freedomhouse.org 本轮访问受限，相关数值一律未作为已核验结论使用。</li>
</ul>

## 九、参考来源清单

<p class="small muted">按来源分级分组，完整 URL，逐点可回溯；仅英文来源，禁止中文来源。</p>
<h4>官方一手（P0 / P1）</h4>
<ol>
<li>World Bank · Worldwide Governance Indicators — <a href="https://www.worldbank.org/en/publication/worldwide-governance-indicators">https://www.worldbank.org/en/publication/worldwide-governance-indicators</a></li>
<li>Inter-Parliamentary Union · Parline — <a href="https://data.ipu.org/">https://data.ipu.org/</a></li>
<li>Inter-Parliamentary Union · Women in parliament in 2025 — <a href="https://www.ipu.org/resources/publications/reports/2026-02/women-in-parliament-in-2025">https://www.ipu.org/resources/publications/reports/2026-02/women-in-parliament-in-2025</a></li>
<li>German Bundestag · Distribution of seats — <a href="https://www.bundestag.de/en/parliament/plenary/distributionofseats">https://www.bundestag.de/en/parliament/plenary/distributionofseats</a></li>
<li>German Bundestag · Election of the Federal Chancellor — <a href="https://www.bundestag.de/en/parliament/function/chancellor">https://www.bundestag.de/en/parliament/function/chancellor</a></li>
<li>U.S. House of Representatives · The House Explained — <a href="https://www.house.gov/the-house-explained">https://www.house.gov/the-house-explained</a></li>
<li>Japan House of Councillors · The Constitution of Japan — <a href="https://www.sangiin.go.jp/eng/law/tcoj/index.htm">https://www.sangiin.go.jp/eng/law/tcoj/index.htm</a></li>
<li>Japan House of Councillors · Greetings from the President — <a href="https://www.sangiin.go.jp/eng/guide/index.htm">https://www.sangiin.go.jp/eng/guide/index.htm</a></li>
<li>UN DESA · E-Government Survey 知识库（维护页） — <a href="https://publicadministration.un.org/egovkb/en-us/">https://publicadministration.un.org/egovkb/en-us/</a></li>
</ol>
<h4>行业机构 / 智库（P2）</h4>
<ol>
<li>V-Dem Institute · The V-Dem Dataset — <a href="https://www.v-dem.net/data/the-v-dem-dataset/">https://www.v-dem.net/data/the-v-dem-dataset/</a></li>
<li>V-Dem Institute · Democracy Reports — <a href="https://www.v-dem.net/publications/democracy-reports">https://www.v-dem.net/publications/democracy-reports</a></li>
<li>V-Dem Institute · Press Release 2026-03-17 — <a href="https://www.v-dem.net/news/press-release-democratic-backsliding-reaches-western-democracies-with-us-decline-unprecedented/">https://www.v-dem.net/news/press-release-democratic-backsliding-reaches-western-democracies-with-us-decline-unprecedented/</a></li>
<li>International IDEA · Global State of Democracy Initiative — <a href="https://www.idea.int/gsod/">https://www.idea.int/gsod/</a></li>
<li>International IDEA · GSoD Indices — <a href="https://www.idea.int/democracytracker/gsod-indices">https://www.idea.int/democracytracker/gsod-indices</a></li>
</ol>

<div class="disc">
  <strong>结论边界与版本治理</strong>：本报告只给框架性说明与可核验信息，不构成政治立场、法律或选举建议，不预测选举结果，不引用匿名消息。报告版本 v1.0（重建后首期基线固定）；核验 / 收敛型运行不升级版本号，只标注「本期读数时点」。信号阈值与红线为「预校准（ex-ante）」，首次中期回测 2027-06。数据截止 2026-12；来源分级与未核验清单见第八节。
</div>
