# Delivery-capacity research: sourced numbers for stage 2 (US, 2029-2040 model)

Markers: **[P]** parsed by me from the primary file or page; **[S]** secondary source or search extract; **[M]** memory, unverified. Derived figures are my arithmetic on [P] inputs unless noted.

Coverage in brief: section A is almost entirely [P]. Sections B-D mix [P] and [S], with real gaps listed at the end. `www.nrel.gov` did not resolve in this session, so NREL items are [P] only where a mirror (docs.nlr.gov, OSTI, seriius.com) served the text. The OEWS zip files returned 403 to curl; I rebuilt the occupation series from BLS HTML tables and archived news releases instead.

Scratch files (nothing under the project was touched):
- /tmp/claude-0/s/221610950100/scratchpad/research2/data/annual_series_fred.csv (all FRED series, 2000-2025)
- /tmp/claude-0/s/221610950100/scratchpad/research2/data/oews.csv (occupation series)
- /tmp/claude-0/s/221610950100/scratchpad/research2/data/nhcci.csv (quarterly NHCCI)
- /tmp/claude-0/s/221610950100/scratchpad/research2/scripts/growth.py (growth calculations)
- /tmp/claude-0/s/221610950100/scratchpad/research2/data/pdf/ (text extracts of the PDFs cited)

---

## A. Employment history

### A1. Industry employment, annual averages, thousands [P]

Source: BLS CES via FRED, `https://fred.stlouisfed.org/graph/fredgraph.csv?id=<ID>&fq=Annual&fas=avg`. 2025 is pre-benchmark.
- Total construction: USCONS (= CES2000000001)
- Residential building: CES2023610001
- Residential specialty trade contractors: CES2023800101
- Heavy and civil engineering: CES2023700001
- NAICS 23713 (power and communication line construction): QCEW private, national annual average, `https://data.bls.gov/cew/data/api/<year>/a/industry/23713.csv`. The API only serves 2014 onward; 2004-2013 is a gap.

| Year | Total constr. | Res. bldg | Res. STC | Res. sum | Heavy/civil | 23713 (QCEW) |
|---|---|---|---|---|---|---|
| 2003 | 6,736 | 837.9 | 1,967.6 | 2,805.5 | 903.3 | n/a |
| 2004 | 6,973 | 895.8 | 2,123.5 | 3,019.3 | 906.8 | n/a |
| 2005 | 7,333 | 960.3 | 2,299.7 | 3,260.0 | 950.8 | n/a |
| 2006 | 7,690 | 1,008.7 | 2,396.1 | 3,404.8 | 985.2 | n/a |
| 2007 | 7,627 | 947.9 | 2,277.4 | 3,225.3 | 1,005.3 | n/a |
| 2008 | 7,162 | 815.9 | 2,000.6 | 2,816.5 | 964.5 | n/a |
| 2009 | 6,017 | 639.2 | 1,612.9 | 2,252.1 | 850.4 | n/a |
| 2010 | 5,518 | 572.3 | 1,463.3 | 2,035.6 | 825.1 | n/a |
| 2011 | 5,530 | 565.3 | 1,449.1 | 2,014.4 | 836.3 | n/a |
| 2012 | 5,646 | 580.9 | 1,475.3 | 2,056.2 | 868.1 | n/a |
| 2013 | 5,857 | 611.6 | 1,565.0 | 2,176.6 | 884.9 | n/a |
| 2014 | 6,151 | 659.1 | 1,670.1 | 2,329.2 | 911.4 | 165.7 |
| 2015 | 6,460 | 693.8 | 1,771.5 | 2,465.3 | 936.6 | 169.8 |
| 2016 | 6,727 | 730.8 | 1,865.0 | 2,595.8 | 952.1 | 173.7 |
| 2017 | 6,967 | 752.7 | 1,945.1 | 2,697.8 | 996.6 | 182.2 |
| 2018 | 7,288 | 798.1 | 2,030.3 | 2,828.4 | 1,051.6 | 195.6 |
| 2019 | 7,493 | 820.4 | 2,088.0 | 2,908.4 | 1,082.4 | 207.9 |
| 2020 | 7,255 | 808.1 | 2,071.2 | 2,879.3 | 1,044.8 | 213.1 |
| 2021 | 7,437 | 867.1 | 2,195.9 | 3,063.0 | 1,039.1 | 221.2 |
| 2022 | 7,763 | 920.4 | 2,305.6 | 3,226.0 | 1,071.4 | 230.9 |
| 2023 | 8,009 | 925.3 | 2,369.7 | 3,295.0 | 1,118.1 | 238.9 |
| 2024 | 8,205 | 936.5 | 2,407.2 | 3,343.7 | 1,156.0 | 239.7 |
| 2025 | 8,263 | 930.0 | 2,381.4 | 3,311.4 | 1,182.2 | 251.5 |

