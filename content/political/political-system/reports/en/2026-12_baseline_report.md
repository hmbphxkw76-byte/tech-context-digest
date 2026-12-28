# Global · Political Systems & Governance · Baseline Report (2026-12)

> Business line: political/political-system · First baseline after rebuild · Status: **ex-ante (pre-calibrated)**
> Data cutoff: 2026-12 (reading time 2026-12-28)｜Report version: v1.0 (fixed for first baseline)
> Source language: English only (including official English pages of non-English countries); Chinese sources forbidden｜Coverage: multi-country comparison (not a single-region business line)
> Comparison base period: 2026-11 baseline (deleted during repository cleanup; used as structural mirror and comparison base)

### Nine-section fixed anchors · First baseline after rebuild (v1.0)

<div class="delta-strip">
  <div class="d add"><div class="n">10</div><div class="l">New this issue (verified claims entered into the report)</div></div>
  <div class="d fix"><div class="n">1</div><div class="l">Correction (CPI value status downgraded; see corrected-facts list in Section 8)</div></div>
  <div class="d same"><div class="n">6</div><div class="l">Unchanged (K01/K02/K03/K05/K07/K08 status carried over)</div></div>
  <div class="d hyp"><div class="n">2/6</div><div class="l">Assumption verification progress (2 of 6 key gaps partially resolved)</div></div>
</div>
<p class="small muted">This report is the rebuilt version of the 2026-11 baseline: the structural skeleton and the nine-section fixed anchors remain isomorphic, while measurement sources are switched to retrievable official English first-hand / industry-institution channels. Prior-baseline values serve only as a comparison anchor; in case of conflict, this issue's traceable evidence prevails.</p>

## 1. Executive Summary

<div class="card leadbox">
  <h3>Core Judgments</h3>
  <ol class="tight">
    <li><b>Measurement baseline</b>: cross-country democracy and governance measurement uses parallel calibers — V-Dem Dataset v16 (published March 2026; 531 indicators / 251 indices), International IDEA GSoD Indices (30 hierarchical concepts, coverage from 1975 for many countries, annual updates) and World Bank WGI 2026 (six dimensions, 200+ economies) are used side by side.<span class="lvl lvl-verified">Verified</span> (K01 / K02 / G02)</li>
    <li><b>Comparability discipline</b>: no direct cross-dataset ranking — V-Dem states that absolute index values are not comparable across versions, and WGI states its scores are perception estimates not to be used for credit ratings; citations must state dataset version, year and caliber.<span class="lvl lvl-verified">Verified</span> (G04 / G05)</li>
    <li><b>Parliamentary composition</b>: the German Bundestag's 21st electoral term has 630 seats (two votes; second vote decisive; 5% threshold); the U.S. House of Representatives has 435 voting members (since 1913). Statutory and actual seat counts are listed separately.<span class="lvl lvl-verified">Verified</span> (K02 / RL-02)</li>
    <li><b>Japan's bicameral Diet</b>: the Constitution of Japan establishes the Diet as the sole law-making organ and highest organ of state power, with two houses; the House of Representatives has a four-year term and may be dissolved, while the House of Councillors has a six-year term with half elected every three years.<span class="lvl lvl-partial">Partial</span> (K03 / G02)</li>
    <li><b>Government formation mechanism</b>: the German Federal Chancellor is elected by the Bundestag in a secret ballot without prior debate and requires an absolute majority; removal is possible only through a constructive vote of no confidence that simultaneously elects a successor.<span class="lvl lvl-partial">Partial</span> (K07 / RL-01)</li>
    <li><b>Election density</b>: IPU Parline records 66 parliamentary elections worldwide in 2025 (49 countries, 62 chambers); there are about 44,961 parliamentarians in the world and 20.7% of Speakers are women.<span class="lvl lvl-partial">Partial</span> (K01 / G01)</li>
    <li><b>Measurement warning</b>: a V-Dem press release dated 2026-03-17 states that democratic backsliding has reached Western democracies and that the U.S. decline is "unprecedented" — an institutional judgment, not an official statistic.<span class="lvl lvl-partial">Partial</span> (K01 / K05)</li>
    <li><b>Digital governance blind spot</b>: the UN E-Government Survey knowledge base was under scheduled maintenance at the reading time, so EGDI values are unavailable and K08 remains grey.<span class="lvl lvl-partial">Partial</span> (K08)</li>
  </ol>
  <p><b>One-line positioning</b>: monitoring of political systems and governance treats official legal texts, election announcements and governance statistics as the only admissible layer; this issue locks the measurement calibers and institutional framework, and event-driven interpretations will roll forward on this baseline.</p>
  <p class="small muted">Sources and timing: data cutoff 2026-12; classification in Section 8, URLs in Section 9.</p>
</div>
<div class="note">Interpretation note: the textual basis is official legal texts / election rules / official statistics and method documents, with URLs attached item by item (Section 9); timeliness follows the 2026-12-28 reading time; the summary contains only verified and partial information, while inferences and assumptions move down to the evidence layer. Thresholds and signal rules are pre-calibrated (ex-ante), with the first interim backtest in 2027-06.</div>

## 2. Policy Ledger and Monitoring Mechanism

<h3>2.1 Ledger structure (field definitions)</h3>
<p>The ledger is the live-value registration carrier (<code>data/processed/political/political-system/political_system_ledger.md</code>); the source registry is <code>source_registry.json</code>. Fields:</p>
<table>
<thead><tr><th>Field</th><th>Definition</th><th>Caliber / example</th></tr></thead>
<tbody>
<tr><td>Indicator ID</td><td>K01–K08 (signals) / RL-01–RL-05 (red lines) / G01–G05 (policy framework)</td><td>One-to-one correspondence; never mixed</td></tr>
<tr><td>Previous / current / change</td><td>Rolling baseline comparison</td><td>First rebuilt issue: previous = 2026-11 baseline</td></tr>
<tr><td>Source</td><td>Official original URL + version date</td><td>Media relay only as a clue, marked "verify against original"</td></tr>
<tr><td>Caliber</td><td>Textual provisions vs actual operation listed separately; electoral system vs party system listed separately</td><td>Turnout ≠ vote share; integrity index ≠ case count</td></tr>
<tr><td>Updated</td><td>Yes / No + update time</td><td>Verification runs do not bump the version number</td></tr>
<tr><td>Corrected-facts list</td><td>Anti-regression: conclusions conflicting with the list must not return</td><td>1 new entry this issue (CPI status)</td></tr>
</tbody>
</table>

