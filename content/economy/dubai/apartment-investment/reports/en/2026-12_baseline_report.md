# Dubai (UAE) · Apartment Residential Market Investment Analysis · Baseline Report (2026-12)

> Business line: economy/dubai/apartment-investment · Type: Investment Analysis & Due Diligence · Cycle: Baseline (rebuilt first edition)
> Data cut-off: 2026-12 · Report version: v1.0 (fixed for the rebuilt first edition) · Reading date this issue: 2026-12-28
> Source language: English only (Chinese-language sources strictly excluded); report body in English, proper nouns and URLs kept as-is
> Comparison base period: 2026-11 first baseline (the old file was removed in cleanup and serves only as a structural mirror and comparison base)

<div class="delta-strip">
  <div class="d add"><div class="n">5 items</div><div class="l">New this issue (Nov-2026 PIX reading, Oct-2026 rent/yield by area, Q3 handovers & transactions, normalization call, quantitative re-run)</div></div>
  <div class="d fix"><div class="n">3 items</div><div class="l">Corrections (I03 price YoY, risk-adjusted ratio, base-case upper bound)</div></div>
  <div class="d same"><div class="n">5 items</div><div class="l">Unchanged (policy thresholds / demand-side readings / FX regime / eight-section anchor / PRIME×MST framework)</div></div>
  <div class="d hyp"><div class="n">0/8</div><div class="l">Assumption verification progress (8 valuation assumptions carried; not verified at baseline; first interim backtest 2027-06)</div></div>
</div>

<p class="small muted">Comparison basis: the conclusion list of the 2026-11 baseline is the comparison base; "new" = newly appeared or first entered into the model at baseline, "corrected" = timing/definition precision or value update, "unchanged" = direction and definition unchanged. Thresholds and signal rules remain "pre-calibrated (ex-ante)"; first interim backtest 2027-06.</p>

<div class="note"><b>Special report index (v1.3 decision artifact)</b>: the executable upgrade of this report is the special study <code>2026-12_baseline_prime-quant-alignment.md</code> (PRIME city assessment four dimensions / eight indicators × MST personal alignment, quantitative toolbox, decision state machine, veto list K1–K5, trigger calendar, behavioral guardrails, comps template and entry/exit rules). Asset profile: <code>data/processed/economy/dubai/apartment-investment/dubai_apartment_investment_registry.md</code>. Source registry: <code>source_registry.json</code> in the same data directory.</div>

## 1. Key Takeaways (Decision Summary)

<div class="card leadbox">
<h3>Core Judgment</h3>
<ol class="tight">
<li><b>Return positioning</b>: registration-basis gross yield 6.0–6.6%, spread over 3M EIBOR 4.3648% of +1.6 to +2.2pp; ready-apartment gross yields by area 4.9%–9.1% (4.1%–7.8% after service charges). <span class="lvl lvl-partial">Partially verified</span> [R10][R11][M02][rec-2][rec-20]</li>
<li><b>Price positioning</b>: PIX headline 203.8 (Nov 2026, −0.3% MoM / −6.5% YoY), apartments −7.0% YoY, six consecutive monthly declines and 7.4% below the May-2026 peak of 220.2. <span class="lvl lvl-partial">Partially verified</span> [P04][rec-1]</li>
<li><b>Valuation range</b> (assumption product, multiple methods side by side): income approach 1,430–1,840 AED/sqft; comparables 1,175–1,430 AED/sqft; current price 1,659–1,817 AED/sqft sits at the upper edge of the overlap. [R03][R10][R11][rec-16][rec-21]</li>
<li><b>Demand side</b>: resident population 4.580m (end-2025, +7.5%), FDI inflows USD 48,243m (2025), international visitors 6.97m (Jan–Aug 2026). <span class="lvl lvl-verified">Verified</span> [S09][M12][M17][rec-7][rec-8][rec-9]</li>
<li><b>Key risks</b>: I01 3M EIBOR about 13.5bp from the hard red line; I03 apartment price YoY −7.0%; I06 delivery realisation rate 41.3% (single source); about 60,000 units scheduled for 2027. <span class="lvl lvl-partial">Partially verified</span> [M02][rec-1][rec-3]</li>
<li><b>Conclusion</b>: selective holding within a "positive spread + price pullback + supply ramp-up" frame (conditional); no buy/sell price call while the net-yield basis and holding-cost breakdown remain unverified. <b>Conditional conclusion</b>: net-yield basis and holding-cost breakdown are single-source / lack dual sources (Sections 5 / 7).</li>
</ol>
<p><b>One-line positioning</b>: an income-generating asset with a positive spread, a price still correcting and supply ramping up; value depends on whether "rent stabilisation × supply absorption" can be verified.</p>
<p><b>Scenario slices</b>: primary scenario "investment decision"; secondary scenario "property research / comparison".</p>
<p class="small muted">Sources and timing: reading date 2026-12-28; metric pointers see Sections 3 / 4, full URLs see Section 8.</p>
</div>