**Fastest growth, 2004-2025 window** (derived from the table):

| Series | Best single year | Best 5 years | Worst year |
|---|---|---|---|
| Total construction | 2005: +360k (+5.2%) | 2013-18: +1,431k, 4.47%/yr (+286k/yr) | 2009: -1,145k (-16.0%) |
| Residential (bldg + STC) | 2005: +241k (+8.0%) | 2012-17: +642k, 5.58%/yr; most jobs 2001-06: +774k, 5.29%/yr | 2009: -564k (-20.0%) |
| Residential building | 2014: +47.5k (+7.8%); most jobs 2005: +64.5k | 2013-18: +186.5k, 5.47%/yr | 2009: -21.7% |
| Residential STC | 2005: +176k (+8.3%) | 2012-17: +470k, 5.68%/yr | 2009: -19.4% |
| Heavy and civil | 2018: +55k (+5.5%) | 2013-18: +167k, 3.51%/yr (+33k/yr) | 2009: -11.8% |
| NAICS 23713 (2014-25 only) | 2018: +13.5k (+7.4%) | 2016-21: +47.5k, 4.96%/yr (+9.5k/yr) | 2024: +0.3% |

- Over the longer record (USCONS from 1990), the fastest five years for total construction were 1995-2000: +1,512k, 5.17%/yr. The largest single-year gain was 1999 (+398k, +6.5%).
- No sustained five-year period in the data exceeds about 5.2%/yr for total construction or about 5.7%/yr for residential.

### A2. Occupations (OEWS national employment) [P]

Sources by year:
- Nov 2004 and May 2005: BLS release text, `https://www.bls.gov/news.release/history/ocwage_11092005.txt` and `https://www.bls.gov/news.release/History/ocwage_05242006.txt`.
- May 2006: `https://www.bls.gov/news.release/archives/ocwage_05172007.pdf`, Table 1 (pdftotext).
- May 2007-2015 and 2024: Table 1 of `https://www.bls.gov/news.release/archives/ocwage_<MMDDYYYY>.htm` (05092008, 05012009, 05142010, 05172011, 03272012, 03292013, 04012014, 03252015, 03302016, 04022025).
- May 2016-2023: `https://www.bls.gov/oes/<year>/may/oes_nat.htm`.
- May 2025: `https://www.bls.gov/news.release/ocwage.t01.htm`.

Caveats on these rows:
- The values were read out of the pages by WebFetch's extraction model, not by a parser I wrote. Only May 2006 was parsed directly.
- For release pages other than May 2009 the reference year is inferred from the release date; the series is internally consistent.
- May 2004 was not retrieved; Nov 2004 is used.
- BLS cautions that OEWS is not designed as a time series (three-year rolling panels; SOC changes in 2010 and 2018; a methodology change in 2021).

