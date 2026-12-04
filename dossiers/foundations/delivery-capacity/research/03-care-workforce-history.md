# Delivery-capacity evidence: occupation growth, training time, supply response (US)

No repo file was touched. Working files are in `/tmp/claude-0/s/221610950100/scratchpad/` (`code/oes.py`, `code/g.py`, `d/*.csv`, `oes/`).

## Verification key
- **[P]** = I parsed the primary file myself (BLS OEWS national XLS/XLSX, BLS CPS PDFs, FRED CSV, NCSBN/NRMP/AAMC/CMS PDFs).
- **[Pt]** = primary page, but read through the fetch tool's extraction model rather than parsed by me. Spot-check before citing.
- **[S]** = secondary source or search-result extract of the abstract.
- **[M]** = unverified, from memory.

Access note: direct `curl` to bls.gov returns 403. The OEWS zips and CPS tables came down through the WebFetch tool; BLS has removed the pre-2019 OEWS HTML pages.

## Series used
- **OEWS**: BLS Occupational Employment and Wage Statistics, national file, `TOT_EMP`, May reference. One zip per year: `https://www.bls.gov/oes/special-requests/oesmYYnat.zip` (YY = 04…25). All 22 files parsed [P].
  - Wage-and-salary jobs only; excludes the self-employed and private-household workers.
  - Each estimate pools three years of survey panels, so year-to-year changes are smoothed, and BLS cautions against time-series use [M].
- **CPS**: BLS Current Population Survey annual averages, Table 11 "Employed persons by detailed occupation" (thousands; includes self-employed).
  - 2005–2010 from `https://www.bls.gov/cps/aaYYYY/cpsaat11.pdf` [P].
  - 2011–2022 from `https://www.bls.gov/cps/aaYYYY/cpsaat11.htm` and 2025 from `https://www.bls.gov/cps/cpsaat11.htm` [Pt].
  - 2023 and 2024 pages returned 404.
- **CES**: BLS Current Employment Statistics via FRED, `https://fred.stlouisfed.org/series/<ID>` [P]. Annual figures are means of seasonally adjusted months, vintage December 2026.

---

## 1. Home health and personal care aides

### (a) Employment

OEWS: home health aides (31-1011), personal care aides (39-9021), and the combined 31-1120 from 2019 [P].

| May | HHA 31-1011 | PCA 39-9021 | Combined | Median hourly wage |
|---|---|---|---|---|
| 2004 | 596,330 | 532,490 | 1,128,820 | 8.81 / 8.12 |
| 2005 | 663,280 | 566,860 | 1,230,140 | 9.04 / 8.34 |
| 2006 | 751,480 | 578,290 | 1,329,770 | |
| 2007 | 834,580 | 595,350 | 1,429,930 | |
| 2008 | 892,410 | 614,190 | 1,506,600 | |
| 2009 | 955,220 | 630,740 | 1,585,960 | |
| 2010 | 982,840 | 686,030 | 1,668,870 | 9.89 / 9.44 |
| 2011 | 924,650 | 820,600 | 1,745,250 | |
| 2012 | 839,930 | 985,230 | 1,825,160 | |
| 2013 | 806,710 | 1,135,470 | 1,942,180 | |
| 2014 | 799,080 | 1,257,000 | 2,056,080 | |
| 2015 | 820,630 | 1,369,230 | 2,189,860 | 10.54 / 10.09 |
| 2016 | 814,300 | 1,492,250 | 2,306,550 | |
| 2017 | 820,960 | 2,035,610 | 2,856,570 | series break |
| 2018 | 797,670 | 2,211,950 | 3,009,620 | 11.63 / 11.55 |
| 2019 | | | 3,161,500 | 12.15 |
| 2020 | | | 3,211,590 | 13.02 |
| 2021 | | | 3,366,480 | 14.15 |
| 2022 | | | 3,504,230 | 14.51 |
| 2023 | | | 3,689,350 | 16.12 |
| 2024 | | | 3,988,140 | 16.78 |
| 2025 | | | 4,305,810 | 17.21 |

- **2017 break**: PCA jumps 543,000 in one year. This is a coverage or classification change, not hiring; I did not find the BLS note explaining it, and my recollection of the cause is unverified [M]. Do not use 2016→2017 as a growth rate.

CES industry employment, thousands, annual average. Home health care services is `CES6562160001` from FRED [P]. Services for the elderly and persons with disabilities is `CES6562412001` from `https://data.bls.gov/timeseries/CES6562412001` [Pt]; I recomputed the 2010, 2014 and 2019 means from the monthly values and they match.

| Year | Home health services | Elderly & disability services | Sum |
|---|---|---|---|
| 2000 | 633.6 | 429.4 | 1,063.0 |
| 2005 | 821.3 | 756.3 | 1,577.6 |
| 2008 | 961.2 | 978.4 | 1,939.6 |
| 2010 | 1,084.5 | 1,123.9 | 2,208.4 |
| 2012 | 1,185.0 | 1,252.6 | 2,437.6 |
| 2014 | 1,262.1 | 1,444.9 | 2,707.0 |
| 2016 | 1,365.5 | 1,638.7 | 3,004.2 |
| 2019 | 1,518.6 | 1,976.4 | 3,495.0 |
| 2020 | 1,494.7 | 1,992.2 | 3,486.9 |
| 2021 | 1,504.2 | 2,069.7 | 3,573.9 |
| 2022 | 1,535.5 | 2,153.9 | 3,689.4 |
| 2023 | 1,620.6 | 2,320.1 | 3,940.7 |
| 2024 | 1,746.5 | 2,516.2 | 4,262.7 |
| 2025 | 1,809.6 | 2,802.2 | 4,611.8 |

