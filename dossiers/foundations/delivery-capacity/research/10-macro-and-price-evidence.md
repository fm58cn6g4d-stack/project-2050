# Room in the economy: sourced parameters and episode evidence

Role: research note for the bounded "room in the economy" indicator (plan years 2029-2040). Status: research draft, written December 3-4, 2026; not reviewed. A helper agent's working paper for the delivery-capacity model's stage 4, kept as written. Companion table: `data/macro_parameters.csv` (69 rows). Series files, the calculation script and its output: `data/macro-fred/`. The fetched text of CBO's two papers is not kept; their addresses are in the table.

## How to read the markers

- **[P]** read directly in the primary file. Here that means only the FRED CSV files in `data/macro-fred/`, which I downloaded and computed from (`calc.py`, output in `calc_output.txt`, in the same folder).
- **[Pt]** primary page or PDF read through a fetch or search tool's text extraction (CBO, Fed, FHWA, BLS, Census, GAO, KFF, Turner, Wood Mackenzie, journal pages). Table layouts can be garbled by extraction; the CBO tables below came through cleanly.
- **[S]** secondary source reporting someone else's figure.
- **[M]** from memory, unverified.

FRED series are fetched from `https://fred.stlouisfed.org/graph/fredgraph.csv?id=SERIES`. Output gaps use real GDP (GDPC1) over CBO potential (GDPPOT) in the vintage FRED carried on December 3, 2026; CBO has revised potential many times, so the gaps people saw at the time differ.

---

## Part A. Demand multipliers and price response

### A1. CBO's multiplier ranges by type of action (all verified)

Source: CBO, *Estimated Impact of the American Recovery and Reinvestment Act on Employment and Economic Output in 2014* (February 2015), Table 3. https://www.cbo.gov/sites/default/files/114th-congress-2015-2016/reports/49958-ARRA.pdf (landing page https://www.cbo.gov/publication/49958). The same ranges are in CBO Working Paper 2015-02, Table 1.

| Type of action | Low | High | Marker |
| --- | --- | --- | --- |
| Purchases of goods and services by the federal government | 0.5 | 2.5 | [Pt] |
| Transfers to state and local governments for infrastructure | 0.4 | 2.2 | [Pt] |
| Transfers to state and local governments for other purposes | 0.4 | 1.8 | [Pt] |
| Transfer payments to individuals | 0.4 | 2.1 | [Pt] |
| One-time payments to retirees | 0.2 | 1.0 | [Pt] |
| Two-year tax cuts for lower- and middle-income people | 0.3 | 1.5 | [Pt] |
| One-year tax cut for higher-income people | 0.1 | 0.6 | [Pt] |
| Extension of first-time homebuyer credit | 0.2 | 0.8 | [Pt] |
| Corporate tax provisions primarily affecting cash flow | 0 | 0.4 | [Pt] |

All eight figures in the request matched the source. Two things the request did not have:

- The table has a ninth row (homebuyer credit, 0.2-0.8), and the corporate row is specifically "provisions primarily affecting cash flow".
- CBO's footnote: the multiplier is "the cumulative impact ... on gross domestic product over several quarters", and the ranges "reflect the fact that the Federal Reserve was holding short-term interest rates about as low as possible and did not tighten monetary policy in response" [Pt]. **These are slack-economy ranges.** They should not be applied as they stand to 2029-2040.

### A2. The near-potential adjustment (verified)

Source: Whalen and Reichling, *The Fiscal Multiplier and Economic Policy Analysis in the United States*, CBO Working Paper 2015-02 (February 2015), Table 2 and the text before it. https://www.cbo.gov/sites/default/files/114th-congress-2015-2016/workingpaper/49925-FiscalMultiplier_1.pdf (landing page https://www.cbo.gov/publication/49925).

Effect on GDP of a $1 increase in demand, by quarter [Pt]:

| Quarter | Slack, Fed limited: low | high | Near potential, Fed typical: low | high |
| --- | --- | --- | --- | --- |
| 1 | 0.50 | 1.45 | 0.50 | 1.43 |
| 2 | 0 | 0.60 | -0.03 | 0.48 |
| 3 | 0 | 0.30 | -0.04 | 0.10 |
| 4 | 0 | 0.15 | -0.05 | -0.10 |
| 5 | 0 | 0 | -0.06 | -0.30 |
| 6 | 0 | 0 | -0.06 | -0.28 |
| 7 | 0 | 0 | -0.05 | -0.25 |
| 8 | 0 | 0 | -0.05 | -0.25 |
| Cumulative, 8 quarters | **0.50** | **2.50** | **0.17** | **0.83** |