| Year | 47-0000 | Carpenters | Constr. laborers | Op. engineers | Electricians | Plumbers | Solar PV | HVAC | Line installers | Wind techs |
|---|---|---|---|---|---|---|---|---|---|---|
| 2004 (Nov) | 6,303,180 | 913,130 | 892,940 | 369,280 | 621,050 | 423,280 | n/a | 232,050 | 103,160 | n/a |
| 2005 | 6,370,400 | 935,920 | 934,000 | 378,720 | 606,500 | 420,770 | n/a | 241,380 | 106,060 | n/a |
| 2006 | 6,680,710 | 985,990 | 1,016,530 | 393,090 | 617,370 | 435,960 | n/a | 250,970 | 110,520 | n/a |
| 2007 | 6,708,200 | 969,670 | 1,053,060 | 403,620 | 624,560 | 435,010 | n/a | 262,570 | 109,990 | n/a |
| 2008 | 6,548,760 | 899,920 | 1,020,290 | 398,910 | 633,010 | 437,540 | n/a | 261,610 | 111,580 | n/a |
| 2009 | 5,751,630 | 743,760 | 856,440 | 368,200 | 579,150 | 400,970 | n/a | 244,410 | 108,980 | n/a |
| 2010 | 5,072,530 | 620,410 | 777,700 | 334,730 | 514,760 | 358,790 | n/a | 224,320 | 105,540 | n/a |
| 2011 | 4,956,770 | 578,910 | 779,370 | 335,410 | 512,290 | 349,320 | n/a | 231,160 | 105,570 | n/a |
| 2012 | 4,978,290 | 567,820 | 814,470 | 335,160 | 519,850 | 340,370 | 4,710 | 240,480 | 112,450 | 3,200 |
| 2013 | 5,088,030 | 580,570 | 824,970 | 340,950 | 542,680 | 351,380 | 4,130 | 251,700 | 111,350 | 3,290 |
| 2014 | 5,290,270 | 617,060 | 852,870 | 344,510 | 566,930 | 372,570 | 5,170 | 261,390 | 114,540 | 3,710 |
| 2015 | 5,477,820 | 639,190 | 887,580 | 355,140 | 592,230 | 391,680 | 6,870 | 274,680 | 115,380 | 3,950 |
| 2016 | 5,585,420 | 676,980 | 912,100 | 356,750 | 607,120 | 411,870 | 8,870 | 294,730 | 117,670 | 4,580 |
| 2017 | 5,728,460 | 693,050 | 962,060 | 365,300 | 631,080 | 428,260 | 9,000 | 307,060 | 116,650 | 4,390 |
| 2018 | 5,962,640 | 718,730 | 1,001,470 | 383,480 | 655,840 | 438,070 | 8,950 | 324,310 | 114,800 | 5,580 |
| 2019 | 6,194,140 | 734,170 | 1,020,350 | 405,750 | 688,620 | 442,870 | 11,080 | 342,040 | 111,660 | 5,960 |
| 2020 | 5,937,830 | 699,300 | 971,330 | 402,870 | 656,510 | 417,440 | 11,490 | 344,020 | 114,930 | 5,860 |
| 2021 | 5,848,950 | 668,060 | 968,760 | 404,820 | 650,580 | 417,620 | 16,420 | 356,960 | 123,940 | 10,100 |
| 2022 | 6,075,520 | 689,770 | 1,012,780 | 423,040 | 690,050 | 427,920 | 27,760 | 374,770 | 119,510 | 9,830 |
| 2023 | 6,225,630 | 700,290 | 1,019,090 | 450,370 | 712,580 | 436,160 | 24,510 | 397,450 | 120,170 | 9,800 |
| 2024 | 6,361,720 | 697,740 | 1,057,660 | 469,270 | 742,580 | 455,940 | 28,280 | 396,870 | 123,680 | 11,220 |
| 2025 | 6,425,160 | 670,090 | 1,096,780 | 478,090 | 757,220 | 465,840 | 31,350 | 409,670 | 131,070 | 9,980 |

**Fastest growth by occupation** (derived; thousands):

| Occupation | Best single year | Best 5 years | Worst year |
|---|---|---|---|
| 47-0000 major group | 2006: +310 (+4.9%) | 2013-18: +875, 3.22%/yr (+175/yr) | 2009: -797 (-12.2%) |
| Carpenters | 2014: +36.5 (+6.3%) | 2013-18: +138, 4.36%/yr | 2009: -17.4% |
| Construction laborers | 2006: +82.5 (+8.8%) | 2013-18: +176.5, 3.95%/yr | 2009: -16.1% |
| Operating engineers | 2023: +27.3 (+6.5%) | 2020-25: +75, 3.48%/yr | 2010: -9.1% |
| Electricians | 2022: +39.5 (+6.1%) | 2014-19: +122, 3.97%/yr (+24/yr) | 2010: -11.1% |
| Plumbers/pipefitters | 2014: +21.2 (+6.0%) | 2012-17: +88, 4.70%/yr | 2010: -10.5% |
| HVAC mechanics | 2016: +20.1 (+7.3%); most jobs 2023: +22.7 | 2014-19: +81, 5.53%/yr (+16/yr) | 2010: -8.2% |
| Line installers | 2021: +9.0 (+7.8%) | 2020-25: +16, 2.66%/yr (+3.2/yr) | 2022: -3.6% |
| Solar PV installers | 2022: +11.3 (+69%) | 2017-22: +18.8, 25.3%/yr | small base, noisy |
| Wind techs | 2021: +4.2 (+72%, coincides with the 2021 method change) | 2017-22: +5.4, 17.5%/yr | small base, noisy |

### A3. Episodes: employment, wages, cost indexes [P]

Series (all FRED unless noted):
- Average hourly earnings, construction production workers: CES2000000008.
- ECI wages and salaries, construction: ECICONWAG.
- Census Constant Quality (Laspeyres) Price Index of New Single-Family Houses Under Construction, 2005=100: `https://www.census.gov/construction/nrs/pdf/price_uc.pdf`.
- NHCCI 2.0 (2003Q1=1), annual mean of quarters: `https://data.transportation.gov/resource/r94d-n4f9.csv`.
- PPI Net Inputs to Construction Industries, Goods: WPUIP2300001.
- PPI New Warehouse Building Construction: PCU236221236221; PPI New Office Building Construction: PCU236223236223.

