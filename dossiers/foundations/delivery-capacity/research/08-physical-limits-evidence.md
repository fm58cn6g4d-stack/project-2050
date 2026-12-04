# Physical delivery limits: yearly series, records and growth rates

Role: research note for the delivery-capacity model's physical limits (stage 3). Status: a helper agent's working paper, compiled December 3-4, 2026, kept as written, not reviewed. Companion data: `data/physical_limits_series.csv` (315 rows).

Markers: **[P]** read directly in the primary file; **[Pt]** primary page read through a fetch tool's extraction; **[S]** secondary source; **[M]** memory, unverified. Figures I calculated from primary numbers are marked [P] and labelled "derived".

---

## 1. Utility-scale capacity additions (GW nameplate, AC)

**Source and method [P].** EIA-860M, October 2026 inventory, `https://www.eia.gov/electricity/data/eia860m/xls/october_generator2026.xlsx`. I summed nameplate MW by each generator's first operating year across the "Operating" and "Retired" sheets. Covers plants of 1 MW and above; Puerto Rico excluded. This is not EIA's own published yearly table, but it reproduces EIA's Electric Power Annual Table 4.6 for 2025: wind 6,272.2 MW (exact match) and solar 29,644.6 MW against my 29,709 MW (`https://www.eia.gov/electricity/annual/xls/epa_04_06.xlsx` [P]).

| Year | Wind | Solar PV | Battery GW | Battery GWh | Wind + solar |
|---|---|---|---|---|---|
| 2010 | 4.86 | 0.25 | 0.01 | 0.0 | 5.11 |
| 2011 | 6.68 | 0.79 | 0.03 | 0.0 | 7.47 |
| 2012 | 13.52 | 1.62 | 0.07 | 0.1 | 15.14 |
| 2013 | 0.87 | 2.77 | 0.04 | 0.1 | 3.64 |
| 2014 | 5.05 | 3.42 | 0.03 | 0.0 | 8.47 |
| 2015 | 8.26 | 3.47 | 0.15 | 0.1 | 11.73 |
| 2016 | 8.79 | 8.11 | 0.20 | 0.3 | 16.90 |
| 2017 | 6.61 | 5.25 | 0.13 | 0.3 | 11.86 |
| 2018 | 7.09 | 4.95 | 0.22 | 0.5 | 12.04 |
| 2019 | 8.53 | 5.85 | 0.21 | 0.6 | 14.38 |
| 2020 | **14.89** | 10.65 | 0.58 | 1.4 | 25.55 |
| 2021 | 13.85 | 13.77 | 3.43 | 10.2 | 27.62 |
| 2022 | 9.48 | 11.30 | 4.31 | 11.8 | 20.78 |
| 2023 | 6.64 | 19.82 | 7.25 | 19.8 | 26.46 |
| 2024 | 5.16 | **31.17** | 11.06 | 30.6 | **36.32** |
| 2025 | 6.27 | 29.71 | **16.38** | 46.7 | 35.98 |
| 2026 (Jan-Oct only) | 8.28 | 20.54 | 13.10 | 35.5 | 28.81 |

Offshore wind is included in wind: 0.03 GW (2016), 0.01 (2021), 0.13 (2024), 1.52 (2026 to October); zero in other years. Solar thermal is excluded (0.80 GW in 2013, 0.41 in 2014, 0.13 in 2015).

| | Record year | Best three-year average | Fastest growth |
|---|---|---|---|
| Wind | 14.89 GW (2020); 13.85 (2021); 13.52 (2012) | 12.74 GW a year (2020-22) | +6.4 GW in one year (2019 to 2020) |
| Solar PV | 31.17 GW (2024) | 26.90 GW a year (2023-25) | +82% (2020), +75% (2023), +57% (2024); +11.3 GW in one year (2023 to 2024) |
| Battery | 16.38 GW / 46.7 GWh (2025) | 11.56 GW a year (2023-25) | from 0.58 GW (2020) to 16.38 GW (2025) |
| Wind + solar | 36.32 GW (2024); 35.98 (2025) | 32.92 GW a year (2023-25) | +11.2 GW in one year (2019 to 2020); +9.9 GW (2023 to 2024) |
| All sources, 2025 | 57.7 GW nameplate added (EPA Table 4.6 [P]) | | |

All derived [P].

**Small-scale solar** [P], EIA Electric Power Annual Table 4.2.B, estimated existing capacity, net summer MW AC, `https://www.eia.gov/electricity/annual/xls/epa_04_02_b.xlsx`. Net additions are my year-on-year differences.