- CBO's words: when output is close to potential and the Fed responds typically, "the cumulative effect on GDP over eight quarters ranges from 0.2 to 0.8" [Pt]. The request's "0.2-0.8" is confirmed.
- My calculation: 0.17 / 0.50 = 0.34 and 0.83 / 2.50 = 0.33. So "about one third the size" holds at both ends. CBO does not itself state "one third"; it is the ratio of its two columns.
- What the range applies to: for purchases it is the whole multiplier; for transfers and tax cuts it is the "indirect effect" that sits on top of the direct effect (how much of each dollar is spent) [Pt]. A simple use: scale each A1 range by one third for years when CBO projects output at potential.
- Shape matters: the first-year effect is about the same in both cases (quarters 1-4 sum to 0.38-1.91 near potential against 0.50-2.50 in slack, my sums). The difference is that the Fed's response takes back output in quarters 5-8. Near potential a push still presses on capacity in year one.
- CBO treats tightening and stimulus as symmetric [Pt].
- The 2012 paper (Reichling and Whalen, WP 2012-08) was not opened: the PDF address I tried returned "page not found". The 2015 paper restates its table.

### A3. How much the 2021 fiscal support added to inflation

| Study | Estimate | What it covers | Marker and URL |
| --- | --- | --- | --- |
| Jordà, Liu, Nechio, Rivera-Reyes, SF Fed Economic Letter 2022-07 | about 3 percentage points on core CPI inflation by 2021Q4 | All pandemic income support (CARES, December 2020, ARP), measured by the gap in real disposable income against OECD peers | [Pt] https://www.frbsf.org/research-and-insights/publications/economic-letter/2022/03/why-is-us-inflation-higher-than-in-other-countries/ |
| Barnichon, Oliveira, Shapiro, SF Fed Economic Letter 2021-27 | about 0.3 point on core PCE inflation in 2021, a bit over 0.2 in 2022, negligible in 2023 | ARP alone; raises vacancies per unemployed person by about 0.6 in 2021 (level then about 1.25; 1960s peak above 1.5) | [Pt] https://www.frbsf.org/research-and-insights/publications/economic-letter/2021/10/is-american-rescue-plan-taking-us-back-to-1960s/ |
| de Soyres, Santacreu, Young, FEDS Note, July 15, 2022 | about 2.5 points of US "excess inflation" (1.8 in the euro area from its own stimulus) | Cross-country regression on 2020 stimulus; authors call it back-of-envelope and "perhaps the higher end" | [Pt] https://www.federalreserve.gov/econres/notes/feds-notes/fiscal-policy-and-excess-inflation-during-covid-19-a-cross-country-view-20220715.html |
| Ball, Leigh, Mishra (Brookings 2022) | labor-market tightness explains 1.04 of the 7.20-point rise in 12-month headline CPI inflation, December 2020 to July 2022 (14.4%); energy 45.2%; backlogs and autos 31.7% | Tightness from all causes, not fiscal policy alone | [S] discussant's slide reproducing the paper's Figure 12: https://www.brookings.edu/wp-content/uploads/2022/07/1c_Sahin_Discussion_Ball_etal_final.pdf |

Reading: the range is 0.3 to 3 points, a factor of ten. The low figure assumes a flat Phillips curve and anchored expectations and was written before the peak. The high figures count all pandemic support and may pick up pandemic severity. All four are analysis, not data, and three come from Federal Reserve staff. No CBO estimate of the ARP's inflation effect was found.

### A4. Phillips-curve slopes (inflation per point of slack)

