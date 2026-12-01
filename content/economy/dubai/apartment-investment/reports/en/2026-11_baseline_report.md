# Dubai (UAE) Apartment Residential Market · First Investment Coverage Report

### Investment Analysis & Due Diligence · Baseline (First Coverage) · Version v1.0 · reading cut-off / current reading time 2026-11-26

<div class="delta-strip">
  <div class="d add"><div class="n">Full</div><div class="l">New this issue (baseline first issue = all baseline items, eight-section skeleton + valuation model)</div></div>
  <div class="d fix"><div class="n">0 items</div><div class="l">Corrections (corrected facts list in Section 7)</div></div>
  <div class="d same"><div class="n">0 items</div><div class="l">Unchanged (no prior report)</div></div>
  <div class="d hyp"><div class="n">0/8</div><div class="l">Assumption verification progress (8 valuation assumptions registered, pending 2027-06 backtest calibration)</div></div>
</div>

<p class="small muted">Baseline first issue: new this issue = all baseline items; the "corrected facts list" is empty, and corrections are recorded item by item as they arise. This report serves as the rolling baseline (comparison anchor) for subsequent quarterly / annual reviews and event triggers; the baseline itself is never re-run.</p>

<div class="note correct"><b>Decision artifact index (v1.3)</b>: an executable upgrade of this baseline is available in the dedicated study "PRIME City Assessment × MST + Decision Discipline" (same directory <code>2026-11_baseline_prime-quant-alignment.html</code>), covering the decision state machine, veto checklist K1–K5, marginal ranking of key assumptions, trigger calendar, behavioral guardrails and comps template; supporting asset profiles are in <code>data/processed/economy/dubai/apartment-investment/</code>.</div>

## 1. Key Takeaways (Decision Summary)

<div class="card leadbox">
<h3>Core Judgment</h3>
<ol class="tight">
<li><b>Return positioning</b>: gross yield 6.0–6.6%, above 3M EIBOR 4.36% (spread +1.6 to +2.2pp); net median 5.4%. <span class="lvl lvl-verified">Verified</span> [R10][R11][M02]</li>
<li><b>Price positioning</b>: transacted median price 1,659 AED/sqft (2026-10), hedonic adjusted index −5.5% YoY, with prices negative for consecutive periods. <span class="lvl lvl-partial">Partially verified</span> [P03][P04][FC-APT-002][FC-APT-003]</li>
<li><b>Valuation range</b> (assumption product, income approach / comparables): 1,430–1,840 AED/sqft, consistent with the current price of 1,659–1,817. [R10][R11][R03]</li>
<li><b>Demand side</b>: resident population 4.58m (+7.5%), FDI inflows USD 4.82bn (2025), international visitors 6.97m (2026 1–8 / Jan–Aug). <span class="lvl lvl-verified">Verified</span> [S09][M12][M17]</li>
<li><b>Key risks</b>: EIBOR about 10.6bp from the hard red line; rent-cut renewal share 21.4%; delivery conversion rate at a low of 41.3%. <span class="lvl lvl-partial">Partially verified</span> [M02][R06][S06]</li>
<li><b>Conclusion</b>: selective holding framed by "positive spread + price pullback" — awaiting confirmation of rental and supply signals, with no buy/sell price call. <b>Conditional conclusion</b>: the net yield basis and holding-cost breakdown are unverified (Sections 5 / 7).</li>
</ol>
<p><b>One-line positioning</b>: a USD-yielding asset with a positive spread, price pullback and supply ramp-up; value depends on validation of "rental stability × supply absorption".</p>
<p><b>Scenario slices</b>: primary scenario "Investment Decision"; secondary scenario "Property research / comparison".</p>
<p class="small muted">Sources and timing: data cut-off 2026-11-26; metric pointers see Sections 3 / 4, URLs see Section 8.</p>
</div>