| Year | Constr. emp (k) | AHE $ | ECI wages | SF const-quality | NHCCI | PPI inputs (goods) | PPI warehouse | PPI office |
|---|---|---|---|---|---|---|---|---|
| 2003 | 6,736 | 18.94 | 93.6 | 85.9 | 1.014 | 140.8 | n/a | n/a |
| 2004 | 6,973 | 19.21 | 96.3 | 93.1 (+8.4%) | 1.110 | 151.8 | n/a | n/a |
| 2005 | 7,333 | 19.44 | 98.8 | 100.0 (+7.4%) | 1.327 | 163.7 | 104.5 | n/a |
| 2006 | 7,690 | 20.00 | 102.3 | 106.0 (+6.0%) | 1.535 | 175.4 | 112.3 | n/a |
| 2007 | 7,627 | 20.93 | 106.4 | 107.0 | 1.544 | 181.4 | 119.0 | 107.8 |
| 2008 | 7,162 | 21.88 | 110.2 | 103.3 | 1.656 | 196.2 | 124.4 | 112.2 |
| 2009 | 6,017 | 22.65 | 111.6 | 98.1 | 1.443 | 188.6 | 127.0 | 115.2 |
| 2010 | 5,518 | 23.21 | 112.4 | 96.4 | 1.439 | 196.8 | 123.6 | 112.4 |
| 2019 | 7,493 | 28.48 | 135.5 | 134.4 | 1.925 | 231.2 | 159.5 | 142.6 |
| 2020 | 7,255 | 29.20 | 139.9 | 139.8 | 1.921 | 228.2 | 162.0 | 146.1 |
| 2021 | 7,437 | 30.46 | 144.6 | 156.0 (+11.6%) | 2.059 | 271.2 | 174.4 | 156.4 |
| 2022 | 7,763 | 32.33 | 150.9 | 181.8 (+16.5%) | 2.601 | 321.1 | 223.5 | 188.1 |
| 2023 | 8,009 | 34.22 | 158.1 | 186.3 | 3.014 | 318.8 | 234.1 | 206.7 |
| 2024 | 8,205 | 35.72 | 163.0 | 190.3 | 3.237 | 320.4 | 233.6 | 207.8 |
| 2025 | 8,263 | 37.29 | 169.3 | 197.4 (p) | 3.225 | 326.4 | 234.8 | 212.6 |

Episode summaries (derived):
- **Boom 2003-06:** employment +954k (4.5%/yr). Hourly earnings rose only 5.6% in total, and ECI wages 9.3%. The single-family index rose 23.4%, NHCCI 51%, and input goods prices 24.5%.
- **Bust 2006-10:** employment -2,172k (-28.2%); the trough year average was 2010 at 5,518k. Residential (bldg + STC) fell from 3,405k to 2,014k (2011), -41%. The single-family index fell 9.1% from 2007 to 2010. Nominal hourly earnings never fell.
- **2021-24:** employment +768k (3.3%/yr). Hourly earnings +17.3% (about 5.5%/yr), ECI wages +12.7%. Single-family index +22% (2021-24), or +30% in 2020-22 alone. NHCCI +68.5% from 2020 to 2024. PPI warehouse +44.5% and office +41.5% from 2020 to 2023. Input goods +40.7% from 2020 to 2022.
- Construction put in place (Census via FRED TTLCONS, $bn SAAR annual average): total 1,654 (2021) to 2,238 (2024); nonresidential 845 to 1,295; highway 103 to 149; power 119 to 168.
- **Not retrieved:** Turner Building Cost Index (page lists PDFs only), ENR indexes (paywalled), PPI final demand construction (FRED ID guess failed).

---

## B. Labor intensity

### B1. Housing

| Coefficient | Value | Source and marker |
|---|---|---|
| Jobs per average single-family home | 2.90 FTE (all US industries, direct plus upstream, no induced); construction value $421k | NAHB, Emrath, Apr 2020, "National Impact of Home Building and Remodeling", nahb.org special study PDF [P] |
| Jobs per rental apartment | 1.25 FTE; construction value $169k | same [P] |
| Remodeling | 0.75 FTE per $100k, i.e. 7.5 per $1M | same [P] |
| Implied all-industry jobs per $1M | single-family 6.9; multifamily 7.4 (2020 dollars) | derived from [P] |
| On-site construction share of NAHB jobs | Table 1 is an image and I could not extract it. Text says construction is the largest wage share; self-employed are excluded; proprietor profits are about 40% of construction wages. I recall roughly 55-60% of the jobs being in construction. | [P] for the text; [M] for the share |
| Construction payroll jobs per $1M put in place, all construction | 6.6 (2005), 5.4 (2019), 4.1 (2022), 3.7 (2024) | derived: USCONS ÷ TTLCONS [P]; nominal dollars; payroll only |
| Residential payroll jobs per $1M residential put in place | 5.2 (2005), 5.3 (2019), 3.5 (2022), 3.55 (2024) | derived: (CES2023610001 + CES2023800101) ÷ TLRESCONS [P]. Numerator excludes self-employed and the residential work of non-residential-classified firms; denominator includes improvements |
| Weatherization (WAP) | 8,500 jobs on about $850M (PY2008) and 28,000 jobs on about $2.7bn (PY2010): about 10 direct plus indirect jobs per $1M | ORNL "Weatherization Works" summary on energy.gov, via search extract [S]; ratio is derived |
| On-site hours per unit | not found from a primary source | gap |
| BLS employment requirements tables (residential construction) | not retrieved; xlsx on bls.gov | gap |