| Source | Slope | Marker and URL |
| --- | --- | --- |
| Chen, CBO Working Paper 2019-07 | core CPI: 0.10-0.15 point over the following year per 1 point of unemployment below the natural rate; core PCE: 0.05-0.08 | [Pt] https://www.cbo.gov/system/files/2019-08/55501-CBO-working-paper-inflation-expectations-and-phillips-curve.pdf (staff paper, "should not be interpreted as CBO's" views) |
| Powell speech, October 2, 2018 | Great Inflation samples (20-year windows from 1965): about 0.5 per point, with persistence near 1. Recent samples: slope "very near zero", persistence about 0.25 | [Pt] https://www.federalreserve.gov/newsevents/speech/powell20181002a.htm |
| Hazell, Herreño, Nakamura, Steinsson, QJE 2022 | regional, nontradeables, 1978-2018: 0.112 (lagged unemployment) to 0.339 (demand instrument) per point over four quarters; structural slope 0.0062. Pre-1990 against post-1990 differ by about a factor of two, not significant | [Pt] https://academic.oup.com/qje/article/137/3/1299/6529257 |
| Fujita, Philadelphia Fed Economic Insights 2019Q3 | full sample 0.20; three subperiods 0.47, 0.28, 0.03 | [Pt] https://www.philadelphiafed.org/-/media/frbp/assets/economy/articles/economic-insights/2019/q3/eiq319-phillips-curve.pdf |

Working rule the sources support: in an anchored-expectations economy, 0.1-0.3 point of inflation per year for each point of unemployment below its natural rate; up to 0.5 with one-for-one persistence if expectations come loose (1965-84). To convert to output gap, the usual Okun ratio is about 2 points of output gap per point of unemployment [M], which halves each figure: roughly 0.05-0.15 per point of output gap, up to 0.25.

Limits: these linear slopes failed in 2021-22. A 2-point positive gap (B3) would predict a few tenths of a point, and core PCE inflation rose about 4 points. The evidence that the curve steepens when vacancies far exceed unemployed workers (Ball-Leigh-Mishra; Benigno-Eggertsson [M]) was not pulled as numbers. Not found: a Federal Reserve FRB/US published slope, Furman's rule of thumb.

---

## Part B. Episodes

All figures [P], computed from FRED, unless marked. Series: FDEFX (federal defense consumption and investment), FGEXPND (federal expenditures, national accounts), GDP, GDPC1, GDPPOT, UNRATE, NROU, CPIAUCSL, CPILFESL, PCEPILFE, FEDFUNDS, TB3MS, GS10, FYONGDA188S (outlays, % of GDP), FYFSGDA188S (surplus or deficit, % of GDP).

### Summary

| Episode | Fiscal push | Slack at the time | Inflation | Interest rates |
| --- | --- | --- | --- | --- |
| Korea 1950-53 | Defense purchases 7.2% of GDP (1950Q2) to 15.8% (1953Q2): +8.6 points. Largely tax-financed: surplus 1.8% of GDP FY1951, deficit 1.7% FY1953 | Output gap +0.5% to +4.0%; unemployment 5.2% (1950) to 2.9% (1953), low 2.5% | CPI +8.2% in eight months to February 1951, then 0.9% (1952) and 0.6% (1953) under controls | 3-month bill 1.20% to 1.89% |
| Vietnam and Great Society 1965-69 | Defense +1.6 points of GDP (9.3% to 10.9%, 1965Q2-1967Q1); all federal spending +2.6 points (17.0% to 19.6%, 1965-68); deficit 0.2% to 2.7% of GDP (FY1965-68) | Output gap +3.1% (1965), +5.3% (1966), +3.9% (1968); unemployment 4.5% to 3.5%, about 2 points under the natural rate | CPI 1.9% (1965) to 5.9% (1969), December to December; core CPI 1.5% to 5.9% | Federal funds 3.90% (Jan 1965) to 9.19% (Aug 1969); 10-year 4.19% to 7.65% |
| Reagan build-up 1979-86 | Defense +1.6 points of GDP over seven years (6.1% to 7.7%); deficit to 5.7% of GDP (FY1983) | Output gap -6.2% (1982); unemployment 9.7% | CPI fell: 12.4% (1980) to 3.8% (1982, 1983) | 10-year 13.0% (1982), 12.4% (1984) |
| ARRA 2009-11 | $836 billion over FY2009-19; $401 billion in FY2010 = 2.7% of GDP [Pt] | Output gap -4.7% (2009), -3.3% (2010); unemployment 9.3%, 9.6% | Core PCE 1.5% (2009), 1.1% (2010), 2.0% (2011) | Federal funds 0.1-0.2%; 10-year 3.3% falling to 1.8% (2012) |
| ARP 2021-22 | $1,856 billion over FY2021-30; $1,164 billion in FY2021 = 4.9% of GDP [Pt], on top of about $900 billion enacted December 2020 | CBO in February 2021 projected a shortfall of $380 billion for the rest of 2021, about 1.6% of GDP [S]. Current vintage: -0.5% (2021Q1), +2.1% (2021Q4) | Core PCE 1.7% (Feb 2021) to 5.6% (Feb and Sep 2022); CPI peak 9.0% (Jun 2022) | Federal funds 0.08% until March 2022, 4.10% (Dec 2022), 5.33% (Dec 2023); 10-year 1.26% to 4.02% |