<div class="preline">Threshold and signal rules are "pre-calibrated (ex-ante)"; first interim backtest 2027-06.</div>

<div class="decision-card">
  <div class="dc-head"><span class="dc-title">Core Judgment: Positive spread + price pullback + supply ramp-up → Selective holding</span><span class="suff need">Information sufficiency: Medium</span></div>
  <div class="dc-grid">
    <div><span class="k">Conclusion:</span> gross yield 6.0–6.6% vs EIBOR 4.36% gives a positive spread, and the valuation range is consistent with the current price; only conditional conclusions before signal confirmation, with no directional bullish call.</div>
    <div><span class="k">Evidence strength:</span> <span class="ev-strong">Strong</span> (DLD / CBUAE / Savills / Peak Trust)</div>
    <div><span class="k">Trigger conditions:</span> any of I01–I08 at amber or above; any red line of the K / RL series.</div>
    <div><span class="k">Counter-evidence:</span> 2027–2030 pipeline &gt;525,000 units; homogeneous new-signing rents −15.3%; delivery conversion rate 41.3%; net yield basis unverified.</div>
    <div><span class="k">Information sufficiency:</span> yields and prices sufficient; net yield, holding costs and vacancy insufficient.</div>
    <div><span class="k">Confidence:</span> 0.7 (Kent: medium-high)</div>
    <div><span class="k">Action:</span> see the action protocol card in Section 6.</div>
  </div>
</div>

## 2. Asset Overview

The subject is the **Dubai apartment asset class (market-level subject)**, not a single developer or project. Investors obtain rental income and capital gains by holding property, and are exposed to five risk categories: price, rent, interest rate, supply and policy.

<table>
<thead><tr><th>Element</th><th>Basis / content</th><th>Source</th></tr></thead>
<tbody>
<tr><td>Tenure regime</td><td>freehold-designated areas permit foreign ownership; elsewhere the basis is leasehold / long-term lease, and the area list follows the DLD official page</td><td>DLD [S-072]</td></tr>
<tr><td>Transaction mechanism</td><td>transfer registration (Property Sale Registration), off-plan Oqood registration, and mortgages governed by CBUAE mortgage rules</td><td>DLD [S-083]; CBUAE [S-085]</td></tr>
<tr><td>Visa threshold</td><td>Golden Visa real-estate investor threshold AED 2,000,000 (total property value / net asset basis; loan and off-plan rules per the official page)</td><td>UAE Government [S-082]</td></tr>
<tr><td>Housing stock</td><td>≈977,000 units (2026, ValuStrat citywide residential basis)</td><td>[S08]</td></tr>
<tr><td>Transaction mix</td><td>2026Q3 residential transactions 34,500 deals / AED 70.8 bn; off-plan transaction share 72.2% (by deal count)</td><td>Savills [P07]; Cavendish Maxwell [P08]</td></tr>
<tr><td>New launches</td><td>2026 1–9 (Jan–Sep) new launches ≈50,000 units</td><td>Savills [S07]</td></tr>
<tr><td>Price level</td><td>average transacted price 1,817 AED/sqft (2026Q3, Savills); median price 1,659 AED/sqft (2026-10, DLD registrations)</td><td>[P01][FC-APT-001]; [P03][FC-APT-002]</td></tr>
</tbody>
</table>

<p class="small muted">Basis note: average price / median price / hedonic adjusted index must not be mixed; housing stock and transactions use the citywide residential basis, while apartment-specific figures follow the metric ledger (P / S pointers).</p>

## 3. Industry and Market Inputs

This section takes only **decision-relevant inputs** and does not repeat the full market picture; monitoring detail is in the apartment monitoring line `content/economy/dubai/apartment` (monthly / quarterly / annual reports) and the metric ledger.