<h3>2.2 Monitoring cadence and triggers</h3>
<ul class="tight">
  <li><b>Main cadence (event-triggered one-off interpretation)</b>: election announcement / result / dispute → election topic; constitutional amendment / judicial reform → institutions topic; government formation / no-confidence / dissolution → political situation topic; major corruption verdict / integrity index release → integrity topic; assembly and association regulation changes → civil society topic.</li>
  <li><b>Annual ledger review</b>: annual V-Dem Dataset update → cross-country governance baseline; OECD Government at a Glance release → governance structure baseline; national election calendars → political cycle baseline; annual ledger review → caliber conflicts and corrected-facts list update.</li>
  <li><b>Leading-signal standard matrix</b>: ① legal and constitutional-amendment texts; ② election announcements and results; ③ seats and cabinet dynamics; ④ integrity indices and cases; ⑤ civil society regulation; ⑥ digital governance institutions.</li>
  <li><b>Distorted-signal list</b>: single-poll swings, anonymous leaks, treating statements as legislation, treating indices as cases, treating textual provisions as actual operation.</li>
</ul>

<h3>2.3 Official publication channel list (P0–P5)</h3>
<table>
<thead><tr><th>Priority</th><th>Channel</th><th>Official URL</th><th>Verified this issue</th></tr></thead>
<tbody>
<tr><td>P0</td><td>World Bank WGI</td><td><a href="https://www.worldbank.org/en/publication/worldwide-governance-indicators">worldbank.org/en/publication/worldwide-governance-indicators</a></td><td>Verified</td></tr>
<tr><td>P0</td><td>German Bundestag (EN)</td><td><a href="https://www.bundestag.de/en">bundestag.de/en</a></td><td>Verified</td></tr>
<tr><td>P0</td><td>U.S. House of Representatives</td><td><a href="https://www.house.gov/the-house-explained">house.gov/the-house-explained</a></td><td>Verified</td></tr>
<tr><td>P0</td><td>Japan House of Councillors (EN)</td><td><a href="https://www.sangiin.go.jp/eng/">sangiin.go.jp/eng/</a></td><td>Verified</td></tr>
<tr><td>P0</td><td>Inter-Parliamentary Union (IPU)</td><td><a href="https://data.ipu.org/">data.ipu.org</a></td><td>Verified</td></tr>
<tr><td>P1</td><td>V-Dem Institute</td><td><a href="https://www.v-dem.net/data/the-v-dem-dataset/">v-dem.net/data/the-v-dem-dataset</a></td><td>Verified</td></tr>
<tr><td>P2</td><td>International IDEA</td><td><a href="https://www.idea.int/gsod/">idea.int/gsod</a></td><td>Verified</td></tr>
<tr><td>P2</td><td>UN E-Government Survey</td><td><a href="https://publicadministration.un.org/egovkb/en-us/">publicadministration.un.org/egovkb</a></td><td>Under maintenance; body not retrieved</td></tr>
<tr><td>Clue</td><td>Freedom House</td><td><a href="https://freedomhouse.org/">freedomhouse.org</a></td><td>Connection failed; clue only</td></tr>
</tbody>
</table>
<div class="note">Channel grading follows business-config Section 4: P0 official laws / election announcements / parliamentary records are the only directly admissible layer; P1 official PDFs / statistical yearbooks; P2 international governance databases (extraction date and version required); P3 English media (clues only); P4 think tanks and industry institutions (cross-check direction); P5 official legal databases / constitutional texts (final arbiter of institutional and procedural calibers).</div>

<h3>2.4 Signal thresholds (K01–K08, ex-ante pre-calibration)</h3>
<table>
<thead><tr><th>ID</th><th>Object</th><th>Level</th><th>Green</th><th>Yellow</th><th>Warning red</th><th>Hard red</th><th>Status this issue</th></tr></thead>
<tbody>
<tr><td>K01</td><td>Elections and turnout</td><td>L1</td><td>Normal cycle</td><td>Significant turnout decline</td><td>Election postponed / cancelled</td><td>Electoral system change</td><td>Not triggered (green)</td></tr>
<tr><td>K02</td><td>Parliamentary composition and seats</td><td>L2</td><td>Normal rotation</td><td>Single-party majority</td><td>Coalition collapse</td><td>Snap election</td><td>Not triggered (green)</td></tr>
<tr><td>K03</td><td>Constitution / judicial reform</td><td>L1</td><td>No change</td><td>Amendment discussion</td><td>Draft submitted</td><td>Amendment passed</td><td>Not triggered (green)</td></tr>
<tr><td>K04</td><td>Administrative division and decentralization</td><td>L2</td><td>No change</td><td>Adjustment discussion</td><td>Mergers / abolitions</td><td>Recentralization</td><td>Grey (blind spot)</td></tr>
<tr><td>K05</td><td>Integrity and transparency</td><td>L2</td><td>Stable index</td><td>Index decline</td><td>Major corruption verdict</td><td>Systemic integrity rollback</td><td>Yellow (caliber pending)</td></tr>
<tr><td>K06</td><td>Civil society and assembly</td><td>L2</td><td>Normal</td><td>Restriction discussion</td><td>New permit requirements</td><td>De facto ban</td><td>Grey (blind spot)</td></tr>
<tr><td>K07</td><td>Government formation and no-confidence</td><td>L1</td><td>Stable</td><td>Cabinet reshuffle</td><td>No-confidence motion</td><td>Government dissolution</td><td>Not triggered (green)</td></tr>
<tr><td>K08</td><td>Digital governance and data institutions</td><td>L3</td><td>Normal</td><td>Legislative discussion</td><td>New rule effective</td><td>Cross-border data restriction</td><td>Grey (blind spot)</td></tr>
</tbody>
</table>

