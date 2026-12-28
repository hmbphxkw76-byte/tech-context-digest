# Global · Social Structure & Stratification · First Baseline Report (2026-12)

> Business line: society/social-structure · Type: policy-analysis · Cycle: baseline (first baseline after rebuild)
> Report version: v1.0 (fixed for first baseline) · Reading timestamp: 2026-12-28 · Data cutoff: 2026-12
> Report URL: https://github.com/hmbphxkw76-byte/tech-context-digest/blob/main/content/society/social-structure/reports/en/2026-12_baseline_report.html
> Audience: social policy researchers, population and labour statistics analysts, public services and welfare agencies (business-config §2)
> Conclusion boundary: framework-level explanations and verifiable information only; not psychological, legal or medical case advice; no extrapolation to individual behaviour.

**New-information statistics module**

| Item | Count | Notes |
|---|---|---|
| New this period | 5 | Indicators with newly obtained official English readings: K01 world population baseline, K04 EU ageing, K05 urbanization, K07 Japan/Korea/EU employment, K06 health coverage direction |
| Corrections | 0 | The "corrected facts list" is empty; no old conclusion needs overturning against the old baseline (2026-11) |
| Unchanged | 3 | K02 household structure, K03 OECD-calibre Gini point value, K08 education attainment and mobility — no update obtained; prior registration retained and marked "to be verified" |
| Assumption verification progress | 1/6 | Media-relay value item eliminated (all values this round traced to official English sources); remaining 5 in §8 U-01–U-06 |

> Comparison base period is the old baseline `content/society/social-structure/reports/2026-11_baseline_report.html` (removed during cleanup; survives only in git history). This report is the **first baseline after rebuild**, dated 2026-12, version v1.0; a baseline is never rerun, and structural changes affect only subsequent new baselines.

---

## I. Executive Summary

**One-line positioning**: Social structure and stratification monitoring treats official statistics and survey microdata as the sole admissible layer; this baseline locks the calibres for population, households, distribution, employment, social protection and urbanization; event interpretation and the annual ledger roll forward on top of the baseline.

**Core judgements**

1. **Population baseline**: UN World Population Prospects 2024 estimates the 2024 world population at about 8.2 billion, projected to peak around 10.3 billion in the mid-2080s and return to about 10.2 billion by 2100; as of 2024, population size has already peaked in 63 countries and areas (including China, Germany, Japan and the Russian Federation), whose combined population is projected to decline by 14% over the next 30 years. (K01 / RL-01) [verified]
2. **Spread of ultra-low fertility**: WPP 2024 reports that total fertility is below 2.1 in more than half of all countries and areas and below 1.4 in nearly one fifth (including China, Italy, the Republic of Korea and Spain); Korea's 2025 TFR is 0.799 (KOSIS), consistent with the "ultra-low fertility" grouping. (K01 / RL-01) [verified]
3. **EU ageing**: Eurostat's *Demography of Europe 2026* shows the EU share aged 65+ rising from 17% in 2005 to 22% in 2025 (about 99 million people), with median age 44.9 years (39.6 in 2005); the UK old-age-dependency ratio stands at 285 in mid-2025. (K04 / RL-03) [verified]
4. **Urbanization**: UN World Urbanization Prospects 2025 shows about 45% of the global population living in cities in 2025 (about 20% in 1950), 33 megacities, projected to rise to 37 by 2050; the rural-urban definition must be stated. (K05) [verified]
5. **Employment calibres side by side**: Japan seasonally adjusted unemployment 2.5% (Nov 2026), Korea 2.0% (employment-to-population ratio 63.2%) and EU 6.2% (Oct 2026); ILO calibre and national self-reported calibre are reported separately. (K07 / RL-05) [partially verified: single official source, no second-source cross-check completed]
6. **Inequality and social-protection gaps**: under the World Bank Poverty and Inequality Platform the US Gini index is 41.8 for 2024 (0–100 scale, about 0.418); the World Bank states that about 4.6 billion people lack essential health services and 2 billion face severe financial hardship from health spending, with coverage stagnating since 2015. (K03 / K06) [partially verified]

**One-line regime read**: Major advanced economies sit in a stacked state of "approaching population peak + crossing ageing thresholds + entrenched ultra-low fertility"; the monitoring focus shifts from "how fast it grows" to "how the structure stratifies and how calibres align".

**Timeline highlights**: UN WPP 2024 (2024-07), UN WUP 2025 (2025-11), Japan 2025 Census recalculation (from 2025-10), Korea 2025 population projections (2026 edition), Eurostat Demography 2026, ONS mid-2025 population estimates (2026-10-01). See §VII.

