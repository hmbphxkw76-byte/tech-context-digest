# Cross-Research-Line Decision Hub · Baseline Report (December 2026)
### 跨研究线决策仪表盘 — 2026 年 12 月 · 基线 · v1.0

<div class="hero-panel">
  <div class="meta-grid">
    <div class="meta-item"><b>Business line</b>: content/economy/insight (category=insight, region omitted, synthesis layer)</div>
    <div class="meta-item"><b>Report type</b>: decision-dashboard · baseline (first issue after rebuild)</div>
    <div class="meta-item"><b>Period</b>: 2026-12 (baseline) | <b>Version</b>: v1.0 (bumped only on core-fact corrections)</div>
    <div class="meta-item"><b>Reading date</b>: 2026-12-28 | <b>Cadence</b>: quarterly (event-triggered refreshes allowed)</div>
    <div class="meta-item"><b>Source strategy</b>: synthesis_only (synthesis layer with no external sources: no external URLs; traceability via [FC-…] fact cards and in-repo pointers)</div>
    <div class="meta-item"><b>Comparison base</b>: 2026-11 baseline (content/economy/insight/reports/2026-11_baseline_report.html)</div>
    <div class="meta-item"><b>Decision cards</b>: 7 (across 6 research lines) | <b>Blind spots</b>: 15 (closed 1 / open 12 / in_progress 2)</div>
    <div class="meta-item"><b>Threshold status</b>: pre-calibrated (ex-ante); first interim backtest 2027-06</div>
    <div class="meta-item"><b>Decision card ledger</b>: data/processed/economy/insight/decision_cards.json</div>
    <div class="meta-item"><b>Scenario slices</b>: data/processed/economy/insight/scenario_slices.md</div>
    <div class="meta-item"><b>Source language policy</b>: sources in English only; no new external collection on this line</div>
    <div class="meta-item"><b>Impact tier</b>: impact_tier = high (investment and employment are both primary scenarios)</div>
  </div>
</div>

<div class="nav-url"><span class="nav-url-label">Index</span> content/economy/insight (in-repo path, no external link) · <a href="../2026-12_baseline_report.html">中文版本</a></div>

<div class="disc">
  <strong>Impact disclosure (mandatory for high-impact business lines):</strong>
  <ul>
    <li><b>Confidence intervals:</b> key figures are expressed as ranges with assumption IDs (see "assumption product" annotations in the body); definitive point values are prohibited.</li>
    <li><b>Timeliness statement:</b> reading date 2026-12-28; the latest upstream reading date is 2026-12-01 (see Section 9).</li>
    <li><b>Disclaimer:</b> this report is an information compilation and does not constitute investment or legal advice, nor is it a basis for employment, visa, or property decisions.</li>
    <li><b>Not professional advice:</b> consult licensed professionals for major decisions.</li>
  </ul>
</div>

## 1. Decision Summary

<div class="delta-strip">
  <div class="d add"><div class="n">7 items</div><div class="l">New this issue (1 new decision card DC-INT-VISA-01 + 6 newly registered upstream facts: K01 November monthly average / BEA Q3 GDP second estimate / hawkish Fed October minutes / OWASP GenAI LLM Top 10 (2026) / MITRE ATLAS counts / FedAI strategy approval)</div></div>
  <div class="d fix"><div class="n">3 items</div><div class="l">Corrected (① US 2026Q3 GDP +3.4%→+4.3%; ② K01 reading basis and threshold distance 4.394390%/10.56bp→4.357426%/14.26bp; ③ DC-AI-TRD-01 evidence re-anchoring: the former weekly line was withdrawn and poisoning-ASR figures are no longer cited as verified)</div></div>
  <div class="d same"><div class="n">6 cards</div><div class="l">Unchanged (conclusions of DC-ECO-APT-01 / DC-ECO-TRD-01 / DC-AI-SEC-01 / DC-AI-IND-01 / DC-AI-CI-01 / DC-AI-TRD-01 carry over; reading updates listed under corrections)</div></div>
  <div class="d hyp"><div class="n">1/15</div><div class="l">Assumption verification progress (numerator = blind spots closed 1; denominator = total blind spots 15 = open 12 + in_progress 2)</div></div>
</div>

<ol class="tight">
  <li><b>The Dubai apartment market is in a "high-level stagnation → supply-delayed rebalancing" phase and the signal structure has not flipped; financing costs at warning-red (K01 14.26bp from the hard red line) are the primary marginal constraint.</b> (DC-ECO-APT-01, evidence strength Medium, requires supplementary P0 information on employment / income / vacancy / completions before a decision)<span class="lvl lvl-partial">Partially verified</span></li>
  <li><b>The global macroeconomy is in an "overheating–stagflation transition zone": core CPI rose +0.3% month-on-month for the third consecutive month, Q3 GDP was revised up to +4.3%, and major central banks have turned collectively hawkish.</b> (DC-ECO-TRD-01, evidence strength Medium, requires supplementary PMI / wage growth / term spread information before a decision)<span class="lvl lvl-partial">Partially verified</span></li>
  <li><b>AI cybersecurity employment is a seller's market with talent supply the tightest constraint; long-term residence splits into Golden / Green / Blue tracks with differentiated thresholds, all renewable permits.</b> (DC-AI-SEC-01 Medium / DC-INT-VISA-01 Strong, the latter directly actionable)<span class="lvl lvl-verified">Verified</span></li>
  <li><b>The AI security attack surface continues to expand: OWASP GenAI LLM Top 10 (2026) promotions and new entries plus MITRE ATLAS growing to 235 techniques make red teaming and Agent security the technical mainline.</b> (DC-AI-TRD-01, evidence strength Medium, requires upstream re-anchoring before a decision)<span class="lvl lvl-verified">Verified</span></li>
  <li><b>Sufficiency distribution: 3 cards directly actionable / 4 requiring supplementary information; 15 blind spots (1 closed), with the four P0 categories (employment / income / vacancy / completions) due 2027-03.</b> (decision_cards.json and the last readable blind-spot ledger version; reading date 2026-12-28)<span class="lvl lvl-partial">Partially verified</span></li>
</ol>

<div class="note">Basis note: this section cites only "verified + partially verified" material; market-sizing figures (e.g. market size USD 3.3bn / USD 820m→1.51bn / USD 3.4bn) are <b>multi-basis assumption products</b> and are excluded from summary point values. Threshold calibration has its first interim backtest in 2027-06; all signal lamps are <span class="lvl lvl-assumption">pre-calibrated (ex-ante)</span>. This is a synthesis_only layer: no external URLs appear, and every figure traces to [FC-…] fact cards or in-repo ledger pointers.</div>

## 2. Decision Card Master Table

<p>Single source of truth for decision cards: <code>data/processed/economy/insight/decision_cards.json</code> (schema_version 1.1, reading date 2026-12-28). Evidence strength: Strong = all key facts verified and dual-source; Medium = main body verified with some partial items; Weak = supported by inference / assumptions. Confidence takes the lowest interval corresponding to the supporting verification coverage.</p>