<h3>2.5 Structural red-line register (RL-01–RL-05)</h3>
<table>
<thead><tr><th>ID</th><th>Object</th><th>Hard threshold</th><th>Action on trigger</th><th>Status this issue</th></tr></thead>
<tbody>
<tr><td>RL-01</td><td>Constitutional order</td><td>Amendment altering power structure or term rules</td><td>Recompute institutional-stability and policy-continuity assumptions</td><td>Not triggered</td></tr>
<tr><td>RL-02</td><td>Electoral system</td><td>Substantive electoral-law change or election cancellation</td><td>Recompute political-cycle and representation assumptions</td><td>Not triggered</td></tr>
<tr><td>RL-03</td><td>Integrity governance</td><td>Systemic integrity rollback (index and cases, dual evidence)</td><td>Recompute compliance-risk and transparency scores</td><td>Not triggered</td></tr>
<tr><td>RL-04</td><td>Civil society</td><td>De facto restriction of association / assembly / media freedom</td><td>Recompute participation and public-opinion assumptions</td><td>Not triggered</td></tr>
<tr><td>RL-05</td><td>Judicial independence</td><td>Reorganization or mandate change of constitutional court / judiciary</td><td>Recompute legal-certainty assumptions</td><td>Not triggered</td></tr>
</tbody>
</table>

<h3>2.6 Policy framework review list (G01–G05)</h3>
<table>
<thead><tr><th>ID</th><th>Policy item</th><th>Official entry point</th><th>Review cycle</th></tr></thead>
<tbody>
<tr><td>G01</td><td>Electoral system and election calendar</td><td>National electoral commissions; IPU Parline elections</td><td>Event-triggered + annual</td></tr>
<tr><td>G02</td><td>Parliament and legislative procedure</td><td>Official parliament sites (Bundestag / house.gov / House of Councillors)</td><td>Event-triggered + annual</td></tr>
<tr><td>G03</td><td>Administrative division and local governance</td><td>Official government sites</td><td>Event-triggered + annual</td></tr>
<tr><td>G04</td><td>Integrity and transparency</td><td>Transparency International method documents; World Bank WGI</td><td>Annual</td></tr>
<tr><td>G05</td><td>Judiciary and constitution</td><td>Constitutional courts / legal databases (official English Constitution of Japan page, etc.)</td><td>Event-triggered + annual</td></tr>
</tbody>
</table>
<p class="small muted">Rules: items without official originals are marked "unverified"; an entry page is not a clause page; any change immediately triggers recomputation of affected conclusions.</p>

<h3>2.7 Research kernel: cycle positioning and transmission quantification</h3>
<p><b>Cycle positioning</b>: political systems and governance monitoring is in a "measurement-baseline rebuild period" — official legal texts / election rules / governance statistics form the admissible layer, and event interpretation awaits triggering (inference; see Section 1).</p>
<p><b>Transmission quantification (ex-ante pre-calibration)</b>: the transmission lag from institutional / election signals to compliance response is an analytical estimate (inference; see Section 1; not an official statistic), to be backfilled after events trigger; this report gives no empirical elasticity coefficient.</p>
<p><b>Policy in-modeling</b>: the policy framework enters the model via the G01–G05 official-entry review list; policy multipliers have no verifiable source and are not modeled.</p>

## 3. Institutional Framework Overview

<h3>3.1 Hierarchy map</h3>
<table>
<thead><tr><th>Level</th><th>Representative instrument</th><th>Force</th><th>Monitoring points</th></tr></thead>
<tbody>
<tr><td>L1 Constitution / basic law</td><td>Constitution of Japan (promulgated 1946); German Grundgesetz; U.S. Constitution; uncodified UK constitution</td><td>Supreme legal constraint</td><td>Textual provisions and actual operation side by side</td></tr>
<tr><td>L2 Electoral / parliamentary law</td><td>Japan Diet Law / Public Offices Election Act; German federal electoral law; U.S. House rules</td><td>Legal constraint</td><td>Electoral system / party system listed separately</td></tr>
<tr><td>L3 Party / political-funding law</td><td>Japan Political Funds Control Act; German Party Act; U.S. FECA</td><td>Legal constraint</td><td>Party thresholds, funding and donation calibers</td></tr>
<tr><td>L4 International / regional mechanisms</td><td>V-Dem Dataset; International IDEA GSoD; World Bank WGI</td><td>Measurement and comparison framework</td><td>Version, extraction date and caliber side by side</td></tr>
</tbody>
</table>

<h3>3.2 Regime map (multi-country comparison)</h3>
<table>
<thead><tr><th>Country</th><th>Regime type</th><th>Parliament / lower-house seats</th><th>Electoral system</th><th>Verification status</th></tr></thead>
<tbody>
<tr><td>Japan</td><td>Parliamentary cabinet (constitutional monarchy)</td><td>Two houses (numbers fixed by law)</td><td>Parallel system (Japanese-original clause check pending this round)</td><td>Partial</td></tr>
<tr><td>Germany</td><td>Parliamentary republic (federal)</td><td>Bundestag 21st term: 630 seats</td><td>Personalized proportional representation (two votes)</td><td>Verified</td></tr>
<tr><td>United States</td><td>Presidential republic (federal)</td><td>House: 435 voting members</td><td>First-past-the-post (FPTP)</td><td>Verified</td></tr>
<tr><td>United Kingdom</td><td>Parliamentary monarchy (unitary)</td><td>To be verified</td><td>To be verified</td><td>Unverified</td></tr>
<tr><td>China</td><td>People's congress system</td><td>To be verified</td><td>To be verified</td><td>Unverified</td></tr>
</tbody>
</table>
<div class="note">The multi-country comparison provides no single "ranking" column; seat counts are statutory / basic quotas, and actual seats can fluctuate with election results and overhang mandates, so year and caliber must be stated when cited (business-config Section 12). Regimes differ widely; cross-caliber indicators must never be ranked directly without labeling their calibers.</div>