<div class="preline">Thresholds and signal rules are "pre-calibrated (ex-ante)"; first interim backtest 2027-06.</div>

<div class="decision-card">
  <div class="dc-head"><span class="dc-title">Core judgment: positive spread + price pullback + supply ramp-up → selective holding (conditional)</span><span class="suff need">Information sufficiency: Medium</span></div>
  <div class="dc-grid">
    <div><span class="k">Conclusion:</span> gross yield is a positive spread over EIBOR and the valuation range is broadly consistent with the current price; only conditional conclusions before signal confirmation, with no directional bullish call.</div>
    <div><span class="k">Evidence strength:</span> <span class="ev-strong">Strong</span> (CBUAE / DLD / UNCTAD / Savills / Peak Trust / PropertyIndex)</div>
    <div><span class="k">Trigger conditions:</span> any of I01–I08 at amber or above; any red line of the K / RL series.</div>
    <div><span class="k">Counter-evidence:</span> 2027–2030 pipeline &gt;525,000 units; off-plan transactions −71% YoY; delivery realisation rate 41.3%; net-yield basis unverified.</div>
    <div><span class="k">Information sufficiency:</span> price and yields sufficient; net yield, holding costs and vacancy insufficient.</div>
    <div><span class="k">Confidence:</span> 0.65 (medium)</div>
    <div><span class="k">Action:</span> see the action protocol card in Section 6.</div>
  </div>
</div>

## 2. Asset Overview

The subject is the **Dubai apartment asset class (market-level subject, not a single developer or project)**. Investors obtain rental income and capital gains by holding property, and are exposed to five risk categories: price, rent, interest rate, supply and policy.

<table>
<thead><tr><th>Element</th><th>Basis / content</th><th>Source</th></tr></thead>
<tbody>
<tr><td>Tenure regime</td><td>freehold-designated areas permit foreign ownership; elsewhere the basis is leasehold / long-term lease, and the area list follows the DLD official page</td><td>DLD [S-072]</td></tr>
<tr><td>Transaction mechanism</td><td>transfer registration (Property Sale Registration), off-plan Oqood registration, and mortgages governed by CBUAE mortgage rules</td><td>DLD [S-083]; CBUAE [S-085]</td></tr>
<tr><td>Visa threshold</td><td>Golden Visa real-estate investor threshold AED 2,000,000 (total property / net asset basis; loan and off-plan rules per the official page)</td><td>UAE Government [S-082]</td></tr>
<tr><td>Housing stock</td><td>≈977,000 units (citywide residential basis, 2026)</td><td>ValuStrat [S08]</td></tr>
<tr><td>Price level</td><td>PIX headline 203.8 (2026-11); all-home median 1,681 AED/sqft; apartment average AED 1,726,634 (median 1,687 AED/sqft)</td><td>PropertyIndex [rec-1]</td></tr>
<tr><td>Transaction mix</td><td>2026Q3 residential transactions 34,500 deals / AED 70.8 bn; off-plan share 72.2% (by deal count); Nov-2026 registrations 9,132</td><td>DXBinteract [P07][P08]; PropertyIndex [rec-1]</td></tr>
<tr><td>FX regime</td><td>1 USD = 3.6725 AED (pegged since 1997)</td><td>CBUAE [S-057]</td></tr>
</tbody>
</table>

<p class="small muted">Definition note: average price ≠ median price ≠ mix-adjusted index (composition effect); listings ≠ transactions; off-plan ≠ primary; resale ≠ ready. Stock and transactions use the citywide residential basis; apartment-specific figures follow the metric ledger (P / S pointers).</p>

## 3. Industry and Market Inputs

This section takes only **decision-relevant inputs** and does not repeat the market picture; monitoring detail is in `content/economy/dubai/apartment` (monthly / quarterly / annual reports) and the metric ledger.