**Interpretation note**: text basis is official statistics / survey microdata / methodological documents, each item carrying a URL (§IX); validity follows the 2026-12-28 reading timestamp; the summary contains only verified and partially verified items, while inference and assumptions sink to the evidence layer. Signal thresholds and red lines are "pre-calibrated (ex-ante)", with the first interim back-test in 2027-06.

---

## II. Policy Ledger and Monitoring Mechanism

### 2.1 Ledger structure (field definitions)

The ledger is the live-value carrier `data/processed/society/social-structure/social_structure_ledger.md`; the source registry is `source_registry.json` in the same directory. Fields:

| Field | Definition | Calibre / example |
|---|---|---|
| Indicator ID | K01–K08 (signals) / RL-01–RL-05 (red lines) / G01–G05 (policy framework) | one-to-one mapping, no mixing |
| Previous / current value / change | rolling baseline comparison | first baseline has no previous value |
| Source | official statistics URL + table number / version date | media relay only as a lead, marked "verify against original" |
| Calibre | resident / household-registration / family-household separated; pre-tax / disposable income separated | population ≠ household; Gini ≠ quintile ratio |
| Updated | yes / no + update time | verification runs do not bump the version |
| Corrected-facts list | anti-regression: conclusions conflicting with the list must not return | empty at first, appended item by item |

### 2.2 Monitoring cadence and triggers

**Main cadence (event-triggered single reports)**: release of census / major sample survey results → population and household topic; release of income and distribution statistics → inequality topic; changes in social security legislation and coverage → welfare topic; urbanization and administrative-division adjustments → urbanization topic; major public crises (disaster / pandemic / accident) → risk topic.

**Annual ledger review**: UN World Population Prospects update → population baseline; OECD Social and Welfare Statistics update → welfare baseline; national statistical yearbooks → structural baseline; annual ledger review → update calibre conflicts and the corrected-facts list.

**Leading-signal standard matrix**: ① population and household statistics; ② income and distribution surveys; ③ employment and labour participation; ④ ageing and dependency ratios; ⑤ social protection coverage; ⑥ urbanization and communities.

**Distortion-signal list**: single-year census fluctuations; treating household-registration calibre as resident calibre; treating survey-sample fluctuation as trend; treating coverage as benefit level; treating urbanization rate as urban quality of life.

### 2.3 Official publication channel list (P0–P5)

| Priority | Channel | Official URL | Update mechanism | Verified this period |
|---|---|---|---|---|
| P0 | Statistics Bureau of Japan (English site) | https://www.stat.go.jp/english/ | population estimates / census / labour force survey | verified (entry) |
| P0 | KOSIS (English site) | https://kosis.kr/eng/ | population / household / employment | verified (entry) |
| P1 | UN World Population Prospects | https://population.un.org/wpp/ | quadrennial | verified |
| P1 | UN World Urbanization Prospects | https://population.un.org/wup/ | annual / irregular | verified |
| P1 | UN WPP 2024 press release | https://www.un.org/sustainabledevelopment/blog/2024/07/press-release-wpp2024/ | per revision | verified |
| P1 | UN WUP 2025 launch advisory | https://www.un.org/sustainabledevelopment/blog/2025/11/media-advisory-wup2025/ | per revision | verified |
| P2 | Eurostat (demography / labour / news) | https://ec.europa.eu/eurostat/web/main/home | rolling | verified (entry) |
| P2 | ONS (UK Office for National Statistics) | https://www.ons.gov.uk/ | rolling | verified (entry) |
| P2 | World Bank WDI / PIP / UHC | https://data.worldbank.org/ · https://www.worldbank.org/en/topic/universalhealthcoverage | annual | partially verified (entry) |
| P2 | OECD Data / Income Distribution Database | https://data.oecd.org/inequality/income-inequality.htm | annual | unverified (Cloudflare block, entry registered only) |
| P2 | ILOSTAT | https://ilostat.ilo.org/ | annual | unverified (Cloudflare block, entry registered only) |
| P2 | UN Data | https://data.un.org/ | annual | unverified |
| P4 | UN DESA | https://www.un.org/en/desa/ | world social reports | unverified |
| P4 | WHO | https://www.who.int/ | health statistics | unverified |
| P4 | UN-Habitat | https://unhabitat.org/ | city reports | unverified |

Channel grading follows business-config §4: P0 official statistical databases / raw survey files are the sole directly admissible layer; P1 official yearbooks / report PDFs (record version, release date, table number); P2 international organisation portals (extraction date required); P3 English media (leads only); P4 industry bodies and think tanks (cross-validation direction); P5 official questionnaires / methodological documents (final arbiter of calibre and comparability).

### 2.4 Signal-rule thresholds (K01–K08, ex-ante pre-calibration)