<table>
<thead><tr><th>Dimension</th><th>Key reading</th><th>Timing</th><th>Source / pointer</th></tr></thead>
<tbody>
<tr><td>Price</td><td>average price 1,817 AED/sqft (−4.8% QoQ); PIX 203.7 points (−0.9% MoM / −5.5% YoY, negative for 2 consecutive months)</td><td>2026Q3 / 2026-10</td><td>Savills [P01]; PropertyIndex [P04][FC-APT-003]</td></tr>
<tr><td>Rent</td><td>new-signing apartment rent median 65,000 AED/year; average rent 77.3 AED/sqft/year; rent-cut renewal share 21.4% (2026Q1 was 4.8%)</td><td>2026-10 / 2026-09 / 2026Q3</td><td>Peak Trust [R01][FC-APT-006]; CM [R03][R06][FC-APT-005]</td></tr>
<tr><td>Yield</td><td>gross yield 6.0–6.6% (DRED / Peak Trust / CM); net yield median 5.4% (service fees only)</td><td>2026Q3 / TTM</td><td>[R10][R11]</td></tr>
<tr><td>Supply</td><td>9M deliveries 40,400 units; 2027 planned 60,000–162,500 units; 2027–2030 pipeline &gt;525,000 units</td><td>2026 1–9 / 2027 / 2027–2030</td><td>C&W Core [S01]; [S03]; Savills [S05]</td></tr>
<tr><td>Financing cost</td><td>3M EIBOR 4.3648%; CBUAE base rate 3.900%; Fed target range 3.75–4.00%</td><td>2026-11-10 / 2026-10-28</td><td>CBUAE [M02][M01]; Federal Reserve [M05]</td></tr>
<tr><td>Macro and external demand</td><td>CPI 2026F 1.8% / 2027F 2.5%; real GDP 2026F 3.1%; Brent 2026F 96 / 2027F 84 US$/bbl</td><td>2026F / 2027F</td><td>CBUAE / IMF [M14][M15]; EIA STEO [M16]</td></tr>
<tr><td>Demand side</td><td>population 4.58m (end-2025, +7.5%); FDI 48,243 US$m (2025); visitors 6.97m (2026 1–8 / Jan–Aug); hotel occupancy 66%</td><td>2025 / 2026</td><td>DDSE [S09]; UNCTAD [M12]; DET [M17][M18]</td></tr>
</tbody>
</table>

<p><b>Qualitative input from industry institutions</b>: CBRE's "UAE Real Estate Market Review Q3 2026" (2026-11-03) notes that Dubai residential has entered a "normalization" phase — transactions, prices and rent growth slowing as supply rises, while Abu Dhabi remains strong on off-plan demand and master-planned communities. [Source: <a href="https://www.cbre.ae/insights/figures/uae-real-estate-market-review-q3-2026" target="_blank" rel="noopener">cbre.ae</a>, 2026]</</p>

<p><b>Cycle positioning</b>: the baseline judgment is "early normalization" — prices negative for consecutive periods ([P04]), transaction growth slowing, rental asking prices weakening, but registration-basis yields holding at 6.0–6.6% ([R10]), placing the market in a "positive spread + price pullback" combination window. <b>Transmission quantification</b>: the rate-to-valuation elasticity is negative and direct (EIBOR ±50bp corresponds to a valuation range of roughly ∓7%–8%, assumption product); supply-to-price transmission lags (planning → permitting → delivery is about 2–4 years, [S01][S03]), so the price pressure from the 2027 supply wave will materialize later. <b>Policy modeled</b>: LTV and visa thresholds enter scenario assumptions as demand-side parameters (G01 / G02); currently treated directionally only, with multipliers not quantified (to be verified). <span class="lvl lvl-partial">Partially verified</span></p>

## 4. Financial Analysis and Valuation Model

### 4.1 Market Series (Valuation Inputs)