<div class="tblwrap">
<table class="fixed">
  <thead>
    <tr>
      <th style="width:118px">ID</th>
      <th style="width:150px">Research line</th>
      <th style="width:230px">Conclusion</th>
      <th style="width:56px">Evidence</th>
      <th style="width:52px">Conf.</th>
      <th style="width:200px">Trigger</th>
      <th style="width:200px">Counter evidence</th>
      <th style="width:130px">Sufficiency</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td>DC-ECO-APT-01</td><td>content/economy/dubai/apartment</td>
      <td>High-level stagnation → supply-delayed rebalancing; signal structure not flipped; financing costs at warning-red (K01 14.26bp from the hard red line) are the primary marginal constraint.</td>
      <td>Medium</td><td>0.55</td>
      <td>K01 breaks 4.50% (confirmed only on two consecutive monthly averages; current 4.357426%, 14.26bp away); K07 price YoY &lt;−5% for 3 consecutive months (2 so far)</td>
      <td>Transaction volume −38% has base/composition effects; new launches ≈50,000 units 9M (−64%) support prices; single-day breaches do not count toward monthly confirmation.</td>
      <td>Needs the four P0 categories before a decision</td>
    </tr>
    <tr>
      <td>DC-ECO-TRD-01</td><td>content/economy/trends</td>
      <td>Global macro in an "overheating–stagflation transition zone"; core CPI +0.3% MoM for 3 months, Q3 GDP revised to +4.3%, central banks collectively hawkish.</td>
      <td>Medium</td><td>0.55</td>
      <td>Core CPI MoM ≥0.3% for 3 consecutive months (met); 12-08/09 FOMC hike landing; euro HICP &gt;4.0%</td>
      <td>Growth still positive (Q3 GDP annualized +4.3%); energy shock receding (Brent from 110+ to ≈USD 90.7 within the month).</td>
      <td>Needs PMI / wages / term spread</td>
    </tr>
    <tr>
      <td>DC-AI-SEC-01</td><td>content/tech/ai-security/dubai</td>
      <td>AI cybersecurity employment is a seller's market; AI security is the structural incremental mainline; talent supply is the tightest constraint.</td>
      <td>Medium</td><td>0.55</td>
      <td>87% of firms struggle to hire; filling cycle 3–6 months; AI is the most scarce skill at 41%</td>
      <td>Emiratisation quotas affect private hiring; L1 SOC may be squeezed by AI automation (demand shifts up); AI certificates are not yet hard requirements.</td>
      <td>Directly actionable</td>
    </tr>
    <tr>
      <td>DC-AI-IND-01</td><td>content/tech/ai-security/industry-research/dubai</td>
      <td>Sovereign AI infrastructure + mandatory compliance + nationalized threats drive the market; delivery is dominated by managed security services and sovereign cloud security; FedAI / Mira upgrade the policy pole.</td>
      <td>Medium</td><td>0.55</td>
      <td>ISR v3.1 mandatory (13 control domains); Stargate UAE first 200MW (under construction); FedAI 50% of government operations agent-enabled in two years</td>
      <td>Market-size bases differ widely (USD 820m vs 3.4bn); no verifiable share figures, concentration unknown; G42 does not disclose cyber revenue share.</td>
      <td>Needs share / value-chain data</td>
    </tr>
    <tr>
      <td>DC-AI-CI-01</td><td>content/tech/ai-security/competitive-intelligence/dubai</td>
      <td>The model layer is highly concentrated (Anthropic + OpenAI = 86% of enterprise LLM API spend) and transmits to local delivery via APIs and product capability; Mythos 5.2 is tier-gated.</td>
      <td>Medium</td><td>0.55</td>
      <td>Menlo share estimate 86%; enterprise AI deployment spend 5.4x; Mythos 5.2 open only to vetted programs</td>
      <td>Open-source models provide an alternative path; IPO pricing relay value pending original filing (S-049); single-provider share estimate.</td>
      <td>Needs local model selection and cost structure</td>
    </tr>
    <tr>
      <td>DC-AI-TRD-01</td><td>content/tech/ai-security/dubai (attack-surface / red-team section; former weekly line withdrawn)</td>
      <td>Attack surface keeps expanding: OWASP GenAI LLM Top 10 (2026) promotions/new entries and MITRE ATLAS growing to 235 techniques; red teaming and Agent security are the technical mainline.</td>
      <td>Medium</td><td>0.55</td>
      <td>OWASP promotions / new entries; ATLAS expansion; Agent tool-chain and supply-chain attack surface spreading</td>
      <td>Framework enumeration without regional frequency statistics; the former weekly line's poisoning-ASR figures no longer have an in-repo anchor and are not cited as verified.</td>
      <td>Needs upstream re-anchoring and first-party reproduction records</td>
    </tr>
    <tr>
      <td>DC-INT-VISA-01</td><td>content/international/immigration/dubai</td>
      <td>Long-term residence splits into Golden / Green / Blue tracks with differentiated thresholds; all are renewable permits and there is no federal PR category.</td>
      <td>Strong</td><td>0.80</td>
      <td>ICP threshold matrix (verified); no UAE "permanent residence" category (terminology boundary)</td>
      <td>u.ae vs ICP duration conflict unresolved (U-01); processing time and fees not published (U-03).</td>
      <td>Directly actionable</td>
    </tr>
  </tbody>
</table>
</div>

<div class="note gap">Evidence-chain changes: the upstream pointers of DC-AI-SEC-01 / DC-AI-IND-01 / DC-AI-CI-01 were moved from legacy paths (e.g. <code>content/tech/security/dubai</code>) to the current directories; the upstream weekly line of DC-AI-TRD-01 (<code>content/tech/ai-security/weekly-roundup</code>) was withdrawn during the tech monthly conversion (see the change note in <code>engine/tools/layout.json</code>), and its attack-surface conclusion is now carried by the OWASP / MITRE sections of the <code>content/tech/ai-security/dubai</code> monthly with a re-anchoring requirement flagged.</div>

## 3. Evidence Strength and Counter-Evidence

<div class="decision-card">
  <div class="dc-head"><span class="dc-title">DC-ECO-APT-01 · Dubai Apartments</span><span class="ev-mid">Evidence: Medium</span><span class="suff need">Needs the four P0 categories before a decision</span></div>
  <div class="dc-grid">
    <div><span class="k">Conclusion:</span> high-level stagnation → supply-delayed rebalancing; signal structure not flipped; financing costs at warning-red (K01 14.26bp from the hard red line).</div>
    <div><span class="k">Confidence:</span> 0.55 (medium)</div>
    <div><span class="k">Evidence:</span> K01 3M EIBOR November monthly average 4.357426% (21 fixing days), 14.26bp from the 4.50% hard red line and 0.74bp past warning-red <span class="fact-ref">[FC-APT-004]</span>; PIX© 203.7 (2026-10, −5.5% YoY, second consecutive negative month) <span class="fact-ref">[FC-APT-003]</span>; median transaction price AED 1,659/sqft (−5.5% YoY) <span class="fact-ref">[FC-APT-002]</span>.</div>
    <div><span class="k">Counter evidence:</span> transaction volume −38% has base/composition effects; new launches ≈50,000 units 9M (−64%) support prices; the 11-24 single-day print of 4.512970% breached but is excluded from monthly confirmation.</div>
    <div><span class="k">Conflicting readings:</span> prices (negative YoY) and supply (sharp contraction) point in opposite directions; presented side by side, not merged; monthly-average and single-day extreme bases are kept separate.</div>
  </div>