### B2. Clean power

**Net-Zero America Annex R, Table 4 employment factors** [P]. Source: `https://netzeroamerica.princeton.edu/img/NZA%20Annex%20R%20-%20Labor%20modeling%20methodology.pdf`. A "job" is one FTE for one year. The report labels these preliminary. The capacity-addition factors cover all sectors tied to additions except where manufacturing is listed separately.

| Resource | Factor |
|---|---|
| Utility-scale solar | 6,468 jobs/GW added (6.5 job-yr/MW); 448 jobs/GW installed (O&M) |
| Distributed solar | 35,337 jobs/GW added (35 job-yr/MW); 541 jobs/GW installed |
| Solar manufacturing | 21,370 jobs/GW of manufacturing capacity |
| Wind | 263 jobs/GW added; 894 jobs/GW installed |
| Nuclear | 9,930 jobs/GW added; 513 jobs/GW installed |
| Natural gas | 346 jobs/GW added; 123 jobs/GW installed |
| Transmission | 4.99 jobs per $M of transmission capex; 444 jobs/GW grid transmission capacity |
| Distribution | 4.45 jobs per $M of distribution capex |
| CO2 | 10.8 jobs per $M of CO2 transport capex; 2.42 per $M of injection capex |

**Mayfield et al. 2023 (Energy Policy 177, 113516) totals** [P, abstract; the decade tables are paywalled]:
- About 3 million direct supply-side energy jobs on average in the 2020s (about $200bn wages).
- About 4-8 million in the 2040s ($200-500bn).
- Share of the US labor force: 1.5% in 2020, rising to 2.5-5% by mid-century.
- A press summary gives 2.8 million (2021), 2.8-3.5 million (2030) and 3.5-8.7 million (2050) [S, Anthropocene Magazine].
- The model excludes efficiency, appliances and vehicles.

**NREL job multipliers** (Truitt et al. 2022, NREL/TP-81486, "State-Level Employment Projections for Four Clean Energy Technologies"; multiplier tables read from the mirror at seriius.com/state-local-tribal/state-employment-projection-support) [P via mirror]. These are stock ratios: jobs per MW of cumulative deployment, not per MW added.

| Technology | Construction jobs/MW 2020 / 2025 / 2030 | All industries 2020 / 2025 / 2030 | 2020 base |
|---|---|---|---|
| Battery storage | 8.8 / 6.1 / 4.9 | 16.7 / 11.6 / 9.1 | 35,263 construction jobs of 66,751; about 4,000 MW |
| PV (all segments) | 1.5 / 1.1 / 0.7 | 2.9 / 2.1 / 1.2 | 156,634 of 293,874; about 102,500 MW |
| Land-based wind | 0.35 (flat) | 0.96 (flat) | 42,054 of 116,817; about 122,000 MW |

**Other clean-power figures:**
- JEDI onshore wind: about 0.7 FTE/MW in construction and 0.3 FTE/MW in O&M [S, search extract of an NREL JEDI validation study].
- Offshore wind (NREL "U.S. Offshore Wind Workforce Assessment", TP-81798) [P via docs.nlr.gov]: 30 GW by 2030 needs an average 15,000 FTE/yr (25% domestic content) to 58,000 FTE/yr (100%) over 2024-30. Of that, manufacturing and supply chain is 12,300-49,000, ports and staging 400-1,600, maritime construction 500-2,100, and O&M 600-2,300 by 2030. Direct plus indirect, no induced.
- INL/ORNL 2024 (INL/RPT-24-80621, osti.gov/servlets/purl/2476483): battery construction 1.76 jobs per MWe-yr and equipment 2.97. These are lifetime-normalized units, not job-years per MW; other technologies were only partly extracted [S].
- Solar Jobs Census productivity (residential about 38.7, commercial about 21.9, utility about 3.3 job-years/MW, 2016) [M].
- Gas combined cycle, CCS plant, IRENA and LBNL per-MW construction factors: not retrieved.