<table>
<thead><tr><th>Metric</th><th>Value</th><th>Unit</th><th>Timing</th><th>Source</th></tr></thead>
<tbody>
<tr><td>[P01] Apartment average transacted price</td><td>1,817</td><td>AED/sqft</td><td>2026Q3</td><td>Savills</td></tr>
<tr><td>[P03] Apartment median transacted price</td><td>1,659</td><td>AED/sqft</td><td>2026-10</td><td>PropertyIndex (DLD)</td></tr>
<tr><td>[R01] New-signing apartment rent median</td><td>65,000</td><td>AED/year</td><td>2026-10</td><td>Peak Trust (Ejari)</td></tr>
<tr><td>[R03] Average rent</td><td>77.3</td><td>AED/sqft/year</td><td>2026-09</td><td>Cavendish Maxwell</td></tr>
<tr><td>[R10] Apartment gross yield</td><td>6.0 / 6.2 / 6.6</td><td>%</td><td>2026Q3 / TTM</td><td>DRED / Peak Trust / CM</td></tr>
<tr><td>[R11] Net yield (service fees only)</td><td>5.4</td><td>% median</td><td>2026Q3</td><td>Peak Trust</td></tr>
<tr><td>[M01] CBUAE base rate</td><td>3.900</td><td>%</td><td>2026-11-10</td><td>CBUAE</td></tr>
<tr><td>[M02] 3M EIBOR</td><td>4.3648</td><td>%</td><td>2026-11-10</td><td>CBUAE</td></tr>
<tr><td>[M05] Fed target range</td><td>3.75–4.00</td><td>%</td><td>2026-10-28</td><td>Federal Reserve</td></tr>
</tbody>
</table>

### 4.2 Income Approach (Direct Capitalization)

<p><b>Model</b>: asset value = net operating income / capitalization rate. The numerator uses [R03] average rent of 77.3 AED/sqft/year; net yield = gross yield − holding-cost gap (a proxy for service fees / vacancy / maintenance, etc.). <span class="lvl lvl-partial">Partially verified</span> [R03][R10][R11]</p>

<table>
<thead><tr><th>Parameter</th><th>Value</th><th>Basis</th></tr></thead>
<tbody>
<tr><td>Gross yield</td><td>6.0–6.6%</td><td>[R10] (listed in parallel: DRED / Peak Trust / CM)</td></tr>
<tr><td>Holding-cost gap (gross − net)</td><td>1.2–1.8pp</td><td>[I05] business-config threshold range; [R11] net median 5.4% versus gross floor 6.0% is a 0.6pp gap, and the actual gap exceeds the proxy floor</td></tr>
<tr><td>Net yield (net basis)</td><td>4.2–5.4%</td><td>Assumption (gross minus holding-cost gap; the net basis deducts service fees only, excluding vacancy / maintenance / agency / interest)</td></tr>
<tr><td>Valuation (= R03 ÷ net yield)</td><td>1,430–1,840</td><td>Assumption product (range)</td></tr>
</tbody>
</table>

### 4.3 Comparables Approach (Price-to-Rent Ratio)

<p>Construct the price-to-rent ratio as the reciprocal of gross yield: 1 ÷ 6.6% ≈ 15.2x, 1 ÷ 5.4% ≈ 18.5x; multiplying by [R03] average rent of 77.3 AED/sqft/year gives <b>1,175–1,430 AED/sqft</b> (assumption product, range). This basis uses gross yield and does not deduct holding costs; it is presented alongside the income-approach net basis without averaging. Relative-position check: the current price of 1,659–1,817 AED/sqft corresponds to a gross yield of roughly 4.2–4.7% (self-computed, assumption product, range), below the [R10] registration-basis 6.0–6.6%; the difference stems from the price basis (median / average / hedonic index) and sample composition, and both are presented without silently selecting one.</p>

### 4.4 Spread Positioning (Cross-Check)