</div>

<div class="decision-card">
  <div class="dc-head"><span class="dc-title">DC-ECO-TRD-01 · Global Macro Trends</span><span class="ev-mid">Evidence: Medium</span><span class="suff need">Needs PMI / wages / term spread</span></div>
  <div class="dc-grid">
    <div><span class="k">Conclusion:</span> global macro in an "overheating–stagflation transition zone"; central banks collectively hawkish, reflation entrenching.</div>
    <div><span class="k">Confidence:</span> 0.55 (medium)</div>
    <div><span class="k">Evidence:</span> US core CPI MoM +0.3% for the third consecutive month (October, BLS); 2026Q3 GDP second estimate +4.3% (BEA); Fed held 3.75–4.00% (10–2 vote) with hawkish October minutes; euro HICP +4.0% (Eurostat); BoE raised to 4.00%.</div>
    <div><span class="k">Counter evidence:</span> US Q3 GDP annualized +4.3% remains positive, no recession; Brent fell from 110+ to ≈USD 90.7 within the month as the energy shock recedes.</div>
    <div><span class="k">Conflicting readings:</span> the "stagflation" label coexists with positive growth, so it is marked a transition zone rather than an end state; CPI YoY is missing because of the absent base period and must be quoted on a MoM basis with that caveat.</div>
  </div>
</div>

<div class="decision-card">
  <div class="dc-head"><span class="dc-title">DC-AI-SEC-01 · AI Cybersecurity Employment</span><span class="ev-mid">Evidence: Medium</span><span class="suff ok">Directly actionable</span></div>
  <div class="dc-grid">
    <div><span class="k">Conclusion:</span> AI cybersecurity employment is a seller's market; AI security is the structural incremental mainline; talent supply is the tightest constraint.</div>
    <div><span class="k">Confidence:</span> 0.55 (medium)</div>
    <div><span class="k">Evidence:</span> 87% hiring difficulty, 3–6 month filling cycle, AI the most scarce skill at 41% <span class="fact-ref">[FC-SEC-005]</span> <span class="fact-ref">[FC-SEC-004]</span>; senior AI security engineer AED 55,000–75,000/month <span class="fact-ref">[FC-SEC-006]</span>; Golden Visa basic-salary threshold ≥AED 30,000 <span class="fact-ref">[FC-SEC-007]</span>.</div>
    <div><span class="k">Counter evidence:</span> Emiratisation quotas affect private hiring; Gartner expects AI to automate parts of L1 SOC work by 2028, shifting demand up the value chain; no sampled job lists an AI certificate as a hard requirement <span class="fact-ref">[FC-SEC-012]</span>.</div>
    <div><span class="k">Search scope:</span> Mordor / ISC2 / recruitment sampling (2025–2026) plus ICP clause pages; no official unemployment series for cross-check.</div>
  </div>
</div>

<div class="decision-card">
  <div class="dc-head"><span class="dc-title">DC-AI-IND-01 · AI Cybersecurity Industry</span><span class="ev-mid">Evidence: Medium</span><span class="suff need">Needs share / value-chain distribution</span></div>
  <div class="dc-grid">
    <div><span class="k">Conclusion:</span> sovereign AI infrastructure + mandatory compliance + nationalized threats drive the market; delivery is dominated by managed security services and sovereign cloud security; FedAI / Mira upgrade the policy pole into platform-led pull <span class="fact-ref">[FC-IND-001]</span>.</div>
    <div><span class="k">Confidence:</span> 0.55 (medium)</div>
    <div><span class="k">Evidence:</span> ISR v3.1 (13 control domains) mandatory <span class="fact-ref">[FC-SEC-009]</span> <span class="fact-ref">[FC-CI-005]</span>; Stargate UAE first 200MW planned for 2026 (under construction) <span class="fact-ref">[FC-SEC-010]</span>; FedAI 50% of government operations agent-enabled in two years <span class="fact-ref">[FC-CI-010]</span>.</div>
    <div><span class="k">Counter evidence:</span> market-size bases differ widely (USD 820m vs 3.4bn) <span class="fact-ref">[FC-SEC-003]</span> <span class="fact-ref">[FC-IND-006]</span>; no verifiable share figures, concentration unknown <span class="fact-ref">[FC-IND-008]</span>; G42 does not disclose cyber revenue share.</div>
    <div><span class="k">Conflicting readings:</span> scale bases are listed side by side (end-user spend vs total revenue including services), not merged; "50% agent-enabled" is a plan value and is not mixed with actuals.</div>
  </div>
</div>

<div class="decision-card">
  <div class="dc-head"><span class="dc-title">DC-AI-CI-01 · Competitive Intelligence</span><span class="ev-mid">Evidence: Medium</span><span class="suff need">Needs local model selection and cost structure</span></div>
  <div class="dc-grid">
    <div><span class="k">Conclusion:</span> the model layer is highly concentrated (Anthropic + OpenAI = 86% of enterprise LLM API spend) and transmits to local delivery; Mythos 5.2 tier-gating affects availability of cyber capability <span class="fact-ref">[FC-CI-001]</span> <span class="fact-ref">[FC-CI-007]</span>.</div>
    <div><span class="k">Confidence:</span> 0.55 (medium)</div>
    <div><span class="k">Evidence:</span> Menlo 2026-11 share estimate (55% + 31% = 86%) <span class="fact-ref">[FC-CI-001]</span>; enterprise AI deployment spend 5.4x (USD 33bn → USD 176.8bn) <span class="fact-ref">[FC-CI-002]</span>.</div>
    <div><span class="k">Counter evidence:</span> Mythos 5.2 tier-gating may restrict availability of cyber capability <span class="fact-ref">[FC-CI-007]</span>; the relayed Anthropic IPO price (USD 83) awaits the original filing (S-049); open-source models offer an alternative path.</div>
    <div><span class="k">Search scope:</span> Menlo Ventures 2026-11 report + vendor announcements + SEC S-1 (pending); single-provider share estimate without a second source.</div>
  </div>
</div>