<h3>3.3 Framework evolution timeline</h3>
<div class="timeline">
  <div class="tl-item"><div class="tl-date">1911-08-08</div><div class="tl-body"><div class="t">U.S. House statutory seat cap</div><div class="d">Public Law 62-5 fixes the number of voting representatives at no more than 435, effective from 1913.<span class="lvl lvl-verified">Verified</span></div></div></div>
  <div class="tl-item"><div class="tl-date">1946-11-03</div><div class="tl-body"><div class="t">Constitution of Japan promulgated</div><div class="d">Establishes popular sovereignty, the Diet as the highest organ of state power and sole law-making organ, and the renunciation of war (Art. 9).<span class="lvl lvl-partial">Partial</span></div></div></div>
  <div class="tl-item"><div class="tl-date">1996</div><div class="tl-body"><div class="t">IPU Parline launched</div><div class="d">Authoritative database on national parliaments; founded in 1996, 30 years old in 2026.<span class="lvl lvl-partial">Partial</span></div></div></div>
  <div class="tl-item"><div class="tl-date">1999</div><div class="tl-body"><div class="t">World Bank WGI first published</div><div class="d">Starting point of the six-dimension governance indicator system, updated annually since.<span class="lvl lvl-partial">Partial</span></div></div></div>
  <div class="tl-item"><div class="tl-date">2025</div><div class="tl-body"><div class="t">Election-heavy year</div><div class="d">IPU records parliamentary polls in 49 countries and 62 chambers (66 elections over the year).<span class="lvl lvl-partial">Partial</span></div></div></div>
  <div class="tl-item"><div class="tl-date">2026-02</div><div class="tl-body"><div class="t">IPU "Women in parliament in 2025" released</div><div class="d">Assesses progress and setbacks in women's representation based on 2025 parliamentary election data.<span class="lvl lvl-partial">Partial</span></div></div></div>
  <div class="tl-item"><div class="tl-date">2026-03</div><div class="tl-body green"><div class="t">V-Dem Dataset v16 released</div><div class="d">Full+Others edition: 531 indicators / 251 indices; Democracy Report 2026 released alongside.<span class="lvl lvl-verified">Verified</span></div></div></div>
  <div class="tl-item"><div class="tl-date">2026-10-09</div><div class="tl-body green"><div class="t">World Bank WGI 2026 update released</div><div class="d">Covers 200+ economies, 1996–2025, drawing on 35 cross-country sources.<span class="lvl lvl-partial">Partial</span></div></div></div>
</div>

<h3>3.4 Terminology calibers (must not be mixed)</h3>
<div class="term"><b>Electoral system ≠ party system</b>: majoritarian / proportional / mixed systems listed separately from one-party / multi-party / two-party systems.<br>
<b>Turnout ≠ vote share</b>: registered-electorate and actual-vote calibers listed separately.<br>
<b>Central government ≠ local government</b>: authority and fiscal powers must state the level.<br>
<b>Integrity index ≠ corruption case count</b>: perception indices and judicial case statistics use different calibers.<br>
<b>Civil society ≠ NGOs</b>: association, assembly and media freedoms listed separately.<br>
<b>Constitutional order ≠ actual operation</b>: textual provisions and actual practice side by side, never substitutes.</div>

## 4. Key Institutions Explained One by One

<h3>4.1 Japan's Diet and bicameralism (constitutional text)</h3>
<p><b>Clause excerpt</b>: the Constitution of Japan (promulgated 1946-11-03), Article 41: the Diet is the "highest organ of state power" and "sole law-making organ of the State"; Article 42 establishes two houses; Article 45 sets a four-year term for the House of Representatives, terminated early on dissolution; Article 46 sets a six-year term for the House of Councillors with half elected every three years.<span class="lvl lvl-partial">Partial</span></p>
<p><b>Interpretation</b>: the clause basis for K02 (parliamentary composition and seats) and K03 (constitution / judicial reform). Seat quotas are "fixed by law", so this baseline does not directly cite quota numbers, avoiding passing old values off as new evidence.</p>
<p><b>Official Q&amp;A / supporting</b>: Japan House of Councillors English site (official English translation of the Constitution). <span class="src-inline">Source: <a href="https://www.sangiin.go.jp/eng/law/tcoj/index.htm">https://www.sangiin.go.jp/eng/law/tcoj/index.htm</a></span></p>

<h3>4.2 Role positioning of Japan's House of Councillors</h3>
<p><b>Clause excerpt</b>: the official English page states that the Senate is "not subject to dissolution", that senators serve six-year terms, and that it strives to fulfill the roles of a "chamber of wisdom" and a "chamber of reconsideration".<span class="lvl lvl-partial">Partial</span></p>
<p><b>Interpretation</b>: forms an institutional contrast with the dissolvable House of Representatives; K02 / K07 monitoring must distinguish the two houses' term and dissolution logics.</p>
<p><b>Official Q&amp;A / supporting</b>: House of Councillors Greetings page. <span class="src-inline">Source: <a href="https://www.sangiin.go.jp/eng/guide/index.htm">https://www.sangiin.go.jp/eng/guide/index.htm</a></span></p>