| ID | Object | Class | Green | Yellow | Warning red | Hard red | Baseline status |
|---|---|---|---|---|---|---|---|
| K01 | Natural population growth | L1 | positive growth | growth approaching zero | turns negative | 2 consecutive years negative | yellow (world still growing but growth approaching zero; 63 countries peaked) |
| K02 | Households and structure | L2 | stable | mean household size falling | household growth stalls | mean <2.0 persons | grey (blind spot in English sources; prior value 42.27%) |
| K03 | Income inequality (Gini) | L2 | <0.35 | 0.35–0.40 | >0.40 | >0.45 for 2 years | yellow (US 0–100 scale 41.8 ≈ 0.418, at the edge of the 0.40 line) |
| K04 | Ageing rate | L2 | <14% | 14–21% | >21% | >28% | yellow (EU 22% crosses the 21% warning line; Japan prior value ~29.3% pending adjudication) |
| K05 | Urbanization rate | L3 | steady increase | growth slows | signs of counter-urbanization | urbanization rate falls | green (45%, steady increase; definition required) |
| K06 | Social protection coverage | L2 | ≥90% | 70–90% | <70% | <50% | yellow (4.6 billion lack essential health services; branch-level data pending) |
| K07 | Unemployment / participation | L1 | unemployment falling | flat | rises for 2 periods | high unemployment with falling participation | green (Japan 2.5% / Korea 2.0% / EU 6.2%; calibres side by side) |
| K08 | Education attainment and mobility | L3 | intergenerational mobility improving | flat | mobility slowing | signs of entrenchment | grey (no UNESCO/OECD English point value this round) |

### 2.5 Structural red-line register (RL-01–RL-05)

| ID | Object | Hard threshold | Action on trigger | Baseline status |
|---|---|---|---|---|
| RL-01 | Population structure | 2 consecutive years of negative growth | recalculate long-run demand and public finance assumptions | not triggered (world aggregate still growing) |
| RL-02 | Income distribution | Gini >0.45 for 2 consecutive years | recalculate social stability and consumption-structure assumptions | not triggered (US 0.418, below 0.45) |
| RL-03 | Ageing | 65+ share >28% or total dependency ratio >60% | recalculate pension and long-term care assumptions | pending adjudication (Japan prior value ~29.3% above 28%; return to original) |
| RL-04 | Social protection | main branch coverage <50% | recalculate poverty and safety-net assumptions | not triggered (no branch-level point value; cannot judge) |
| RL-05 | Employment | high unemployment with persistently falling participation | recalculate household income and demand assumptions | not triggered (Japan / Korea / EU readings low) |

### 2.6 Policy-framework review list (G01–G05)

| ID | Policy item | Official entry | Review cycle |
|---|---|---|---|
| G01 | Population and family policy | national statistics / competent authorities (SBJ, KOSIS, ONS, Eurostat) | event-triggered + annual |
| G02 | Income distribution and taxation | national statistics offices / tax authorities, World Bank PIP | annual |
| G03 | Social security and welfare | competent authorities + ILO | event-triggered + annual |
| G04 | Urbanization and communities | competent authorities + UN-Habitat | annual |
| G05 | Risk and public crises | competent emergency authorities + WHO | event-triggered + annual |

Rules: items without an official original are marked "unverified"; an entry page is not a clause page; any change → immediately recalculate affected conclusions.

### 2.7 Research core: cycle positioning and transmission quantification

- **Cycle positioning**: the project is in a "calibre-baseline establishment phase": official statistics / survey microdata form the admissible layer, and event interpretation awaits triggers (inference, basis in §I).
- **Transmission quantification (ex-ante pre-calibration)**: the transmission lag from structural indicators to policy response is an analytical estimate (inference, not official statistics), back-filled after event triggers; no empirical elasticity coefficients are given in this report.
- **Policy modelling**: the policy framework enters the model through the G01–G05 official-entry review list; policy multipliers have no verifiable source and are not entered.

---

## III. Structural Framework Overview

### 3.1 Layer map

| Layer | Representative files / data | Force | Monitoring focus |
|---|---|---|---|
| L1 International standards / conventions | UN population statistics standards; UN WPP / WUP; ILO labour statistics standards | calibre and definition framework | versions, definitions and estimation methods side by side |
| L2 National statistics | Japan population estimates / Population Census; Korea KOSIS; ONS; Eurostat | official statistical constraint | resident / household-registration / family-household separated |
| L3 Survey microdata | labour force surveys; household income and expenditure surveys; census samples | raw surveys | sample, weighting and error calibres |
| L4 Policy texts | social security regulations; population and family policy; urban planning | policy constraint | coverage ≠ expenditure; text ≠ implementation |

### 3.2 Indicator map (cross-country comparison)