<table>
<thead><tr><th>Dimension</th><th>Key reading</th><th>Timing</th><th>Source / pointer</th></tr></thead>
<tbody>
<tr><td>Price</td><td>PIX headline 203.8 (−0.3% MoM / −6.5% YoY); apartments 195.5 (−7.0% YoY); all-home median 1,681 AED/sqft</td><td>2026-11</td><td>PropertyIndex [P04][rec-1]</td></tr>
<tr><td>Rent</td><td>Ejari-registered apartment new-signing median AED 65,000/yr; like-for-like median 0.0% MoM, +0.9% vs Apr-2026</td><td>2026-10</td><td>Peak Trust [R01][rec-2]</td></tr>
<tr><td>Yield</td><td>ready-apartment gross 4.9%–9.1%, net of service charges 4.1%–7.8%; registration-basis gross 6.0–6.6%</td><td>2026-08~10 / TTM</td><td>Peak Trust [rec-2]; [R10][rec-20]</td></tr>
<tr><td>Supply</td><td>9M handovers 40,400 units; FY2026 expected 50,900 (+9% vs 2025); about 60,000 planned for 2027; 2027–2030 pipeline &gt;525,000</td><td>2026Q3 / 2027 / 2027–2030</td><td>C&amp;W [rec-3]; Savills [S01][S03][S05][rec-16]</td></tr>
<tr><td>Transactions</td><td>off-plan −71% YoY, secondary −33% YoY; launch activity −67%</td><td>2026Q3</td><td>C&amp;W [rec-3]</td></tr>
<tr><td>Financing cost</td><td>3M EIBOR 4.3648% (carried from 2026-11-10); CBUAE base rate 3.900%; Fed target range 3.75–4.00%</td><td>2026-11-10 / 2026-10-28</td><td>CBUAE [M02][M01][rec-5]; Federal Reserve [M05]</td></tr>
<tr><td>Macro and external demand</td><td>CPI 2026F 1.8% / 2027F 2.5%; real GDP 2026F 3.1%; Brent 2026F 96 / 2027F 84 US$/bbl</td><td>2026F / 2027F</td><td>IMF / CBUAE [M14][M15][rec-11]; EIA STEO [M16][rec-12]</td></tr>
<tr><td>Demand side</td><td>population 4.580m (+7.5%); FDI USD 48,243m; visitors 6.97m (Jan–Aug); hotel occupancy 66%</td><td>2025 / 2026</td><td>DDSE [S09][rec-7]; UNCTAD [M12][rec-8]; DET [M17][M18][rec-9]</td></tr>
</tbody>
</table>

<p><b>Institutional qualitative input</b>: CBRE's "UAE Real Estate Market Review Q3 2026" (2026-11-03) judges Dubai residential to have entered <b>normalization</b> — transaction activity, price growth and rental increases moderating amid rising supply, while Abu Dhabi remains strong. [Source: <a href="https://www.cbre.ae/insights/figures/uae-real-estate-market-review-q3-2026" target="_blank" rel="noopener">cbre.ae</a>, 2026]
</p>

<p><b>Cycle positioning</b>: the baseline judgement is "early normalization" — prices negative for six consecutive months ([P04][rec-1]), transactions contracting ([rec-3]), asking rents soft, but registration-basis yields holding at 6.0–6.6% ([R10][rec-20]); a "positive spread + price pullback" window. <b>Transmission quantification</b>: the rate-to-valuation elasticity is negative and direct (EIBOR ±50bp ≈ ∓7%–8% on valuation, assumption product); supply-to-price transmission lags (plan → permit → delivery about 2–4 years, [S01][S03]). <b>Policy modelled</b>: LTV and visa thresholds enter as directional demand parameters (G01 / G02); multipliers not quantified (to be verified). <span class="lvl lvl-partial">Partially verified</span></p>

## 4. Financial Analysis and Valuation Model

### 4.1 Market Series (Valuation Inputs)

<table>
<thead><tr><th>Metric</th><th>Value</th><th>Unit</th><th>Timing</th><th>Source</th></tr></thead>
<tbody>
<tr><td>[P01] Apartment average transacted price</td><td>1,817</td><td>AED/sqft</td><td>2026Q3</td><td>Savills [rec-16]</td></tr>
<tr><td>[P03] Apartment median transacted price</td><td>1,659</td><td>AED/sqft</td><td>2026-10</td><td>PropertyIndex (DLD)</td></tr>
<tr><td>[P04] PIX© mix-adjusted index</td><td>203.8 (−0.3% MoM / −6.5% YoY)</td><td>point</td><td>2026-11</td><td>PropertyIndex [rec-1]</td></tr>
<tr><td>[R01] New-signing apartment rent median</td><td>65,000</td><td>AED/yr</td><td>2026-10</td><td>Peak Trust (Ejari) [rec-2]</td></tr>
<tr><td>[R03] Average rent</td><td>77.3</td><td>AED/sqft/yr</td><td>2026-09</td><td>Cavendish Maxwell [rec-21]</td></tr>
<tr><td>[R10] Apartment gross yield</td><td>6.0 / 6.2 / 6.6</td><td>%</td><td>2026Q3 / TTM</td><td>DRED / Peak Trust / CM [rec-20]</td></tr>
<tr><td>[R11] Net yield (service fees only)</td><td>5.4</td><td>% median</td><td>2026Q3</td><td>Peak Trust [rec-20]</td></tr>
<tr><td>[M01] CBUAE base rate</td><td>3.900</td><td>%</td><td>2026-11-10</td><td>CBUAE [rec-5]</td></tr>
<tr><td>[M02] 3M EIBOR</td><td>4.3648</td><td>%</td><td>2026-11-10 (carried)</td><td>CBUAE [rec-5]</td></tr>
</tbody>
</table>