<h3>4.3 German Bundestag electoral system</h3>
<p><b>Clause excerpt</b>: the Bundestag's 21st electoral term is set at 630 seats; each voter has two votes (first vote for a constituency candidate, second vote for a party), the second vote being decisive for seat allocation; in principle only parties above five percent of second votes nationwide enter the Bundestag, with exceptions for national-minority parties and parties winning at least three direct constituency mandates.<span class="lvl lvl-verified">Verified</span></p>
<p><b>Interpretation</b>: electoral system (proportional representation plus threshold) and party system (party lists) must be registered separately; statutory and actual seats can fluctuate with overhang mandates, so the year must be cited.</p>
<p><b>Ambiguity juxtaposition</b>: the "5% threshold" and the "three-direct-mandate exception" are parallel clauses and must not be merged into a single threshold statement.</p>
<p><b>Official Q&amp;A / supporting</b>: Bundestag Distribution of seats page. <span class="src-inline">Source: <a href="https://www.bundestag.de/en/parliament/plenary/distributionofseats">https://www.bundestag.de/en/parliament/plenary/distributionofseats</a></span></p>

<h3>4.4 German Chancellor election and constructive no-confidence</h3>
<p><b>Clause excerpt</b>: the Federal Chancellor is proposed by the Federal President and elected by the Bundestag in a secret ballot "without prior debate", requiring an absolute majority in Parliament; removal is possible only through a constructive vote of no confidence that simultaneously elects a successor by a majority.<span class="lvl lvl-partial">Partial</span></p>
<p><b>Interpretation</b>: the clause basis for K07; a "constructive vote of no confidence" and an ordinary no-confidence motion are listed separately and not counted together.</p>
<p><b>Official Q&amp;A / supporting</b>: Bundestag Election of the Federal Chancellor page. <span class="src-inline">Source: <a href="https://www.bundestag.de/en/parliament/function/chancellor">https://www.bundestag.de/en/parliament/function/chancellor</a></span></p>

<h3>4.5 U.S. House seats and rules</h3>
<p><b>Clause excerpt</b>: the number of representatives with full voting rights is 435, set by Public Law 62-5 of August 8, 1911 and in effect since 1913; seats are apportioned by population; there are also five delegates without voting rights and one resident commissioner for Puerto Rico.<span class="lvl lvl-verified">Verified</span></p>
<p><b>Interpretation</b>: K02 monitoring must distinguish the 435 voting members from non-voting delegates; redistricting is a yellow-light trigger condition.</p>
<p><b>Official Q&amp;A / supporting</b>: house.gov The House Explained. <span class="src-inline">Source: <a href="https://www.house.gov/the-house-explained">https://www.house.gov/the-house-explained</a></span></p>

<h3>4.6 V-Dem democracy measurement framework</h3>
<p><b>Clause excerpt</b>: V-Dem Dataset v16 (published March 2026): the Full+Others edition contains 531 indicators and 251 indices (plus 62 external indicators); the Core edition contains the five high-level democracy indices, 93 sub-indices and the 179 indicators constituting them. It distinguishes five high-level principles: electoral, liberal, participatory, deliberative and egalitarian.<span class="lvl lvl-verified">Verified</span></p>
<p><b>Interpretation</b>: the measurement anchor for K01 / K02; the institute explicitly states that absolute index values must not be compared across dataset versions, so cross-time comparison must stay within one version.</p>
<p><b>Official Q&amp;A / supporting</b>: V-Dem Dataset page and Democracy Reports page. <span class="src-inline">Source: <a href="https://www.v-dem.net/data/the-v-dem-dataset/">https://www.v-dem.net/data/the-v-dem-dataset/</a>; <a href="https://www.v-dem.net/publications/democracy-reports">https://www.v-dem.net/publications/democracy-reports</a></span></p>

<h3>4.7 World Bank WGI six-dimension governance framework</h3>
<p><b>Clause excerpt</b>: the WGI 2026 update covers six dimensions — Voice and Accountability, Political Stability, Government Effectiveness, Regulatory Quality, Rule of Law and Control of Corruption — spanning 200+ economies and 1996–2025 and drawing on 35 cross-country sources; the official usage advisory states these are perception estimates, not definitive ratings.<span class="lvl lvl-partial">Partial</span></p>
<p><b>Interpretation</b>: one alternative measurement caliber for K05; listed alongside CPI (perception) and case counts (judicial caliber), none substituting for another.</p>
<p><b>Official Q&amp;A / supporting</b>: World Bank WGI homepage. <span class="src-inline">Source: <a href="https://www.worldbank.org/en/publication/worldwide-governance-indicators">https://www.worldbank.org/en/publication/worldwide-governance-indicators</a></span></p>

<h3>4.8 International IDEA and the comparability discipline</h3>
<p><b>Clause excerpt</b>: International IDEA defines democracy as popular control over public decision-making and decision-makers combined with equality among citizens in exercising that control; its conceptual framework divides democracy into four main categories and five related factors; the GSoD Indices cover 30 hierarchically-arranged concepts, with coverage beginning in 1975 for many countries, updated annually, scored 0–1.<span class="lvl lvl-partial">Partial</span></p>
<p><b>Interpretation</b>: the V-Dem / IDEA / WGI calibers are registered in parallel; any cross-country comparison must state regime type, dataset version and year, and no single "ranking" column is provided.</p>
<p><b>Official Q&amp;A / supporting</b>: IDEA GSoD and Indices pages. <span class="src-inline">Source: <a href="https://www.idea.int/gsod/">https://www.idea.int/gsod/</a>; <a href="https://www.idea.int/democracytracker/gsod-indices">https://www.idea.int/democracytracker/gsod-indices</a></span></p>

## 5. Impact-Object Matrix