**Transmission:**
- Brattle/WIRES, May 2011, Table 6 [P via Exa text of the Brattle PDF]: $1bn of US transmission investment supports 12,696 FTE-years in total, of which 4,275 are direct (design, construction, equipment manufacturing); output $2.4bn; 82% domestic content assumed. 2011 dollars, IMPLAN.
- Grid Strategies for WIRES: 11,000-25,000 direct, indirect and induced job-years per $1bn [S].
- ACORE fact sheet: 11.3 (DC) and 27 (AC) jobs per $1M including induced [S].
- Jobs per mile: not found.

**USEER 2025 (2024 data)** [P]. Source: `https://www.energy.gov/sites/default/files/2025-08/National%20USEER_08282025.pdf`.

| Sector | 2024 employment | Construction-industry share |
|---|---|---|
| Energy total | 8.5 million (5.4% of US jobs) | n/a |
| Electric power generation | 933,800 | n/a |
| Solar | 370,600 | 181,700 (49.0%) |
| Wind | 133,000 | 44,200 (33.2%) |
| Nuclear | 57,900 | n/a |
| Transmission, distribution and storage | 1,463,700 | 537,800 (36.7%); utilities 443,600 (30.3%) |
| Traditional electricity T&D | 732,500 | n/a |
| Battery storage | 78,800 | n/a |
| Energy efficiency | 2,381,700 | not extracted |

**Lineworkers:** 131,070 electrical power-line installers and repairers in May 2025 (OEWS, section A2) [P]. Annual lineworker apprenticeship completions: not found. "About 45% of lineworkers eligible to retire within a decade" [S, trade press].

### B3. Transportation

| Estimate | Jobs per $1bn | Direct / indirect / induced | Source and marker |
|---|---|---|---|
| CEA 2011, highway and transit (current official FHWA reference) | 13,000 job-years | CEA 2009 split: 64% direct plus indirect, 36% induced | `https://www.fhwa.dot.gov/policy/otps/pubs/impacts/` [P via Exa text] |
| FHWA 2007 (now "out of date") | 27,800 | 9,536 construction-oriented (on-site plus direct inputs); 4,324 supporting; 13,962 induced | FHWA page [P] for the total; CRS R40080 [S] for the split |
| FHWA 1996 (Keane), 2000 dollars | 38,638 | 7,250 direct on-site; 18,080 indirect; 13,308 induced | `https://ops.fhwa.dot.gov/freight/freight_analysis/highway_ops/hiway_ops2.htm` [P via Exa]; on-site is 29% of non-induced |
| JOBMOD v1.1 | 21,219 (direct plus indirect) | n/a | same [P] |
| APTA 2020, transit capital | 12,593 (use 12,600) | 4,410 direct; 3,313 indirect; 4,870 induced | APTA "Economic Impact of Public Transportation Investment", Exhibit 4-4 [P via Exa] |
| APTA 2020, transit operations | 19,958 | 8,702 / 3,204 / 8,052 | same [P] |
| CEA 2009, ARRA overall | 10,870 (about $92k per job-year) | n/a | cited in APTA Exhibit 4-5 [S] |

- FHWA states that jobs per $1bn fall as prices and wages rise. With NHCCI up 68% from 2020 to 2024, nominal-dollar coefficients from 2007-2011 overstate today's labor per dollar.
- CBO-specific figure: not found.

### B4. Heat pumps

| Item | Value | Source and marker |
|---|---|---|
| Single-zone cold-climate heat pump | 10-16 hours per install; crews of 2-3; 86-137 units per crew-year; about 29-69 installs per installer-year | Energy Action Network Vermont, 2021 intern report based on contractor interviews, `https://www.eanvt.org/wp-content/uploads/2021/09/Raquel-Smith-Workforce-Development-Final-Report-EAN.pdf` [P via Exa]; small sample |
| Multi-zone cold-climate heat pump | 20-30 hours; 46-69 units per crew-year; about 15-34 per installer-year | same [P] |
| Productive hours per installer | 1,372.8 per year | same [P] |
| UK benchmark | 20-25 heat pumps per trained installer per year (installers also do other work); scenarios at 30-40 | Nesta, "How to scale a highly skilled heat pump industry" [P via Exa] |
| UK utilisation | 48% of installer time on heat pumps now; modeled ceiling 72% | Heat Pump Association 2024 [P via Exa] |
| California | 750,000 installs/yr needed, about 22-24 per HVAC or plumbing contractor business (34,092 businesses in 2023) | Opinion Dynamics, CALMAC 2024 [P via Exa] |
| US contractor guides | 4-8 hours for a simple swap; 24-40 labor hours for a whole-home ducted job | vendor sites [S]; low reliability |
| US HVAC workforce | 409,670 HVAC mechanics and installers (May 2025) | OEWS [P] |