<ul class="tight">
<li>Gross yield − 3M EIBOR = <b>+1.6 to +2.2pp</b> ([R10] versus [M02]); against CPI 2026F of 1.8% ([M14]) the real spread is about +4.2 to +4.8pp (self-computed, assumption product, range).</li>
<li>The AED is pegged to the USD (1 USD = 3.6725 AED, CBUAE [S-057]), so the spread is a USD-rate asset against USD liabilities; FX risk for RMB investors is USD/CNY, and no conversion conclusion is drawn here.</li>
</ul>

### 4.5 Valuation Range (Multiple Methods Presented Together)

<table>
<thead><tr><th>Method</th><th>Range (AED/sqft)</th><th>Basis note</th></tr></thead>
<tbody>
<tr><td>Income approach (net yield 4.2–5.4%)</td><td>1,430–1,840</td><td>Assumption product; net basis deducts service fees only</td></tr>
<tr><td>Comparables approach (price-to-rent 15.2–18.5x)</td><td>1,175–1,430</td><td>Assumption product; gross basis does not deduct holding costs</td></tr>
<tr><td>Market current price (reference)</td><td>1,659–1,817</td><td>[P03] median / [P01] average</td></tr>
</tbody>
</table>

<p><b>Conclusion</b>: the three ranges overlap at 1,430–1,840, and the current price sits at the upper edge of the overlap. Pricing is neither significantly overvalued nor discounted with a materially wider yield cushion. Scenario ranges are in Section 6.</p>

## 5. Risk Register

<table>
<thead><tr><th>Risk</th><th>Trigger condition</th><th>Impact magnitude</th><th>Mitigation dependency</th></tr></thead>
<tbody>
<tr><td>Rising financing costs</td><td>3M EIBOR ≥4.50% (I01 hard red line)</td><td>mortgage payments and affordability deteriorate, spread narrows</td><td>Fed path ([M05]), CBUAE policy</td></tr>
<tr><td>Rent decline</td><td>homogeneous new-signing leases turn YoY negative ([R09] already −15.3%)</td><td>gross yield revised down, valuation under pressure</td><td>population / employment inflows ([S09]), tourism ([M17])</td></tr>
<tr><td>Concentrated supply delivery</td><td>2027 planned 60,000–162,500 units ([S03])</td><td>vacancy and absorption pressure</td><td>delivery conversion rate ([S06], 41.3% low)</td></tr>
<tr><td>Off-plan delivery and developer credit</td><td>delivery conversion rate &lt;45% with planned volume at a record high (I06)</td><td>capital gain realization delayed</td><td>DLD / Oqood escrow mechanism [S-065]</td></tr>
<tr><td>Weakening landlord pricing power</td><td>rent-cut renewal share exceeds 25% (RL-02, apartment monitoring line threshold, pointer)</td><td>rent and net yield revised down</td><td>Ejari registration structure ([R06])</td></tr>
<tr><td>Policy threshold adjustment</td><td>Golden Visa threshold / LTV rule changes (G01 / G02)</td><td>demand structure changes</td><td>u.ae / CBUAE official pages [S-082][S-085]</td></tr>
<tr><td>Data blind spots</td><td>net yield, holding costs and vacancy lack dual-source, same-basis data</td><td>valuation range uncertainty</td><td>blind-spot ledger (four P0 categories + three items from this line)</td></tr>
</tbody>
</table>

<div class="note correct"><b>Major open items</b>: ① net yield rests on a single source (Peak Trust median 5.4%), and the holding-cost breakdown is unverified; ② the delivery conversion rate of 41.3% is a second-hand republication single source and requires dual-source, same-basis data; ③ the 2027 supply range differs 2.7x between its lower and upper bounds (60,000 vs 162,500), and the basis is not aligned.</div>