### 4.2 Income Approach (Direct Capitalization)

<p><b>Model</b>: asset value = net operating income ÷ capitalization rate. The numerator uses [R03] average rent of 77.3 AED/sqft/yr; net yield = gross yield − holding-cost gap (service charge / vacancy / maintenance proxy). <span class="lvl lvl-partial">Partially verified</span> [R03][R10][R11][rec-21][rec-2]</p>

<table>
<thead><tr><th>Parameter</th><th>Value</th><th>Basis</th></tr></thead>
<tbody>
<tr><td>Gross yield</td><td>6.0–6.6%</td><td>[R10] (DRED / Peak Trust / CM listed in parallel) [rec-20]</td></tr>
<tr><td>Holding-cost gap (gross − net)</td><td>0.5–1.8pp</td><td>[I05] threshold range; Peak Trust measured 0.5–1.4pp across 23 areas [rec-2]; [R11] net median 5.4% vs gross floor 6.0% = 0.6pp</td></tr>
<tr><td>Net yield (net basis)</td><td>4.2–5.4%</td><td>Assumption (gross minus holding-cost gap; net basis deducts service charges only, excluding vacancy / maintenance / agency / interest)</td></tr>
<tr><td>Valuation (= R03 ÷ net yield)</td><td>1,430–1,840</td><td>Assumption product (range)</td></tr>
</tbody>
</table>

<p><b>Worked example (JVC, tool <code>engine/tools/valuation.py::cap_rate</code>)</b>: NOI 92.4 AED/sqft/yr, value 1,265 AED/sqft, service charge 14 → gross cap rate 7.31%, net cap rate 6.20%. <span class="lvl lvl-assumption">Assumption</span> [rec-2]</p>

### 4.3 Comparables Approach and Price-to-Rent Matrix

<p>The price-to-rent ratio is the reciprocal of gross yield: 1 ÷ 6.6% ≈ 15.2x, 1 ÷ 5.4% ≈ 18.5x; multiplied by [R03] 77.3 AED/sqft/yr gives <b>1,175–1,430 AED/sqft</b> (assumption product, range). This basis uses gross yield and does not deduct holding costs; it is presented alongside the income-approach net basis without averaging. Relative-position check: the current price of 1,659–1,817 corresponds to a gross yield of roughly 4.2–4.7% (self-computed, assumption product, range), below the [R10] registration-basis 6.0–6.6%; the difference stems from the price basis (median / average / hedonic index) and sample composition, and both are presented without silently selecting one.</p>

<table>
<thead><tr><th>Rent (AED/sqft/yr) ＼ Gross yield</th><th>5.4%</th><th>6.0%</th><th>6.6%</th></tr></thead>
<tbody>
<tr><td>70 (stress tier)</td><td>1,296</td><td>1,167</td><td>1,061</td></tr>
<tr><td>77.3 ([R03] current)</td><td>1,431</td><td>1,288</td><td>1,171</td></tr>
<tr><td>85 (recovery tier)</td><td>1,574</td><td>1,417</td><td>1,288</td></tr>
</tbody>
</table>

<p><b>Reading</b>: the current price of 1,659–1,817 sits on the "recovery tier × low yield" side, implying rent-recovery expectations; if rent merely holds at the current tier, the implied valuation floor is 1,061–1,171. <span class="lvl lvl-assumption">Assumption</span> [P01][P03][R03]</p>

### 4.4 Spread Positioning (Cross-Check)

<ul class="tight">
<li>Gross yield − 3M EIBOR = <b>+1.6 to +2.2pp</b> ([R10] vs [M02]); against CPI 2026F of 1.8% ([M14]) the real spread is about <b>+4.2 to +4.8pp</b> (self-computed, assumption product, range); the premium over the CBUAE base rate of 3.90% is 2.1–2.7pp (<code>valuation.relative_valuation</code> worked example 2.3pp). <span class="lvl lvl-partial">Partially verified</span></li>
<li>The AED is pegged to the USD (1 USD = 3.6725 AED, [S-057]): the spread is a USD asset against USD liabilities; for RMB-based investors the FX risk is USD/CNY, and no conversion conclusion is drawn here.</li>
</ul>