<div class="decision-card">
  <div class="dc-head"><span class="dc-title">DC-AI-TRD-01 · AI Security Red Team (evidence re-anchored)</span><span class="ev-mid">Evidence: Medium</span><span class="suff need">Needs upstream re-anchoring and first-party reproduction records</span></div>
  <div class="dc-grid">
    <div><span class="k">Conclusion:</span> the attack surface keeps expanding: OWASP GenAI LLM Top 10 (2026) promotions/new entries and MITRE ATLAS growing to 235 techniques; red teaming and Agent security are the technical mainline.</div>
    <div><span class="k">Confidence:</span> 0.55 (medium)</div>
    <div><span class="k">Evidence:</span> OWASP GenAI LLM Top 10 (2026-08-04): Excessive Agency 6→3, Unbounded Consumption 10→6, new Hidden Context Exposure (8); MITRE ATLAS techniques 221→235, 85 case studies / 50 groups / 39 software (verified via <code>content/tech/ai-security/dubai/reports/2026-12_monthly.html</code> §2).</div>
    <div><span class="k">Counter evidence:</span> the list is a framework enumeration without regional frequency statistics; the former weekly line's poisoning ASR (78% / 94.8%→1.0%) no longer has an in-repo anchor and is not cited as verified.</div>
    <div><span class="k">Evidence-chain change:</span> the former upstream <code>content/tech/ai-security/weekly-roundup</code> was withdrawn (<code>engine/tools/layout.json</code>); this card's evidence strength was downgraded from Strong to Medium and the gap was added to the re-anchoring list.</div>
  </div>
</div>

<div class="decision-card">
  <div class="dc-head"><span class="dc-title">DC-INT-VISA-01 · Dubai Long-Term Residence Pathways</span><span class="ev-strong">Evidence: Strong</span><span class="suff ok">Directly actionable</span></div>
  <div class="dc-grid">
    <div><span class="k">Conclusion:</span> Golden / Green / Blue tracks with differentiated thresholds; all renewable permits, with no federal PR category.</div>
    <div><span class="k">Confidence:</span> 0.80 (high)</div>
    <div><span class="k">Evidence:</span> ICP Golden Residence Guide: specialist salary ≥AED 30,000/month, real-estate investor property value ≥AED 2,000,000; ICP Green Residence Guide: skilled worker ≥AED 15,000/month, freelancer ≥AED 360,000/year for the prior two years; ICP Blue Residence Guide: financial support ≥AED 1,000,000 / fully-owned capital ≥AED 2,000,000 (verified via <code>dubai_visa_ledger.md</code> §2 / §3).</div>
    <div><span class="k">Counter evidence:</span> u.ae vs ICP duration conflict unresolved (U-01: real estate / entrepreneur 5 vs 10 years); processing time and fees not published (U-03); no English authoritative source for Dubai-level implementation rules (U-05).</div>
    <div><span class="k">Search scope:</span> ICP / u.ae / GDRFA / MOCCAE official English pages (re-checked 2026-12-01) plus the ledger's unverified list U-01–U-06.</div>
  </div>
</div>

## 4. Trigger Conditions and Threshold Distance

<p>Threshold calibration has its first interim backtest in 2027-06 and a full backtest in 2027-12; all signal lamps are <span class="lvl lvl-assumption">pre-calibrated (ex-ante)</span>. Distance calculation: K01 4.500000% − 4.357426% = 14.26bp (self-computed on the ledger basis).</p>

<div class="tblwrap">
<table class="fixed">
  <thead>
    <tr>
      <th style="width:130px">ID</th>
      <th style="width:290px">Trigger condition</th>
      <th style="width:190px">Current reading</th>
      <th style="width:150px">Threshold distance</th>
      <th style="width:180px">Signal lamp</th>
    </tr>
  </thead>
  <tbody>
    <tr><td>DC-ECO-APT-01</td><td>K01 3M EIBOR breaks the 4.50% hard red line (confirmed on two consecutive monthly averages)</td><td>4.357426% (November monthly avg)</td><td>14.26bp (approaching)</td><td><span class="lamp y"></span>Yellow (ex-ante)</td></tr>
    <tr><td>DC-ECO-APT-01</td><td>K07 price YoY &lt;−5% for 3 consecutive months</td><td>2 consecutive months &lt;−5%</td><td>1 month short</td><td><span class="lamp y"></span>Yellow (ex-ante)</td></tr>
    <tr><td>DC-ECO-TRD-01</td><td>Core CPI MoM ≥0.3% for 3 consecutive months</td><td>3 consecutive months at +0.3%</td><td>Triggered</td><td><span class="lamp r"></span>Red (ex-ante)</td></tr>
    <tr><td>DC-ECO-TRD-01</td><td>Fed 12-08/09 rate hike lands</td><td>Market pricing pending verification</td><td>Not verifiable</td><td><span class="lamp k"></span>Grey (ex-ante)</td></tr>
    <tr><td>DC-AI-SEC-01</td><td>87% hiring difficulty / 3–6 month filling cycle / AI the most scarce skill at 41%</td><td>Met</td><td>Triggered</td><td><span class="lamp r"></span>Red (ex-ante)</td></tr>
    <tr><td>DC-AI-IND-01</td><td>ISR mandatory / Stargate 200MW / FedAI 50%</td><td>ISR applicable; 200MW under construction; FedAI approved</td><td>Partially triggered</td><td><span class="lamp y"></span>Yellow (ex-ante)</td></tr>
    <tr><td>DC-AI-CI-01</td><td>Menlo share 86% / enterprise AI deployment spend 5.4x</td><td>Met</td><td>Triggered</td><td><span class="lamp r"></span>Red (ex-ante)</td></tr>
    <tr><td>DC-AI-TRD-01</td><td>OWASP promotion / ATLAS expansion</td><td>Published</td><td>Triggered</td><td><span class="lamp r"></span>Red (ex-ante)</td></tr>
    <tr><td>DC-INT-VISA-01</td><td>Golden / Green threshold matrix (specialist 30,000 / skilled worker 15,000 AED per month)</td><td>Met</td><td>Triggered (entry thresholds clear)</td><td><span class="lamp g"></span>Green (ex-ante)</td></tr>
  </tbody>
</table>
</div>