<div class="note correct"><b>Counter-voices (at least two; do not silently select one)</b>:
<ul class="tight">
<li><b>Oversupply thesis vs demand inflow</b>: bears emphasize the 2027–2030 pipeline of &gt;525,000 units ([S05]); bulls emphasize population of 4.58m (+7.5%), FDI of USD 4.82bn and visitors of 6.97m ([S09][M12][M17]). This report presents both and leans toward "supply pressure is real, the demand side is supportive but elasticity is unknown".</li>
<li><b>Rent basis split</b>: asking-basis homogeneous new signings are −15.3% versus month 1 / January ([R09], fäm / DLD), while the registration basis shows a "stable trajectory" for the rental market (DLD official news [S-062]). The bases differ; this report anchors on the registration basis and treats asking prices as a leading signal.</li>
<li><b>Broad decline vs prime resilience</b>: overall average price is −4.8% QoQ ([P01]), while the US$10m+ prime market tracked by Knight Frank remains active ([S-050]) — structural stratification; the aggregate basis cannot represent prime assets.</li>
</ul></div>

## 6. Scenarios and Sensitivity

<table>
<thead><tr><th>Scenario</th><th>Assumption set</th><th>Valuation range (AED/sqft)</th><th>Trigger condition</th></tr></thead>
<tbody>
<tr><td>Optimistic</td><td>rent +3 to +5%; net yield compresses to 4.0–4.5% (strong demand + supply absorbed)</td><td>1,800–2,030 (assumption product, range)</td><td>continued net inflows of population / employment; EIBOR declines</td></tr>
<tr><td>Base</td><td>rent 0 to +2%; net yield 4.2–5.4%</td><td>1,430–1,840 (assumption product, range)</td><td>normalization continues (CBRE qualitative view)</td></tr>
<tr><td>Pessimistic</td><td>rent −5 to −8%; net yield expands to 5.6–6.2% (supply shock + rates stay high)</td><td>1,180–1,310 (assumption product, range)</td><td>I01 hard red line + concentrated supply delivery</td></tr>
</tbody>
</table>

<table>
<thead><tr><th>Sensitivity parameter</th><th>Change</th><th>Impact on valuation (base rent 77.3)</th></tr></thead>
<tbody>
<tr><td>Net yield</td><td>±0.5pp</td><td>valuation roughly ∓7%–8% (assumption product)</td></tr>
<tr><td>Rent</td><td>±5%</td><td>valuation moves ±5% in the same direction (assumption product)</td></tr>
<tr><td>Interest rate (EIBOR)</td><td>+50bp with full pass-through</td><td>spread narrows about 0.5pp, valuation range shifts down (assumption product, range)</td></tr>
</tbody>
</table>

<div class="note correct"><b>Conclusion-change direction statement</b>: the baseline conclusion is "selective holding (conditional)"; if I01 triggers the hard red line and I08 rent turns YoY negative, the conclusion is downgraded to "reduce and wait"; if I03 price stabilizes and I02 gross yield exceeds 7.0%, it is upgraded to "active allocation".</div>

<h3>6.1 Action Protocol Card</h3>

<div class="action-card immediate">
  <div class="a-head"><span class="prio immediate">Immediate action</span><span class="a-title">Clear the net yield basis</span></div>
  <div class="a-meta"><b>Trigger condition:</b> the single-source status of net yield persists. <b>Threshold:</b> escalate if dual-source, same-basis data are not filled for 2 consecutive periods. <b>Responsible role:</b> business line owner. <b>Timeline:</b> register within 24 hours, review within 1 cycle. <b>Verification metric:</b> registry assumption table status + to-be-verified list.</div>
</div>

<div class="action-card watch">
  <div class="a-head"><span class="prio watch">Continuous watch</span><span class="a-title">I01 / I08 threshold tracking</span></div>
  <div class="a-meta"><b>Trigger condition:</b> 3M EIBOR or rent YoY approaches the threshold. <b>Threshold:</b> follow the I01 / I08 definitions in Section 5 of business-config (pre-calibrated). <b>Responsible role:</b> monitoring post. <b>Timeline:</b> within the monthly window. <b>Verification metric:</b> EIBOR fixing and Ejari registration readings ingested.</div>