| Country / area | 65+ share | Reference year | Calibre | Source | Verification status |
|---|---|---|---|---|---|
| EU | 22% | 2025-01-01 | 65+ share of total population | Eurostat Demography 2026 | verified |
| Japan | ~29.3% | to be verified (prior) | 65+ share of total population | SBJ population estimates | partially verified |
| Korea | 21.21% | 2025 resident registration | 65+ share | MOIS (prior registration) | partially verified |
| UK | to be added (90+ = 645,000) | mid-2025 | population aged 90+ | ONS | verified |
| World | no point value | 2024 | 65+ share | UN WPP 2024 | to be verified |

Cross-country comparison uses no single "ranking" column; the calibre columns (definition / year / income calibre / data source) must appear side by side (business-config §12).

### 3.3 Framework evolution

| Year | Event | Significance | Verification status |
|---|---|---|---|
| 1950s | UN population statistics system established | WPP published continuously since the 1950s, forming the cross-country estimates/projections baseline | verified |
| 2024-07 | UN WPP 2024 (28th edition) released | 8.2 billion in 2024, peak in the mid-2080s; based on 1,910 censuses (1950–2023) and 3,189 sample surveys | verified |
| 2025-11 | UN WUP 2025 summary released | 45% urban in 2025, 33 megacities; unified "Degree of Urbanization" method used for the first time | verified |
| from 2025-10 | Japan 2025 Population Census recalculation | population estimates recalculated using complete census counts (2025-10 to 2026-05) | partially verified |
| 2026 | Eurostat *Demography of Europe 2026* | EU 65+ share 22% (2025), median age 44.9 | verified |
| 2026-10 | ONS mid-2025 population estimates | UK 69.5 million; net international migration 222,900; old-age-dependency ratio 285 | verified |

### 3.4 Terminology distinctions (not interchangeable)

- **Population ≠ households**: resident / household-registration / household counts are reported separately.
- **Gini coefficient ≠ income quintile ratio**: different inequality measures require year and income definition (pre-tax / disposable); the World Bank PIP uses a 0–100 scale while the OECD uses a 0–1 disposable-income scale, so they are not directly comparable.
- **Ageing rate ≠ dependency ratio**: the 65+ share and the total dependency ratio (child + old-age) are reported separately; the ONS old-age-dependency ratio (OADR) is pensionable-age persons per 1,000 working-age persons, a different calibre from the total dependency ratio.
- **Urban population ≠ uniform urbanization calibre**: national urban-rural definitions differ; cross-country comparison must state the definition; WUP 2025 uses a unified Degree of Urbanization method for the first time.
- **Social protection coverage ≠ social protection expenditure**: coverage and expenditure shares are reported separately.
- **Unemployment rate ≠ labour force participation rate**: ILO calibre and national self-reported calibre are reported separately; leaving the labour force is not the same as improved employment.

---

## IV. Group-by-Group Interpretation of Key Strata

### 4.1 Older population (EU / Japan / Korea / UK)

**Data excerpt**: the EU 65+ share rose from 17% in 2005 to 22% in 2025 (about 99 million people), with 80+ at 6% and median age 44.9; the UK had an estimated 645,000 people aged 90+ and 16,400 centenarians in 2025, with a mid-2025 OADR of 285; Japan's 65+ share is about 29.3% and Korea's 2025 resident-registration 65+ share is 21.21% (prior registration values). [partially verified]

**Interpretation**: on K04 (ageing rate), the EU 22% has crossed the 21% warning line and Japan's prior value of about 29.3% touches the 28% hard-red band; monitoring must pair the "65+ share" with the "total dependency ratio" and state the calibre (resident / resident-registration / household-registration). Whether RL-03 is triggered for Japan is **pending adjudication**.

**Official sources / companions**: Eurostat Demography 2026; ONS Ageing; SBJ population estimates; MOIS resident-registration statistics.

Sources: https://ec.europa.eu/eurostat/web/interactive-publications/demography-2026 ; https://www.ons.gov.uk/peoplepopulationandcommunity/birthsdeathsandmarriages/ageing ; https://www.stat.go.jp/data/jinsui/ ; https://www.mois.go.kr/

### 4.2 Household structure (Korea single-person households)

**Data excerpt**: Korea's 2025 resident-registration single-person households account for 42.27% (prior baseline value); this round's English official sources (KOSIS English homepage, Statistics Bureau of Japan English site) did not cover the latest single-person-household share. [to be verified]

**Interpretation**: K02 (households and structure) monitoring must separate "total households", "mean household size" and "single-person-household share"; rising single-person households compound with ageing and urbanization, affecting housing, care and community-service demand. Ambiguity side by side: resident-registration calibre ≠ resident calibre; a rising single-person share does not mean family functions disappear and must be paired with intergenerational co-residence rates.

**Official sources / companions**: MOIS *Resident Registration Population Statistics*; KOSIS household statistics.