<div class="note gap">Threshold distances are pre-calibrated (ex-ante) readings, not backtested trigger lines; historical thresholds and change logs live in the in-repo ledgers (this line's <code>threshold_calibration.py</code> is not yet in the repository and is listed as an open item).</div>

<h3>Transmission quantification (pre-calibrated ex-ante)</h3>
<p><span class="lvl lvl-assumption">Assumption</span> the interest-rate → rent → capitalisation transmission elasticity is taken as −0.25 (range −0.15 to −0.40, assumed) with a 6–9 month lag: starting from K01 3M EIBOR breaking 4.50%, the response of rents and capitalisation rates lags 6–9 months, so the DC-ECO-APT-01 trigger window is set to two consecutive monthly averages rather than a single month. The elasticity and lag are first-year mechanism assumptions, not backtested; until the first interim backtest in 2027-06 and full backtest in 2027-12, all signal lamps remain pre-calibrated (ex-ante).</p>

## 5. Information Sufficiency and Gap List

<div class="stat-strip">
  <div class="stat grn"><div class="n">3</div><div class="l">Directly actionable</div></div>
  <div class="stat yel"><div class="n">4</div><div class="l">Needs supplementary information</div></div>
  <div class="stat"><div class="n">7</div><div class="l">Total decision cards</div></div>
  <div class="stat pre"><div class="n">4</div><div class="l">P0 blind-spot categories</div></div>
  <div class="stat gry"><div class="n">15</div><div class="l">Total blind spots (1 closed)</div></div>
</div>

<div class="tblwrap">
<table class="fixed">
  <thead>
    <tr>
      <th style="width:140px">ID</th>
      <th style="width:190px">Sufficiency</th>
      <th style="width:300px">Missing information types</th>
      <th style="width:300px">Pointer</th>
    </tr>
  </thead>
  <tbody>
    <tr><td>DC-ECO-APT-01</td><td>Needs supplementary information</td><td>B02 employment / unemployment; B15 income / wages; B01 vacancy; B03 completion registrations</td><td>Blind-spot ledger P0 four categories (due 2027-03)</td></tr>
    <tr><td>DC-ECO-TRD-01</td><td>Needs supplementary information</td><td>PMI (gap G-01); wage growth; 3M / 6M / 1Y term spreads</td><td>trends ledger gaps / blind-spot ledger</td></tr>
    <tr><td>DC-AI-SEC-01</td><td>Directly actionable</td><td>—</td><td>—</td></tr>
    <tr><td>DC-AI-IND-01</td><td>Needs supplementary information</td><td>CR3 / CR5 shares; value-chain profit-pool distribution</td><td>Annual refresh (2027-02-28)</td></tr>
    <tr><td>DC-AI-CI-01</td><td>Needs supplementary information</td><td>Local enterprise model-selection distribution; model cost as share of delivery cost</td><td>Quarterly refresh record (2027-01-31)</td></tr>
    <tr><td>DC-AI-TRD-01</td><td>Needs supplementary information</td><td>Former weekly-line upstream sources (withdrawn); Microsoft poisoning-study paper / reproduction records</td><td>Re-anchoring list (2027-02-28)</td></tr>
    <tr><td>DC-INT-VISA-01</td><td>Directly actionable</td><td>Processing time and fees (U-03; affects timeline only)</td><td>Immigration ledger unverified list</td></tr>
  </tbody>
</table>
</div>

## 6. Action Protocol

<p>Actions follow the five-element protocol (trigger condition + threshold + responsible role + deadline + observable verification metric) in three priority tiers: immediate action / continuous watch / record only. Source: the actions field of each card in <code>decision_cards.json</code>.</p>

<h3>Immediate action</h3>

<div class="action-card immediate">
  <div class="a-head"><span class="prio immediate">Immediate action</span><span class="a-title">Maintain the six-part financing-cost monitoring set (DC-ECO-APT-01)</span></div>
  <div class="a-meta">
    <b>Trigger condition:</b> 3M EIBOR approaching the K01 hard red line.<br>
    <b>Threshold:</b> 3M EIBOR within ≤25bp of the K01 hard red line (currently 14.26bp).<br>
    <b>Role:</b> research lead.<br>
    <b>Deadline:</b> 2027-01-31.<br>
    <b>Verification metric:</b> K01 threshold distance (bp; improvement = widening).
  </div>
</div>

<div class="action-card immediate">
  <div class="a-head"><span class="prio immediate">Immediate action</span><span class="a-title">Lock the target to the Golden Visa threshold (DC-AI-SEC-01)</span></div>
  <div class="a-meta">
    <b>Trigger condition:</b> seller's-market structure in AI cybersecurity employment persists.<br>
    <b>Threshold:</b> basic monthly salary ≥AED 30,000.<br>
    <b>Role:</b> research lead.<br>
    <b>Deadline:</b> 2027-01-31.<br>
    <b>Verification metric:</b> offer basic salary (AED / month).
  </div>
</div>

<div class="action-card immediate">
  <div class="a-head"><span class="prio immediate">Immediate action</span><span class="a-title">Add the 2026 OWASP promotions to the RedTeam_AI test set (DC-AI-TRD-01)</span></div>
  <div class="a-meta">
    <b>Trigger condition:</b> OWASP GenAI LLM Top 10 (2026) promotions / new entries verified via the upstream monthly.<br>
    <b>Threshold:</b> complete ≥1 reproduction round (≥3 cases) before 2027-01-31.<br>
    <b>Role:</b> model owner.<br>
    <b>Deadline:</b> 2027-01-31.<br>
    <b>Verification metric:</b> PyRIT / garak case count and reproduction records.
  </div>
</div>

<div class="action-card immediate">
  <div class="a-head"><span class="prio immediate">Immediate action</span><span class="a-title">Lock the primary pathway on the Golden / Green threshold matrix (DC-INT-VISA-01)</span></div>
  <div class="a-meta">
    <b>Trigger condition:</b> long-term residence pathway choice (specialist / skilled worker).<br>
    <b>Threshold:</b> basic monthly salary ≥AED 30,000 (Golden) or ≥AED 15,000 (Green).<br>
    <b>Role:</b> research lead.<br>
    <b>Deadline:</b> 2027-01-31.<br>
    <b>Verification metric:</b> offer basic salary and occupation level (MOHRE 1–3).
  </div>
</div>

<h3>Continuous watch</h3>

<div class="action-card watch">
  <div class="a-head"><span class="prio watch">Continuous watch</span><span class="a-title">Close P0 blind spots through data acquisition (DC-ECO-APT-01)</span></div>
  <div class="a-meta">
    <b>Trigger condition:</b> P0 four-category responsibility window expires.<br>
    <b>Threshold:</b> monthly (by the 5th of the following month), ≥1 blind spot closed.<br>
    <b>Role:</b> data acquisition.<br>
    <b>Deadline:</b> 2027-03-31.<br>
    <b>Verification metric:</b> blind-spot ledger closed count (expected ≥1).
  </div>
</div>

<div class="action-card watch">
  <div class="a-head"><span class="prio watch">Continuous watch</span><span class="a-title">Rolling update of the weekly s2.0 cycle-positioning section (DC-ECO-TRD-01)</span></div>
  <div class="a-meta">
    <b>Trigger condition:</b> each weekly release.<br>
    <b>Threshold:</b> 1 issue per week (within 3 days of the data cut-off).<br>
    <b>Role:</b> research lead.<br>
    <b>Deadline:</b> 2027-01-31.<br>
    <b>Verification metric:</b> cycle_clock phase call (four phases + transition zone).
  </div>
</div>

<div class="action-card watch">
  <div class="a-head"><span class="prio watch">Continuous watch</span><span class="a-title">Track and file the 12-08/09 FOMC statement and SEP (DC-ECO-TRD-01)</span></div>
  <div class="a-meta">
    <b>Trigger condition:</b> FOMC meeting.<br>
    <b>Threshold:</b> update the rate-path ledger within 3 days of the meeting.<br>
    <b>Role:</b> data acquisition.<br>
    <b>Deadline:</b> 2027-01-15.<br>
    <b>Verification metric:</b> K04 federal funds target ceiling and dot plot.
  </div>
</div>

<div class="action-card watch">
  <div class="a-head"><span class="prio watch">Continuous watch</span><span class="a-title">Track the ICP final confirmation of the 2026 Abu Dhabi Golden Visa circular (DC-AI-SEC-01)</span></div>
  <div class="a-meta">
    <b>Trigger condition:</b> ICP page update.<br>
    <b>Threshold:</b> obtain the official English clause page before 2027-01-31.<br>
    <b>Role:</b> data acquisition.<br>
    <b>Deadline:</b> 2027-01-31.<br>
    <b>Verification metric:</b> icp.gov.ae clause page (official English).
  </div>
</div>

<div class="action-card watch">
  <div class="a-head"><span class="prio watch">Continuous watch</span><span class="a-title">Add share and value-chain data at the annual refresh (DC-AI-IND-01)</span></div>
  <div class="a-meta">
    <b>Trigger condition:</b> annual refresh window opens.<br>
    <b>Threshold:</b> complete the annual refresh before 2027-02-28.<br>
    <b>Role:</b> data acquisition.<br>
    <b>Deadline:</b> 2027-02-28.<br>
    <b>Verification metric:</b> financial statements / Menlo / Gartner share series.
  </div>
</div>

<div class="action-card watch">
  <div class="a-head"><span class="prio watch">Continuous watch</span><span class="a-title">Re-anchor the attack-surface conclusions of the withdrawn weekly line (DC-AI-TRD-01)</span></div>
  <div class="a-meta">
    <b>Trigger condition:</b> the former weekly line's evidence chain is broken.<br>
    <b>Threshold:</b> obtain a first-party source or an explicit downgrade label before 2027-02-28.<br>
    <b>Role:</b> data acquisition.<br>
    <b>Deadline:</b> 2027-02-28.<br>
    <b>Verification metric:</b> first-party paper / official repository link.
  </div>
</div>

<div class="action-card watch">
  <div class="a-head"><span class="prio watch">Continuous watch</span><span class="a-title">Review the U-01 duration conflict and U-04 Dubai applicability (DC-INT-VISA-01)</span></div>
  <div class="a-meta">
    <b>Trigger condition:</b> ICP / GDRFA page update.<br>
    <b>Threshold:</b> obtain an aligned ICP / GDRFA page before 2027-02-28.<br>
    <b>Role:</b> data acquisition.<br>
    <b>Deadline:</b> 2027-02-28.<br>
    <b>Verification metric:</b> icp.gov.ae / gdrfad.gov.ae clause pages.
  </div>
</div>

<h3>Record only</h3>

<div class="action-card archive">
  <div class="a-head"><span class="prio archive">Record only</span><span class="a-title">Log model-layer concentration and tier-gating developments (DC-AI-CI-01)</span></div>
  <div class="a-meta">
    <b>Trigger condition:</b> quarterly refresh.<br>
    <b>Threshold:</b> complete the quarterly refresh before 2027-01-31.<br>
    <b>Role:</b> research lead.<br>
    <b>Deadline:</b> 2027-01-31.<br>
    <b>Verification metric:</b> Menlo / vendor announcements / SEC S-1 original filing.
  </div>
</div>

## 7. Scenario Slices

<p>Single source of truth for slices: <code>data/processed/economy/insight/scenario_slices.md</code> (reading date 2026-12-28). Each scenario outputs only what that scenario needs; shared facts use <span class="fact-ref">[FC-…]</span> and ledger pointers.</p>

<div class="slice">
  <div class="slice-head">Scenario 1: Investment decision (primary) | Question: enter / invest / hold?</div>
  <table class="fixed">
    <thead>
      <tr><th style="width:18%">Item</th><th style="width:82%">Content</th></tr>
    </thead>
    <tbody>
      <tr><td>Conclusion</td><td>"High-level stagnation → supply-delayed rebalancing"; signal structure not flipped; financing costs at warning-red (DC-ECO-APT-01)</td></tr>
      <tr><td>Evidence strength</td><td>Medium (partially verified)</td></tr>
      <tr><td>Trigger condition</td><td>K01 3M EIBOR breaks 4.50% (two consecutive monthly averages; currently 4.357426%, 14.26bp away); K07 price YoY &lt;−5% for 3 consecutive months (2 so far)</td></tr>
      <tr><td>Counter evidence</td><td>Volume −38% has base/composition effects; new launches ≈50,000 units 9M (−64%) support prices; single-day breaches excluded from confirmation</td></tr>
      <tr><td>Valuation anchor</td><td>cap rate / DCF ranges from <code>valuation.py</code>; multi-scenario losses from <code>monte_carlo.py</code> (<code>stress_test.py</code> not implemented, listed as a gap); Fed path is exogenous (three discount-rate assumptions)</td></tr>
      <tr><td>Tail loss</td><td><code>monte_carlo.py</code> multi-scenario ranges (oil breakout / Hormuz closure / capital outflow / LTV tightening / handover collapse; parameters assumed and labelled "assumption product")</td></tr>
      <tr><td>Sufficiency</td><td>Needs the four P0 categories (employment / income / vacancy / completions) before a decision</td></tr>
      <tr><td>Immediate action</td><td>Maintain the six-part financing-cost monitoring set (role: research lead; deadline 2027-01-31; threshold ≤25bp)</td></tr>
    </tbody>
  </table>
</div>

<div class="slice">
  <div class="slice-head">Scenario 2: Employment decision (primary) | Question: can I go, and how?</div>
  <table class="fixed">
    <thead>
      <tr><th style="width:18%">Item</th><th style="width:82%">Content</th></tr>
    </thead>
    <tbody>
      <tr><td>Conclusion</td><td>AI cybersecurity employment is a seller's market and AI security is the structural incremental mainline (DC-AI-SEC-01); long-term residence pathways have differentiated thresholds and are all renewable (DC-INT-VISA-01)</td></tr>
      <tr><td>Evidence strength</td><td>Medium (employment) / Strong (visa thresholds)</td></tr>
      <tr><td>Trigger condition</td><td>87% hiring difficulty; 3–6 month filling cycle; AI the most scarce skill at 41% <span class="fact-ref">[FC-SEC-005]</span>; Golden specialist ≥AED 30,000/month, Green skilled worker ≥AED 15,000/month</td></tr>
      <tr><td>Counter evidence</td><td>Emiratisation quotas affect private hiring; L1 SOC may be squeezed by AI automation (demand shifts up); certificates are not yet hard requirements</td></tr>
      <tr><td>Key thresholds</td><td>Golden Visa basic salary ≥AED 30,000 <span class="fact-ref">[FC-SEC-007]</span>; Green ≥AED 15,000/month and freelancer ≥AED 360,000/year; Blue financial support ≥AED 1,000,000 / capital ≥AED 2,000,000 (DC-INT-VISA-01); no federal PR category</td></tr>
      <tr><td>Salary anchor</td><td>Senior AI security engineer AED 55,000–75,000/month (recruitment sample, partially verified) <span class="fact-ref">[FC-SEC-006]</span></td></tr>
      <tr><td>Sufficiency</td><td>Directly actionable (pathway and thresholds); timeline decisions need processing time and fees (U-03)</td></tr>
      <tr><td>Immediate action</td><td>Lock the primary pathway on the Golden / Green matrix (role: research lead; deadline 2027-01-31; verification: offer basic salary + MOHRE occupation level)</td></tr>
    </tbody>
  </table>
</div>

<div class="slice">
  <div class="slice-head">Scenario 3: Policy making (primary) | Question: policy implications and compliance response</div>
  <table class="fixed">
    <thead>
      <tr><th style="width:18%">Item</th><th style="width:82%">Content</th></tr>
    </thead>
    <tbody>
      <tr><td>Conclusion</td><td>Mandatory compliance forms the institutional base of the local market and compliance capability acts as an access amplifier; agentic government upgrades the policy pole into platform-led pull (DC-AI-CI-01 / DC-AI-IND-01)</td></tr>
      <tr><td>Evidence strength</td><td>Medium (partially verified)</td></tr>
      <tr><td>Trigger condition</td><td>ISR v3.1 (13 control domains) mandatory <span class="fact-ref">[FC-SEC-009]</span>; NCAP restricts uncertified MSSPs <span class="fact-ref">[FC-CI-005]</span>; FedAI 50% of government operations agent-enabled in two years <span class="fact-ref">[FC-CI-010]</span></td></tr>
      <tr><td>Counter evidence</td><td>Policy-text verification rate 1/5 (G05 verified; G01–G04 lack official clause pages), so multipliers cannot be estimated; u.ae vs ICP duration conflict unresolved (U-01)</td></tr>
      <tr><td>Policy multiplier</td><td><code>policy_multiplier.py</code>: unverified policies yield only reference_range, never numeric multipliers (of G01–G05 only G05 supports a rule-type statement)</td></tr>
      <tr><td>Affected-party matrix</td><td>DESC ISR applies to government entities and third parties handling government data; NCAP applies to MSSPs serving critical infrastructure; Blue Residence applies to environmental and sustainability contributors</td></tr>
      <tr><td>Sufficiency</td><td>Needs policy-text verification (G01–G04) and U-01 alignment before a decision</td></tr>
      <tr><td>Continuous watch</td><td>Recompute demand scenarios once official English clause pages / PDF hashes are obtained (role: data acquisition; deadline 2027-02-28)</td></tr>
    </tbody>
  </table>
</div>

## 8. Blind Spots and Closure Progress

<p>Blind-spot ledger: <code>engine/report-audits/blind-spot-ledger.md</code> (last readable version 2026-11-20, taken from repository history; the file is not currently in the tree, see the open item at the end of this section). Closure conditions (any one): ① official first-hand value plus dual-source confirmation; ② confirmation that no official series will ever exist and substitution with a high-frequency proxy (proxy and calibration recorded); ③ proof of no material impact on conclusions (sensitivity proof).</p>

<div class="stat-strip">
  <div class="stat gry"><div class="n">12</div><div class="l">open</div></div>
  <div class="stat yel"><div class="n">2</div><div class="l">in_progress (B02 / B05)</div></div>
  <div class="stat grn"><div class="n">1</div><div class="l">closed (B12)</div></div>
  <div class="stat hard"><div class="n">4</div><div class="l">P0 categories (B01 / B02 / B03 / B15)</div></div>
  <div class="stat"><div class="n">15</div><div class="l">Total blind spots (target ≤6 unclosed)</div></div>
</div>

<div class="tblwrap">
<table class="fixed">
  <thead>
    <tr>
      <th style="width:48px">ID</th>
      <th style="width:200px">Item</th>
      <th style="width:52px">Priority</th>
      <th style="width:170px">Impact</th>
      <th style="width:80px">Due</th>
      <th style="width:190px">Closure condition</th>
      <th style="width:96px">Status</th>
      <th style="width:96px">KPI</th>
    </tr>
  </thead>
  <tbody>
    <tr><td>B01</td><td>Official residential vacancy series</td><td>P0</td><td>Core intermediate variable of supply–rent transmission missing</td><td>2027-03</td><td>② proxy substitution (ValuStrat / REIDIN + DLD unit dataset self-built)</td><td>open</td><td>KPI-5</td></tr>
    <tr><td>B02</td><td>Employment / unemployment values</td><td>P0</td><td>Demand-side judgement lags (K13 grey)</td><td>2027-03</td><td>① dual-source entry after the 2026 labour force survey releases</td><td>in_progress</td><td>KPI-5 / KPI-2</td></tr>
    <tr><td>B03</td><td>Official Dubai completion registrations</td><td>P0</td><td>Supply delivery cannot be officially anchored</td><td>2027-03</td><td>② proxy substitution (DM completion certificates + three provider bases side by side)</td><td>open</td><td>KPI-5</td></tr>
    <tr><td>B04</td><td>DLD Smart Rental Index downloadable series</td><td>P1</td><td>Rent cycle cannot be officially anchored</td><td>2027-01</td><td>① obtain downloadable series; or ② proxy substitution</td><td>open</td><td>KPI-5</td></tr>
    <tr><td>B05</td><td>Visa thresholds / LTV / transfer fees / escrow statutes</td><td>P1</td><td>Policy not quantifiable (G01–G04)</td><td>2026-12</td><td>① official English clause page / PDF hash archived</td><td>in_progress</td><td>KPI-2 / KPI-5</td></tr>
    <tr><td>B06</td><td>FCSC official CPI / GDP English series URL</td><td>P1</td><td>Macro-basis verification</td><td>2027-01</td><td>① obtain the official series</td><td>open</td><td>KPI-5</td></tr>
    <tr><td>B07</td><td>2026-09 rate-hike effective date (3.65%→3.90%)</td><td>P1</td><td>Rate-path timing</td><td>2026-12</td><td>① CBUAE official page verification</td><td>open</td><td>KPI-2</td></tr>
    <tr><td>B08</td><td>Dubai population "≈4.8m" (2026-09)</td><td>P1</td><td>Demand denominator</td><td>2027-01</td><td>① DDSE official English page verification</td><td>open</td><td>KPI-5</td></tr>
    <tr><td>B09</td><td>Household count 858,000</td><td>P1</td><td>Per-household demand denominator</td><td>2027-01</td><td>① DSC official English page verification</td><td>open</td><td>KPI-5</td></tr>
    <tr><td>B10</td><td>Dubai 2026H1 GDP breakdown (AED473bn headline)</td><td>P2</td><td>Growth-structure judgement</td><td>2027-02</td><td>① obtain breakdown; or ② label the headline basis</td><td>open</td><td>KPI-5</td></tr>
    <tr><td>B11</td><td>UNCTAD WIR 2026 PDF direct link</td><td>P2</td><td>FDI long-run baseline auditability</td><td>2027-01</td><td>① official PDF direct link; or ② keep index-text verification record</td><td>open</td><td>KPI-5</td></tr>
    <tr><td>B12</td><td>Interest-rate term structure (3M / 6M / 1Y spreads)</td><td>P1</td><td>Financing conditions and recession expectations</td><td>2026-12</td><td>① CBUAE / daily fixing series entered</td><td>closed (2026-11-20)</td><td>KPI-5 / KPI-3</td></tr>
    <tr><td>B13</td><td>Credit structure (mortgage balance / NPL / LTV distribution)</td><td>P1</td><td>Leverage risk unmeasurable</td><td>2027-02</td><td>① CBUAE monetary and credit statistics entered</td><td>open</td><td>KPI-5</td></tr>
    <tr><td>B14</td><td>Exchange-rate / capital-flow series</td><td>P2</td><td>Cross-border funds' marginal impact on property</td><td>2027-02</td><td>① CBUAE / UNCTAD series entered</td><td>open</td><td>KPI-5</td></tr>
    <tr><td>B15</td><td>Income / wage series (Dubai LFS / salary guides)</td><td>P0</td><td>Affordability computable only as monthly payment, not payment-to-income</td><td>2027-03</td><td>① LFS / salary guide official English pages dual-sourced</td><td>open</td><td>KPI-5 / KPI-2</td></tr>
  </tbody>
</table>
</div>

<div class="note">Closure progress this issue: closed 1 / 15 (B12, 2026-11-20; consistent with the 1/15 numerator in assumption verification progress); 14 unclosed, I-08 = 0.0667, still 8 items from the ≤6 target. The P0 four categories (B01 vacancy / B02 employment / B03 completions / B15 income) had their responsibility windows extended from 2026-12 to 2027-03; the DDSE Labour Force Survey 2026 has started (5,000 households) but results are not yet released. <b>Open item</b>: the blind-spot ledger file itself is no longer in the current repository tree (removed during audit-layer cleanup); the status above comes from its last readable version (2026-11-20, repository history), and restoring or rebuilding that ledger is a pending task.</div>

## 9. Reference Sources and Reading Dates

<h3>In-repo pointers (single source of truth)</h3>
<ul class="tight">
  <li>Decision card ledger: <code>data/processed/economy/insight/decision_cards.json</code> (schema_version 1.1, reading date 2026-12-28)</li>
  <li>Scenario slices: <code>data/processed/economy/insight/scenario_slices.md</code></li>
  <li>Blind-spot ledger: <code>engine/report-audits/blind-spot-ledger.md</code> (last readable version 2026-11-20; not currently in the tree)</li>
  <li>Fact card libraries: <code>engine/fact_cards/apartment_fact_cards.json</code>, <code>security_fact_cards.json</code>, <code>industry_research_fact_cards.json</code>, <code>competitive_intelligence_fact_cards.json</code></li>
  <li>Upstream source registries: <code>data/processed/economy/dubai/apartment/source_registry.json</code>, <code>data/processed/economy/trends/source_registry.json</code>, <code>data/processed/tech/ai-security/dubai/source_registry.json</code>, <code>data/processed/international/immigration/dubai/source_registry.json</code></li>
  <li>Upstream live-value ledgers: <code>data/processed/economy/dubai/apartment/quant_signal_status.csv</code>, <code>quant_policy_multipliers.csv</code>, <code>indicator_latest.json</code>; <code>data/processed/economy/trends/economy_trend_ledger.md</code>; <code>data/processed/international/immigration/dubai/dubai_visa_ledger.md</code></li>
  <li>Decision-support tools: <code>engine/tools/valuation.py</code>, <code>monte_carlo.py</code>, <code>policy_multiplier.py</code>, <code>signal_synth.py</code>, <code>market_sizing.py</code> (the threshold calibration tool <code>threshold_calibration.py</code> is not in the repository; see open items)</li>
</ul>

<h3>Fact cards cited in this report ([FC-…])</h3>
<p><span class="fact-ref">[FC-APT-001]</span> <span class="fact-ref">[FC-APT-002]</span> <span class="fact-ref">[FC-APT-003]</span> <span class="fact-ref">[FC-APT-004]</span> <span class="fact-ref">[FC-APT-005]</span> <span class="fact-ref">[FC-APT-006]</span> <span class="fact-ref">[FC-APT-007]</span> <span class="fact-ref">[FC-APT-008]</span> <span class="fact-ref">[FC-SEC-002]</span> <span class="fact-ref">[FC-SEC-003]</span> <span class="fact-ref">[FC-SEC-004]</span> <span class="fact-ref">[FC-SEC-005]</span> <span class="fact-ref">[FC-SEC-006]</span> <span class="fact-ref">[FC-SEC-007]</span> <span class="fact-ref">[FC-SEC-009]</span> <span class="fact-ref">[FC-SEC-010]</span> <span class="fact-ref">[FC-SEC-011]</span> <span class="fact-ref">[FC-SEC-012]</span> <span class="fact-ref">[FC-IND-001]</span> <span class="fact-ref">[FC-IND-003]</span> <span class="fact-ref">[FC-IND-006]</span> <span class="fact-ref">[FC-IND-007]</span> <span class="fact-ref">[FC-IND-008]</span> <span class="fact-ref">[FC-CI-001]</span> <span class="fact-ref">[FC-CI-002]</span> <span class="fact-ref">[FC-CI-004]</span> <span class="fact-ref">[FC-CI-005]</span> <span class="fact-ref">[FC-CI-007]</span> <span class="fact-ref">[FC-CI-008]</span> <span class="fact-ref">[FC-CI-009]</span> <span class="fact-ref">[FC-CI-010]</span></p>

<h3>Reading dates and version governance</h3>
<ul class="tight">
  <li><b>Reading date:</b> 2026-12-28; <b>report version:</b> v1.0 (first baseline after rebuild; bumped only on core-fact corrections). Latest upstream reading date 2026-12-01.</li>
  <li><b>New-information module:</b> 7 new items / 3 corrected / 6 cards unchanged / assumption verification progress 1/15 (see Section 1).</li>
  <li><b>Source strategy:</b> synthesis_only — no external URLs appear in this report; traceability runs through <span class="fact-ref">[FC-…]</span> fact cards and in-repo pointers.</li>
  <li><b>Basis statement (report-specific):</b> decision-card fields take <code>decision_cards.json</code> as the single source of truth; slices take <code>scenario_slices.md</code>; blind-spot status takes <code>blind-spot-ledger.md</code>.</li>
  <li><b>Research limitations (report-specific):</b> sample of 7 decision cards + 15 blind spots; covers 6 research lines (economy 2 / tech 3 / international 1); method is convergence + exposure + triggering, with no new external collection; market-sizing figures are listed on multiple bases, never merged and never used as summary point values; DC-AI-TRD-01's upstream anchor is broken, so related figures are demoted to "pending re-anchoring".</li>
  <li><b>Open items:</b> ① the blind-spot ledger file is not in the current tree (status taken from the last readable version); ② <code>threshold_calibration.py</code> is not in the repository; ③ <code>stress_test.py</code> / <code>transmission.py</code> are not implemented (listed as contract tools in Section 4 of the decision-delivery spec); ④ the relayed Anthropic IPO price (USD 83) awaits the original S-1; ⑤ the poisoning-ASR figures behind DC-AI-TRD-01 await a first-party source for re-anchoring.</li>
</ul>

<div class="disc"><strong>Boundary of conclusions:</strong> this report is a cross-research-line synthesis layer and gives no buy/sell prices, exchange-rate levels, leverage ratios or position sizing; actions provide only "trigger condition + threshold + role + deadline + verification metric". Until threshold calibration completes (by 2027-06), all signal lamps are <span class="lvl lvl-assumption">pre-calibrated (ex-ante)</span>.</div>
