# Study Abroad Information and Decision-Making in 14 Countries · Inaugural Baseline Report

**Version**: v1.0 ｜ **Data cut-off**: 2026-11-21 ｜ **Coverage**: 14 countries × degree levels (29 combinations) ｜ **Source rule**: English-language official sources only (national ministries of education / immigration authorities / official study portals / university websites / multilateral organisations)

> This report is the v1.0 inaugural baseline and serves as the comparison anchor for all subsequent periodic updates. Its structure is a fixed nine-section anchor; the order and numbering must not be altered. Information-level labels: **Verified** / Partially verified / Inference / Assumption.

## 1. Key Takeaways (Summary)

**New information this issue**: **29** new framework and baseline readings for country × degree-level combinations; corrections **0**; unchanged **0**; assumption verification progress **0/14** (pre-calibrated ex-ante; first mid-term backtest window 2027-06).

<div class="slice">
  <p class="slice-head">Scenario slice · Study-placement decisions / Career decisions</p>
  <p>The primary scenario is study-placement decisions (school selection / track selection / cost estimation); the related scenario is career decisions (post-graduation work / residence transition); the secondary scenario is research reference (cross-country framework comparison). (Source: business-config Section 9, pointer)</p>
</div>

- The four Nordic countries generally charge tuition for English-taught master's programmes for non-EU students, while doctoral candidates mostly hold salaried positions; the cost structure differs from the UK/US model (Partially verified).
- France's public system applies differentiated fees for EU / non-EU students; the CTI-accredited engineering schools form a separate track (Verified).
- Post-graduation pathways in the Netherlands, Sweden, and Denmark are the key variable in the "study → work" transition (Verified).
- Aggregate tuition ranges for the US / Canada / Australia / New Zealand / Malaysia are largely absent from English-language official pages and must be verified school by school (Partially verified).
- Expansion of Hong Kong's research postgraduate places and HKPFS; Canada's 2024 regulations tighten non-degree pathways (Verified).
- Blind spot: English-language official pages for non-English-speaking countries and ISCED version mapping remain to be completed.

## 2. Global Study Abroad Market and Policy Trends

**Coverage matrix (14 countries × degree levels)**:

| Destination | Bachelor's | Master's | Doctoral | Engineering schools |
|---|---|---|---|---|
| United States | — | ✓ | ✓ | — |
| Singapore | — | ✓ | ✓ | — |
| Malaysia | ✓ | ✓ | — | — |
| Hong Kong | — | ✓ | ✓ | — |
| New Zealand | — | ✓ | ✓ | — |
| Australia | — | ✓ | ✓ | — |
| Canada | — | ✓ | ✓ | — |
| Finland | — | ✓ | ✓ | — |
| Ireland | — | ✓ | ✓ | — |
| Netherlands | — | ✓ | ✓ | — |
| Denmark | — | ✓ | ✓ | — |
| Norway | — | ✓ | ✓ | — |
| Sweden | — | ✓ | ✓ | — |
| France | — | ✓ | ✓ | ✓ |

**2.1 International student mobility**