| Year | Existing GW | Net addition GW |
|---|---|---|
| 2015 | 9.78 | n/a |
| 2016 | 12.77 | 2.99 |
| 2017 | 16.15 | 3.38 |
| 2018 | 19.55 | 3.40 |
| 2019 | 23.21 | 3.67 |
| 2020 | 27.58 | 4.37 |
| 2021 | 33.08 | 5.50 |
| 2022 | 39.83 | 6.75 |
| 2023 | 47.77 | **7.95** |
| 2024 | 53.23 | 5.45 |
| 2025 | 59.09 | 5.86 |

Record 7.95 GW (2023); best three-year average 6.72 GW (2022-24). The table does not go back before 2015.

**Lead time.** See item 3: a median of 61 months from interconnection request to operation for projects completed in 2025.

---

## 2. High-voltage transmission

### 2a. New line-miles at 345 kV and above, by year

Three series exist and they disagree in some years, because FERC keeps revising and Grid Strategies adds ERCOT project data.

| Year | Grid Strategies chart [P, measured] | FERC latest December edition [S for 2009-18; P for 2019-25] | FERC 345 kV / 500 kV+ [P] | FERC 230 kV and below [P] |
|---|---|---|---|---|
| 2008 | not found | not found | | |
| 2009 | n/a | 820 | | |
| 2010 | 1,050 | 1,060 | | |
| 2011 | 770 | 779 | | |
| 2012 | 1,290 | 1,300 | | |
| 2013 | **3,980** | **4,195** | | |
| 2014 | 1,760 | 1,730 | | |
| 2015 | 1,790 | 1,586 | | |
| 2016 | 1,040 | 1,051 | | |
| 2017 | 360 | 363 (Jan-Nov) | | |
| 2018 | 880 | 917 | | |
| 2019 | 600 | 612.2 | 604.5 / 7.7 | 303.4 |
| 2020 | 900 | 904.2 | 652.8 / 251.4 | 229.1 |
| 2021 | 340 | 566.6 | 566.6 / 0.0 | 801.0 |
| 2022 | 100 | 198.0 | 197.7 / 0.3 | 476.6 |
| 2023 | 440 (about 400 + 50, stated) | 59.5 | 59.5 / 0.0 | 260.2 |
| 2024 | 888 (334 + 554, stated) | 906.1 | 352.1 / 554.0 | 791.3 |
| 2025 | 435 (stated) | 402.6 (first estimate) | 400.8 / 1.8 | 380.3 |

Sources:
- **Grid Strategies / ACEG, "Fewer New Miles", July 2025, Rev. 1**, updated Figure 1, `https://gridstrategiesllc.com/wp-content/uploads/ACEG_Grid-Strategies_Fewer-New-Miles-2025_Rev-1.pdf` [P]. The chart has no data labels. I measured the bars in the PDF at 400 dpi; each value is good to about ±15 miles. Check: my readings average 1,769 / 936 / 531 miles for 2010-14 / 2015-19 / 2020-24, against the report's stated 1,781 / 942 / 536. The 2024 edition PDF on cleanenergygrid.org returned 403; the gridstrategiesllc.com copy was read [P] and gives the older averages (1,700 / 925 / 350) and 55 miles for 2023 before FERC's revision.
- **2025: 435 miles**, Grid Strategies, "United States Trails the World in High-Capacity Transmission Construction", November 2026, `https://gridstrategiesllc.com/wp-content/uploads/GS_US-Trails-the-World-in-High-Capacity-Transmission-Construction-1.pdf` [P]. Same report: five-year averages of roughly 1,900 (2011-15), 800 (2016-20) and 400 (2021-25) miles a year.
- **FERC Energy Infrastructure Updates**, "Transmission Projects Completed", January-December cumulative. 2019-2025 read by me in the December editions (prior-year column of the next December edition; URLs per row in the CSV) [P]. The 2025 edition: `https://www.ferc.gov/sites/default/files/2026-03/December%20MIR%202025.docx`. 2009-2018 come from a third-party compilation of the same FERC reports, `https://powerhopper.energy/...us-345kv-plus-latest-ferc-2009-2025.csv` (full URL in the CSV) [S]; I did not check those against the archived FERC files.
- The 2023 gap (59.5 against about 450) is a FERC revision made in mid-2025 that the December 2024 edition does not show. Grid Strategies notes FERC does not say which lines were added.