<p>The matrix expands by "institution / mechanism × affected party × direction of impact", with clause basis and indicator pointers in each cell; this issue is a baseline, so magnitudes await event-triggered backfill.</p>
<table>
<thead><tr><th>Institution / mechanism</th><th>Affected party</th><th>Direction of impact</th><th>Basis / pointer</th></tr></thead>
<tbody>
<tr><td>Electoral system (K01 / RL-02)</td><td>Policymakers / parties</td><td>Substantive electoral-law change → recompute political-cycle and representation assumptions</td><td>IPU Parline elections; [G01]</td></tr>
<tr><td>Parliamentary composition and seats (K02)</td><td>Policymakers / researchers</td><td>Single-party majority / coalition collapse → recompute legislative and cabinet assumptions</td><td>Bundestag 630 / house.gov 435; [G02]</td></tr>
<tr><td>Constitution / judicial reform (K03 / RL-01 / RL-05)</td><td>Legal compliance teams</td><td>Amendment or judicial reorganization → recompute stability and legal-certainty assumptions</td><td>Constitution of Japan Art.41/42/45/46; [G05]</td></tr>
<tr><td>Integrity index (K05 / RL-03)</td><td>Compliance / international teams</td><td>Index decline or major corruption verdict → recompute compliance risk</td><td>WGI Control of Corruption; [G04]</td></tr>
<tr><td>Civil society (K06 / RL-04)</td><td>Researchers / civil organizations</td><td>Association / assembly / media restrictions → recompute participation and sentiment assumptions</td><td>UN OHCHR; [G03]</td></tr>
<tr><td>Government formation / no-confidence (K07)</td><td>Policymakers</td><td>Cabinet reshuffle / no-confidence / dissolution → recompute policy continuity</td><td>German constructive no-confidence mechanism; [G02]</td></tr>
<tr><td>Digital governance (K08)</td><td>Compliance / data teams</td><td>New rule effective / cross-border data restriction → recompute compliance boundaries</td><td>UN E-Government Survey (under maintenance); [G04]</td></tr>
</tbody>
</table>

<div class="decision-card">
  <div class="dc-head"><span class="dc-title">DC-1 Measurement calibers rebuilt; event interpretation awaits triggering</span><span class="suff need">Information sufficiency: medium</span></div>
  <div class="dc-grid">
    <div><span class="k">Conclusion:</span> official legal texts and official V-Dem / IDEA / WGI measurements form the baseline; the institutional framework and calibers have been rebuilt and locked; event-triggered interpretation and the annual ledger roll forward on top.</div>
    <div><span class="k">Evidence strength:</span> <span class="ev-strong">Strong</span> (official originals / official method documents)</div>
    <div><span class="k">Confidence:</span> 0.75 (high)</div>
    <div><span class="k">Trigger:</span> any K01–K08 yellow light or above; any RL-01–RL-05 red line.</div>
    <div><span class="k">Counter-evidence:</span> OECD / CPI / Freedom House / UN E-Gov bodies were all unavailable this round (U-04–U-08).</div>
    <div><span class="k">Sufficiency:</span> institutional framework sufficient; real-time country status and digital governance insufficient.</div>
  </div>
</div>
<div class="decision-card">
  <div class="dc-head"><span class="dc-title">DC-2 Cross-country comparison must state calibers side by side</span><span class="suff ok">Direction decidable</span></div>
  <div class="dc-grid">
    <div><span class="k">Conclusion:</span> no direct ranking across regimes and datasets; V-Dem is not comparable across versions and WGI is a perception estimate, so citations must carry version / year / caliber.</div>
    <div><span class="k">Evidence strength:</span> <span class="ev-strong">Strong</span> (official usage notes from two institutions)</div>
    <div><span class="k">Confidence:</span> 0.85 (high)</div>
    <div><span class="k">Trigger:</span> any cross-country ranking request triggers a caliber check.</div>
    <div><span class="k">Counter-evidence:</span> media relays often omit calibers; verify against originals.</div>
    <div><span class="k">Sufficiency:</span> the rule is directly decidable; country mapping pending.</div>
  </div>
</div>

## 6. Compliance Response Recommendations (Advisory Chapter)

<div class="note correct"><b>Boundary of conclusions</b>: this chapter is advisory and separated from facts; it does not constitute a political position, legal advice or electoral advice; major compliance decisions require consulting licensed legal professionals. Ambiguous original clauses are presented with multiple readings, never silently choosing one.</div>

<h3>6.1 Recommendations</h3>
<ul class="tight">
  <li><b>Official-original traceability SOP</b> (recommendation): institutional and electoral conclusions must be traced back to official legal texts / election announcements; an entry page is not a clause page.</li>
  <li><b>Separate institutional calibers</b> (recommendation): electoral system, party system, turnout, vote share, integrity index and case count are registered item by item and never merged.</li>
  <li><b>Measurement version labeling</b> (recommendation): V-Dem / IDEA / WGI citations must state version and extraction date; cross-country comparisons list regime type and year side by side with no single ranking.</li>
  <li><b>Seat-count calibers</b> (recommendation): statutory quotas and actual seats are listed separately, noting overhang mandates / redistricting.</li>
  <li><b>Boundary of conclusions</b> (recommendation): do not predict election results and do not take political positions; event interpretation starts after triggering.</li>
</ul>

<h3>6.2 Open items</h3>
<ul class="tight">
  <li>Transparency International CPI concrete values (site access restricted this round; see U-04).</li>
  <li>OECD Government at a Glance concrete values (403 blocked this round; see U-05).</li>
  <li>Legislative progress of Japan's House of Representatives seat-quota adjustment (interpret after triggering).</li>
  <li>Clause-level comparison of non-English official legal originals (Japanese / Chinese / German).</li>
</ul>

<h3>6.3 Scenario slices</h3>
<div class="slice">
  <p class="slice-head">Scenario slice · Policymaking</p>
  <p>Use official legal texts and official measurements as the policy baseline; prioritize tracking electoral-system change (K01 / RL-02), single-party majority (K02) and integrity-index decline (K05); thresholds and signal rules are pre-calibrated (ex-ante), with the first interim backtest in 2027-06. (Source: business-config Section 13, pointer)</p>
</div>
<div class="slice">
  <p class="slice-head">Scenario slice · Compliance response</p>
  <p>Institutional and electoral calibers are registered side by side, with legal instruments and political signals kept separate; for cross-border compliance, official legal texts are the final arbitration layer (P5), and media relays serve only as clues. (Source: business-config Sections 3 / 4, pointer)</p>
</div>