Sources: https://www.mois.go.kr/ ; https://kosis.kr/

### 4.3 Income inequality (Gini calibre)

**Data excerpt**: the World Bank Poverty and Inequality Platform Gini is built on primary household survey data (high-income economies mostly from the Luxembourg Income Study), with the United States at 41.8 for 2024 (0–100 scale); the OECD Income Distribution Database uses a household disposable-income calibre (0–1) and its table values were not obtained this round. [partially verified]

**Interpretation**: K03 (income inequality) requires pre-tax / disposable-income calibres and scales (0–1 / 0–100) side by side; the Gini, the income quintile ratio and the Palma ratio are not interchangeable. On the World Bank PIP scale, the US 0.418 sits at the upper edge of the K03 yellow band (at the 0.40 line); country mapping remains to be filled.

**Official sources / companions**: World Bank Poverty and Inequality Platform; OECD Income Distribution Database (entry unverified).

Sources: https://data.worldbank.org/indicator/SI.POV.GINI ; https://data.oecd.org/inequality/income-inequality.htm

### 4.4 Employment and labour participation

**Data excerpt**: Japan seasonally adjusted unemployment 2.5% (Nov 2026); Korea unemployment 2.0% and employment-to-population ratio 63.2% (Nov 2026); EU unemployment 6.2% (Oct 2026). [partially verified: each is a single official source]

**Interpretation**: K07 (unemployment / participation) requires ILO and self-reported calibres side by side; when unemployment falls but participation also falls, the employment rate must be used to re-check so that exits from the labour force are not misread as employment improvement. Values here are national self-reported calibres; ILO calibres remain to be added.

**Official sources / companions**: Japan Labour Force Survey (Basic Tabulation); Korea KOSIS economically active population; Eurostat unemployment statistics.

Sources: https://www.stat.go.jp/english/ ; https://kosis.kr/eng/ ; https://ec.europa.eu/eurostat/web/main/home

### 4.5 Urbanization and settlement structure

**Data excerpt**: UN WUP 2025 shows about 45% of the global population living in cities in 2025 (20% in 1950), 33 megacities (8 in 1975) projected to rise to 37 by 2050; the town share fell from 40% in 1950 to 36% in 2025 and rural areas hold 19%. [verified]

**Interpretation**: K05 (urbanization rate) requires the urban-rural definition; WUP 2025 adopts a unified "Degree of Urbanization" method, splitting settlements into city / town / rural for comparable estimates. The urbanization rate is not urban quality of life and must be paired with infrastructure, housing and public-service indicators.

**Official sources / companions**: UN World Urbanization Prospects 2025.

Sources: https://www.un.org/sustainabledevelopment/blog/2025/11/media-advisory-wup2025/ ; https://population.un.org/wup/

### 4.6 World population baseline and ultra-low fertility (UN WPP 2024)

**Data excerpt**: UN WPP 2024 estimates the 2024 world population at about 8.2 billion, projected to peak around 10.3 billion in the mid-2080s and return to about 10.2 billion by 2100; population size has already peaked in 63 countries and areas as of 2024, whose combined population is projected to decline by 14% over the next 30 years; a further 48 countries are projected to peak between 2025 and 2054. Total fertility is below 2.1 in more than half of all countries and areas and below 1.4 in nearly one fifth. By the late 2070s, the number of persons aged 65+ is projected to surpass the number of children under 18. [verified]

**Interpretation**: the baseline anchor for K01 (natural population growth) and RL-01 (population structure); the peaked group and still-growing regions are reported separately, with no single global trend extrapolation. Ultra-low fertility and population peaking occur together and are the core mechanism turning K01 from green to yellow.

**Official sources / companions**: UN WPP 2024 data portal and press release.

Sources: https://population.un.org/wpp/ ; https://www.un.org/sustainabledevelopment/blog/2024/07/press-release-wpp2024/

---

## V. Impact-Object Matrix

The matrix expands as "structural indicator × affected party × impact direction", with calibre basis and indicator pointers per cell; this is a baseline, and impact magnitudes are back-filled after event triggers.