### 4.5 Risk-Adjusted Ratio

<p><b>Ratio = spread ÷ volatility proxy</b>: spread +1.6 to +2.2pp ÷ |PIX YoY 6.5%| ([rec-1], single-period proxy) ≈ <b>0.25–0.34</b> (assumption product, range). Meaning: each unit of price volatility borne buys roughly 0.25–0.34x of income premium — a thin premium: it supports opportunity on the income side, not aggressive bidding. The rolling volatility series is missing; to be verified. <span class="lvl lvl-assumption">Assumption</span></p>

### 4.6 Valuation Range (Multiple Methods Presented Together)

<table>
<thead><tr><th>Method</th><th>Range (AED/sqft)</th><th>Basis note</th></tr></thead>
<tbody>
<tr><td>Income approach (net yield 4.2–5.4%)</td><td>1,430–1,840</td><td>Assumption product; net basis deducts service charges only</td></tr>
<tr><td>Comparables approach (price-to-rent 15.2–18.5x)</td><td>1,175–1,430</td><td>Assumption product; gross basis does not deduct holding costs</td></tr>
<tr><td>Market current price (reference)</td><td>1,659–1,817</td><td>[P03] median / [P01] average; PIX all-home median 1,681 [rec-1]</td></tr>
</tbody>
</table>

<p><b>Conclusion</b>: the three bases overlap at 1,430–1,840, and the current price sits at the upper edge of the overlap — neither significantly overvalued nor discounted with a materially wider margin of safety. Scenario ranges are in Section 6.</p>

### 4.7 Market Sizing (Assumption Product, Order-of-Magnitude Reference Only)

<p><code>market_sizing.top_down</code> run: TAM = 977,000 units × 65,000 AED/yr = <b>AED 63.505bn</b>; SAM/SOM depend on 0.45 / 0.20 penetration assumptions (not locally backtested), used only for resource ordering and not admitted into the decision summary. <span class="lvl lvl-assumption">Assumption</span> [S09][R01]</p>

## 5. Risk Register

<table>
<thead><tr><th>Risk</th><th>Trigger condition</th><th>Impact magnitude</th><th>Mitigation dependency</th></tr></thead>
<tbody>
<tr><td>Rising financing costs</td><td>3M EIBOR ≥4.50% (I01 hard red line)</td><td>mortgage payments and affordability deteriorate, spread narrows</td><td>Fed path [M05]; CBUAE [M01][rec-5]</td></tr>
<tr><td>Rent decline</td><td>like-for-like rent YoY turns negative (now 0.0% MoM)</td><td>yield revised down</td><td>population / employment [S09]; tourism [M17]</td></tr>
<tr><td>Concentrated supply delivery</td><td>about 60,000 units planned for 2027 ([rec-3]); &gt;525,000 for 2027–2030 ([S05])</td><td>vacancy and absorption pressure</td><td>realisation rate [S06]</td></tr>
<tr><td>Off-plan delivery and developer credit</td><td>I06 &lt;45% with planned volume at a record high</td><td>capital gain realization delayed</td><td>DLD / Oqood escrow [S-065]</td></tr>
<tr><td>Weakening landlord pricing power</td><td>rent-cut renewal share &gt;25% (RL-02; now 21.4%)</td><td>rent and net yield revised down</td><td>Ejari structure [R06]</td></tr>
<tr><td>Policy threshold adjustment</td><td>Golden Visa threshold / LTV rule changes (G01 / G02)</td><td>demand structure changes</td><td>u.ae [S-082]; CBUAE [S-085]</td></tr>
<tr><td>Data blind spots</td><td>net yield, holding costs and vacancy lack dual-source</td><td>valuation range uncertainty</td><td>blind-spot ledger (four P0 categories + three items from this line)</td></tr>
</tbody>
</table>

<div class="note correct"><b>Major open items</b>: ① net yield rests on a single source (Peak Trust net median 5.4%) and the holding-cost breakdown is unverified; ② the delivery realisation rate of 41.3% is a second-hand republication single source; ③ the 2027 supply range differs 2.7x between lower and upper bounds (60,000 vs 162,500), definitions not aligned; ④ the volatility proxy uses only single-period PIX YoY; ⑤ transaction volume YoY (I04) and permitted-floor-area YoY (I07) were not collected this period.</div>