No NREL, LBNL or RMI labor-hours figure was found.

---

## C. Training and pipeline

| Item | Value | Source and marker |
|---|---|---|
| Construction apprentices "served" | FY20 306k+; FY21 308k+; FY22 318k+; FY23 340k+; FY24 451k+ (+22% over 5 years per DOL text) | DOL fact sheet, `https://apprenticeship.gov/sites/default/files/DOL_IndustryFS_Construction_2025.pdf` [P]. "Served" exceeds active; the FY24 jump may be definitional |
| Active construction apprentices, FY2025 | 313,000-336,000 | IEC analysis of DOL data, ieci.org, Apr 2026 [S] |
| Completers of 4-5 year construction programs, FY2025 | 38,000-43,000 per year | same [S] |
| Construction completions, earlier year | 31,327; registered programs yield about 35,000 new workers a year | RAND 2024/2025 [S]; the 35,000 figure is on the RAND article page, the 31,327 came from a search extract |
| Dropout | about 40% of apprentices leave before completing; up to half of those in the first 6 months | RAND article, Apr 2025 [S] |
| Programs | about 7,000 registered construction programs; nearly half have 1-2 apprentices | RAND [S] |
| Union share | nearly 68% of construction apprentices are in union (JATC) programs; 11% of the construction workforce is unionized; since 2020 nonunion apprentices +60% and union about +20% | IEC [S]; advocacy source |
| Electricians | 4-5 year apprenticeship, about 2,000 on-the-job hours per year; about 821,000 jobs (2025); +9% (+75,900) for 2025-35; about 72,700 openings per year | BLS Occupational Outlook Handbook, `https://www.bls.gov/ooh/construction-and-extraction/electricians.htm` [P] |
| Electrician apprentices | 47,483 active in FY2019 (top occupation); IEC enrolls nearly 22,000 | dol.gov FY2019 results via search [S]; IEC [S] |
| Other trades' years to journey level | plumbers 4-5, carpenters 3-4, linemen about 3.5-4, operating engineers 3-4 | [M] |
| Shortage claims | ABC: 430,000+ new workers needed in 2025; about 350,000 (2026); 450,000 (2027) | via RAND and IEC [S]; advocacy model |
| Foreign-born share | 26.3% of the construction workforce in 2024 (record); about one-third of construction trades; CA 42.1%, FL 40.6%, TX 39% | NAHB analysis of the 2024 ACS, eyeonhousing.org [S] |
| Alternative foreign-born estimate | 28% (3.946 million) | FWD.us [S] |
| Age | median 42 (2024 ACS); 22% aged 55+; share 55+ rose from 11.5% (2003) to 22.7% (2020) | NAHB [S]; BLS Spotlight 2022 [S] |
| Labor-supply elasticity | Inverse wage-setting elasticity for construction: 3.55 (s.e. 1.34) on QWI industry data 1991-2010; 23.5 (s.e. 28.9) on ACS occupation data. Employment response to housing transaction value 0.497 (QWI) and 0.288 (ACS); wage response 0.140 and 0.012. Adjustment in busts is via exits; entry is not cyclical | Pischke, NBER WP 22496 / Economica 2018, Table 4, `https://researchonline.lse.ac.uk/id/eprint/86633/1/Pischke_Wage%20flexibility_2018.pdf` [P via Exa] |
| Empirical wage response in surges | 2003-06: employment +14.2%, hourly earnings +5.6%. 2021-24: employment +10.3%, hourly earnings +17.3%, during economy-wide inflation | derived from section A [P] |

Not found: RAPIDS national counts by occupation (active and completers, electricians and line installers), and any JATC or NABTU statement of training capacity.

---

## D. Physical bottlenecks