</div>

<div class="action-card archive">
  <div class="a-head"><span class="prio archive">Record/archive only</span><span class="a-title">Quarterly review</span></div>
  <div class="a-meta"><b>Trigger condition:</b> fixed quarterly window. <b>Threshold:</b> once per quarter. <b>Responsible role:</b> business line owner. <b>Timeline:</b> within the quarterly window. <b>Verification metric:</b> quarterly review report and registry update records.</div>
</div>

## 7. Compliance and Boundaries

<div class="note correct"><b>Source legality statement</b>: this report uses only public lawful sources (original releases from government / central banks / statistics agencies / multilateral bodies, English research from industry institutions, listing portals and media leads) and does not use non-public information; media republications serve only as leads and are marked "original to be verified".</div>

<div class="note correct"><b>Conflict-of-interest statement</b>: this repository is a public research repository; the author holds no positions related to this report and has no economic interest tied to its conclusions; the report accepts no paid or commissioned mandates from any institution.</div>

<div class="disc"><b>Disclaimer and non-professional advice</b>: this report does not constitute an investment offer to the general public, nor investment, legal, tax or licensed-professional advice; readers must consult licensed professionals and decide independently. Valuations are model outputs (assumption product, range), not buy/sell quotes; the data cut-off is 2026-11-26 (current reading time), and subsequent changes are outside this report's coverage. Confidence interval: core valuation range 1,430–1,840 AED/sqft; timeliness statement: reading time 2026-11-26, with quarterly / annual review cadence.</div>

<p><b>Impact tier disclosure</b>: <code>impact_tier = high</code> (mandatory four elements disclosed: confidence interval / timeliness statement / disclaimer / non-professional advice — all present). <b>Blind spots</b>: the employment / income / vacancy / completions categories reuse the shared blind-spot ledger; this line adds three items — net yield basis, holding-cost breakdown and USD/CNY FX path — all listed in the registry to-be-verified list.</p>

## 8. Sources

<p class="small muted">Classification: T1 official first-hand; T2 industry institutions; T3 listing portals; T4 media republications (must be marked "original to be verified"). Full registry see <code>data/processed/economy/dubai/apartment-investment/source_registry.json</code>.</p>

<h3>Official first-hand (T1)</h3>
<ul class="tight">
<li>Central Bank of the UAE (CBUAE) — EIBOR / statistics / statistical bulletin: <a href="https://www.centralbank.ae/en/forex-eibor/eibor-rates/" target="_blank" rel="noopener">centralbank.ae/eibor</a>; <a href="https://centralbank.ae/media/cysbl3ar/statistical-bulletin-september-2026.pdf" target="_blank" rel="noopener">Statistical Bulletin Sep 2026</a>; <a href="https://rulebook.centralbank.ae/en/rulebook/regulations-regarding-mortgage-loans" target="_blank" rel="noopener">Mortgage regulations</a></li>
<li>U.S. Federal Reserve — FOMC statement (2026-10-28): <a href="https://www.federalreserve.gov/newsevents/pressreleases/monetary20261028a.htm" target="_blank" rel="noopener">federalreserve.gov</a></li>
<li>Dubai Land Department (DLD) — indexes / rental index / transactions and rentals open data: <a href="https://dubailand.gov.ae/en/open-data/indexes-home/" target="_blank" rel="noopener">dubailand.gov.ae/indexes</a>; <a href="https://www.dubaipulse.gov.ae/data/dld-registration/dld_transactions-open" target="_blank" rel="noopener">Dubai Pulse · DLD Transactions</a>; <a href="https://www.dubaipulse.gov.ae/data/dld-registration/dld_rent_contracts-open" target="_blank" rel="noopener">Dubai Pulse · Rent Contracts</a></li>
<li>Digital Dubai / DDSE — population 4.580m (end-2025): <a href="https://www.digitaldubai.ae/" target="_blank" rel="noopener">digitaldubai.ae</a></li>
<li>Dubai Statistics Centre (DSC): <a href="https://www.dsc.gov.ae/" target="_blank" rel="noopener">dsc.gov.ae</a></li>
<li>Government of Dubai Media Office — tourism data: <a href="https://mediaoffice.ae/en/news/2026/september/13-09/dubai-tourism-records-highest-visitor-numbers-since-february-as-atm-2026-opens" target="_blank" rel="noopener">mediaoffice.ae</a></li>
<li>UAE Government — Golden Visa: <a href="https://u.ae/en/information-and-services/visa-and-emirates-id/Types-of-visas/golden-visa" target="_blank" rel="noopener">u.ae</a></li>
<li>UNCTAD — WIR 2026 (FDI): <a href="https://unctad.org/" target="_blank" rel="noopener">unctad.org</a></li>
<li>International Monetary Fund (IMF) — UAE country page: <a href="https://imf.org/external/country/are/index.htm" target="_blank" rel="noopener">imf.org</a></li>
<li>U.S. Energy Information Administration — STEO: <a href="https://www.eia.gov/outlooks/steo/" target="_blank" rel="noopener">eia.gov/steo</a></li>
<li>Dubai Municipality — building permits / completion certificates open data: <a href="https://dm.gov.ae/open-data/" target="_blank" rel="noopener">dm.gov.ae/open-data</a></li>
</ul>