<div class="note correct"><b>Counter-voices (at least two; no silent selection)</b>:
<ul class="tight">
<li><b>Oversupply thesis vs demand inflow</b>: bears emphasize the 2027–2030 pipeline of &gt;525,000 units ([S05]); bulls emphasize population 4.58m (+7.5%), FDI USD 48,243m and visitors 6.97m ([S09][M12][M17]). Both are presented; this report leans toward "supply pressure is real, demand is supportive but elasticity is unknown".</li>
<li><b>Rent basis split</b>: Peak Trust like-for-like median is 0.0% MoM (Oct 2026), while C&amp;W's average-rent basis is −7% YoY (2026Q3). The registration basis is anchored, with asking-basis treated as a leading signal; both are shown.</li>
<li><b>Broad decline vs prime resilience</b>: the headline price is −6.5% YoY ([rec-1]), while Knight Frank's US$10m+ prime market remains active [S-050] — structural stratification; the aggregate basis cannot represent prime assets.</li>
</ul></div>

## 6. Scenarios and Sensitivity

<table>
<thead><tr><th>Scenario</th><th>Assumption set</th><th>Valuation range (AED/sqft)</th><th>Trigger condition</th></tr></thead>
<tbody>
<tr><td>Optimistic</td><td>rent +3 to +5%; net yield compresses to 4.0–4.5% (strong demand + supply absorbed)</td><td>1,770–2,030 (assumption product, range)</td><td>continued net inflows of population / employment; EIBOR declines</td></tr>
<tr><td>Base</td><td>rent 0 to +2%; net yield 4.2–5.4%</td><td>1,430–1,880 (assumption product, range)</td><td>normalization continues (CBRE qualitative view)</td></tr>
<tr><td>Pessimistic</td><td>rent −5 to −8%; net yield expands to 5.6–6.2%</td><td>1,150–1,310 (assumption product, range)</td><td>I01 hard red line + concentrated supply delivery</td></tr>
</tbody>
</table>

<table>
<thead><tr><th>Sensitivity parameter</th><th>Change</th><th>Impact on valuation (base rent 77.3)</th></tr></thead>
<tbody>
<tr><td>Net yield</td><td>±0.5pp</td><td>valuation roughly ∓7%–8% (assumption product)</td></tr>
<tr><td>Rent</td><td>±5%</td><td>valuation moves ±5% in the same direction (assumption product)</td></tr>
<tr><td>Interest rate (EIBOR)</td><td>+50bp with full pass-through</td><td>spread narrows about 0.5pp, range shifts down (assumption product, range)</td></tr>
</tbody>
</table>

<p><b>Monte Carlo cross-check</b> (<code>monte_carlo.simulate</code>, seed 42, n=20000): drivers = rent ±3%, net yield ±0.3pp; elasticity derived from ΔV/V ≈ ΔR/R − Δy/y (base net yield 5.4%, implied elasticity to Δy −18.5) → P10/P50/P90 ≈ −8.0% / −0.03% / +8.0%, VaR95 −10.4%, ES95 −13.2%. <span class="lvl lvl-assumption">Assumption</span> (driver distributions and elasticities are explicit assumptions, pending the 2027-06 backtest)</p>

<div class="note"><b>Conclusion-change direction statement</b>: the baseline conclusion is "selective holding (conditional)"; if I01 triggers the hard red line and I08 rent turns YoY negative, the conclusion is downgraded to "reduce and wait"; if I03 price stabilizes and I02 gross yield exceeds 7.0%, it is upgraded to "active allocation".</div>

<h3>6.1 Action Protocol Card</h3>

<div class="action-card immediate">
  <div class="a-head"><span class="prio immediate">Immediate action</span><span class="a-title">Clear the net-yield basis</span></div>
  <div class="a-meta"><b>Trigger condition:</b> the single-source status of net yield persists. <b>Threshold:</b> escalate if dual-source, same-basis data are not filled for 2 consecutive periods. <b>Responsible role:</b> business line owner. <b>Timeline:</b> register within 24 hours, review within 1 cycle. <b>Verification metric:</b> registry assumption table status + to-be-verified list.</div>
</div>

<div class="action-card watch">
  <div class="a-head"><span class="prio watch">Continuous watch</span><span class="a-title">I01 / I08 threshold tracking</span></div>
  <div class="a-meta"><b>Trigger condition:</b> 3M EIBOR or rent YoY approaches the threshold. <b>Threshold:</b> per business-config Section 5 (pre-calibrated ex-ante). <b>Responsible role:</b> monitoring post. <b>Timeline:</b> within the monthly window. <b>Verification metric:</b> EIBOR fixing and Ejari registration readings ingested.</div>
</div>

<div class="action-card archive">
  <div class="a-head"><span class="prio archive">Record/archive only</span><span class="a-title">Quarterly review</span></div>
  <div class="a-meta"><b>Trigger condition:</b> fixed quarterly window. <b>Threshold:</b> once per quarter. <b>Responsible role:</b> business line owner. <b>Timeline:</b> within the quarterly window. <b>Verification metric:</b> quarterly review report and registry update records.</div>