| Structural indicator | Affected party | Impact direction | Basis / pointer |
|---|---|---|---|
| Natural population growth (K01 / RL-01) | policymakers | persistent negative growth → recalculate long-run demand and public finance assumptions | UN WPP 2024; [G01] |
| Household structure (K02) | public services / welfare agencies | rising single-person households → recalculate housing, care and community demand | resident registration / household surveys (to be verified); [G01] |
| Income inequality (K03 / RL-02) | policymakers / research bodies | rising Gini → recalculate consumption structure and social stability assumptions | World Bank PIP / OECD calibres; [G02] |
| Ageing rate (K04 / RL-03) | pension / long-term care bodies | 65+ share crossing thresholds → recalculate pension and care assumptions | Eurostat / ONS / national statistics; [G03] |
| Urbanization rate (K05) | urban planning / communities | slowing growth or counter-urbanization → recalculate infrastructure investment | UN WUP 2025; [G04] |
| Social protection coverage (K06 / RL-04) | welfare / safety-net bodies | falling coverage → recalculate poverty and safety-net assumptions | World Bank UHC / ILO (to be verified); [G03] |
| Unemployment / participation (K07 / RL-05) | labour / statistics bodies | high unemployment with falling participation → recalculate household income assumptions | self-reported / ILOSTAT; [G02] |
| Health coverage (K06) | health policy / welfare bodies | 4.6 billion lacking essential health services → recalculate fiscal sustainability assumptions | World Bank UHC; [G03] |

**Decision cards**

**DC-1 Population peaking and ultra-low fertility run together; calibre layering is the decision premise**

| Field | Content |
|---|---|
| conclusion | The world population is still growing but 63 countries have peaked and nearly one fifth of countries are in ultra-low fertility; monitor with three separate calibres of population / household / fertility (verified). |
| evidence_strength | strong (UN WPP 2024 press release + data portal, dual-source agreement) |
| confidence | 0.80 (high) |
| trigger | 65+ share crossing 21% warning line or 28% hard red; 2 consecutive years of negative population growth (RL-01); TFR persistently <1.4. |
| counter_evidence | Latest annual point values for Japan / Korea not verified item by item against originals (U-01 / U-02). |
| sufficiency | direction is decidable; country point values need official table numbers. |

**DC-2 Ageing and employment calibres must be paired; no direct cross-country ranking**

| Field | Content |
|---|---|
| conclusion | The EU 65+ share of 22% crosses the 21% warning line; Japanese / Korean self-reported calibres must be separated from ILO calibres, and leaving the labour force is not employment improvement (partially verified). |
| evidence_strength | medium (single official sources from Eurostat / ONS / national statistics; no second-source cross-check completed) |
| confidence | 0.70 (medium-high) |
| trigger | ageing threshold crossed with the total dependency ratio rising in parallel; high unemployment with falling participation (RL-05). |
| counter_evidence | OECD / ILOSTAT entries blocked by Cloudflare; ILO calibres missing. |
| sufficiency | calibre rules are decidable; cross-country mapping and ILO calibres remain to be added. |

**DC-3 Inequality and social-protection coverage have measurement gaps; no point-value decisions**

| Field | Content |
|---|---|
| conclusion | Gini differs by scale and income definition (0–1 / 0–100; pre-tax / disposable), and coverage cannot be conflated with benefit level (partially verified). |
| evidence_strength | weak (single official source + methodological document) |
| confidence | 0.40 (low) |
| trigger | Gini >0.40 (after calibre harmonization) or main-branch coverage <50% (RL-04). |
| counter_evidence | OECD IDD table values and branch-level social security coverage not obtained. |
| sufficiency | a harmonised Gini and social-security coverage series is needed before deciding. |

---

## VI. Compliance Response Recommendations (Recommendation Chapter)

**Conclusion boundary**: this chapter contains "recommendations", separated from facts; it is not psychological, legal or medical case advice and does not extrapolate to individuals. Where the original text is ambiguous, multiple readings are listed side by side rather than silently choosing one.

### 6.1 Recommendation list

- **Official-statistics traceback SOP (recommendation)**: population, income and employment conclusions must be traced back to official statistical databases / raw survey files; an entry page is not a clause page; when Cloudflare blocks access, switch to official press releases / publication pages and note "entry not obtained".
- **Calibres side by side (recommendation)**: resident / household-registration / family-household; pre-tax / disposable income; 0–1 / 0–100 scales; coverage / expenditure share; ILO / self-reported calibres are all reported separately.
- **Version and table-number labelling (recommendation)**: UN WPP / WUP / Eurostat / ONS / Japan statistics citations must state version, year and table number; cross-country comparison lists definitions and years side by side.
- **Inequality measurement (recommendation)**: the Gini, the income quintile ratio and the Palma ratio are not interchangeable; state the income definition and scale.
- **Conclusion boundary (recommendation)**: no extrapolation to individuals and no individual career-planning advice; event interpretation starts only after triggers.

### 6.2 Open-items list

- Japan's latest official 65+ point value and table number (to be verified, for RL-03 adjudication).
- Calibre mapping between Korean resident-registration statistics and KOSIS / 통계청.
- OECD Income Distribution Database disposable-income Gini table values (entry blocked).
- Official originals for branch-level social security coverage and expenditure shares by country.
- ILOSTAT unemployment / participation series in ILO calibre (entry blocked).
- English official source for the latest single-person-household share.

### 6.3 Scenario slices