<h3>6.4 Action protocol cards</h3>
<div class="action-card immediate">
  <div class="a-head"><span class="prio immediate">Immediate action</span><span class="a-title">A1 RL red-line trigger</span></div>
  <div class="a-meta"><b>Trigger:</b> any RL-01–RL-05 red line fires. <b>Threshold:</b> RL-01–RL-05 hard thresholds (see 2.5). <b>Action:</b> recompute affected conclusions and write back to the ledger within 24 hours. <b>Owner:</b> business-line lead. <b>Deadline:</b> upon trigger. <b>Verification metric:</b> ledger update record + corrected-facts list.</div>
</div>
<div class="action-card watch">
  <div class="a-head"><span class="prio watch">Continuous observation</span><span class="a-title">A2 K01–K03 yellow lights</span></div>
  <div class="a-meta"><b>Trigger:</b> election postponement / discussion, single-party majority, amendment discussion, cabinet reshuffle. <b>Threshold:</b> K01–K03 yellow-light thresholds (see 2.4). <b>Action:</b> complete official-original traceability within 48 hours and decide whether to escalate to an event interpretation. <b>Owner:</b> monitoring post. <b>Deadline:</b> upon trigger. <b>Verification metric:</b> original URL and verification status registration.</div>
</div>
<div class="action-card archive">
  <div class="a-head"><span class="prio archive">Record and archive only</span><span class="a-title">A3 Annual ledger review</span></div>
  <div class="a-meta"><b>Trigger:</b> annual review node / V-Dem annual update. <b>Threshold:</b> one review per year. <b>Action:</b> refresh the measurement baseline and policy framework, update the corrected-facts list and archive. <b>Owner:</b> annual review. <b>Deadline:</b> annual. <b>Verification metric:</b> ledger version and archive record.</div>
</div>

## 7. Effective Timeline

<table>
<thead><tr><th>Policy / mechanism</th><th>Key node</th><th>Date</th><th>Basis</th></tr></thead>
<tbody>
<tr><td>U.S. House seat cap</td><td>Public Law 62-5 sets the 435-seat cap</td><td>1911-08-08</td><td>house.gov (rec-9)</td></tr>
<tr><td>U.S. House 435 seats</td><td>Effective</td><td>1913</td><td>house.gov (rec-9)</td></tr>
<tr><td>Constitution of Japan</td><td>Promulgated</td><td>1946-11-03</td><td>sangiin.go.jp (rec-10)</td></tr>
<tr><td>IPU Parline</td><td>Database launched</td><td>1996</td><td>data.ipu.org (rec-5)</td></tr>
<tr><td>World Bank WGI</td><td>First published</td><td>1999</td><td>worldbank.org (rec-4)</td></tr>
<tr><td>Global election-heavy year</td><td>Elections in 49 countries / 62 chambers</td><td>2025</td><td>ipu.org (rec-5 / rec-6)</td></tr>
<tr><td>IPU "Women in parliament in 2025"</td><td>Released</td><td>2026-02</td><td>ipu.org (rec-6)</td></tr>
<tr><td>V-Dem Dataset v16</td><td>Released</td><td>2026-03</td><td>v-dem.net (rec-1 / rec-2)</td></tr>
<tr><td>World Bank WGI 2026 update</td><td>Released</td><td>2026-10-09</td><td>worldbank.org (rec-4)</td></tr>
</tbody>
</table>
<h3>7.1 Pending-effect and pending-detail list</h3>
<ul class="tight">
  <li>UN E-Government Survey maintenance end date and next EGDI release cadence (to track).</li>
  <li>OECD Government at a Glance release and concrete table values (to track; 403 blocked this round).</li>
  <li>V-Dem Dataset next version (v17) and Democracy Report 2027 cadence (to track).</li>
  <li>Legislative progress and effective arrangements of Japan's House of Representatives seat-quota adjustment (interpret after triggering).</li>
</ul>

## 8. Data Governance and Limitations

<h3>8.1 Source grading (pointer)</h3>
<p>Sources follow the four-layer grading and P0–P5 acquisition priority of business-config Section 4 (pointer; not reproduced): <b>official first-hand</b> (official legal texts / election announcements / parliamentary records / official statistics) is the only directly admissible layer; <b>industry institutions</b> (V-Dem / International IDEA / IPU); <b>portal / database</b> (WGI / V-Dem Dataset; extraction date and version required); <b>media relay</b> (must be marked "verify against original"). Freedom House / commercial rating agencies are clues only.</p>

<h3>8.2 Textual timeliness and version governance</h3>
<ul class="tight">
  <li><b>Reading time</b>: 2026-12-28; legal and electoral status follows official pages, and dynamic status must be traced to status pages.</li>
  <li><b>Version governance</b>: v1.0 (fixed for the first baseline after rebuild); verification / convergence runs do not bump the version number, only labeling "reading time of this issue".</li>
  <li><b>Baseline attribute</b>: this report is the comparison anchor for subsequent event interpretations and annual ledgers; the baseline is never rerun, and structural changes affect only later new baselines.</li>
  <li><b>Comparison base</b>: the 2026-11 baseline has been deleted and serves only as a structural mirror and comparison base; values not re-verified this round are not cited as verified conclusions.</li>
</ul>

<h3>8.3 Verification status statistics</h3>
<ul class="tight">
  <li><b>Verified (3)</b>: clm-1 parallel measurement calibers, clm-4 German/U.S. seats and electoral rules, clm-10 comparability discipline.</li>
  <li><b>Partial (7)</b>: clm-2, clm-3, clm-5, clm-6, clm-7, clm-8, clm-9 (single-institution sources or restricted access).</li>
  <li><b>Inference</b>: the "direction / magnitude" cells in the impact-object matrix are directional judgments.</li>
  <li><b>Assumptions</b>: 2 of the 6 key gaps U-01–U-06 partially resolved (k=2/6).</li>
</ul>