<h3>Industry institutions (T2)</h3>
<ul class="tight">
<li>Savills Middle East — Dubai Residential Q3 2026: <a href="https://www.savills.ae/research_articles/379881/395342-0" target="_blank" rel="noopener">savills.ae</a></li>
<li>CBRE UAE — UAE Real Estate Market Review Q3 2026: <a href="https://www.cbre.ae/insights/figures/uae-real-estate-market-review-q3-2026" target="_blank" rel="noopener">cbre.ae</a></li>
<li>JLL — UAE Living / Market Dynamics: <a href="https://www.jll.com/en-ae/insights/market-dynamics/uae-living" target="_blank" rel="noopener">jll.com</a></li>
<li>Cushman & Wakefield — Residential Q3 2026 Dubai UAE: <a href="https://www.cushwake.ae/en/marketbeats/marketbeat-residential-q3-2026-dubai-uae" target="_blank" rel="noopener">cushwake.ae</a></li>
<li>Cavendish Maxwell: <a href="https://cavendishmaxwell.com/" target="_blank" rel="noopener">cavendishmaxwell.com</a></li>
<li>Peak Trust — Rent Yield Monitor: <a href="https://peaktrust.ae/insights/rent-yield-monitor/2026-10" target="_blank" rel="noopener">peaktrust.ae</a></li>
<li>ValuStrat — Dubai Real Estate Review Q3 2026: <a href="https://valustrat.com/products/dubai-real-estate-review-q3-2026" target="_blank" rel="noopener">valustrat.com</a></li>
<li>PropertyIndex.ae — Dubai Real Estate Price Index: <a href="https://www.propertyindex.ae/dubai-real-estate-price-index" target="_blank" rel="noopener">propertyindex.ae</a></li>
<li>DXBinteract — Market Reports Q3 2026: <a href="https://dxbinteract.com/market-reports/2026/Q3" target="_blank" rel="noopener">dxbinteract.com</a></li>
<li>Knight Frank — Dubai Residential / Prime: <a href="https://www.knightfrank.ae/newsroom/press-release" target="_blank" rel="noopener">knightfrank.ae</a></li>
</ul>

<h3>Media leads (T4, must be marked "original to be verified")</h3>
<ul class="tight">
<li>Khaleej Times — reporting on rents and tenant structure (lead; figures cross-checked against the registration basis)</li>
<li>The Gulf Pulse / OffPlan Insider — asking price and launch leads (leading signals only)</li>
</ul>