**Scenario slice · Policy-making**: use UN WPP / WUP / national statistical office data as the policy baseline, prioritising population peaking (K01 / RL-01), ageing threshold crossings (K04 / RL-03) and household-structure change (K02); thresholds and signal rules are "pre-calibrated (ex-ante)", with the first interim back-test in 2027-06. (Source: business-config §13, pointer)

**Scenario slice · Research reference**: cross-country comparison uniformly labels definition, year and income calibre; population, household, inequality and employment calibres are listed side by side; media relay is only a lead and must be checked against official pages. (Source: business-config §3 / §11, pointer)

### 6.4 Action-protocol cards

**Immediate action · A1 RL-03 adjudication and red-line monitoring**
- Trigger condition: official original confirms Japan 65+ share >28%, or any of RL-01–RL-05 is triggered.
- Threshold: RL-03 (65+ >28% or total dependency ratio >60%) and the other RL hard thresholds (see §2.4 / §2.5).
- Responsible role: business line owner.
- Deadline: adjudication completed within 30 days of the official original's release.
- Observable verification metric: ledger update record + corrected-facts list + official URL / table number.

**Continuous observation · A2 K01 / K04 / K06 yellow lights**
- Trigger condition: population growth approaching zero, ageing crossing the 21% warning line, widening health-coverage gap.
- Threshold: K01 / K04 / K06 yellow-light thresholds (see §2.4).
- Responsible role: monitoring post.
- Deadline: traceback to official statistical originals within 48 hours of the trigger; decide whether to escalate to an event report.
- Observable verification metric: official URL, table number and verification status registration.

**Archive only · A3 Annual ledger review**
- Trigger condition: annual review node / UN WPP update.
- Threshold: one review per year.
- Responsible role: annual review.
- Deadline: annual.
- Observable verification metric: ledger version and archive record.

---

## VII. Effective Timeline

| Data / mechanism | Key node | Date | Basis |
|---|---|---|---|
| UN World Population Prospects 28th edition | 8.2 billion, mid-2080s peak | 2024-07-11 | population.un.org/wpp |
| UN World Urbanization Prospects 2025 summary | 45% urban, 33 megacities | 2025-11-18 | population.un.org/wup |
| Japan 2025 Population Census recalculation | population estimates recalculated on complete census counts | from 2025-10 | stat.go.jp |
| Korea 2025 population projections / KOSIS key indicators | TFR 0.799, life expectancy 84.0 | 2026 edition | kosis.kr/eng |
| Eurostat *Demography of Europe 2026* | EU 65+ share 22%, median age 44.9 | 2026 edition | ec.europa.eu/eurostat |
| ONS mid-2025 population estimates | UK 69.5 million, net migration 222,900 | 2026-10-01 | ons.gov.uk |
| Eurostat monthly temporary-protection statistics | 4.38 million granted (2026-10-31) | 2026-12-22 | ec.europa.eu/eurostat |

### 7.1 Pending and pending-detail list

- UN WPP 2026 edition and the next round of national census results (to be tracked).
- Japan's latest 65+ point value and RL-03 adjudication (to be verified).
- OECD IDD disposable-income Gini table values (entry blocked, to be verified).
- Annual data on social security coverage and expenditure shares by country (to be verified).
- ILOSTAT calibre series (entry blocked, to be verified).

---

## VIII. Data Governance and Limitations

### 8.1 Source grading (pointer)

Sources follow the four-layer grading and P0–P5 acquisition priorities of business-config §4 (pointer, body not reproduced): official first-hand sources (national statistics offices / official databases / raw survey files) are the sole directly admissible layer; industry bodies (official survey agencies, Pew Research as leads only); listing portals / databases (World Bank WDI, UN Data, OECD Data, national microdata portals, extraction date required); media relay (must be marked "verify against original" and never treated as equal to official first-hand).

### 8.2 Text validity and version governance

- **Reading timestamp**: 2026-12-28; portal snapshots must state extraction date and table number.
- **Version governance**: this report is v1.0 (fixed for the first baseline after rebuild); verification/convergence runs do not bump the version and only state the "reading timestamp".
- **Baseline attribute**: this report is the comparison anchor for later event interpretation and the annual ledger; a baseline is never rerun, and structural changes affect only subsequent new baselines.

### 8.3 Verification-status statistics

- **Verified**: key UN WPP 2024 estimates (dual source), UN WUP 2025 urban population (dual source), EU ageing and urbanization (Eurostat + UN), UK older-age population (two ONS products).
- **Partially verified**: Japan population and unemployment, Korea population and employment, EU population and unemployment, EU temporary protection, World Bank Gini (all single official sources, no second-source cross-check); Japan / Korea 65+ prior values.
- **Inference**: "direction / magnitude" in the impact-object matrix is directional judgement; the K03 yellow reading depends on scale conversion.
- **Assumptions**: 6 registered; 1 verified this baseline (the media-relay item was eliminated), the remaining 5 pending.