<h3>8.4 Corrected-facts list (1 entry this issue)</h3>
<div class="note correct">❌ Do not say "Transparency International CPI concrete values are verified" — the transparency.org body could not be retrieved at this reading time; the correct statement is "the CPI caliber is registered, concrete values are pending verification". [Source: https://www.transparency.org/en/cpi, access restricted 2026-12-28]</div>

<h3>8.5 Unverified list (U-01–U-08)</h3>
<table>
<thead><tr><th>ID</th><th>Unverified item</th><th>Impact and handling</th></tr></thead>
<tbody>
<tr><td>U-01</td><td>Clause-level comparison of non-English official legal originals (Japanese / Chinese / German)</td><td>Only the English Constitution page was used this round; Japanese original clause numbers pending</td></tr>
<tr><td>U-02</td><td>Official originals for China's NPC seat quota and electoral procedure</td><td>Entry registered only; no factual citation made</td></tr>
<tr><td>U-03</td><td>Legislative progress of Japan's House of Representatives seat-quota adjustment</td><td>Interpret item by item after triggering (K02 / RL-02)</td></tr>
<tr><td>U-04</td><td>Transparency International CPI concrete values</td><td>Site access restricted; pending verification</td></tr>
<tr><td>U-05</td><td>OECD Government at a Glance concrete values</td><td>403 blocked this round; pending verification</td></tr>
<tr><td>U-06</td><td>Freedom House / commercial rating agency values</td><td>Connection failed; clues only</td></tr>
<tr><td>U-07</td><td>UK House of Commons seats and procedure English official body</td><td>parliament.uk blocked; pending verification</td></tr>
<tr><td>U-08</td><td>UN E-Government Survey EGDI values</td><td>Knowledge base under maintenance; K08 remains blind spot</td></tr>
</tbody>
</table>

<h3>8.6 Interpretation limitations</h3>
<ul class="tight">
  <li>This baseline handles only official texts and institutional frameworks; it does not collect public-opinion reactions, makes no predictions and cites no anonymous sources.</li>
  <li>"Magnitude" in the impact-object matrix requires event-triggered backfill; this issue gives only direction and clause basis.</li>
  <li>This theme has no fact-card library (engine/fact_cards/); the body uses indicator IDs + pointers (K / RL / G); no [FC-…] pointers were fabricated.</li>
  <li>transparency.org / oecd.org / parliament.uk / freedomhouse.org were inaccessible this round; related values were never used as verified conclusions.</li>
</ul>

## 9. Reference Source List

<p class="small muted">Grouped by source grade, full URLs, traceable item by item; English sources only, Chinese sources forbidden.</p>
<h4>Official first-hand (P0 / P1)</h4>
<ol>
<li>World Bank · Worldwide Governance Indicators — <a href="https://www.worldbank.org/en/publication/worldwide-governance-indicators">https://www.worldbank.org/en/publication/worldwide-governance-indicators</a></li>
<li>Inter-Parliamentary Union · Parline — <a href="https://data.ipu.org/">https://data.ipu.org/</a></li>
<li>Inter-Parliamentary Union · Women in parliament in 2025 — <a href="https://www.ipu.org/resources/publications/reports/2026-02/women-in-parliament-in-2025">https://www.ipu.org/resources/publications/reports/2026-02/women-in-parliament-in-2025</a></li>
<li>German Bundestag · Distribution of seats — <a href="https://www.bundestag.de/en/parliament/plenary/distributionofseats">https://www.bundestag.de/en/parliament/plenary/distributionofseats</a></li>
<li>German Bundestag · Election of the Federal Chancellor — <a href="https://www.bundestag.de/en/parliament/function/chancellor">https://www.bundestag.de/en/parliament/function/chancellor</a></li>
<li>U.S. House of Representatives · The House Explained — <a href="https://www.house.gov/the-house-explained">https://www.house.gov/the-house-explained</a></li>
<li>Japan House of Councillors · The Constitution of Japan — <a href="https://www.sangiin.go.jp/eng/law/tcoj/index.htm">https://www.sangiin.go.jp/eng/law/tcoj/index.htm</a></li>
<li>Japan House of Councillors · Greetings from the President — <a href="https://www.sangiin.go.jp/eng/guide/index.htm">https://www.sangiin.go.jp/eng/guide/index.htm</a></li>
<li>UN DESA · E-Government Survey knowledge base (maintenance page) — <a href="https://publicadministration.un.org/egovkb/en-us/">https://publicadministration.un.org/egovkb/en-us/</a></li>
</ol>
<h4>Industry institutions / think tanks (P2)</h4>
<ol>
<li>V-Dem Institute · The V-Dem Dataset — <a href="https://www.v-dem.net/data/the-v-dem-dataset/">https://www.v-dem.net/data/the-v-dem-dataset/</a></li>
<li>V-Dem Institute · Democracy Reports — <a href="https://www.v-dem.net/publications/democracy-reports">https://www.v-dem.net/publications/democracy-reports</a></li>
<li>V-Dem Institute · Press Release 2026-03-17 — <a href="https://www.v-dem.net/news/press-release-democratic-backsliding-reaches-western-democracies-with-us-decline-unprecedented/">https://www.v-dem.net/news/press-release-democratic-backsliding-reaches-western-democracies-with-us-decline-unprecedented/</a></li>
<li>International IDEA · Global State of Democracy Initiative — <a href="https://www.idea.int/gsod/">https://www.idea.int/gsod/</a></li>
<li>International IDEA · GSoD Indices — <a href="https://www.idea.int/democracytracker/gsod-indices">https://www.idea.int/democracytracker/gsod-indices</a></li>
</ol>

<div class="disc">
  <strong>Boundary of conclusions and version governance</strong>: this report provides only framework explanations and verifiable information; it does not constitute a political position, legal advice or electoral advice, makes no election predictions and cites no anonymous sources. Version v1.0 (fixed for the first baseline after rebuild); verification / convergence runs do not bump the version number, only labeling "reading time of this issue". Signal thresholds and red lines are pre-calibrated (ex-ante), with the first interim backtest in 2027-06. Data cutoff 2026-12; source grading and the unverified list appear in Section 8.
</div>