- Other years of home health services: 2001 638.7, 2002 679.7, 2003 732.5, 2004 776.6, 2006 865.8, 2007 913.9, 2009 1,026.7, 2011 1,140.6, 2013 1,230.1, 2015 1,314.3, 2017 1,419.8, 2018 1,467.2.
- Other years of elderly and disability services: 2001 479.6, 2002 539.8, 2003 614.4, 2004 684.2, 2006 823.6, 2007 895.5, 2009 1,070.4, 2011 1,161.8, 2013 1,347.3, 2015 1,557.4, 2017 1,728.8, 2018 1,846.8.

CPS personal care aides, thousands: 2005 668, 2006 703, 2007 766, 2008 871, 2009 926, 2010 973 [P]; 2011 1,057, 2012 1,071, 2013 1,242, 2014 1,254, 2015 1,251, 2016 1,396, 2017 1,365, 2018 1,354, 2019 1,458, 2020 1,282, 2021 1,411, 2022 1,407, 2025 1,840 [Pt]. CPS home health aides (separate only from 2020): 571, 570, 617 (2020–22), 726 (2025) [Pt].

PHI, "Direct Care Workers in the United States: Key Facts 2025", `https://www.phinational.org/wp-content/uploads/2025/09/PHI-DCW-Key-Facts-Report-2025.pdf` [S; PHI analysis of OEWS]:
- Direct care workforce: nearly 3.5 million (2014) to nearly 5.4 million (2024), up nearly 1.8 million.
- Home care workers: 1,353,340 (2014) to 3,160,500 (2024). This spans the 2017 OEWS break, so "more than doubled" overstates real growth (my caveat).
- Residential care aides over 687,000; nursing assistants in nursing homes over 492,000.
- At least 1.5 million independent providers in consumer-directed programs.
- Projected 2024–34: +772,000 direct care jobs, +681,000 in home care, 9.7 million total openings.
- PHI's 2026 release puts the workforce at nearly 5.8 million: `https://www.phinational.org/news/direct-care-workforce-grows-to-nearly-5-8-million-as-demand-for-care-accelerates-and-federal-rollbacks-threaten-job-quality/` [S].

### (b) Fastest growth (my calculations from the tables above)

| Series | Fastest 5 years | Fastest single year |
|---|---|---|
| OEWS combined, excluding the 2017 break | By %: 2004–09, +457,140 (91,000 a year; 7.0% a year). By jobs: 2020–25, +1,094,220 (219,000 a year; 6.0% a year) | By %: 2004–05, +101,320 (9.0%). By jobs: 2024–25, +317,670 (8.0%); 2023–24 was +298,790 (8.1%) |
| CES elderly & disability services | By %: 2000–05, +326,900 (65,000 a year; 12.0% a year). By jobs: 2020–25, +810,000 (162,000 a year; 7.1% a year). 2014–19 was +531,500 (6.5% a year) | By %: 2002–03, +74,600 (13.8%). By jobs: 2024–25, +286,000 (11.4%) |
| CES home health services | 2001–06, +227,100 (45,000 a year; 6.3% a year) | 2023–24, +125,900 (7.8%) |
| CES sum of the two | 2020–25, +1,124,900 (225,000 a year; 5.8% a year). 2014–19 was +788,000 (5.2% a year) | 2024–25, +349,100 (8.2%) |
| CPS personal care aides | 2006–11, +354,000 (8.5% a year) | 2012–13, +171,000 (16.0%; survey noise) |