### 8.4 Unverified list (U-01–U-06)

| ID | Unverified item | Impact and handling |
|---|---|---|
| U-01 | Japan's latest official 65+ point value and table number | affects RL-03 adjudication; return to SBJ population-estimate table numbers |
| U-02 | Calibre mapping between Korean resident-registration statistics and KOSIS / 통계청 | two calibres side by side, never merged |
| U-03 | OECD Income Distribution Database disposable-income Gini table values | entry blocked by Cloudflare; switch to OECD publications / press-release path |
| U-04 | Branch-level social security coverage and expenditure shares by country | K06 / RL-04 give threshold and direction only, no point value |
| U-05 | ILOSTAT unemployment / participation in ILO calibre | entry blocked; K07 temporarily uses self-reported calibres |
| U-06 | Media-relayed household-structure and social-expenditure values | this round fully traced to official sources; **this item is now closed** (assumption verification progress 1/6) |

### 8.5 Interpretation limitations

- This baseline handles only official statistics and policy texts; it does not collect opinion reactions, does not extrapolate to individuals and does not cite anonymous sources.
- "Impact magnitudes" of structural indicators require back-filling after event triggers; this baseline matrix gives only direction and calibre basis.
- The corrected-facts list is empty at first; corrections are appended item by item to prevent regression.
- This topic has no fact-card library (engine/fact_cards/); the body cites via indicator IDs + pointers (K / RL / G); no [FC-…] pointers were fabricated.

---

## IX. Source List

Grouped by source grade, with full URLs for point-by-point traceback; media relay would be marked "verify against original" (no media was directly cited this period).

**Official first-hand (P0 / P1)**

- Statistics Bureau of Japan (English site) — https://www.stat.go.jp/english/
- Japan Result of the Population Estimates — https://www.stat.go.jp/english/data/jinsui/2.html
- KOSIS (English site) — https://kosis.kr/eng/
- UN World Population Prospects 2024 — https://population.un.org/wpp/
- UN WPP 2024 press release — https://www.un.org/sustainabledevelopment/blog/2024/07/press-release-wpp2024/
- UN World Urbanization Prospects — https://population.un.org/wup/
- UN WUP 2025 launch advisory — https://www.un.org/sustainabledevelopment/blog/2025/11/media-advisory-wup2025/
- Eurostat home (key indicators) — https://ec.europa.eu/eurostat/web/main/home
- Eurostat Demography of Europe 2026 — https://ec.europa.eu/eurostat/web/interactive-publications/demography-2026
- Eurostat news (temporary protection) — https://ec.europa.eu/eurostat/web/products-eurostat-news/w/ddn-20261222-3
- ONS mid-2025 population estimates — https://www.ons.gov.uk/peoplepopulationandcommunity/populationandmigration/populationestimates/bulletins/annualmidyearpopulationestimates/mid2025
- ONS Ageing — https://www.ons.gov.uk/peoplepopulationandcommunity/birthsdeathsandmarriages/ageing
- World Bank Gini index (PIP) — https://data.worldbank.org/indicator/SI.POV.GINI
- World Bank Universal Health Coverage — https://www.worldbank.org/en/topic/universalhealthcoverage

**Industry bodies (P4)**

- National Institute of Population and Social Security Research — https://www.ipss.go.jp/

**Listing portals (reference only)**

- OECD Income Distribution Database — https://data.oecd.org/inequality/income-inequality.htm (reference, entry unverified)
- OECD Data — https://data.oecd.org/ (reference, entry unverified)
- ILOSTAT — https://ilostat.ilo.org/ (reference, entry unverified)
- UN Data — https://data.un.org/ (reference, unverified)
- UN DESA — https://www.un.org/en/desa/ (unverified)
- WHO — https://www.who.int/ (unverified)
- UN-Habitat — https://unhabitat.org/ (unverified)

**Conclusion boundary and version governance**: this report provides framework-level explanations and verifiable information only, and is not psychological, legal or medical case advice, nor does it extrapolate to individuals. Report version v1.0 (fixed for the first baseline after rebuild); verification/convergence runs do not bump the version and only state the "reading timestamp". Signal thresholds and red lines are "pre-calibrated (ex-ante)", with the first interim back-test in 2027-06. Data cutoff 2026-12; source grading and the unverified list appear in §VIII.

---

| Version | Date | Change |
|---|---|---|
| v1.0 | 2026-12-28 | First baseline after rebuild (run_id 3c5ab4fbbe86, contract chain P1–P7); nine-section skeleton isomorphic with the old baseline (2026-11) |