</div>

## 7. Compliance and Boundaries

<div class="note"><b>Source legality statement</b>: this report uses only public lawful sources (original releases from government / central banks / statistics agencies / multilateral bodies, English research from industry institutions, registration-data platforms, listing portals and media leads) and does not use non-public information; media republications serve only as leads and are marked "original to be verified".</div>

<div class="note"><b>Conflict-of-interest statement</b>: this repository is a public research repository; the author holds no positions related to this report and has no economic interest tied to its conclusions; the report accepts no paid or commissioned mandates from any institution.</div>

<div class="disc"><b>Disclaimer and non-professional advice</b>: this report does not constitute an investment offer to the general public, nor investment, legal, tax or licensed-professional advice; readers must consult licensed professionals and decide independently. Valuations are model outputs (assumption products, ranges), not buy/sell quotes; the data cut-off is 2026-12, reading date 2026-12-28, and later changes are outside this report's coverage. Core valuation range 1,430–1,840 AED/sqft (income approach); timeliness statement: reading date 2026-12-28, review cadence quarterly / annually.</div>

<p><b>Impact tier disclosure</b>: <code>impact_tier = high</code> (mandatory four elements: confidence interval / timeliness statement / disclaimer / non-professional advice — all present). <b>Blind spots</b>: the employment / income / vacancy / completions categories reuse the shared blind-spot ledger; this line adds three items — net yield basis, holding-cost breakdown and USD/CNY FX path — all listed in the registry to-be-verified list.</p>

<div class="note correct"><b>Corrected-facts list (vs the 2026-11 baseline; anti-regression)</b>:
<ul class="tight">
<li>❌ Do not state "PIX YoY −5.5% (Oct 2026)" again — the latest reading is 203.8, −6.5% YoY (Nov 2026). [Source: propertyindex.ae, 2026-11]</li>
<li>❌ Do not state "risk-adjusted ratio 0.29–0.40" again — restated as 0.25–0.34 on the Nov-2026 volatility proxy. [Source: propertyindex.ae, 2026-11]</li>
<li>❌ Do not state "base-case upper bound 1,840" again — recomputed as 1,430–1,880 from R03 ÷ 4.2%. [Source: in-repo quantitative tools]</li>
</ul></div>

<div class="note gap"><b>To-be-verified list</b>: ① dual-source, same-basis net yield; ② holding-cost breakdown (vacancy / maintenance / agency); ③ dual-source delivery realisation rate; ④ alignment of the 2027 supply range definitions; ⑤ current-period official 3M EIBOR extraction; ⑥ transaction volume YoY (I04) and permitted-floor-area YoY (I07); ⑦ rolling volatility series; ⑧ 2026 rental-law changes (Law No. 25 / 31) — found only in Chinese-language sources, excluded under the source-language policy, pending an authoritative English original.</div>

## 8. Sources

<p class="small muted">Classification: T1 official first-hand; T2 industry institutions; T3 listing portals; T4 media republications (must be marked "original to be verified"). Full registry: <code>data/processed/economy/dubai/apartment-investment/source_registry.json</code>.</p>