| Item | Value | Source and marker |
|---|---|---|
| Interconnection queue, end-2025 | about 8,200 active projects; 1,312 GW generation plus 749 GW storage. Solar 773 GW, storage 749, gas 253 (+86%), wind 220. 549 GW has a draft or executed interconnection agreement but is not yet online | LBNL "Queued Up: 2026 Edition", `https://energyanalysis.lbl.gov/publications/queued-2026-edition-characteristics` [P via Exa] |
| Queue completion rate | 13% of capacity requested 2000-2020 was online by end-2025; 75% withdrawn | same [P] |
| Queue duration | median request-to-operation over 5 years (61 months) for projects built in 2025; 55 months in 2024, 36 in 2015, 22 in 2008. Agreement-to-operation 35 months (2024) | 2026 and 2025 editions [P via Exa; the 61 months is from a search highlight] |
| Queue, end-2024 | 2,290 GW active (1,400 generation, 890 storage); 10,303 projects; 19% of projects and 13% of capacity from 2000-2019 completed; over 700 GW withdrawn in 2024 | LBNL 2025 edition PDF [P via Exa] |
| Transmission built, 345 kV and above | averages: 1,781 miles/yr (2010-14); 942 (2015-19); 536 (2020-24). 2013 peak nearly 4,000. 2023: about 450 (revised from 55). 2024: 888 (334 at 345 kV plus 554 at 500 kV; revised from 322) | ACEG/Grid Strategies "Fewer New Miles", July 2025, with addendum on FERC revisions, gridstrategiesllc.com PDF [P] |
| Transmission needed | about 5,000 miles/yr of high-capacity lines. This is Grid Strategies' extrapolation from DOE's National Transmission Planning Study (2024) on about 150,000 GW-miles of existing capacity, more than five times the recent pace | same [P] for the claim; the DOE study itself was not parsed |
| DOE Needs Study 2023 | 47,300 GW-miles of new within-region transmission by 2035 (+57%) in the moderate-load, high-clean-energy case; interregional transfer capacity a multiple of today's | draft-report figures via search [S]. I recall the final being +64% / 54,500 GW-miles [M]. The fact sheet PDF was fetched but its numbers are in graphics |
| Distribution transformers | stock of 60-80 million units, upwards of 3 TW. Capacity needed by 2050 is 160-260% above 2021. Lead times up to 2 years (four times pre-2022). Prices up 4-9 times in 3 years | NREL, McKenna et al., TP-6A40-87653, Feb 2024 [P via docs.nlr.gov mirror]; NREL calls the estimates preliminary |
| Distribution transformer demand | +41% since 2019; lead times from 3-6 months (2019) to 1-2 years or more (2024) | DOE Office of Electricity webinar text [S] |
| Large power transformers | lead times about 50 weeks (2021), 120 weeks average (2024), range 80-210 weeks. Q2 2025: about 128 weeks for power transformers and 144 for generator step-up units; step-up units over 160 weeks by Q1 2026. Estimated 2025 supply shortfall 30% (power) and 10% (distribution). Over 80% imported | Wood Mackenzie and Bloomberg via search [S]. DOE domestic-capacity figure not retrieved |
| Housing completions, total private units | record 2,100k (1973); 2,004k (1972); 1,980k (2006); 1,932k (2005); trough 585k (2011); 1,627k (2024); 1,489k (2025) | Census via FRED COMPUTNSA, monthly average × 12 [P]; rounding within ±1k of the Census annual figure |
| Single-family completions | 1,655k (2006); 1,019k (2024) | FRED COMPU1UNSA × 12 [P] |
| Housing starts | 2,073k (2005); 554k (2009); 1,603k (2021); 1,370k (2024) | FRED HOUST annual average [P] |
| Heat pump shipments (air-source) | 4.33 million (2022); 3,616,632 (2023); 4,122,004 (2024, +14.0%); about 3.64 million (2025, vs 3.25 million gas furnaces) | AHRI year-end releases via search, IIR and ACHR News [S]. AHRI's own PDF returned 403 |

---

## Gaps

1. **OEWS:** May 2004 is missing (Nov 2004 used); values were model-extracted rather than parsed; time-series comparability is limited.
2. **NAICS 23713 before 2014:** not served by the QCEW API. CES publishes 23713 as CES2023713001, but it is not on FRED.
3. **Cost indexes:** Turner, ENR and PPI final demand construction not retrieved.
4. **Housing:** NAHB Table 1 industry split, BLS employment requirements tables, and on-site hours per unit not retrieved.
5. **Clean power:** JEDI default per-MW outputs, LBNL and IRENA factors, and gas combined cycle, CCS and nuclear construction job-years per MW beyond Annex R not retrieved. The Annex R wind factor (263 jobs/GW added) is implausibly low against JEDI's roughly 700 per GW, so treat it with caution. Mayfield decade-by-decade tables are paywalled.
6. **Transmission:** jobs per mile, lineworker apprenticeship completions, and RAPIDS occupation-level counts not found.
7. **Heat pumps:** no US national-lab labor-hours source; the figures are one small Vermont study plus UK and California benchmarks.
8. **DOE studies:** Needs Study final numbers and National Transmission Planning Study were not parsed from the primaries; DOE large power transformer domestic-capacity share not retrieved.
9. **Access:** `www.nrel.gov` would need to be allowed in the session's network settings for direct verification. BLS `oesmYYnat.zip` files and the `data.bls.gov/OESServices` endpoint were blocked. apprenticeship.gov and ahrinet.org returned 403 to WebFetch, though a plain curl of the DOL PDF worked.