### (c) Training and licensing
- Home health aides at Medicare-certified agencies: at least 75 hours, including 16 classroom hours before 16 supervised practical hours, plus 12 in-service hours a year. 42 CFR 484.80, `https://www.ecfr.gov/current/title-42/chapter-IV/subchapter-G/part-484/subpart-B/section-484.80` [S, search extract of the rule text].
- 17 states and DC exceed 75 hours; six states and DC reach 120 hours; maximum is Maine at 180. PHI, 2016 table, `https://www.phinational.org/wp-content/uploads/2017/07/hha-training-reqs.pdf` [S; dated, and PHI's own pages conflict on 16 versus 17].
- Personal care aides: no federal training standard; state Medicaid programs set requirements [M].
- BLS Occupational Outlook Handbook: high school diploma or less, short on-the-job training; 4,677,100 jobs in 2025, +847,300 (18%) projected 2025–35, about 760,500 openings a year. `https://www.bls.gov/ooh/healthcare/home-health-aides-and-personal-care-aides.htm` [Pt].
- Training is not the binding constraint; pay and turnover are.

### (d) Supply response to pay, and turnover
- **Howes, San Francisco IHSS** (wages nearly doubled over 52 months, 1997–2002):
  - Providers rose 54% against 47% growth in consumers, with more than half the growth in the 27 months after the wage reached $9. `https://digitalcommons.conncoll.edu/econfacpub/2` [S, abstract and text extract].
  - One-year retention of new providers rose from 39% to 74%; a $1 raise from $8 lifts retention 17 points; health insurance adds 21 points. `https://digitalcommons.conncoll.edu/econfacpub/4/` [S, abstract].
- **Baughman and Smith, Boston Fed working paper 07-4**, `https://www.bostonfed.org/-/media/Documents/Workingpapers/PDF/neppcwp0704.pdf` [S, text extract]:
  - Job-duration elasticity with respect to the wage is about 0.15–0.20.
  - Medicaid wage pass-throughs are associated with 7% higher wages.
  - Employer health insurance makes leaving 30–38% less likely in a given month.
  - They cite Burkett (2005): aggregate supply elasticity of 2.3 for nursing aides (1.6 Bayesian) against 0.6 for registered nurses.
- **Baughman and Smith, Medical Care 2010**: workers in pass-through states earn up to 12% more after adoption. `https://doi.org/10.1097/mlr.0b013e3181d6888a` [S, abstract]. Their 2007 draft found no rise in selection into direct care work: `https://papers.ssrn.com/sol3/papers.cfm?abstract_id=993854` [S, abstract].
- **Yan et al. 2022** (2,496 counties, 2012–18): home health aide wages were $1.00 higher where the state minimum went from under $8 to over $10. Neither minimum-wage increases nor the overtime-rule extension was associated with employment overall, with a gain only in less competitive markets. `https://pmc.ncbi.nlm.nih.gov/articles/PMC10686279/` [S, abstract].
- **ARPA section 9817 HCBS funds**: I found no controlled national estimate of the effect on wages or employment.
  - MACPAC's implementation brief is at `https://www.macpac.gov/wp-content/uploads/2026/01/Issue-Brief-Implementation-of-ARPA-Section-9817-Additional-Support-for-Medicaid-HCBS-during-COVID-2-1.pdf` [S].
  - Health Affairs Forefront notes pass-through to wages was not guaranteed and calls for a national evaluation: `https://www.healthaffairs.org/do/10.1377/forefront.20240318.757726/` [S].
  - ASPE state case studies are at `https://ASPE.HHS.gov/sites/default/files/documents/ba806f15767b42593752744aab3e17ba/dcw-wages-state-case-studies.pdf` (not read).
- **Turnover**:
  - Home care agency caregivers, median: 81.6% (2018), 77.1% (2022), 79.2% (2023), about 75% (2024). Activated Insights benchmarking survey, via `https://www.hcaoa.org/newsletters/home-care-turnover-rate-jumps-to-80hcaoa-is-here-to-help-members` and `https://activatedinsights.com/latest-news/activated-insights-releases-2025-benchmarking-report-unveiling-key-drivers-of-retention-and-revenue-in-home-based-care-industry/` [S; industry survey of agencies that opt in].
  - PHI gives "nearly 75 percent in 2024": `https://www.phinational.org/policy-research/direct-care-workforce-key-facts/` [S].

---

## 2. Nursing assistants

### (a) Employment
OEWS [P]. 2004–11 is 31-1012 "Nursing aides, orderlies, and attendants"; 2012–18 is 31-1014; 2019 on is 31-1131. Orderlies were split out in 2012, which is a break.

| May | Employment | May | Employment |
|---|---|---|---|
| 2004 | 1,384,120 | 2015 | 1,420,570 |
| 2005 | 1,391,430 | 2016 | 1,443,150 |
| 2006 | 1,376,660 | 2017 | 1,453,670 |
| 2007 | 1,390,260 | 2018 | 1,450,960 |
| 2008 | 1,422,720 | 2019 | 1,419,920 |
| 2009 | 1,438,010 | 2020 | 1,371,050 |
| 2010 | 1,451,090 | 2021 | 1,314,830 |
| 2011 | 1,466,700 | 2022 | 1,310,090 |
| 2012 | 1,420,020 | 2023 | 1,351,760 |
| 2013 | 1,427,830 | 2024 | 1,388,430 |
| 2014 | 1,427,740 | 2025 | 1,448,910 |

- Median hourly wage: 10.09 (2004), 11.54 (2010), 12.36 (2015), 14.26 (2019), 17.19 (2022), 20.32 (2025) [P].
- CES nursing care facilities (`CES6562310001`, thousands) [P]: 2000 1,513.5; 2005 1,577.6; 2010 1,657.7; 2011 1,669.7 (peak); 2015 1,648.6; 2019 1,595.8; 2020 1,499.6; 2021 1,375.0; 2022 1,355.3; 2023 1,423.0; 2024 1,492.8; 2025 1,549.4.
- CPS "Nursing, psychiatric, and home health aides", thousands: 2005 1,900; 2006 1,906; 2007 1,879; 2008 1,889; 2009 2,002; 2010 1,928 [P]; 2011 1,981; 2012 2,119; 2013 2,134; 2014 1,980; 2015 2,032; 2016 2,058; 2017 1,936; 2018 2,035; 2019 2,086 [Pt]. CPS nursing assistants: 2020 1,364; 2021 1,248; 2022 1,236; 2025 1,404 [Pt].

### (b) Fastest growth
- Flat for 20 years, between 1.31 and 1.47 million.
- Fastest 5 years within one classification: 2006–11, +90,040 (18,000 a year; 1.3% a year).
- Fastest single year: 2024–25, +60,480 (4.4%).
- Post-COVID rebound 2022–25: +138,820 (3.4% a year), back to the 2010–18 level.
- Nursing care facilities: 2022–23, +67,700 (5.0%).

### (c) Training and licensing
- State-approved program, state competency exam, and listing on the state registry (required for nursing home work). BLS handbook, `https://www.bls.gov/ooh/healthcare/nursing-assistants.htm` [Pt]. 1,558,700 jobs in 2025; +3% projected 2025–35.
- Federal floor is 75 hours under 42 CFR 483.152, unchanged for about 30 years [S via PHI; eCFR text not read].

### (d) Supply response
- **Ruffini, "Worker earnings, service quality, and firm profitability: Evidence from nursing homes and minimum wage reforms"** [S, text extract of the working paper at `https://equitablegrowth.org/working-papers/worker-earnings-service-quality-and-firm-profitability-evidence-from-nursing-homes-and-minimum-wage-reforms/`; journal version not read]. A 10% minimum-wage increase:
  - raises nursing assistant earnings 1.1–3.4%;
  - causes no significant fall in employment (a slight rise in full-time-equivalent assistants, via part-timers);
  - cuts annual turnover about 3% in California facilities, with no significant change in the national county-level data;
  - lowers the chance of any quality-of-care violation by 0.6 points;
  - raises revenue per resident 0.7%, about 75% from private-pay prices and 25% from fewer Medicaid residents.
- Burkett elasticity of 2.3 (1.6): see group 1.
- Turnover: the median for nursing assistants in nursing homes was nearly 100% in 2017–18 (PHI, citing payroll-data research) [S].

---

## 3. Registered nurses

### (a) Employment
OEWS [P]. 2004–11 is 29-1111, which included advanced practice nurses; 29-1141 from 2012 excludes them. That is a break of about −90,000.

| May | Employment | May | Employment |
|---|---|---|---|
| 2004 | 2,311,970 | 2015 | 2,745,910 |
| 2005 | 2,368,070 | 2016 | 2,857,180 |
| 2006 | 2,417,150 | 2017 | 2,906,840 |
| 2007 | 2,468,340 | 2018 | 2,951,960 |
| 2008 | 2,542,760 | 2019 | 2,982,280 |
| 2009 | 2,583,770 | 2020 | 2,986,500 |
| 2010 | 2,655,020 | 2021 | 3,047,530 |
| 2011 | 2,724,570 | 2022 | 3,072,700 |
| 2012 | 2,633,980 | 2023 | 3,175,390 |
| 2013 | 2,661,890 | 2024 | 3,282,010 |
| 2014 | 2,687,310 | 2025 | 3,379,720 |

- Median hourly wage: 25.16 (2004), 31.10 (2010), 32.45 (2015), 35.24 (2019), 39.05 (2022), 46.90 (2025) [P].
- CPS registered nurses, thousands: 2005 2,416; 2006 2,529; 2007 2,629; 2008 2,778; 2009 2,839; 2010 2,843 [P]; 2011 2,706; 2012 2,875; 2013 2,892; 2014 2,888; 2015 2,973; 2016 3,102; 2017 3,159; 2018 3,213; 2019 3,242; 2020 3,256; 2021 3,201; 2022 3,363; 2025 3,528 [Pt]. The 2011 CPS reclassification is a break.

### (b) Fastest growth
- Fastest 5 years, OEWS: 2020–25, +393,220 (79,000 a year; 2.5% a year). Earlier: 2006–11, +307,420 (2.4% a year); 2014–19, +294,970 (2.1% a year).
- Fastest 5 years, CPS: 2005–10, +427,000 (85,000 a year; 3.3% a year).
- Fastest single year: OEWS 2015–16, +111,270 (4.1%); CPS 2007–08, +149,000 (5.7%).

### Pipeline: first-time, US-educated NCLEX-RN candidates
NCSBN annual "NCLEX Examination Statistics", summary table [P unless noted].

| Year | Candidates | Passed | Pass rate | Source |
|---|---|---|---|---|
| 2005 | 99,187 | about 86,600 (my calculation) | 87.3% | `https://www.ncsbn.org/public-files/Table_of_Pass_Rates_2005.pdf` [S, search extract] |
| 2010 | 140,882 | 123,158 | 87.4% | `https://www.ncsbn.org/public-files/12_REVISED_2010NCLEXExamStats_Vol52.pdf` |
| 2011 | 144,554 | 127,068 | 87.9% | `https://ncsbn.org/public-files/13_NCLEXExamStats_Vol57_final.pdf` |
| 2015 | 157,957 | 133,497 | 84.5% | `https://www.ncsbn.org/public-files/16_2015_NCLEXExamStats_vol68.pdf` |
| 2017 | 157,736 | 137,412 | 87.1% | `https://ncsbn.org/public-files/2017_NCLEXExamStats.pdf` |
| 2019 | 171,374 | 151,120 | 88.2% | `https://ncsbn.org/public-files/2019_NCLEXExamStats.pdf` |
| 2020 | 177,394 | 153,579 | 86.6% | `https://www.ncsbn.org/public-files/2020_NCLEXExamStats.pdf` |
| 2022 | 187,990 | 150,216 | 79.9% | `https://www.ncsbn.org/public-files/2022_NCLEXExamStats-final.pdf` |
| 2023 | 186,374 | 165,058 | 88.6% | `https://ncsbn.org/public-files/2023_NCLEXExamStats_Final.pdf` |
| 2024 | 186,760 | 170,256 | 91.2% | `https://ncsbn.org/public-files/2024_NCLEXExamStats_Final.pdf` |
| 2025 | 192,916 | 167,272 | 86.7% | `https://ncsbn.org/public-files/2025_NCLEXExamStats_Final.pdf` |

- Peak candidates: 2025. Peak passers: 2024.
- Fastest expansion: 2005–10, +41,700 candidates (8,300 a year; 7.3% a year). 2010–19 ran about 2.2% a year; 2019–25 about 2.0% a year.
- First-time internationally educated candidates: 8,572 (2015), 21,040 (2019), 35,090 (2022), 52,827 (2025) [P].

### Qualified applications turned away
AACN, baccalaureate and graduate programs combined; these are applications, not unique people.
- 2025: 92,672 (6,496 master's and 10,359 doctoral). 1,588 full-time faculty vacancies; 7.2% vacancy rate. `https://www.aacnnursing.org/news-data/fact-sheets/nursing-faculty-shortage` [Pt].
- 2024: 80,162; 2022: 78,191; 2023: 65,766 [S, search extract of AACN releases; year labels in press coverage are inconsistent].
- 2021: 91,938 [S, year not clearly attached]. 2019: 80,407 [M].

### (c) Training and licensing
- State licence requires an approved program and the NCLEX-RN. BLS handbook, `https://www.bls.gov/ooh/healthcare/registered-nurses.htm` [Pt]. 3,465,400 jobs in 2025; +194,700 (6%) projected 2025–35.
- Program lengths: associate degree 2–3 years, bachelor's 4 years, accelerated second-degree 12–18 months [M]. The fetch tool's reading of "about 4 years" for all degree types looked garbled.
- Bottleneck is school capacity (faculty, clinical sites, preceptors) per AACN above.

### (d) Supply response
- **Buerhaus, Auerbach and Staiger, Health Affairs 2009** [P, PDF at `https://sites.dartmouth.edu/dstaiger/files/2019/06/buerhaus-et-al-health-aff-2009.pdf`]:
  - Hospital RN employment rose by about 243,000 full-time equivalents (18%) in 2007–08, the largest two-year rise in their data; 2002–03 was +184,000.
  - The 2007–08 surge came while real wages fell. It was driven by the recession (spouses' job loss), meaning re-entry and more hours from existing licensees.
- **Staiger, Auerbach and Buerhaus, NEJM 2012**: part of the 2005–10 expansion was a temporary bubble expected to deflate as unemployment fell. `https://www.rand.org/pubs/external_publications/EP20120097.html` [S].
- **Auerbach et al., Health Affairs 2011**, "Registered nurse supply grows faster than projected amid surge in new entrants ages 23–26", `https://www.healthaffairs.org/doi/abs/10.1377/hlthaff.2011.0588`: page returned 403; my recollection is a 62% rise in full-time-equivalent nurses aged 23–26 between 2002 and 2009 [M].
- **Staiger, Spetz and Phibbs, Journal of Labor Economics 2010** (VA wage natural experiment): short-run elasticity of supply to an individual hospital about 0.1. `https://econpapers.repec.org/RePEc:ucp:jlabec:v:28:y:2010:i:2:p:211-236` [S, abstract].
- Burkett aggregate elasticity for nurses: 0.6 [S, via Baughman and Smith].
- **DiNardi 2017** (ACA Medicaid expansions): nurses' weekly hours +1.5% (0.55 hours); no significant effect on RN employment; licensed practical nurse employment +15%. `https://ideas.repec.org/jmp/2017/pdi509.pdf` [S, abstract; job-market paper].

---

## 4. Physicians, nurse practitioners, physician assistants

### (a) Physicians
OEWS misses self-employed physicians and its detail codes changed in 2012, 2019 and 2021, so AAMC counts are the better level series.

AAMC active physicians:
- 2016: 877,616 (271.6 per 100,000); 810,043 MDs and 67,534 DOs. 2017 State Physician Workforce Data Report, Table 1.1 [P; copy at `https://www.medchi.org/Portals/18/Files/Practice Services/2017_state_physician_workforce_data_report.pdf`].
- 2014: 265.5 per 100,000 [S].
- 2022: 989,320 (297 per 100,000); 840,259 in direct patient care. `https://www.aamc.org/data-reports/data/2023-key-findings-and-definitions` [S, search extract].
- 2025: 1,044,078; 905,452 in direct patient care. `https://www.aamc.org/data-reports/data/2025-key-findings` [Pt].
- Implied growth: 2016–22 +111,700 (18,600 a year; 2.0% a year); 2022–25 +54,800 (18,300 a year; 1.8% a year). Report and dashboard methods may differ.
- Residents and fellows: +14.5% (+15,449) 2006–16 [P]; +34.7% 2015–25 [Pt].

OEWS wage-and-salary physicians [P]:
- 29-1060 Physicians and surgeons: 611,650 (2012); 623,380; 633,480; 642,720; 649,850; 666,490; 679,280 (2018). Fastest 5 years 2013–18, +55,900 (1.7% a year); fastest single year 2016–17, +16,640 (2.6%).
- 29-1210 Physicians: 641,380 (2021); 702,910; 716,950; 727,050; 754,760 (2025). Surgeons 29-1240: 58,280 (2021) to 49,380 (2025).
- Family practice (29-1062, then 29-1215): 106,750 (2004); 97,820 (2010); 127,430 (2015); 114,130 (2018); 109,370 (2019); 98,590 (2020); 112,010 (2023); 107,510 (2025). Flat and noisy.

CPS physicians and surgeons, thousands: 2005 830; 2006 863; 2007 888; 2008 877; 2009 914; 2010 872 [P]; 2011 822; 2012 911; 2013 934; 2014 1,014; 2015 1,007; 2016 1,061; 2017 1,079; 2018 1,094; 2019 1,098 [Pt]. From 2020 the table splits "other physicians" and surgeons: 929+54 (2020), 921+59, 933+48, 929+73 (2025) [Pt]; this is a break. 2005–19 is about 2.0% a year.

BLS handbook: 862,800 jobs in 2025; +4% projected 2025–35. `https://www.bls.gov/ooh/healthcare/physicians-and-surgeons.htm` [Pt].

### Residency entrants
NRMP Main Residency Match, first-year (PGY-1) positions offered; "Results and Data 2025", Table 5 [P]: `https://www.nrmp.org/wp-content/uploads/2025/05/Main_Match_Results_and_Data_20250529_FINAL.pdf`.

| Year | PGY-1 positions | Year | PGY-1 positions |
|---|---|---|---|
| 2016 | 27,825 | 2021 | 35,194 |
| 2017 | 28,796 | 2022 | 36,277 |
| 2018 | 30,150 | 2023 | 37,425 |
| 2019 | 32,108 | 2024 | 38,494 |
| 2020 | 34,167 | 2025 | 40,041 |

- 2016–25: +12,216 (1,360 a year; 4.1% a year); 27th consecutive annual increase [P].
- 2025 totals: 43,237 positions offered, 40,764 filled [P]. 2026: 44,344 offered, 41,482 filled. `https://www.ama-assn.org/medical-students/preparing-residency/largest-match-day-record-dive-2026-numbers` [S].
- Part of the 2016–20 rise is osteopathic programs moving into the NRMP match under single accreditation, not new slots [M]. Active DO seniors in the match rose from 2,763 to 6,581 over 2016–20 [P], which is consistent with that.
- I did not retrieve ACGME first-year counts or pre-2016 NRMP figures.

### (a) Nurse practitioners and physician assistants
OEWS [P].

| May | NP 29-1171 | PA 29-1071 | May | NP | PA |
|---|---|---|---|---|---|
| 2004 | n/a | 59,470 | 2015 | 136,060 | 98,470 |
| 2005 | n/a | 63,350 | 2016 | 150,230 | 104,050 |
| 2006 | n/a | 62,960 | 2017 | 166,280 | 109,220 |
| 2007 | n/a | 67,160 | 2018 | 179,650 | 114,710 |
| 2008 | n/a | 71,950 | 2019 | 200,600 | 120,090 |
| 2009 | n/a | 76,900 | 2020 | 211,280 | 125,280 |
| 2010 | n/a | 81,420 | 2021 | 234,690 | 132,940 |
| 2011 | n/a | 83,540 | 2022 | 258,230 | 140,910 |
| 2012 | 105,780 | 83,640 | 2023 | 280,140 | 145,740 |
| 2013 | 113,370 | 88,110 | 2024 | 307,390 | 155,540 |
| 2014 | 122,050 | 91,670 | 2025 | 323,040 | 162,150 |

- Nurse practitioners: fastest 5 years 2014–19, +78,550 (15,700 a year; 10.4% a year); 2020–25 +111,760 (22,400 a year; 8.9% a year). Fastest single year by %: 2018–19, +20,950 (11.7%); by jobs: 2023–24, +27,250 (9.7%).
- Physician assistants: fastest 5 years by %: 2006–11, +20,580 (5.8% a year); by jobs: 2020–25, +36,870 (7,400 a year; 5.3% a year). Fastest single year: 2014–15, +6,800 (7.4%).
- Combined: 2014–19, +106,970 (21,400 a year; 8.5% a year).
- CPS nurse practitioners, thousands: 100 (2011), 149 (2015), 225 (2019), 263 (2022), 325 (2025). CPS physician assistants: 74 (2005), 99 (2010), 74 (2015), 131 (2019), 160 (2022), 153 (2025); small sample, noisy [P/Pt].
- Auerbach, Buerhaus and Staiger, Health Affairs 2020: nurse practitioners went from about 91,000 to 190,000 over 2010–17, driven by education-program expansion, and reduced the RN workforce by up to 80,000. `https://scholarworks.montana.edu/handle/1/16118` [S, abstract].
- Their 2018 NEJM projections: supply growth of 6.8% a year for nurse practitioners, 4.3% for physician assistants, 1.1% for physicians through 2030 [S, as cited in a later Health Affairs article].
- BLS handbook: nurse practitioners 336,300 (2025) to 474,100 (2035), +41%; physician assistants 168,900 (2025), +21% [Pt].

### (c) Training and licensing
- Physicians: bachelor's, 4 years of medical school, 3–9 years of residency, optional 1–3 year fellowship; state licence [Pt, BLS handbook]. Medicare-funded residency slots have been capped since the 1997 Balanced Budget Act, with 1,000 added in 2021 and 200 in 2023 legislation [M].
- Nurse practitioners: RN licence, master's or doctorate, national certification, state licence [Pt]. Typically 2–4 years after the bachelor's [M].
- Physician assistants: master's of at least 2 years after a bachelor's; national exam; state licence [Pt].

### (d) Supply response
- **Clemens and Gottlieb, American Economic Review 2014**: "a 2 percent increase in payment rates leads to a 3 percent increase in care provision" (Medicare area price shocks; elasticity about 1.5 of services, not headcount). `https://www.aeaweb.org/articles?id=10.1257/aer.104.4.1320` [Pt, abstract quote].
- Hours elasticities are small [S, as summarised in review papers found by search; originals not read]:
  - Rizzo and Blumenthal (1994), US self-employed physicians: 0.23 uncompensated, 0.44 compensated.
  - Baltagi et al. (2005), Norway: about 0.3 short-run.
  - Sæther (2005): 0.18–0.28.
- Headcount is set by the training pipeline (the PGY-1 series above), not by wages, on any 5-year horizon.

---

## 5. Child care workers and preschool teachers

### (a) Employment
OEWS [P]. Wage-and-salary only; excludes self-employed home-based providers, which is why CPS is about twice as large.

| May | Child care 39-9011 | Preschool 25-2011 | May | Child care | Preschool |
|---|---|---|---|---|---|
| 2004 | 513,110 | 354,800 | 2015 | 573,440 | 370,190 |
| 2005 | 557,680 | 348,690 | 2016 | 569,370 | 385,550 |
| 2006 | 572,950 | 361,600 | 2017 | 562,420 | 409,740 |
| 2007 | 576,680 | 380,930 | 2018 | 564,630 | 424,520 |
| 2008 | 581,670 | 392,170 | 2019 | 561,520 | 431,350 |
| 2009 | 595,650 | 389,660 | 2020 | 494,360 | 370,940 |
| 2010 | 611,280 | 369,380 | 2021 | 438,520 | 391,670 |
| 2011 | 631,240 | 349,430 | 2022 | 459,460 | 415,360 |
| 2012 | 624,520 | 340,350 | 2023 | 497,450 | 430,240 |
| 2013 | 597,900 | 352,730 | 2024 | 520,180 | 445,080 |
| 2014 | 582,970 | 352,420 | 2025 | 518,910 | 478,780 |

- Median hourly wage, child care: 8.06 (2004), 9.28 (2010), 9.77 (2015), 11.65 (2019), 13.71 (2022), 16.82 (2025). Preschool: 10.09, 12.35, 13.74, 14.67, 16.99, 18.34 [P].

CES child day care services, `CES6562440001`, thousands, annual average [P]: `https://fred.stlouisfed.org/series/CES6562440001`.

| Year | Jobs | Year | Jobs | Year | Jobs |
|---|---|---|---|---|---|
| 2005 | 789.7 | 2012 | 851.4 | 2019 | 1,021.2 |
| 2006 | 818.3 | 2013 | 843.3 | 2020 | 860.1 |
| 2007 | 850.4 | 2014 | 853.9 | 2021 | 888.8 |
| 2008 | 859.5 | 2015 | 877.8 | 2022 | 968.1 |
| 2009 | 852.9 | 2016 | 911.6 | 2023 | 1,047.7 |
| 2010 | 847.8 | 2017 | 943.6 | 2024 | 1,090.1 |
| 2011 | 849.9 | 2018 | 972.4 | 2025 | 1,096.0 |

- Earlier: 2000 695.7; 2001 714.6; 2002 744.1; 2003 755.2; 2004 764.6.
- Monthly values fell through 2026: 1,096.8 (June) to 1,080.2 (October) [P].

CPS, thousands:
- Childcare workers: 2005 1,329; 2006 1,401; 2007 1,341; 2008 1,314; 2009 1,292; 2010 1,247 [P]; 2011 1,231; 2012 1,314; 2013 1,230; 2014 1,218; 2015 1,206; 2016 1,280; 2017 1,225; 2018 1,193; 2019 1,193; 2020 928; 2021 974; 2022 1,007; 2025 1,106 [Pt].
- Preschool and kindergarten teachers: 2005 719; 2006 690; 2007 667; 2008 685; 2009 691; 2010 712 [P]; 2011 707; 2012 678; 2013 695; 2014 664; 2015 695; 2016 692; 2017 712; 2018 716; 2019 655; 2020 535; 2021 613; 2022 645; 2025 644 [Pt].

### (b) Fastest growth

| Series | Fastest 5 years | Fastest single year |
|---|---|---|
| OEWS child care workers | 2004–09, +82,540 (16,500 a year; 3.0% a year). Below the 2011 peak in every year since | 2004–05, +44,570 (8.7%); rebound 2022–23, +37,990 (8.3%) |
| OEWS preschool teachers | 2020–25, +107,840 (21,600 a year; 5.2% a year), a rebound. Pre-COVID: 2014–19, +78,930 (4.1% a year) | 2024–25, +33,700 (7.6%); 2016–17, +24,190 (6.3%) |
| CES child day care | 2020–25, +235,900 (47,200 a year; 5.0% a year), a rebound. Pre-COVID: 2014–19, +167,300 (33,500 a year; 3.6% a year) | 2021–22, +79,300 (8.9%); pre-COVID 2018–19, +48,800 (5.0%) |

### (c) Training and licensing
- Child care workers: requirements vary by state and employer, from none to a high school diploma; some require the Child Development Associate credential. BLS handbook, `https://www.bls.gov/ooh/personal-care-and-service/childcare-workers.htm` [Pt]. 1,010,300 jobs in 2025; −2% projected. The credential needs 120 training hours and 480 hours of experience [M].
- Preschool teachers: typically at least an associate degree; public-school programs need a bachelor's and state licence. `https://www.bls.gov/ooh/education-training-and-library/preschool-teachers.htm` [Pt]. 583,200 jobs in 2025; +4% projected.

### (d) Supply response and turnover
- **Blau, "The Supply of Child Care Labor", Journal of Labor Economics 1993**: labour-supply elasticity of 1.2–1.9. `https://econpapers.repec.org/RePEc:ucp:jlabec:v:11:y:1993:i:2:p:324-47` [S, abstract]. 1980s data; a newer Sloan/Upjohn project is re-estimating: `https://sloan.org/grant-detail/g-2024-22667`.
- **Virginia Teacher Recognition Program** (Bassok, Doromal, Michie and Wong, 2021; randomized, 568 teachers at 72 sites): up to $1,500 over 8 months cut child care centre teacher turnover from 30% to 15%, with no effect in school-based sites. `https://www.brookings.edu/articles/how-can-we-improve-early-childhood-education-use-public-dollars-to-pay-teachers-more/` [S; Brookings summary, report not read].
- **DC Early Childhood Educator Pay Equity Fund** (Mathematica, synthetic control on QCEW data):
  - +219 educators (about 7%) by 2023 Q3: `https://mathematica.org/publications/two-year-labor-market-impacts-of-washington-dcs-early-childhood-educator-pay-equity-fund` [S].
  - +341 (about 11%) after three years (report dated April 2026): `https://www.mathematica.org/publications/three-year-labor-market-impacts-of-washington-dcs-early-childhood-educator-pef` [S].
- **ARPA child care stabilization grants** (White House Council of Economic Advisers, November 2023): child care wages about +10% (about $3,800 a year) and employment about +7% by 2023 Q1, against comparison industries. `https://bidenwhitehouse.archives.gov/cea/written-materials/2023/11/07/child-care-stabilization/` [S].
  - This is executive-branch analysis with no independent replication found; an advocacy summary quotes 16% for wages.
  - The Council's June 2024 follow-up discusses unravelling after the funds expired on September 30, 2023; the CES monthly figures flatten in 2025 and decline in 2026 [P].
- **Turnover**: no official national rate. Published ranges are 26–40% a year (`https://i2d2.iastate.edu/wp-content/uploads/2024/01/I2D2_Brief4_v7a.pdf`), 25–30% (Mathematica blog), and 36–38% for centre teachers in a 2026 Virginia working paper [all S]. The Cleveland Fed (January 2024) ranks child care among the highest-turnover occupations: `https://www.clevelandfed.org/publications/cd-reports/2024/20240119-childcare-and-education-workforce` [S].

---

## Surge episode (i): health care employment after the ACA expansion

CES health care, `CES6562000101`, thousands, annual average [P]: `https://fred.stlouisfed.org/series/CES6562000101`.

| Year | Level | Change | Year | Level | Change |
|---|---|---|---|---|---|
| 2010 | 13,777.5 | | 2018 | 15,963.5 | +246.6 |
| 2011 | 14,026.7 | +249.2 | 2019 | 16,268.7 | +305.2 |
| 2012 | 14,280.7 | +254.0 | 2020 | 15,847.7 | −421.0 |
| 2013 | 14,490.8 | +210.1 | 2021 | 15,995.6 | +147.9 |
| 2014 | 14,675.5 | +184.7 | 2022 | 16,305.2 | +309.6 |
| 2015 | 15,040.9 | +365.4 | 2023 | 16,948.4 | +643.2 |
| 2016 | 15,414.2 | +373.3 | 2024 | 17,634.9 | +686.5 |
| 2017 | 15,716.9 | +302.7 | 2025 | 18,105.2 | +470.3 |

- 2015–16 averaged +369,000 a year (2.5%) against +224,000 a year (1.6%) in 2011–14: about 145,000 a year above the prior trend, roughly 290,000 over two years (my calculation).
- The largest absolute surge on record is 2023–24, not the ACA years.
- Components, 2014→2016 [P]: ambulatory care +449,600 (`CES6562100001`, 6,630.7 to 7,080.3); hospitals +228,200 (`CES6562200001`, 4,786.8 to 5,015.0); physician offices +115,200 (`CES6562110001`, 2,411.2 to 2,526.4).
- **Roehrig, Turner and Hempstead, Health Affairs Forefront, November 2015**: health job growth was 1.5%, 1.2% and 3.0% in the three years to June 2015. Across 40 states, each 1-point rise in the insured share added 0.38 points to health job growth; the intercept was 0.3 points, so most of the 1.8-point acceleration is attributed to coverage. `https://www.healthaffairs.org/content/forefront/expanded-coverage-appears-explain-much-recent-increase-health-job-growth` [S; blog analysis, authors note the data are noisy].
- Provider supply and waits:
  - Miller and Wherry, NEJM 2017: expansion states saw a 2.6-point rise in care delayed by appointment waits (P = 0.02), alongside an 8.2-point fall in uninsurance [S, press summaries].
  - Michigan secret-shopper study, Health Affairs 2015: appointment availability for new Medicaid patients +6 points, privately insured −2 points, waits stable at 1–2 weeks. `https://pubmed.ncbi.nlm.nih.gov/26202057/` [S, abstract].
  - Ten-state follow-up 2012–16: Medicaid appointment availability +5.4 points, private stable, median wait +1 day for both. `https://www.pubmed.gov/27355810/` [S; attribution to this link not confirmed].
  - DiNardi: nurse hours +1.5%, no RN employment effect (group 3).
- Not found: the Neprash 2021 paper, or any Dillender paper on health-sector jobs (the Dillender, Heinrich and Houseman paper is about part-time work).

## Surge episode (ii): home care during 2010s Medicaid HCBS rebalancing

- **HCBS share of Medicaid long-term services spending**: 43% (FY2008); passed 50% in FY2013; 58.6% in FY2019 ($95.0 billion of $162.1 billion). CMS/Mathematica, "Medicaid LTSS Annual Expenditures Report FY2019", `https://www.medicaid.gov/medicaid/long-term-services-supports/downloads/ltssexpenditures2019.pdf` [P]. Three-year national figures from Table C.8: 55.4%, 56.1%, 58.6% (FY2017–19).
- Calendar-year basis: 57.4% (2019), 60.9% (2020), 63.2% (2021), 63.8% (2023). CMS rebalancing briefs, `https://www.medicaid.gov/medicaid/long-term-services-supports/downloads/ltss-rebalancing-brief-2023.pdf` [S; different basis from the fiscal-year series].
- **Home care employment** (CES sum of the two industries, group 1 table):
  - 2010 to 2019: 2,208,400 to 3,495,000, +1,286,600 (143,000 a year; 5.2% a year).
  - Elderly and disability services alone: +852,500 (6.5% a year). Home health services: +434,100 (3.8% a year).
  - Nursing care facilities over the same period: −61,900.
- OEWS occupation count over 2010–16 (before the break): 1,668,870 to 2,306,550, +637,680 (106,000 a year; 5.5% a year), all in personal care aides (+806,000) while home health aides fell 169,000.
- Wages barely moved while employment grew: the personal care aide median was $9.44 (2010) and $10.54 (2016) [P]. All-occupation median: $16.27 and $17.81.

---

## Gaps
- CPS 2023 and 2024 (pages 404).
- NCLEX 2006–09, 2012–14, 2016, 2018 and 2021 (files exist at ncsbn.org, not fetched).
- ACGME first-year counts and NRMP before 2016.
- AAMC totals for 2010, 2018 and 2020.
- Any controlled estimate of ARPA HCBS wage effects.
- The BLS explanation of the 2017 personal care aide break.
- The published version of Ruffini and the full Bassok report.