- United States: IIE's *Open Doors* is the industry benchmark measure (enrolled stock + OPT), supported by the US Department of State ECA; the government student-record measure is SEVP / SEVIS. The two must not be conflated. [Source](https://opendoorsdata.org/)
- The latest US SEVP *SEVIS by the Numbers* uses calendar-year 2024 data; on 2026-07-17 DHS issued a final rule establishing fixed periods of stay and extension procedures for F academic students, J exchange visitors, and others. [Source](https://www.ice.gov/sevis)
- Canada: as of 2023-12-31, international students in Canada exceeded 930,000; study permit issuance rose +123% from 2019 to 2023; 2023 source countries: India 40%, China 10%, Philippines 5%. [Source](https://www.canada.ca/en/immigration-refugees-citizenship/corporate/transparency/transition-binders/deputy-minister-2024/international-students.html)
- Hong Kong: UGC-funded research postgraduate places increased from 7,200 to 9,600 in the 2030/31 academic year (approx. +30%); the Hong Kong PhD Fellowship Scheme increased from 400 to 550 fellowships in the 2029/30 academic year. [Source](https://www.ugc.edu.hk/eng/ugc/about/press_speech_other/press/2026/pr20260916.html)

**2.2 Recent destination-country policy developments**

| Destination | Policy development | Source |
|---|---|---|
| United States | DHS final rule (2026-07-17) sets fixed periods of stay; two Broadcast Messages were stayed by court injunctions and should not be cited | https://www.ice.gov/sevis |
| Canada | 2024 regulations: off-campus work capped at 24 hours per week; transferring institutions requires prior approval of a new study permit; DLI compliance reporting and LOA verification | https://www.canada.ca/en/immigration-refugees-citizenship/news/2024/11/new-international-student-program-regulations-take-effect.html |
| Hong Kong | Expansion of research postgraduate places and HKPFS; the Northern Metropolis University Town designated as an international higher-education hub | https://www.ugc.edu.hk/eng/ugc/about/press_speech_other/press/2026/pr20260916.html |
| Denmark | From 2026-10-01, the post-graduation job-seeker residence permit is adjusted (in some cases from a maximum of 3 years to 6 months or 1 year); accompanying spouses/partners generally no longer receive residence permits | https://www.nyidanmark.dk/en-GB/News-Front-Page/2026/09/SIRI---Nye-regler-for-studerende |
| France | Differentiated fees for non-EU students (master's €3,950/year); Eiffel Scholarship amounts increased from 2026-01 | https://www.campusfrance.org/en/tuition-fees-France |

**2.3 Trend assessment (Inference)**

- Destination-country policies overall show a divergence between "expanding high-end research places + tightening non-degree/language pathways": Hong Kong expands research places while Canada caps applications—opposite directions, but both point to structural optimisation.
- Nordic fees for non-EU students are now the norm, but the position-based (salaried) nature of doctoral study means "PhD cost" and "master's cost" cannot be compared on the same basis.

**2.4 Research core parameters**

- **Cycle positioning**: this report covers the baseline period (2026-11); subsequent issues move into monthly updates; the baseline serves as the comparison anchor.
- **Transmission quantification**: the **elasticity** and **time lag** of destination-country policy changes on international student flows lag due to visa processing cycles, typically by 1–2 application cycles (Inference, pending back-test calibration).
- **Policy modelling**: visa/tuition policy changes are incorporated into cost and pathway calculations; the policy multiplier is treated within an assumed range of 1.0–1.5 (pre-calibrated ex-ante).

## 3. Destination Supply/Demand, Costs, and Scholarships (Core Module)

**Key readings (selection; live values maintained in the ledger)**:

| Indicator | Reading | Source |
|---|---|---|
| Total international students in the United States (2025/26 academic year, IIE Open Doors basis) | To be verified (official page dynamically rendered; not directly verified this time) | opendoorsdata.org |
| International students in Canada (2023-12-31) | 930,000+ | canada.ca (IRCC) |
| Hong Kong UGC research postgraduate place target | 7,200 → 9,600 (2030/31 academic year) | ugc.edu.hk |
| Non-EU master's tuition at French public universities | €3,950/year | campusfrance.org |
| Non-EU master's tuition range, Netherlands | €12,000–30,000/year | studyinholland.nl |
| Non-EU master's tuition range, Sweden | SEK 80,000–320,000/academic year | studyinsweden.se |
| Non-EU master's tuition range, Ireland | €11,000–40,000/year | educationinireland.com |

> Indicator pointers: K01–K14 (live values maintained in the ledger `data/processed/education/study-abroad/study_abroad_ledger.md`).

**3.1 Cost matrix (tuition for non-EU international students, official basis)**

| Destination | Level | Tuition range (local currency/unit: year) | Source |
|---|---|---|---|
| United States | Master's/Doctoral | To be verified (large public/private variation; no official aggregate range) | — |
| Singapore | Master's/Doctoral | To be verified (Tuition Grant may reduce fees; service obligation applies) | moe.gov.sg |
| Malaysia | Bachelor's/Master's | To be verified (official portal provides no aggregate range) | — |
| Hong Kong | Master's/Doctoral | To be verified | — |
| New Zealand | Master's/Doctoral | To be verified (official page dynamically rendered) | — |
| Australia | Master's/Doctoral | To be verified (official portal offers course-level lookup only) | — |
| Canada | Master's/Doctoral | To be verified | — |
| Finland | Master's | €9,000–20,000; doctoral studies tuition-free | studyinfinland.fi |
| Ireland | Master's | €11,000–40,000 | educationinireland.com |
| Netherlands | Master's | €12,000–30,000 (average) | studyinholland.nl |
| Denmark | Master's | DKK 45,000–120,000 (approx. €6,000–16,000) | studyindenmark.dk |
| Norway | Master's | Varies by institution (no unified official range) | studyinnorway.no |
| Sweden | Master's | SEK 80,000–320,000 | studyinsweden.se |
| France | Master's (public) | Non-EU €3,950; engineering €630 (some €2,620) | campusfrance.org |

> Basis note: the above is on a **non-EU international student** basis; students from the EU/EEA/Switzerland benefit from lower or tuition-free tiers in France, the Netherlands, Denmark, Norway, Sweden, etc., and the bases must not be mixed.

**3.2 Living costs (official basis)**

| Destination | Monthly benchmark (unit: local currency) | Source |
|---|---|---|
| Finland | Migri minimum €800/month (€9,600/year); official recommendation €900–1,200 | studyinfinland.fi |
| Denmark | SIRI self-support standard DKK 7,426/month (2026) | nyidanmark.dk |
| Norway | NOK 15,488/month (NOK 170,368/year, 2026–27) | studyinnorway.no |
| Sweden | SEK 10,656/month (Migrationsverket 2026 self-support requirement) | studyinsweden.se |
| Netherlands | €1,000–1,500/month (rent €450–1,000) | studyinholland.nl |
| France | Food approx. €300/month; Paris annual transport pass €374.4 | campusfrance.org |
| New Zealand | To be verified | — |

**3.3 Major scholarships**

| Destination | Programme | Amount | Source |
|---|---|---|---|
| France | Eiffel Scholarship | Master's €1,200/month, Doctoral €2,000/month (from 2026-01), exemption from public-institution tuition | campusfrance.org |
| Netherlands | NL Scholarship (Holland Scholarship) | €5,000 (non-EEA, first year) | studyinnl.org |
| Denmark | Danish Government Scholarship | Full/partial tuition waiver + living allowance (high-achieving non-EU students) | studyindenmark.dk |
| Sweden | SI Scholarship for Global Professionals | Full tuition + SEK 12,000/month + SEK 15,000 travel grant (China is not on the 34-country list) | si.se |
| Norway | Erasmus Mundus, etc. | No individual scholarship open to all international students | studyinnorway.no |
| Finland | Institutional tuition waivers | No government scholarship programme | studyinfinland.fi |
| Hong Kong | HKPFS | Places expanded to 550 (2029/30) | ugc.edu.hk |

**3.4 Destination-specific highlights**

- **United States**: the cost structure varies along two dimensions—"public/private × region"—with no official aggregate range; verification must be school by school. Doctoral students generally receive funding (assistantship/fellowship), varying by institution. [To be verified]
- **Singapore**: the Tuition Grant is open to international students, who must hold a Student's Pass (ICA) and provide two guarantors; recipients usually carry a service obligation. [Source](https://www.moe.gov.sg/financial-matters/tuition-grant-scheme/application-process)
- **Malaysia**: the EMGS official FAQ states that "tuition depends on the course and institution; please use the fee calculator to estimate," with no aggregate range. [Source](https://educationmalaysia.gov.my/)
- **Hong Kong**: expansion of research postgraduate places and the HKPFS is the recent main thread; taught master's (MPP) is mainly self-funded. [Source](https://www.ugc.edu.hk/eng/ugc/about/press_speech_other/press/2026/pr20260916.html)
- **France**: public university EU master's €255/year, engineering €630/year, doctoral €397/year; non-EU master's €3,950/year (bachelor's €2,902/year); doctoral studies are not subject to differentiated fees. [Source](https://www.campusfrance.org/en/tuition-fees-France)

## 4. Institution and Programme Type Breakdown

| Destination | Institution types and numbers | Source |
|---|---|---|
| United States | Comprehensive universities / institutes of technology / liberal arts colleges / community colleges (community colleges award associate degrees and fall outside this report's levels) | To be verified |
| Singapore | Public universities / polytechnics / private institutions (MOE ESD tiered statistics) | moe.gov.sg |
| Malaysia | Public universities / private universities / university colleges / foreign branch campuses (EMGS manages international students) | educationmalaysia.gov.my |
| Hong Kong | UGC-funded institutions (8) + self-financing institutions | ugc.edu.hk |
| New Zealand | 8 national universities + polytechnics / ITPs (NZQA quality framework) | studyinnewzealand.govt.nz |
| Australia | Comprehensive universities / institutes of technology; AQF framework + ESOS Act 2000 | studyaustralia.gov.au |
| Canada | Universities / colleges (DLI system; colleges 42% and universities 38% of the international student enrolment distribution) | canada.ca |
| Finland | 13 universities + 22 universities of applied sciences (UAS); 600+ English-taught bachelor's/master's programmes | studyinfinland.fi |
| Ireland | Universities / institutes of technology; NFQ framework (maintained by QQI) | educationinireland.com |
| Netherlands | 17 research universities + 36 universities of applied sciences (Studielink official register) | studielink.nl |
| Denmark | 5 categories: universities, university colleges, business academies, academies of art, maritime education and training institutions | studyindenmark.dk |
| Norway | 11 universities, 9 specialised university institutions, 14 university colleges, 12 accredited-programme university colleges | nokut.no |
| Sweden | 39 universities (including specialised institutions for technology, medicine, art, sport, etc.) | studyinsweden.se |
| France | 3,500+ higher-education institutions: 78 universities, 267 doctoral schools, 227 schools authorised to award the engineering qualification, 220 business/management schools, 45 public art schools, 22 architecture schools | campusfrance.org |

**French engineering schools (separate track)**: the Diplôme d'Ingénieur is accredited and supervised by the CTI (Commission des Titres d'Ingénieur, an independent quality body established by law in 1934); only CTI-accredited institutions may award the engineering qualification. [Source](https://www.cti-commission.fr/en/)

## 5. Application Requirements and Candidate Profile

**5.1 Duration and degree structure (ISCED 2011 mapping)**

| Destination | Bachelor's | Master's | Doctoral | Source |
|---|---|---|---|---|
| United States | 4 years | 1–2 years | 5–6 years (including coursework) | To be verified |
| Canada | 3–4 years | 1–2 years | 4–6 years | To be verified |
| Hong Kong | 4 years | 1–2 years | 3–4 years | To be verified |
| Singapore | 3–4 years | 1–2 years | 3–5 years | To be verified |
| New Zealand | 3 years | 1–2 years | 3–4 years | To be verified |
| Australia | 3 years | 1–2 years | 3–4 years | To be verified |
| Finland | 3 years (university) / 3.5–4.5 years (UAS) | 2 years (120 ECTS); UAS 1–1.5 years | approx. 4 years | studyinfinland.fi |
| Ireland | 3–4 years | 1–2 years | 3–4 years | educationinireland.com |
| Netherlands | 3–4 years | Research 1–3 years (60–180 ECTS); HBO 1–4 years | ≥4 years (employment contract) | studyinholland.nl |
| Denmark | 3 years (180 ECTS) | 2 years (120 ECTS; since 2021 a 1-year 60-ECTS option added) | 3 years (180 ECTS) | studyindenmark.dk |
| Norway | 3 years (180 ECTS) | 2 years | Position-based | studyinnorway.no |
| Sweden | 3 years (180 ECTS) | 1 year (60 ECTS) or 2 years (120 ECTS) | Third cycle | studyinsweden.se |
| France | Licence 180 ECTS | Master +120 ECTS (cumulative 300) | Doctorat 16 semesters / 480 ECTS from bachelor's level; 3–6 years | campusfrance.org |

**5.2 Application rounds and deadlines**

| Destination | Key rounds | Source |
|---|---|---|
| France | Etudes en France (mandatory procedure for 75 countries including China); Mon Master opens 2027-02, submissions Feb–Mar, main admissions in Jun; DAP 10-01 to 12-15; Parcoursup Dec to Jul of the following year | campusfrance.org |
| Netherlands | Studielink; numerus fixus deadline Jan 15, 23:59; non-fixus deadline May 1 | studielink.nl |
| Denmark | Bachelor's via Optagelse.dk: international applicant quota 2 deadline Mar 15, 12:00; master's direct application to institutions | studyindenmark.dk |
| Sweden | Autumn main round closes mid-Jan; spring mid-Aug; up to 4 choices per round | studyinsweden.se |
| Finland | Most English-taught bachelor's/master's programmes use the January joint application (autumn intake); the first joint application for spring 2027 runs 2027-01-07 to 01-21 | studyinfinland.fi |
| Norway | No unified English-language official deadline found (official guidance points to individual institutions/UCAS) | studyinnorway.no |

**5.3 Language requirements**

| Destination | Requirement | Source |
|---|---|---|
| Denmark | English B = IELTS 6.5 / TOEFL iBT 79–93; English A = IELTS 7.0 / 94–101 | studyindenmark.dk |
| Sweden | English 6 = IELTS 6.5 (each component ≥5.5) / TOEFL 90 (writing 20); English 7 = IELTS 7.0 | universityadmissions.se |
| Netherlands | Mainly English-taught; IND requires IELTS 6.0 or equivalent for the "designated overseas institution" route | ind.nl |
| France | French not mandatory for English-taught programmes; French-taught programmes require DELF/DALF/TCF/TEF, B1/B2 recommended | campusfrance.org |
| Finland | Accepts IELTS/TOEFL/PTE/Cambridge; scores vary by institution and programme | studyinfinland.fi |

**5.4 Entry thresholds**

- Netherlands master's requires a recognised bachelor's degree + course matching + English test score; doctoral entry requires a recognised master's degree and is highly selective. [Source](https://www.studyinholland.nl/dutch-education/phd)
- Norway master's requires a degree equivalent to a Norwegian bachelor's (180 ECTS) plus at least 1.5 years of relevant study; the basic threshold is GSU. [Source](https://studyinnorway.no/node/35)
- Finland master's requires a bachelor's degree; UAS master's additionally requires 2 years of relevant work experience. [Source](https://www.studyinfinland.fi/admissions/bachelors-and-masters-admissions)
- France doctoral studies require a master's diploma, supervisor acceptance, and funding (funding mandatory for science and engineering). [Source](https://www.campusfrance.org/en/what-involved-Doctorate-France)

## 6. Credential Recognition and Professional Qualifications

| Destination | Recognition / quality-assurance body | Source |
|---|---|---|
| United States | No nationwide recognition body; regional accreditation (To be verified) | — |
| Canada | To be verified | — |
| Hong Kong | UGC institution qualifications framework (HKQF) | ugc.edu.hk |
| Singapore | MOE registration and CASE Trust | moe.gov.sg |
| New Zealand | NZQA (New Zealand Qualifications Authority) | nzqa.govt.nz |
| Australia | TEQSA (official page not verified this time) | teqsa.gov.au |
| Malaysia | MQA (Malaysian Qualifications Agency) | mqa.gov.my |
| Finland | FINEEC (Finnish Education Evaluation Centre; quality monitoring) | studyinfinland.fi |
| Ireland | QQI (Quality and Qualifications Ireland, maintains the NFQ) | qqi.ie |
| Netherlands | Nuffic (international credential evaluation IDW, €148.83/application) | idw.nl |
| Denmark | Danish Agency for Higher Education and Science (ufsn.dk) | studyindenmark.dk |
| Norway | HK-dir (Directorate for Higher Education and Skills; took over NOKUT's foreign-education recognition from 2023-01-01) | hkdir.no |
| Sweden | UHR (Swedish Council for Higher Education; English page not verified this time) | uhr.se |
| France | ENIC-NARIC France (France Éducation international; statement of equivalence €120/application) | campusfrance.org |

> Distinction of recognition bases: **credential recognition** (equivalency) differs from **professional accreditation** (licensure); post-study home-country recognition (e.g., by the Chinese Service Center for Scholarly Exchange, CSCSE) falls outside this report's English-only source scope and must be verified separately.

## 7. Recommended Post-Arrival Pathways (Conclusions)

> This chapter contains recommendations and inferences; facts and inferences are kept separate. It does not promise admission outcomes, does not guarantee visa outcomes, and does not constitute case-specific advice on study placement, studying abroad, or credential recognition.

**7.1 Student visas and post-graduation pathways**

| Destination | Student visa type | Post-graduation work / residence | Source |
|---|---|---|---|
| United States | F-1 academic student (SEVIS) | OPT (STEM extendable to 36 months) → H-1B (To be verified) | ice.gov |
| Canada | Study permit | PGWP up to 3 years → provincial nomination / federal Express Entry | canada.ca |
| Hong Kong | Student visa / entry permit | IANG (To be verified) | — |
| Singapore | Student's Pass (ICA) | To be verified | ica.gov.sg |
| New Zealand | Full Fee Paying Student Visa (from NZD $850, up to 4 years; 25 hours per week during term) | Post-study work visa (To be verified) | immigration.govt.nz |
| Australia | Student Visa (To be verified) | To be verified | — |
| Finland | Migri student residence permit; doctoral candidates use the research residence permit (up to 2 years) | 2-year job-seeker/entrepreneur permit; permanent residence possible after 4 years of continuous residence | studyinfinland.fi |
| Ireland | To be verified | Third Level Graduate Scheme (To be verified) | — |
| Netherlands | Student residence permit (€254, decision period 60 days, up to 5 years; ≤16 hours per week during term) | Orientation year (zoekjaar; applicable within 3 years after graduation, free employment) | ind.nl |
| Denmark | SIRI student residence permit (DKK 3,060, processing 2 months, funds DKK 7,426/month) | Job-seeker residence permit (up to 3 years if applied before 2026-10-01; thereafter 6 months or 1 year; doctoral candidates still 3 years) | nyidanmark.dk |
| Norway | UDI study residence permit | Job-seeker residence permit up to 1 year (not counted toward permanent residence) | udi.no |
| Sweden | Migrationsverket higher-education residence permit (first instalment of tuition must be paid first) | 12-month post-graduation extension for job seeking/entrepreneurship | studyinsweden.se |
| France | VLS-TS "étudiant" (4 months–1 year; annual work limit 964 hours; funds €877.50/month) | Temporary residence for job seeking/new business creation, 12 months, non-renewable; applicable within 4 years of obtaining the diploma | campusfrance.org |

**7.2 Decision cards**

<div class="decision-card">
  <div class="dc-head"><span class="dc-title">DC-1 Nordic cost structure</span><span class="suff ok">Direction decidable</span></div>
  <div class="dc-grid">
    <div><span class="k">Conclusion:</span> the four Nordic countries generally charge tuition for English-taught master's programmes for non-EU students, while doctoral candidates mostly hold salaried positions; the cost structure differs from the UK/US model (Partially verified).</div>
    <div><span class="k">Evidence strength:</span> <span class="ev-mid">Medium</span> (official study portals).</div>
    <div><span class="k">Confidence:</span> 0.6 (Medium)</div>
    <div><span class="k">Trigger:</span> a Nordic destination is selected.</div>
    <div><span class="k">Counter-evidence / risk:</span> some institutions in Norway/Denmark still charge no tuition or offer full waivers.</div>
    <div><span class="k">Information sufficiency:</span> direction decidable; institution-level costs to be added.</div>
  </div>
</div>

<div class="decision-card">
  <div class="dc-head"><span class="dc-title">DC-2 France's dual tracks</span><span class="suff ok">Decidable</span></div>
  <div class="dc-grid">
    <div><span class="k">Conclusion:</span> France's public system applies differentiated fees for EU/non-EU students, and the CTI-accredited engineering schools form a separate track; value for money must be assessed track by track (Verified).</div>
    <div><span class="k">Evidence strength:</span> <span class="ev-strong">Strong</span> (Campus France / CTI).</div>
    <div><span class="k">Confidence:</span> 0.8 (High)</div>
    <div><span class="k">Trigger:</span> considering a French engineering school.</div>
    <div><span class="k">Counter-evidence / risk:</span> non-EU differentiated fees raise the cost of public master's programmes.</div>
    <div><span class="k">Information sufficiency:</span> decidable; institution-level costs to be added.</div>
  </div>
</div>

<div class="decision-card">
  <div class="dc-head"><span class="dc-title">DC-3 Post-graduation pathways</span><span class="suff ok">Decidable</span></div>
  <div class="dc-grid">
    <div><span class="k">Conclusion:</span> post-graduation pathways in the Netherlands, Sweden, and Denmark are the key variable in the "study → work" transition (Verified).</div>
    <div><span class="k">Evidence strength:</span> <span class="ev-strong">Strong</span> (IND / Study in Sweden / SIRI).</div>
    <div><span class="k">Confidence:</span> 0.75 (Medium-high)</div>
    <div><span class="k">Trigger:</span> concern about staying after graduation.</div>
    <div><span class="k">Counter-evidence / risk:</span> time limits shortened in some countries (Denmark from 2026-10).</div>
    <div><span class="k">Information sufficiency:</span> decidable; multi-country time limits await country-by-country verification.</div>
  </div>
</div>

<div class="decision-card">
  <div class="dc-head"><span class="dc-title">DC-4 Cost-data gaps</span><span class="suff need">Information needed</span></div>
  <div class="dc-grid">
    <div><span class="k">Conclusion:</span> aggregate tuition and living-cost ranges for the US/Canada/Australia/New Zealand/Malaysia are largely missing from English-language official pages and must be verified school by school (Partially verified).</div>
    <div><span class="k">Evidence strength:</span> <span class="ev-mid">Medium</span> (official portals provide no aggregates).</div>
    <div><span class="k">Confidence:</span> 0.5 (Medium)</div>
    <div><span class="k">Trigger:</span> undertaking cost calculations.</div>
    <div><span class="k">Counter-evidence / risk:</span> course-level costs are available on individual institutional websites.</div>
    <div><span class="k">Information sufficiency:</span> information needed; school-by-school verification is feasible.</div>
  </div>
</div>

**7.3 Action protocol**

<div class="action-card immediate">
  <div class="a-head"><span class="prio immediate">Immediate action</span><span class="a-title">A1 Verify institution-level costs and language thresholds</span></div>
  <div class="a-meta"><b>Trigger:</b> entering the school-selection stage.<br><b>Threshold:</b> course-level costs and language thresholds recorded for ≥3 institutions per country.<br><b>Responsible role:</b> researcher of this business line.<br><b>Deadline:</b> before 2027-01.<br><b>Verification metric:</b> ledger indicators 2 / 5 written back to the source register.</div>
</div>

<div class="action-card watch">
  <div class="a-head"><span class="prio watch">Ongoing monitoring</span><span class="a-title">A2 Track post-graduation pathway time limits</span></div>
  <div class="a-meta"><b>Trigger:</b> destination immigration-authority policy update.<br><b>Threshold:</b> ≥1 change in pathway time limits for the Netherlands/Sweden/Denmark.<br><b>Responsible role:</b> researcher of this business line.<br><b>Deadline:</b> monthly review.<br><b>Verification metric:</b> ledger indicator 7 updated with an official URL.</div>
</div>

<div class="action-card archive">
  <div class="a-head"><span class="prio archive">Record/archive only</span><span class="a-title">A3 Record cross-country framework and basis differences</span></div>
  <div class="a-meta"><b>Trigger:</b> changes to national degree systems/recognition bases.<br><b>Threshold:</b> ≥1 change in ISCED mapping or the list of recognition bodies.<br><b>Responsible role:</b> researcher of this business line.<br><b>Deadline:</b> record upon event trigger.<br><b>Verification metric:</b> ledger indicators 8 / 11 updated.</div>
</div>

## 8. Data Reliability and Limitations

**8.1 Verification status**

- **Verified**: France (Campus France / CTI), the Netherlands (Study in Holland / IND), the four Nordic countries (official study portals / immigration authorities), Ireland (Education Ireland / QQI), New Zealand visa parameters, Canada IRCC figures, Hong Kong UGC policy, US SEVP policy.
- **Partially verified**: US Open Doors figures (official page dynamically rendered; not directly verified this time); Australia TEQSA, New Zealand tuition, Malaysia MQA pages (official pages blocked or dynamically rendered).
- **No English-language official source found**: aggregate tuition ranges for the US/Canada/Australia/New Zealand/Malaysia; visa processing times in multiple countries; unified GPA thresholds across countries.

**8.2 Limitations**

- This report is a **framework baseline**: it establishes the coverage matrix, indicator definitions, and source stratification; in-depth country readings (especially costs and visa processing times) are left to phased updates.
- The source-language rule excludes some destination countries' Chinese-language official materials (e.g., the MOE recognition list), which require separate authorisation before verification.
- Figures vary by "domestic/international", "taught/research", and "EU/non-EU" bases; bases must be aligned before cross-table comparison.
- Thresholds are pre-calibrated (ex-ante); the first mid-term backtest window is 2027-06.

**8.3 Pending review list**

1. US Open Doors 2026 figures (official page dynamically rendered).
2. Aggregate tuition ranges for Australia, New Zealand, Malaysia, Canada, and the US (requires accessible official mirrors or course-level, school-by-school verification).
3. Visa processing times in multiple countries (official pages interactive/dynamically rendered).
4. ISCED version mapping for English-language official pages of non-English-speaking countries.

## 9. Sources

**Multilateral / statistics**
- IIE Open Doors：https://opendoorsdata.org/
- UNESCO ISCED 2011：https://isced.uis.unesco.org/
- US SEVP / SEVIS：https://www.ice.gov/sevis
- Canada IRCC：https://www.canada.ca/en/immigration-refugees-citizenship/corporate/transparency/transition-binders/deputy-minister-2024/international-students.html
- Canada 2024 regulations：https://www.canada.ca/en/immigration-refugees-citizenship/news/2024/11/new-international-student-program-regulations-take-effect.html
- Hong Kong UGC：https://www.ugc.edu.hk/eng/ugc/about/press_speech_other/press/2026/pr20260916.html
- Hong Kong Censtatd：https://www.censtatd.gov.hk/en/EIndexbySubject.html?scode=370&pcode=FA100238

**France**
- Campus France credential equivalences：https://www.campusfrance.org/en/French-degrees-LMD-equivalences
- Campus France doctorate：https://www.campusfrance.org/en/what-involved-Doctorate-France
- Campus France tuition fees：https://www.campusfrance.org/en/tuition-fees-France
- Campus France budget：https://www.campusfrance.org/en/preparing-budget-student-France
- Campus France application：https://www.campusfrance.org/en/application-higher-education-france
- Campus France higher education：https://www.campusfrance.org/en/French-higher-education
- Campus France student visa：https://www.campusfrance.org/en/student-long-stay-visa
- Campus France graduate residence：https://www.campusfrance.org/en/job-seeker-business-creator-residence-permit
- Campus France Eiffel：https://www.campusfrance.org/en/france-excellence-eiffel-scholarship-implementation
- CTI：https://www.cti-commission.fr/en/

**Netherlands**
- Study in Holland master's：https://www.studyinholland.nl/dutch-education/masters
- Study in Holland PhD：https://www.studyinholland.nl/dutch-education/phd
- Study in Holland tuition fees：https://www.studyinholland.nl/finances/tuition-fees
- Study in Holland living costs：https://www.studyinholland.nl/finances/daily-student-expenses-and-cost-of-living-in-the-netherlands
- Studielink：https://info.studielink.nl/en/how-to-use-studielink/make-sure-you-are-on-time
- IND student residence：https://ind.nl/en/residence-permits/study/student-residence-permit-for-university-or-higher-professional-education
- IND Orientation year：https://ind.nl/en/residence-permits/work/residence-permit-for-orientation-year
- Nuffic IDW：https://idw.nl/en/to-work/
- NL Scholarship：https://www.studyinnl.org/finances/nl-scholarship

**Finland**
- Study in Finland institutions：https://www.studyinfinland.fi/universities
- Fees：https://www.studyinfinland.fi/admissions/fees-and-costs
- Admissions：https://www.studyinfinland.fi/admissions/bachelors-and-masters-admissions
- Residence permit：https://www.studyinfinland.fi/admissions/student-residence-permit
- After graduation：https://www.studyinfinland.fi/life-in-finland/opportunities-after-graduation
- Scholarships：https://www.studyinfinland.fi/funding-your-studies/bachelors-and-masters-scholarships

**Denmark**
- Study in Denmark degree system：https://www.studyindenmark.dk/study-options/what-can-i-study
- Tuition fees：https://www.studyindenmark.dk/study-options/tuition-fees-and-scholarships
- Budget：https://www.studyindenmark.dk/live-in-denmark/bank-budget
- How to apply：https://www.studyindenmark.dk/study-options/how-to-apply
- Language：https://www.studyindenmark.dk/study-options/how-to-apply/language-requirements
- Scholarships：https://www.studyindenmark.dk/study-options/scholarships
- SIRI / immigration：https://nyidanmark.dk/en-GB/You-want-to-apply/Study/Higher-education
- 2026 regulations：https://www.nyidanmark.dk/en-GB/News-Front-Page/2026/09/SIRI---Nye-regler-for-studerende

**Norway**
- Study in Norway requirements and costs：https://studyinnorway.no/cost_and_requirements
- Master's admissions：https://studyinnorway.no/node/35
- Scholarships：https://studyinnorway.no/scholarships-degree-students
- NOKUT institutions：https://www.nokut.no/en/higher-education/higher-education-institutions/
- HK-dir：https://hkdir.no/en/foreign-education
- UDI studies：https://www.udi.no/en/want-to-apply/studies/
- UDI job seeking：https://www.udi.no/en/want-to-apply/work-immigration/job-seekers/

**Sweden**
- Study in Sweden degrees：https://studyinsweden.se/plan-your-studies/degree-programmes/
- Fees：https://studyinsweden.se/plan-your-studies/fees-costs/
- How to apply：https://studyinsweden.se/plan-your-studies/how-to-apply/
- Permits：https://studyinsweden.se/moving-to-sweden/permits-visas/
- Universities：https://studyinsweden.se/universities/
- Universityadmissions English requirements：https://www.universityadmissions.se/en/entry-requirements/english-language-requirements/
- Migrationsverket：https://www.migrationsverket.se/en/you-want-to-apply/study/higher-education.html
- SI Scholarship：https://si.se/en/apply/scholarships/swedish-institute-scholarships-for-global-professionals/

**Ireland**
- Education Ireland undergraduate fees：https://www.educationinireland.com/en/plan-your-study-abroad/undergraduate-tuition-fees
- Postgraduate fees：https://www.educationinireland.com/en/plan-your-study-abroad/postgraduate-tuition-fees
- QQI：https://www.qqi.ie/
- SUSI：https://susi.ie/

**Australia / New Zealand / Malaysia**
- Study Australia：https://www.studyaustralia.gov.au/en
- New Zealand visa：https://www.immigration.govt.nz/new-zealand-visas/apply-for-a-visa/visa-factsheet/full-fee-paying-student-visa
- NZQA：https://www.nzqa.govt.nz/
- EMGS：https://educationmalaysia.gov.my/
- MQA：https://www.mqa.gov.my/
- MOHE：https://www.mohe.gov.my/

**Singapore / Hong Kong (supplementary)**
- Singapore MOE statistics：https://www.moe.gov.sg/about-us/publications/education-statistics-digest
- Singapore Tuition Grant：https://www.moe.gov.sg/financial-matters/tuition-grant-scheme/application-process

---

*This report is the v1.0 inaugural baseline, with a data cut-off of 2026-11-21; source requirements follow the project prompt (English-language official sources only).*