<div class="refs">
<h4>Official first-hand (T1)</h4>
<ol>
<li>Central Bank of the UAE — EIBOR Rates: <a href="https://www.centralbank.ae/en/forex-eibor/eibor-rates/" target="_blank" rel="noopener">centralbank.ae/en/forex-eibor/eibor-rates</a></li>
<li>Central Bank of the UAE — Mortgage Regulations (Rulebook): <a href="https://rulebook.centralbank.ae/en/rulebook/regulations-regarding-mortgage-loans" target="_blank" rel="noopener">rulebook.centralbank.ae</a></li>
<li>Dubai Land Department — Open Data Indexes: <a href="https://dubailand.gov.ae/en/open-data/indexes-home/" target="_blank" rel="noopener">dubailand.gov.ae/en/open-data/indexes-home</a></li>
<li>Dubai Pulse / DLD Open Data — Transactions: <a href="https://www.dubaipulse.gov.ae/data/dld-transactions/dld_transactions-open" target="_blank" rel="noopener">dubaipulse.gov.ae/data/dld-transactions</a></li>
<li>Dubai Pulse / DLD Open Data — Rent Contracts: <a href="https://www.dubaipulse.gov.ae/data/dld-registration/dld_rent_contracts-open" target="_blank" rel="noopener">dubaipulse.gov.ae/data/dld-registration/dld_rent_contracts-open</a></li>
<li>Digital Dubai / DDSE: <a href="https://www.digitaldubai.ae/" target="_blank" rel="noopener">digitaldubai.ae</a></li>
<li>Government of Dubai Media Office — Tourism: <a href="https://mediaoffice.ae/en/news/2026/september/13-09/dubai-tourism-records-highest-visitor-numbers-since-february-as-atm-2026-opens" target="_blank" rel="noopener">mediaoffice.ae</a></li>
<li>UAE Government — Golden Visa: <a href="https://u.ae/en/information-and-services/visa-and-emirates-id/Types-of-visas/golden-visa" target="_blank" rel="noopener">u.ae</a></li>
<li>UNCTAD — World Investment Report: <a href="https://unctad.org/" target="_blank" rel="noopener">unctad.org</a></li>
<li>International Monetary Fund — UAE Country Page: <a href="https://imf.org/external/country/are/index.htm" target="_blank" rel="noopener">imf.org</a></li>
<li>U.S. Energy Information Administration — STEO: <a href="https://www.eia.gov/outlooks/steo/" target="_blank" rel="noopener">eia.gov/outlooks/steo</a></li>
<li>U.S. Federal Reserve — FOMC Statement 2026-10-28: <a href="https://www.federalreserve.gov/newsevents/pressreleases/monetary20261028a.htm" target="_blank" rel="noopener">federalreserve.gov</a></li>
<li>Dubai Municipality — Open Data: <a href="https://dm.gov.ae/open-data/" target="_blank" rel="noopener">dm.gov.ae/open-data</a></li>
</ol>
<h4>Industry institutions (T2)</h4>
<ol>
<li>PropertyIndex.ae — Dubai Real Estate Price Index (Nov 2026 reading): <a href="https://www.propertyindex.ae/dubai-real-estate-price-index" target="_blank" rel="noopener">propertyindex.ae/dubai-real-estate-price-index</a></li>
<li>Peak Trust — Dubai Rent &amp; Yield Monitor, October 2026: <a href="https://peaktrust.ae/insights/rent-yield-monitor/2026-10" target="_blank" rel="noopener">peaktrust.ae/insights/rent-yield-monitor/2026-10</a></li>
<li>Cushman &amp; Wakefield — MarketBeat Residential Q3 2026 Dubai UAE: <a href="https://www.cushwake.ae/en/marketbeats/marketbeat-residential-q3-2026-dubai-uae" target="_blank" rel="noopener">cushwake.ae</a></li>
<li>CBRE UAE — UAE Real Estate Market Review Q3 2026: <a href="https://www.cbre.ae/insights/figures/uae-real-estate-market-review-q3-2026" target="_blank" rel="noopener">cbre.ae</a></li>
<li>Savills Middle East — Research: <a href="https://www.savills.ae/research_articles/379881/395342-0" target="_blank" rel="noopener">savills.ae</a></li>
<li>JLL — UAE Living / Market Dynamics: <a href="https://www.jll.com/en-ae/insights/market-dynamics/uae-living" target="_blank" rel="noopener">jll.com</a></li>
<li>Cavendish Maxwell: <a href="https://cavendishmaxwell.com/" target="_blank" rel="noopener">cavendishmaxwell.com</a></li>
<li>ValuStrat — Dubai Real Estate Review Q3 2026: <a href="https://valustrat.com/products/dubai-real-estate-review-q3-2026" target="_blank" rel="noopener">valustrat.com</a></li>
<li>DXBinteract — Market Reports Q3 2026: <a href="https://dxbinteract.com/market-reports/2026/Q3" target="_blank" rel="noopener">dxbinteract.com</a></li>
<li>Knight Frank — Press Releases: <a href="https://www.knightfrank.ae/newsroom/press-release" target="_blank" rel="noopener">knightfrank.ae</a></li>
<li>Dubai Real Estate Data — Yields: <a href="https://www.dubairealestatedata.com/yields" target="_blank" rel="noopener">dubairealestatedata.com/yields</a></li>
</ol>
<h4>Media republications (T4; original to be verified)</h4>
<ol>
<li>None (this business line admits English sources only; Chinese-language sources are excluded; policy: <code>engine/docs/source-language-policy.md</code>). Reuters / FT and similar English media serve as leads only and are not used as numeric evidence.</li>
</ol>
</div>

<div class="disc"><strong>Definition and boundary statement:</strong> this report is an Investment Analysis &amp; Due Diligence baseline (2026-12 rebuilt first edition); facts and inferences are separated, self-computed values are labelled "assumption product / self-computed"; price, rent and yield definitions are presented side by side and never merged; no specific buy/sell price, leverage ratio or position sizing is given. Data cut-off 2026-12, report version v1.0, reading date 2026-12-28. Thresholds and signal rules are "pre-calibrated (ex-ante)"; first interim backtest 2027-06.</div>