### B1. Korean War, 1950-53

- Push: the largest of the five, +8.6 points of GDP in three years. Robert Gordon's account: tax rates were raised immediately, the full-employment surplus reached 6% of GNP in the second half of 1950, then slid to -3% by early 1953, "a fiscal stimulus that might have been extremely inflationary were it not for the influence of price controls" [Pt] https://www.nber.org/system/files/chapters/c11296/c11296.pdf
- Prices: +8.2% from June 1950 to February 1951 is 12.5% at an annual rate over the eight months and 21.6% over the last three (my calculations). The Federal Reserve History essay says "by February 1951, CPI inflation had reached an annualized rate of 21 percent" [Pt] https://www.federalreservehistory.org/essays/treasury-fed-accord. The burst came from anticipatory buying before the spending arrived. December-to-December CPI: 5.8% (1950), 6.0% (1951), 0.9% (1952), 0.6% (1953).
- Rates: the Fed was pegging Treasury yields until the Accord of March 4, 1951 [Pt, same essay].
- Use: an 8-point real-resource claim was absorbed with an output gap of +3 to +4% and unemployment under 3%, but only with tax increases, wage and price controls and credit controls. It is not a guide to what an uncontrolled economy would do.

### B2. Vietnam and the Great Society, 1965-69

- Push: about 2.5-3 points of GDP in three years, more than half of it not defense. On budget outlays, FRED shows 15.9% of GDP (FY1965) to 18.9% (FY1968), +3.0. I recall OMB's historical tables as 16.6% and 19.8% [M]; the rise is similar and the level differs, so check before quoting levels.
- It landed on an economy already above potential (gap +3.1% in 1965 in today's vintage). Orphanides's point, cited in the Fed History essay, is that officials at the time thought there was slack: potential was overstated in real time [Pt] https://www.federalreservehistory.org/essays/great-inflation
- Prices: about 4 points of extra inflation in four years, and it did not come back down: CPI 5.6% in 1970 with unemployment back at 5.0% and the gap at -0.7%.
- The 1968 income tax surcharge moved the budget to a 0.3% surplus in FY1969 without stopping inflation.
- Crude slope: 4 points of inflation over four years with unemployment about 2 points under its natural rate is about 0.5 point per year per point, the same as Powell's Great Inflation figure in A4.

### B3. 2021-22

- ARP cost: CBO, *Estimated Budgetary Effects of H.R. 1319, American Rescue Plan Act of 2021, as passed by the Senate March 6, 2021*: deficits +$1,855.6 billion over 2021-2030; $1,163.5 billion in FY2021; $528.5 billion in FY2022 [Pt] https://www.cbo.gov/system/files/2021-03/Estimated_Budgetary_Effects_of_HR_1319_as_passed_0.pdf. Against calendar 2021 GDP of $23,746 billion: 4.9% in the first half-year, 7.8% in total (my calculation).
- Gap as seen at the time: $380 billion for the rest of 2021 and roughly $700 billion through 2023 [S, Committee for a Responsible Federal Budget reading CBO's February 2021 outlook] https://www.crfb.org/blogs/how-much-would-american-rescue-plan-overshoot-output-gap. So the first-year push was about three times the projected shortfall before any multiplier. CRFB is a deficit-reduction advocate; the gap figure is CBO's, the framing is theirs.
- Outcome: unemployment 6.2% (Feb 2021) to 3.9% (Dec 2021) to 3.5% (late 2022); core PCE inflation up about 4 points within a year. The measured gap never exceeded about +2%, so the gap understated the pressure: supply was also impaired, and demand was concentrated in goods.
- Share due to fiscal policy: 0.3 to 3 points (A3).

### B4. Reagan defense build-up (brief)

Same size as Vietnam's defense rise (+1.6 points of GDP) but spread over seven years and started with a 6% negative gap and tight money. Inflation fell throughout. The cost showed up in interest rates and the deficit, not prices.

### B5. Interest-rate rules of thumb

- Debt: "each increase of 1 percentage point in federal debt as a percentage of GDP boosts interest rates by 2 to 3 basis points" on average over the long term [Pt]. Gamber and Seliski, CBO Working Paper 2019-01, https://www.cbo.gov/publication/55018. The response is smaller for policies that add to investment or labor supply and larger for those that do not [Pt]. CBO revisited this in Working Paper 2024-05 (https://www.cbo.gov/publication/60314), which I did not open.
- Taylor rule: federal funds rate = neutral real rate + inflation + 0.5 × (inflation − target) + 0.5 × (output gap). So +0.5 point per 1% of output gap and +1.5 points per point of inflation; Taylor set the neutral real rate and the target at 2% each [Pt] https://www.federalreserve.gov/monetarypolicy/principles-for-the-conduct-of-monetary-policy.htm. The Fed's "balanced approach" variant uses 1.0 on the gap [M].
- Example (my arithmetic): a plan that holds output 1% above potential and adds 0.2 point of inflation implies a policy rate about 0.8 point higher.

### B6. ARRA 2009-11 (slack case)

- CBO: ARRA raised real GDP by 0.4-1.8% in 2009, 0.7-4.1% in 2010, 0.4-2.3% in 2011, and lowered unemployment by 0.4-1.8 points in 2010 [Pt, Table 2 of the February 2015 report].
- A push of 2.7% of GDP in its peak year met a gap of -3% to -5%. Core inflation stayed between 1% and 2% and long rates fell. Construction prices fell (C6).

---

## Part C. Sector prices under demand pressure

General inflation for comparison [P]: CPI +9.5% from December 2003 to December 2006; +14.0% from December 2020 to December 2022; +17.8% to December 2023.

### C1. Construction

| Measure | 2004-06 boom | 2021-23 | Marker and URL |
| --- | --- | --- | --- |
| FHWA highway construction cost index (bid prices) | +58.4%, 2003Q4 to 2006Q3 (1.0216 to 1.6184), my calculation | +26.4% from 2021Q4 to 2022Q4; +43.7% from 2019Q4 to 2022Q4 against 13.2% expected from the 2003-19 trend | [Pt] https://www.fhwa.dot.gov/policy/otps/nhcci/pt1.cfm ; https://www.fhwa.dot.gov/policy/otps/nhcci/NHCCI_narrative_article_2022_q4.pdf |
| Same, from the 2020Q4 trough | | +49.8% to 2022Q3 (1.8601 to 2.7862); +71.5% to 2024Q1 on the revised series | [S] https://enotrans.org/article/highway-construction-costs-have-risen-50-in-two-years/ ; https://enotrans.org/article/highway-construction-costs-continue-to-rise-at-9-6-annual-rate/ |
| Turner Building Cost Index (non-residential, annual average) | 621 (2003) to 793 (2006): +27.7%; yearly +5.5, +9.5, +10.6 (my calculations from levels) | 1177 (2020) to 1373 (2023): +16.7%; yearly +1.9, +8.0, +6.0 | [Pt] https://www.turnerconstruction.com/uploads/Q4-2007.pdf ; https://www.turnerconstruction.com/uploads/cost-index-Q4-2024.pdf?v=a92aa |
| Census constant-quality index, new single-family houses under construction | not pulled | 139.8 (2020) to 181.8 (2022): +30.0%; yearly +11.6, +16.5, then +2.5 (2023) | [Pt] https://www.census.gov/construction/nrs/pdf/price_uc.pdf |
| Producer prices, construction materials (WPUSI012011) | +20.1%, Dec 2003-Dec 2006 | +31.6%, Dec 2020-Dec 2022 | [P] |
| Producer prices, new warehouse building (PCU236221236221) | +16.2%, Dec 2004-Dec 2006 | +45.8%, Dec 2020-Dec 2022 | [P] |
| Producer prices, inputs to highway and street construction (WPUIP2312301) | series starts 2010 | +33.1%, Dec 2020-Dec 2022 | [P] |
| Construction hourly earnings, production workers (CES2000000008) | +7.5%, Dec 2003-Dec 2006, against +10.2% for all private (AHETPI) | +17.7%, Dec 2020-Dec 2023, against +17.1% | [P] |
| Employment cost index, construction wages (ECICONWAG) | +9.7%, 2003Q4-2006Q4, against +8.5% all private | +13.8%, 2020Q4-2023Q4, against +15.1% | [P] |

Reading:

- In both booms construction prices rose two to six times as fast as consumer prices, and highway bid prices moved most.
- Construction wages did not outrun other wages in either boom. The excess was in materials, energy (asphalt) and contractors' margins. FHWA itself attributes much of 2021-22 to material shortages and oil [Pt].
- Turner's index lagged in 2021 (+1.9%) and caught up later, so the timing differs by index.
- Rough size for the indicator: when construction demand pressed on capacity, construction prices ran 10 to 35 points above general inflation over two to three years. Neither episode isolates public demand: 2004-06 was a private housing boom with a commodity surge, 2021-22 a supply shock with strong private demand.

### C2. Home care

- Median hourly wage, home health and personal care aides: $14.07 (May 2021) [Pt] https://www.bls.gov/osmr/research-papers/2023/pdf/ec230020.pdf to $16.12 (May 2023) [Pt] http://www.bls.gov/oes/2023/may/oes311120.htm. That is +14.6% in two years (my calculation), against +12.1% for all private production workers and +13.0% for the CPI over the same months [P]. BLS says this survey is not built for comparisons over time.
- PHI, an advocacy group for these workers, using the same BLS data adjusted for inflation: home care median wages fell $0.72 an hour from 2021 to 2022 as pandemic money ran out, then rose $1.16 in 2023, to $16.13 [Pt] https://www.phinational.org/wp-content/uploads/2024/09/PHI_Key_Facts_Report_2024.pdf
- State response: 48 of 50 responding states raised home and community-based provider payment rates; 28 made them ongoing; 24 required the increase to pass through to wages; 20 set or raised a wage floor; 36 used the 2021 Act's money for bonuses [Pt, KFF 2022 survey] https://www.kff.org/medicaid/ongoing-impacts-of-the-pandemic-on-medicaid-home-community-based-services-hcbs-programs-findings-from-a-50-state-survey/. MACPAC: at least 22 states planned to keep rate increases after the money expired [Pt] https://www.macpac.gov/wp-content/uploads/2023/11/Medicaid-Payment-Policies-to-Support-the-Home-and-Community-Based-Services-HCBS-Workforce.pdf
- Reading: here the price is set by Medicaid, so pressure shows up as shortages and waiting lists until states raise rates. Wage gains were a few points above the economy and partly reversed when funding lapsed.

### C3. Nurses

- Travel nurses: average weekly pay $1,896 (January 2020) to $3,782 (December 2021), +99.5%; settled near $2,997 by July 2022 [S, Vivian Health marketplace data reported by Becker's] https://www.beckershospitalreview.com/compensation-issues/states-look-to-reel-in-travel-nurse-costs/. The New York State Comptroller repeats the figures and adds that state hospital contract labor costs rose more than 110% [S] https://www.osc.ny.gov/files/reports/osdc/pdf/report-2-2024.pdf. At the January 2022 peak, travel pay was 148% above staff nurse pay [S] https://cepr.net/publications/how-does-travel-nurse-pay-compare-to-permanent-staff-nurses/
- Staff registered nurses, median hourly wage: $37.31 (May 2021), $39.05 (May 2022), $41.38 (May 2023) [Pt] https://www.bls.gov/oes/2021/May/oes_nat.htm ; http://www.bls.gov/oes/2022/May/oes_nat.htm ; http://www.bls.gov/oes/2023/may/oes291141.htm. That is +10.9% over two years, below the +12.1% for all private production workers [P].
- Reading: with a fixed stock of licensed workers, sudden demand doubled the spot price within two years while contract wages barely moved. The marginal worker cost about twice the average.

### C4. Child care

- Consumer price index, day care and preschool (BLS series CUUR0000SEEB03), 12-month change [Pt] https://data.bls.gov/timeseries/CUUR0000SEEB03?output_view=pct_12mths, against all items [P]:

| December | Day care and preschool | All items |
| --- | --- | --- |
| 2021 | 2.7% | 7.2% |
| 2022 | 5.4% | 6.4% |
| 2023 | 4.5% | 3.3% |
| 2024 | 5.9% | 2.9% |

- Peak 7.0% in April 2023. Cumulative December 2021 to December 2024: +16.7% (322.648 to 376.669, my calculation from index levels at https://data.bls.gov/timeseries/CUUR0000SEEB03) against +13.1% for all items [P]. Child care prices lagged the general surge by about a year, then ran 1 to 3 points a year above it. Child day care employment was still 12% below February 2020 at the end of 2021 (CES6562440001: 1,048.6 to 923.4 thousand) and recovered by end-2023 (1,083.4) [P].
- New York City universal pre-K (2014): capacity for children under 2 at private centers fell by 2,700 seats, all of it in high-poverty areas and not offset by home day care; one infant or toddler seat lost for every seven four-year-olds who moved to public pre-K; complaints and violations rose at nearby centers [Pt, abstract only] Jessica Brown, https://papers.ssrn.com/sol3/papers.cfm?abstract_id=3360616. The abstract gives no price figure.
- Quebec ($5-a-day care from 1997): regulated places more than doubled between 1997 and 2005; demand exceeded supply, with press reports of queues up to 35,000 children; the government raised sector wages by 38-40% on average over four years from 1999 [Pt, Baker, Gruber and Milligan, citing Tougas 2002] https://www.nber.org/system/files/working_papers/w11832/w11832.pdf. The provincial subsidy went from $209 million (1995) to $1.3 billion (2003-04) [Pt, Lefebvre and Merrigan] https://cirano.qc.ca/files/publications/2005s-09.pdf. Families without a subsidized place turned to unsubsidized care with a tax credit, which the province enlarged in 2008 and 2009 [Pt] http://cirpee.org/fileadmin/documents/Cahiers_2011/CIRPEE11-01.pdf
- Reading: with a fixed fee, pressure appears as queues and as a higher public cost per place (the wage increase was a policy choice, not a market outcome), and the uncovered ages or providers lose supply. No measured price effect on Quebec's unsubsidized sector was found.

### C5. Electrical equipment

- Producer price index, power, distribution and specialty transformer manufacturing (PCU335311335311): +69.3% from January 2020 to December 2024; the commodity index for transformers and power regulators (WPU1174) +68.1%; CPI +22.6% [P]. To October 2026: +89.4%. In the five years before (January 2015 to January 2020): +7.7%. The request's "up about 70-80%" is right at the low end for 2020-24.
- Wood Mackenzie: lead times about 50 weeks in 2021, 120 weeks on average in 2024, 80 to 210 weeks for large units; prices up 60-80% since January 2020; only about 20% of US demand met by domestic supply [Pt] https://www.woodmac.com/news/opinion/supply-shortages-and-an-inflexible-market-give-rise-to-high-power-transformer-lead-times/. June 2024: power and generator step-up lead times about 150 weeks, pad-mount distribution units about 75 weeks; supplier margins up four to five times since 2020 and now about 20% of unit cost [Pt] https://www.woodmac.com/news/opinion/4-years-into-a-difficult-transformers-market-in-the-us-is-there-a-potential-end-in-sight/. August 2025: supply shortfalls of 30% (power) and 10% (distribution) in 2025; demand up 116% and 41% since 2019 [Pt] https://www.woodmac.com/press-releases/power-transformers-and-distribution-transformers-will-face-supply-deficits-of-30-and-10-in-2025/. Wood Mackenzie sells this research.
- National Infrastructure Advisory Council, June 2024: a wait of 2 to 4 years against months as recently as 2020; prices 80% higher since the start of the pandemic [Pt] https://www.cisa.gov/sites/default/files/2024-09/NIAC_Addressing%20the%20Critical%20Shortage%20of%20Power%20Transformers%20to%20Ensure%20Reliability%20of%20the%20U.S.%20Grid_Report_06112024_508c_pdf_0.pdf
- Reading: this is the sharpest case. Price rose about 45 points more than general inflation in five years and delivery times more than doubled, and both have stayed there, because adding capacity takes years. A Department of Energy document was not opened.

### C6. ARRA 2009-11: did highway prices rise? No.

- The FHWA index fell 21.4% from 2008Q3 (1.7848) to 2009Q4 (1.4026) and was still 19.9% down at 2010Q4 (1.4300) (my calculations) [Pt] https://www.fhwa.dot.gov/policy/otps/nhcci/pt1.cfm
- GAO, 2009: bids on the first contracts ran 5 to 30% under estimates [Pt] https://www.gao.gov/assets/a123181.html. By state: California 26% under on average with about 90% of bids under estimate; North Carolina 20%; Illinois 15%; New York 15%; Pennsylvania 14.4%; Massachusetts 13% [Pt] https://www.gao.gov/assets/a203948.html. The Transportation Secretary told the Senate that some bids were 15 to 20% lower and Oregon's averaged 30% lower [Pt] https://www.govinfo.gov/content/pkg/CHRG-111shrg53780/html/CHRG-111shrg53780.htm
- Other indexes: construction materials -0.3% and warehouse building -3.7% from December 2008 to December 2010 [P]; Turner's index -4.0% in 2010 [Pt].
- Reading: the same kind of spending that met 50% price rises in 2021-22 met 20% price cuts in 2009-10. State of the sector decides the result. Part of the 2008-09 fall was oil and materials coming off their 2008 peak.

---

## What this supports for the indicator

1. Use CBO's A1 ranges as the slack-year multipliers and one third of them (A2) for years at potential, with the full first-year effect kept as the measure of pressure.
2. Price response per point of positive gap: about 0.05-0.15 point a year while expectations hold; 0.25 or more if they do not. Treat this as a floor in tight sectors: the episodes show the aggregate slope understates what happens when the push is large and concentrated.
3. Sizes that went badly: +2.5-3 points of GDP in three years on an economy at +3% (1965-68); about 5 points in one year on a projected shortfall under 2% (2021). Sizes that did not: 2.7 points on a -3 to -5% gap (2010); 1.6 points over seven years on deep slack (1980s); 8.6 points with controls and taxes (Korea).
4. Sector checks matter more than the aggregate: construction, licensed health workers and long-lead equipment each showed price rises of tens of points above general inflation with little or no change in the aggregate gap.

## Gaps

1. Reichling and Whalen 2012 (CBO WP 2012-08) and the October 2012 data release were not opened; the 2015 paper restates them.
2. CBO's own February 2021 output-gap figures: taken from CRFB [S], CBO file not opened.
3. No CBO estimate of the ARP's inflation effect found. Bianchi-Fisher-Melosi (Chicago Fed) and Di Giovanni and co-authors (New York Fed) not pulled.
4. Ball-Leigh-Mishra numbers are from a discussant's slide [S]; the BLS summary of the paper was garbled and is not used.
5. Phillips curve: no published FRB/US slope, no Furman rule of thumb, no numbers on steepening at high vacancy ratios. The Okun ratio of 2 and the balanced-approach coefficient of 1.0 are [M].
6. Federal outlays as a share of GDP for FY1965-68: FRED and my memory of OMB's tables differ in level by about 0.7-0.9 point.
7. Output gaps are today's CBO vintage, not what was known at the time. 1950s potential is especially uncertain.
8. Korea and Vietnam: no figure pulled for the separate effect of controls, and none for Great Society spending alone.
9. Construction: no index pulled for the Census series in 2004-06; FRED has no highway inputs series before 2010; nothing isolates public from private demand.
10. Home care: sizes of state rate increases not found; no study pulled on wage floors and Medicaid rates (for example New York's home care minimum wage). BLS home health hourly earnings series were not on FRED under the IDs tried, and BLS's own download site and data service refused automated requests.
11. Nurses: travel pay rests on one marketplace's data [S]. No Peterson-KFF or hospital association figure read.
12. Child care: the day care index came through BLS's page via search extraction, not a downloaded file. No price effect found for NYC or Quebec's uncovered sector; Brown's paper read in abstract only.
13. Transformers: no Department of Energy or national laboratory document opened.
14. BLS occupational wage comparisons across years are indicative only; BLS advises against them.
15. FRED IDs that failed and were dropped: CES0500000008, CES6562160008, CES6562440008, CES6562200008, CES6562310008, CUSR0000SEEB03, CUUR0000SEEB03, CUUR0000SA0, A824RC1Q027SBEA. Files CUSR0000SEEB and CUUR0000SEEB in `data/` are "tuition, other school fees and childcare", a broader index, and are not used above.