**Record and averages**
- Record year: 2013, 3,980 miles [P, chart] or 4,195 [S]. This was the Texas CREZ build-out.
- Best three-year average: 2013-15, about 2,510 miles a year [P, chart] (2,503 on the FERC series [S]).
- Recent pace: 536 miles a year (2020-24, stated [P]); about 400 (2021-25 [P]).
- 230 kV: FERC publishes only a "230 kV and below" class, so a "230 kV and above" yearly series is **not found**. Record in that class in 2019-25: 801 miles (2021) [P].
- DOE Needs Study: 33,000 circuit-miles above 100 kV were built or rebuilt in 2011-2020, of which 20,000 at 345 kV or above [Pt]. That is 2,000 a year at 345 kV+ including rebuilds, higher than the new-line series above.

### 2b. Existing system

DOE, Annual U.S. Transmission Data Review, March 2018, Figure 2-2 (NERC inventory, US only, end of 2016), `https://www.energy.gov/sites/default/files/2018/03/f49/2018%20Transmission%20Data%20Review%20FINAL.pdf` [P; read from the figure's table image and summed across the eight NERC regions by me].

| Voltage class | Circuit-miles |
|---|---|
| 100-199 kV | 211,227 |
| 200-299 kV | 86,397 |
| 330-399 kV | 63,804 |
| 400-599 kV | 26,784 |
| 600-799 kV | 2,391 |
| DC | 3,970 |
| **345 kV and above, AC** | **92,979** |
| **200 kV and above, AC** | **179,376** (183,346 with DC) |

- No newer US-only figure by voltage class was found. NERC's September 2025 fact sheet gives 526,833 circuit-miles above 100 kV for its whole footprint including Canada [Pt].
- The often-quoted "240,000 miles at 230 kV and above" traces to a 2019 DOE report via ASCE [S]; not verified.

**Growth as % a year (derived, on 92,979 miles at 345 kV+):** record 2013 = 4.3%; best three years 2.7% a year; 2020-24 average 0.6% a year; 2025 = 0.5%. Grid Strategies' "about 5,000 miles a year needed" is 5.4% a year.

### 2c. What the DOE studies say is needed

**National Transmission Needs Study, final, October 2023** `https://www.energy.gov/sites/default/files/2023-12/National%20Transmission%20Needs%20Study%20-%20Final_2023.12.1.pdf` [P], Table VI-3 and executive summary. Contiguous US, median of six models, against a 2020 system of 85.6 TW-miles.

| Scenario group (load / clean energy) | New within-region by 2035 | Growth | Interregional transfer capacity growth by 2035 |
|---|---|---|---|
| Moderate / moderate | 17.0 TW-mi | +20% | +25% |
| Moderate / high (closest to enacted law in 2023) | 54.5 TW-mi | **+64%** | **+114%** (about 125 GW new) |
| High / high | 109.8 TW-mi | +128% | +412% |

This corrects the existing note: the 47,300 GW-miles / +57% there is the draft; the final is 54,500 GW-miles / +64% (the note's [M] recollection was right). Derived: +64% over 2020-2035 is 3.4% a year compound.

**National Transmission Planning Study, 2024**, executive summary `https://www.energy.gov/sites/default/files/2024-10/NationalTransmissionPlanningStudy-ExecutiveSummary.pdf` [P].
- Total transmission grows to 2.1-2.6 times the 2020 system by 2050 (current policies, mid demand); interregional 1.9-3.5 times.
- High demand: 2.5-3.3 times. With 90% emissions cuts by 2035: 2.4-3.5 times, "annual transmission installations multiple times the current development rate".
- Derived: 2.1-2.6 times over 30 years is 2.5-3.2% a year compound. These are capacity terms (MW-miles), not line miles.

### 2d. Lead time

- 7 to 10.5 years: planning 24-36 months, environmental studies 12-18, permits 24-36, construction 24-36. DOE/NETL, "New Energy Infrastructure Outlook", 2025, `https://www.osti.gov/servlets/purl/2587709` [Pt].
- California sample of 14 projects: 10 years 3 months (50-200 kV) and 11 years 9 months (200 kV+); CAISO's own estimate is 7-10 years. CPUC Public Advocates Office, June 2023 (URL in CSV) [Pt].
- "Large multi-state projects continue to take upwards of a decade or more"; one line due in 2027 has been in development for about 20 years; two 2025 SPP projects took six years from plan approval. Grid Strategies, November 2026 [P].
- Brattle: 5-10 years or longer; EEI: 7-10 years [Pt].

---

## 3. Interconnection

LBNL, "Queued Up: 2026 Edition", June 2026, `https://emp.lbl.gov/sites/default/files/2026-06/Queued%20Up%202026%20Edition.pdf` [P, PDF text].

- **53 GW reached operation in 2025** out of 2,290 GW active at the end of 2024: a throughput of 2% a year.
- Median request-to-operation: 61 months for projects built in 2025 (36 in 2015, 22 in 2008). This upgrades the existing note's "search highlight" figure to [P].
- Completion: 13% of capacity (19% of projects) requested in 2000-2020 was operating by end-2025; 75% withdrawn; 10% still active. By region ERCOT 24%, ISO-NE 18%, CAISO 8%.
- Cumulative operating sample: 4,789 projects, about 567 GW. 549 GW has a draft or signed agreement but is not built.
- GW completing in each earlier year: **not found** as numbers. The report shows it only as a chart, and warns that in-service dates exist for only 73% of operating projects. Item 1 is the better yearly series.

---

## 4. Transformers

### Price index [P]

BLS producer price index, power and distribution transformers, FRED series PCU335311335311, `https://fred.stlouisfed.org/graph/fredgraph.csv?id=PCU335311335311`. Annual averages of the monthly values.

| Year | Index | Change |
|---|---|---|
| 2015 | 230.2 | |
| 2016 | 227.8 | -1.0% |
| 2017 | 234.6 | +3.0% |
| 2018 | 245.9 | +4.8% |
| 2019 | 252.2 | +2.5% |
| 2020 | 255.3 | +1.3% |
| 2021 | 299.6 | +17.3% |
| 2022 | 396.3 | +32.3% |
| 2023 | 416.6 | +5.1% |
| 2024 | 429.7 | +3.1% |
| 2025 | 442.7 | +3.0% |
| 2026 (Jan-Oct) | 465.1 | +5.1% |

**2020 to 2025: +73.4%.** 2019 to 2025: +75.6%. October 2026 monthly value: 483.9.

### Lead times

No single source gives a consistent year-by-year series for 2019-2025. What was found:

| Period | Lead time | Source |
|---|---|---|
| Before 2020 | Large power transformer in less than a year | DOE, Large Power Transformer Resilience report, July 2024 [Pt] |
| 2019 | Distribution transformers 3-6 months | existing note [S] |
| 2021 | About 50 weeks average | Wood Mackenzie, quoted in NIAC June 2024 [Pt] |
| 2024 | 120 weeks average; large units 80-210 weeks; utilities waiting 2-4 years; one US plant quoting 5 years | same [Pt] |
| 2024 | Large power transformers up to and beyond 36 months | DOE [Pt] |
| 2024 | Distribution transformers 1-2 years or more | existing note [S] |
| Q2 2025 | 128 weeks (power), 144 weeks (generator step-up) | existing note [S]; not re-verified |

2020, 2022 and 2023 values: **not found**.

### Demand against domestic capacity

- 2019: 137 large power transformers made in the US for US use (18%); 617 imported (82%). Domestic maximum capacity about 343 a year at 40% utilisation. Demand for new units above 60 MVA about 750 a year, expected about 900 by 2027; makers report demand jumps of up to 70% in a year. A new factory takes 1-3 years to build. DOE (URL in CSV) [Pt].
- 2024: domestic share about 20%; NIAC target 50% by 2029. NIAC, June 2024 [Pt].
- 2025: supply shortfall 30% (power) and 10% (distribution; a companion article says 6%). Demand since 2019 up 116% (power), 274% (generator step-up), 41% (distribution). Imports 80% of power and 50% of distribution transformer supply. Wood Mackenzie, 14 August 2025, `https://www.woodmac.com/press-releases/power-transformers-and-distribution-transformers-will-face-supply-deficits-of-30-and-10-in-2025/` [Pt].
- Distribution transformers: stock 60-80 million; capacity needed by 2050 is 160-260% above 2021 (NREL, already in the existing note; not re-read).

### Announced new capacity

- $1.8 billion of North American expansions announced since 2023; Wood Mackenzie says constraints "will persist well into the 2030s" [Pt].
- Siemens Energy, Charlotte NC: $150 million, first units early 2026 [Pt].
- Hitachi Energy, South Boston VA: about $457 million large power transformer plant, part of more than $1 billion, announced September 2025 [Pt].
- Units a year from these plants: **not found**.

---

## 5. Heat pumps and furnaces

AHRI historical data pages (tables are published as images; read directly) [P]:
`https://www.ahrinet.org/analytics/statistics/historical-data/central-air-conditioners-and-air-source-heat-pumps` and `https://www.ahrinet.org/analytics/statistics/historical-data/furnaces-historical-data`. AHRI's pages go back to 2006 only.

| Year | Air-source heat pumps | Gas warm-air furnaces | Central air conditioners |
|---|---|---|---|
| 2006 | 2,118,469 | 3,196,715 | 4,950,827 |
| 2007 | 1,898,905 | 2,782,006 | 4,507,692 |
| 2008 | 1,865,310 | 2,279,677 | 3,968,044 |
| 2009 | 1,642,064 | 2,174,528 | 3,515,648 |
| 2010 | 1,747,920 | 2,453,279 | 3,419,290 |
| 2011 | 1,765,002 | 2,216,160 | 3,744,691 |
| 2012 | 1,697,796 | 2,243,397 | 3,915,869 |
| 2013 | 1,968,632 | 2,601,760 | 4,201,068 |
| 2014 | 2,353,990 | 2,734,713 | 4,499,660 |
| 2015 | 2,269,196 | 2,814,203 | 4,545,876 |
| 2016 | 2,429,867 | 2,942,545 | 4,900,992 |
| 2017 | 2,619,782 | 3,133,768 | 5,185,747 |
| 2018 | 2,920,080 | 3,416,571 | 5,395,913 |
| 2019 | 3,110,888 | 3,453,314 | 5,359,775 |
| 2020 | 3,418,478 | 3,351,176 | 5,910,284 |
| 2021 | 3,916,766 | **4,008,894** | **6,282,285** |
| 2022 | **4,334,479** | 3,872,368 | 6,053,575 |
| 2023 | 3,616,632 | 2,989,516 | 5,040,042 |
| 2024 | 4,122,004 | 3,120,677 | 5,559,766 |
| 2025 | 3,644,596 | 3,247,426 | 4,104,933 |

Derived [P]:
- **Heat pump record: 4,334,479 (2022).** Best three-year average: 4.02 million a year (2022-24).
- **Largest one-year growth:** +19.6% (2014); +16.0% (2013); +14.6% (2021); +14.0% (2024). Largest in units: +505,000 (2024) and +498,000 (2021).
- **Largest three-year growth:** +39.3% (2019 to 2022), which is 11.7% a year; +34.1% (2018 to 2021).
- Largest falls: -16.6% (2023), -11.6% (2025).
- Heat pumps have outsold gas furnaces every year since 2022 (also in 2020).
- Combined heat pumps plus central air conditioners peaked at 10.39 million (2022). This is the industry's demonstrated output of the same basic outdoor unit, and a rough ceiling for a quick switch of air conditioner sales to heat pumps.
- Gas furnace record 4.01 million (2021); best three-year average 3.74 million (2020-22).

This confirms the existing note's [S] figures for 2022-2025 as [P].

**Heat pump water heaters**, ENERGY STAR certified units shipped, yearly Unit Shipment Data summary reports (PDF text), archive at `https://www.energystar.gov/partner-resources/products_partner_resources/brand-owner/unit-shipment-data/archives` [P]: 55,000 (2015); 52,000 (2016); 72,000 (2017); 65,000 (2018); 84,000 (2019); 104,000 (2020); 112,000 (2021); 141,000 (2022); **190,000 (2023)**, about 4% of water heater sales. Fastest year +35% (2023). 2024 and 2025: not found.

**Homes heated mainly by fossil fuels**, EIA RECS 2020, Table HC6.1, `https://www.eia.gov/consumption/residential/data/2020/hc/pdf/HC%206.1.pdf` [Pt]. Of 123.53 million occupied homes:
- Natural gas 62.71 million; propane 5.21; fuel oil or kerosene 4.93. **Total 72.85 million (59%)** (derived). Wood 2.25 million.
- Electricity 42.57 million, of which heat pumps 17.19 million (ducted 16.13, mini-split 1.06) and resistance heating about 24.5 million.
- Central warm-air furnaces: gas 53.26 million, propane 4.03, oil 3.10: 60.39 million fossil furnaces. Gas or oil boilers 8.13 million.

**Furnace replacement rate (derived).** Gas furnace shipments have run at 3.0-4.0 million a year since 2017 (3.25 million in 2025). That is 5.6-7.5% of the 53.26 million gas-furnace homes a year, including furnaces for new homes, so about 3 million fossil furnace replacement decisions come up each year. A direct published replacement-only figure: not found.

**Arithmetic for the model (derived).** Converting 72.85 million fossil-heated homes over the 12 years 2029-2040 needs about 6.1 million homes a year, against a record of 4.33 million heat pump units, most of which today go to homes that already have heat pumps or to new construction.

---

## 6. Housing: manufactured homes

Census Bureau (data from IBTS and the Manufactured Housing Institute), `https://www2.census.gov/programs-surveys/mhs/tables/time-series/shiphist.xlsx` [P]. The file covers 1959-2020.

- Record shipments: **579,900 (1973)**; 575,900 (1972); 491,700 (1971). Later peak 373,100 (1998). 2019: 94,600; 2020: 94,400.
- Record total new units (derived): 1973 = 2,100,000 private completions (existing note) + 579,900 = **about 2.68 million**; 1972 = about 2.58 million.
- Shipments for 2021-2025: not retrieved.

---

## 7. Child care and pre-K capacity

No national year-by-year series of licensed capacity (slots) was found. What exists:

- Licensed centers, Child Care Aware of America survey, 41 states: 92,597 (2019); 89,236 (2020); 90,884 (2021); 93,124 (2022) [S, quoted by Silicon Valley Community Foundation]. Fastest year +2.5% (2021 to 2022).
- Same organisation, 40 states with complete data: 84,592 (2020) to 92,550 (2024), +9.4% in four years or 2.3% a year; +1.5% in 2023-24. `https://www.childcareaware.org/price-landscape24/` [Pt]. The two samples differ and cannot be joined.
- Licensed family child care homes fell from 106,899 (2019) to 94,936 (2022) [S].
- Licensed capacity, centers plus homes, 43 states, 2021: 8.7 million slots, against 12.3 million children under 6 with all parents working [Pt]. One year only.
- National Survey of Early Care and Education (ACF): centers serving children under 6 fell from 121,000 (2019) to 117,000 (2024); enrolment of children aged 0-13 from 9.8 million to 9.0 million [Pt].

So the best observed growth is in the number of centers, about 2.5% a year, during a period of over $50 billion in federal relief funding. Rooms or classrooms: not found.

---

## Gaps

1. **Wind, solar, storage:** the yearly series is my own tabulation of EIA-860M, not a table EIA publishes. It matches EIA's 2025 annual table, but earlier years may differ slightly from EIA's "Today in Energy" figures (repowered plants keep their original year; small plants under 1 MW are excluded). 2026 covers January-October only. Small-scale solar before 2015 not available in the table used.
2. **Transmission, by year:** 2008 not found. 2010-2022 Grid Strategies values are measured from an unlabelled chart (±15 miles). 2009-2018 FERC values are from a third-party compilation [S]. FERC and Grid Strategies differ widely for 2021-2023 because of later FERC revisions; the 2025 figure will probably be revised up. No "230 kV and above" series exists in FERC's reports.
3. **Transmission, existing:** the US-only split by voltage is for end-2016. Adding about 5,000 miles since would put 345 kV+ near 98,000 circuit-miles (my estimate, not sourced). The "240,000 miles at 230 kV+" figure was not verified.
4. **Interconnection:** GW completing per year from the queues is published only as a chart, except 2025 (53 GW). LBNL's 2025 edition was not re-read.
5. **Transformers:** no consistent yearly lead-time series; 2020, 2022, 2023 missing. Unit capacity of the new Siemens and Hitachi plants not found. Wood Mackenzie and DOE figures were read through a fetch tool, not the original files. NREL's distribution transformer study not re-read.
6. **Heat pumps:** AHRI's public tables start in 2006. Heat pump water heater data are ENERGY STAR certified units only and stop at 2023. No published furnace replacement-only rate.
7. **Housing:** manufactured home shipments after 2020 not retrieved.
8. **Child care:** no national licensed-capacity time series; center counts cover 40-41 states and come partly from a secondary source.
9. **Access notes:** `ferc.gov/media/...` landing pages and the cleanenergygrid.org PDF returned 403 to curl; direct `ferc.gov/sites/default/files/...` documents, eia.gov, ahrinet.org, energy.gov, energystar.gov, census.gov and emp.lbl.gov downloaded normally.
