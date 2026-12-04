# Agency hiring history: how fast have federal agencies actually grown?

Role: research note for the hiring calendar. Status: draft from one research session (December 2026), not reviewed. A helper agent's working paper for the delivery-capacity model's stage 3, kept as written. The data file is `data/agency_hiring_history.csv` (2,435 rows, one per data point).

## How to read this note

- **Markers.** [P] = I read the number in the primary file itself. [Pt] = primary page, read through a fetch tool's text extraction. [S] = secondary source. [M] = memory, unverified (none used).
- **Main source.** OPM's Federal Workforce Data site publishes one record per federal employee per month. I downloaded every September file for 2005 to 2026 and every monthly hires and separations file, and added them up myself. These are [P]. Page: https://data.opm.gov/get-data/data-downloads. File list: https://data.opm.gov/api/v1/files/employment (also `/accessions`, `/separations`). Exact file URLs are in the CSV.
- **Cross-checks on the OPM sums.** Border Patrol agents, September 2005: OPM 11,109, CBP's own table 11,264. IRS, September 2023: OPM 89,872, IRS 90,451. Immigration judges, FY2017: OPM 336, EOIR 338. VHA net growth FY2023: OPM +27,950, VA +28,233. The sums are close to the agencies' own counts.
- **"Staff"** means people on board on the last day of September (head count, not full-time equivalents), all work schedules, unless a line says otherwise.
- **"New hires"** excludes transfers from other agencies. **"Separations"** counts every exit, including temporary jobs that ended. So the separation rate overstates true attrition where seasonal or temporary work is common (IRS, FEMA, Interior).
- **(a)** = largest one-year net gain, FY2006 to FY2025. **(b)** = best three-year net gain, as a yearly number and a compound yearly rate. **(c)** = gross hires and separation rate in the peak year. **(d)** = time to hire or time to full productivity.
- FY2026 figures are preliminary. OPM says some Defense records for September 2026 are missing.
- All (a)-(d) figures are my own arithmetic on the source series. They are data. The reasons given for each surge (a law, a fee rule) are my reading and are analysis.

## 1. IRS

Staff [P]: 2005: 92,609, 2006: 91,340, 2007: 87,417, 2008: 90,311, 2009: 93,432, 2010: 94,428, 2011: 91,435, 2012: 89,956, 2013: 83,666, 2014: 78,185, 2015: 76,588, 2016: 77,116, 2017: 72,946, 2018: 74,533, 2019: 74,412, 2020: 80,269, 2021: 80,442, 2022: 84,425, 2023: 89,872, 2024: 99,001, 2025: 94,953, 2026: 71,533.

Full-time permanent only [P]: 2005: 80,835, 2006: 81,473, 2007: 80,111, 2008: 79,393, 2009: 83,641, 2010: 85,279, 2011: 82,181, 2012: 78,372, 2013: 75,766, 2014: 72,278, 2015: 70,049, 2016: 68,155, 2017: 64,381, 2018: 62,221, 2019: 64,056, 2020: 66,764, 2021: 70,767, 2022: 71,283, 2023: 78,545, 2024: 86,373, 2025: 84,876.

Revenue agents, job series 0512 [P]: 2005: 12,792, 2006: 13,581, 2007: 13,167, 2008: 13,098, 2009: 14,428, 2010: 14,749, 2011: 13,904, 2012: 13,072, 2013: 12,290, 2014: 11,503, 2015: 10,742, 2016: 10,400, 2017: 9,605, 2018: 8,944, 2019: 8,793, 2020: 8,350, 2021: 8,642, 2022: 8,478, 2023: 8,032, 2024: 10,622, 2025: 10,506.

IRS's own full-time-equivalent count [P] (Data Book Table 6-2, https://www.irs.gov/pub/irs-soi/25db-6-02-cs.xlsx): 2021: 78,661; 2022: 79,070; 2023: 82,990; 2024: 90,516; 2025: 95,226. This count lags head count when hiring is fast.

- (a) FY2024: +9,129 (10.2%). Full-time permanent: +7,828 (10.0%) in FY2024 and +7,262 (10.2%) in FY2023.
- (b) FY2021-24: +6,186 a year (7.2% a year). In the earlier build-up, FY2007-10: +2,337 a year (2.6% a year).
- (c) FY2024: 18,887 new hires (21% of prior-year staff), 9,340 separations (9.9%). TIGTA counts "almost 22,000" hires in FY2022 and "approximately 31,000" in FY2023, but those include internal moves; external hires were 14,790 and 16,262 [P] (https://www.tigta.gov/sites/default/files/reports/2024-09/2024108069fr.pdf). OPM gives 15,577 and 15,960.
- 2009-2010: new hires were 16,602 (FY2009) and 13,329 (FY2010), but net gains were only +3,121 and +996, because much of the hiring was seasonal.
- Revenue agents. FY2023: 327 hired, 571 left, net -446 [P]. FY2024: 3,255 hired, 579 left, net +2,590 (32%) [P]. TIGTA's two main audit divisions show the same: 7,032 to 9,411 agents, September 2023 to September 2024 [Pt] (https://www.tigta.gov/sites/default/files/reports/2025-08/2025308030fr.pdf). Earlier peak: 1,995 hired in FY2009, net +1,330.
- (d) Time to hire: 111 days (FY2022) and 95 days (FY2023) for ordinary outside hires; 63 and 82 days with direct-hire authority. 36% of all FY2022-23 hires took more than 80 days [P] (TIGTA link above). Time to productivity: a new revenue agent takes two to three years to train fully, and each 100 new agents take 18 experienced agents off casework for two years [Pt] (https://www.tigta.gov/sites/default/files/reports/2023-09/202330054fr_0.pdf). A revenue officer takes four to five years to reach senior level [Pt] (https://www.gao.gov/assets/gao-19-176.pdf).
- What came after: staff fell from 99,001 (September 2024) to 71,533 (September 2026) [P].

**Fastest sustained net growth: 6,186 a year (7.2% a year), in FY2021-24.** Revenue agents alone: +2,590 in one year, but only once, and after a year of net loss.

## 2. SSA (and state disability offices)

Staff [P]: 2005: 66,147, 2006: 63,647, 2007: 62,407, 2008: 63,990, 2009: 67,632, 2010: 69,963, 2011: 67,136, 2012: 65,113, 2013: 62,543, 2014: 64,684, 2015: 65,717, 2016: 64,394, 2017: 62,297, 2018: 62,519, 2019: 61,991, 2020: 61,447, 2021: 59,808, 2022: 57,754, 2023: 61,410, 2024: 58,409, 2025: 52,045, 2026: 49,720.

- (a) FY2023: +3,656 (6.3%). SSA's own count of full-time permanent staff: 56,423 to 59,591, +3,168 (5.6%) [P] (https://oig.ssa.gov/~assets/uploads/022330.pdf).
- (b) FY2007-10: +2,519 a year (3.9% a year).
- (c) FY2023: 8,397 new hires (14.5% of staff); 5,049 separations (8.5%). SSA says it hired "over 7,800", more than 600 a month against 300 the year before, with peak months over 900, and credits direct-hire authority. It paused hiring in June 2023 over budget worries [P] (same report). FY2008-10 hires: 7,567, 8,561, 8,661 [P].
- The gain did not last. Staff fell by 3,001 in FY2024 and 6,364 in FY2025.
- State disability offices (DDS; state employees paid by SSA). FY2009: 2,600 hired, net +1,400 [Pt] (https://www.ssa.gov/legislation/testimony_111909.html). Net +1,390 in FY2009 and +1,256 in FY2010 [Pt] (https://oig-files.ssa.gov/audits/full/A-07-10-10162.pdf). FY2023: about 2,500 hired, net a little over 700 [Pt] (https://www.ssa.gov/legislation/testimony_102623.html). Attrition: 9-11% in FY2008-10; 18% in FY2022, and 25% for examiners [P] (https://oig.ssa.gov/~assets/uploads/072309.pdf). Total DDS staff by year: not found, so no percent.
- (d) A new disability examiner trains for about a year and takes about two years to add to output [P] (same report); SSA says two to three years to full proficiency [Pt]. SSA time to hire in days: not found.

**Fastest sustained net growth: 2,519 a year (3.9% a year), in FY2007-10.** Best single year 6.3%.

## 3. CMS

Staff [P]: 2005: 4,887, 2006: 4,634, 2007: 4,598, 2008: 4,418, 2009: 4,435, 2010: 4,887, 2011: 5,315, 2012: 5,692, 2013: 5,842, 2014: 5,772, 2015: 6,033, 2016: 6,302, 2017: 6,143, 2018: 5,992, 2019: 6,074, 2020: 6,128, 2021: 6,086, 2022: 6,219, 2023: 6,531, 2024: 6,557, 2025: 5,628.

- (a) FY2010: +452 (10.2%).
- (b) FY2009-12: +419 a year (8.7% a year). Over the whole Affordable Care Act stand-up, FY2009-16: +267 a year (5.1% a year).
- (c) FY2010: 847 new hires (19% of staff), 371 separations (8.0%).
- Caution: the insurance-market office (CCIIO) moved into CMS from the HHS Secretary's office on April 1, 2011 [Pt] (CMS 2011 financial report). In FY2011 CMS grew by 428 but hired only 473 and lost 372, so about 300 of that year's gain is a reorganization. CCIIO had 347 staff on September 30, 2013 [Pt] (https://www.gao.gov/products/gao-14-697).
- (d) Not found.

**Fastest sustained net growth: 419 a year (8.7% a year), in FY2009-12**, of which roughly 100 a year was a transfer of an existing office. Hiring alone supports about 6-7% a year.

## 4. HUD

Staff, whole department, excluding the housing-enterprise regulator that left in 2008 [P]: 2005: 9,713, 2006: 9,598, 2007: 9,354, 2008: 9,520, 2009: 9,563, 2010: 10,041, 2011: 9,758, 2012: 9,260, 2013: 8,747, 2014: 8,444, 2015: 8,209, 2016: 8,061, 2017: 7,827, 2018: 7,466, 2019: 7,434, 2020: 7,845, 2021: 7,983, 2022: 8,196, 2023: 8,566, 2024: 8,843, 2025: 8,224, 2026: 5,845.

- HUD has shrunk over the period: 9,713 to 8,224, and to 5,845 by September 2026. It has had short growth spells only.
- (a) FY2010: +478 (5.0%), with 142 of those transferred in. By percent, FY2020: +411 (5.5%).
- (b) FY2021-24: +287 a year (3.5% a year).
- (c) FY2010: 1,219 new hires, only 606 permanent; 1,090 separations.
- (d) Not found.

**Fastest sustained net growth: 287 a year (3.5% a year), in FY2021-24.** HUD has never grown fast in this period.

## 5. USCIS

Staff [P]: 2005: 8,676, 2006: 8,610, 2007: 8,588, 2008: 10,447, 2009: 10,590, 2010: 10,311, 2011: 10,620, 2012: 11,506, 2013: 12,653, 2014: 13,246, 2015: 14,151, 2016: 15,349, 2017: 16,654, 2018: 17,761, 2019: 19,208, 2020: 19,225, 2021: 18,089, 2022: 19,119, 2023: 20,558, 2024: 22,004, 2025: 21,962, 2026: 20,322.

- (a) FY2008: +1,859 (21.6%), the surge after the 2007 fee rule and naturalization backlog.
- (b) By number, FY2021-24: +1,305 a year (6.7% a year). By percent, FY2014-17: +1,136 a year (7.9% a year). FY2007-09 was one jump: +2,002 over two years, then flat.
- (c) FY2008: 2,104 new hires (24.5% of staff), 610 separations (6.4%). FY2022-24: 1,857, 1,995 and 2,097 new hires a year, about 1,000-1,200 separations.
- USCIS's own counts: 19,983 on board at end of 2022, 20,631 by June 2023 [Pt]. Its 2022 goal was 4,400 more staff by year end; OPM shows about 1,860 hires that fiscal year. In April 2024 it was at 87.5% of authorized positions [Pt] (https://www.dhs.gov/sites/default/files/2024-07/24_0628_cisomb_2024-annual-report.pdf).
- Asylum officers, year end [Pt] (https://www.dhs.gov/sites/default/files/2024-01/2023_1101_uscis_asylum_application_processing_fy2023.pdf): 2012: 238, 2013: 245, 2014: 337, 2015: 349, 2016: 500, 2017: 546, 2018: 542, 2019: 552, 2020: 840, 2021: 736, 2022: 826; 727 in June 2023. (a) FY2020: +288 (52%). (b) FY2017-20: +98 a year (15.4% a year); FY2013-16: +85 a year (26.8% a year). A hiring freeze then cost about 100 officers in a year.
- OPM job series 0930 at USCIS (a wider group than asylum officers) [P]: 2019: 868, 2020: 1,175, 2022: 1,171, 2023: 1,095, 2024: 1,407. FY2024: 423 hired, 57 left.
- (d) New adjudicators need six weeks of basic training, and hiring surges delayed access to it [Pt]. Time to hire in days: not found.

**Fastest sustained net growth: 1,305 a year (6.7% a year), in FY2021-24.** One-year record 21.6% (FY2008). Asylum officers: 98 a year (15.4% a year), FY2017-20.

## 6. EOIR immigration judges

EOIR's own table [Pt] (https://www.justice.gov/eoir/media/1344911/dl?inline; FY2010-16 from https://www.justice.gov/eoir/page/file/1095671/dl?inline=):

| FY | Hired | On board | FY | Hired | On board |
| --- | --- | --- | --- | --- | --- |
| 2010 | 17 | 245 | 2019 | 92 | 442 |
| 2011 | 39 | 273 | 2020 | 99 | 517 |
| 2012 | 4 | 267 | 2021 | 65 | 559 |
| 2013 | 8 | 262 | 2022 | 104 | 634 |
| 2014 | 0 | 249 | 2023 | 133 | 734 |
| 2015 | 20 | 254 | 2024 | 46 | 735 |
| 2016 | 56 | 289 | 2025 | 14 | 634 |
| 2017 | 64 | 338 | 2026 | 312 | 753 |
| 2018 | 81 | 395 | | | |

- (a) Through FY2025: FY2023, +100 (15.8%). By percent: FY2020, +75 (17.0%).
- (b) FY2020-23: +72 a year (12.4% a year). By percent, FY2015-18: +47 a year (15.9% a year).
- (c) Peak hiring before 2026 was 133 (FY2023). Departures ran about 10-45 a year until FY2025, when 115 left and 14 were hired.
- FY2026 is outside the window asked for but matters: 312 hired, net +119 (18.8%), so about 193 left. Preliminary, and I did not check how the 312 were recruited or vetted.
- (d) Hiring a judge took 742 days on average from 2011 to August 2016, and 647 days for hires begun after a freeze ended in 2014 [P] (https://www.gao.gov/assets/gao-17-438.pdf, p. 39).
- All EOIR staff [P]: 2014: 1,371, 2015: 1,398, 2016: 1,487, 2017: 1,696, 2018: 1,794, 2019: 1,976, 2020: 2,291, 2021: 2,290, 2022: 2,461, 2023: 2,611, 2024: 2,716, 2025: 2,403, 2026: 2,355. Best three years: FY2017-20, +198 a year (10.5% a year).

**Fastest sustained net growth: 72 judges a year (12.4% a year), in FY2020-23.**

## 7. FEMA

FEMA is three workforces: permanent staff, multi-year disaster staff (CORE), and on-call reservists. Totals swing with disasters.

All staff [P]: 2005: 22,738, 2006: 27,543, 2007: 16,119, 2008: 16,256, 2009: 16,741, 2010: 17,045, 2011: 18,422, 2012: 16,926, 2013: 15,035, 2014: 14,425, 2015: 13,652, 2016: 14,745, 2017: 17,732, 2018: 19,872, 2019: 20,220, 2020: 21,020, 2021: 22,580, 2022: 22,146, 2023: 23,122, 2024: 24,348, 2025: 23,903.

Full- or part-time, not on-call [P]: 2005: 4,987, 2006: 7,552, 2007: 7,524, 2008: 8,097, 2009: 7,677, 2010: 7,582, 2011: 7,781, 2012: 7,780, 2013: 8,153, 2014: 8,576, 2015: 8,591, 2016: 9,074, 2017: 9,652, 2018: 9,976, 2019: 11,200, 2020: 12,588, 2021: 13,849, 2022: 14,211, 2023: 15,142, 2024: 16,502, 2025: 16,470.

Full-time permanent [P]: 2005: 2,277, 2006: 2,213, 2007: 2,538, 2008: 3,373, 2009: 4,129, 2010: 4,463, 2011: 4,797, 2012: 4,878, 2013: 5,011, 2014: 4,820, 2015: 4,614, 2016: 4,722, 2017: 4,853, 2018: 4,781, 2019: 4,678, 2020: 4,827, 2021: 4,938, 2022: 4,890, 2023: 4,991, 2024: 5,304, 2025: 5,421.

- (a) All staff, FY2006 (Katrina): +4,805 (21%), with 8,090 hires; then -11,424 the next year. This is a temporary surge, not growth.
- Post-Katrina permanent build-up: 2,213 (2006) to 4,463 (2010). (a) FY2008: +835 (33%). (b) FY2007-10: +642 a year (20.7% a year). But permanent new hires were only 310-370 a year. Most of the gain was existing temporary staff moved to permanent posts.
- Not-on-call staff, modern period: (b) FY2018-21: +1,291 a year (11.6% a year). New hires in this group peaked at 1,657 (FY2024).
- GAO: at the start of FY2022 FEMA had 8,802 CORE, 7,869 reservists and 4,873 permanent staff; the disaster workforce was 11,401 against a target of 17,670 [Pt] (https://www.gao.gov/assets/820/819721.pdf).
- (d) Not found. GAO says FEMA's time-to-hire figures were calculated inconsistently.

**Fastest sustained net growth: 1,291 a year (11.6% a year) in not-on-call staff, FY2018-21.** The post-Katrina permanent figure (642 a year, 20.7%) is mostly conversions.

## 8. Labor: Wage and Hour investigators, and OSHA inspectors

Wage and Hour compliance staff, OPM job series 0249 and 1849 (investigators plus their supervisors and specialists) [P]: 2005: 959, 2006: 938, 2007: 930, 2008: 940, 2009: 1,146, 2010: 1,305, 2011: 1,337, 2012: 1,359, 2013: 1,330, 2014: 1,303, 2015: 1,329, 2016: 1,304, 2017: 1,266, 2018: 1,182, 2019: 1,101, 2020: 1,130, 2021: 1,131, 2022: 1,111, 2023: 1,098, 2024: 1,016, 2025: 959.

- (a) FY2009: +206 (21.9%). (b) FY2008-11: +132 a year (12.5% a year). (c) 209 hired in FY2009 and 196 in FY2010; 52 and 87 left.
- DOL's own investigator count: low of 731 in 2008; 300 hired from late FY2009; over 1,000 by November 2011 [Pt] (https://www.govinfo.gov/content/pkg/CHRG-112hhrg70971/pdf/CHRG-112hhrg70971.pdf). 898 at the start of FY2010 and 1,038 at the end [S]. Year-end series from the division's files via EPI [S]: 2008: 731, 2009: 894, 2010: 1,035, 2012: 1,067, 2021: 782. On that series (a) is +163 (22%) and (b) is +101 a year (12.2% a year), FY2007-10.
- The gain eroded: 1,359 (2012) to 959 (2025) [P].
- (d) Not found in a primary source.

OSHA, all staff [P]: 2005: 2,130, 2006: 2,063, 2007: 2,076, 2008: 2,087, 2009: 2,126, 2010: 2,291, 2011: 2,272, 2012: 2,271, 2013: 2,231, 2014: 2,161, 2015: 2,101, 2016: 2,058, 2017: 1,962, 2018: 1,864, 2019: 1,853, 2020: 1,866, 2021: 1,840, 2022: 2,016, 2023: 2,049, 2024: 1,896, 2025: 1,728.

- (a) FY2022: +176 (9.6%); 338 hired, 209 left. (b) FY2007-10: +72 a year (3.3% a year).
- Inspectors including supervisors [S] (AFL-CIO from OSHA data): 2009: 929, 2010: 1,016, 2011: 1,059, 2021: 886, 2022: 1,050, 2023: 1,078, 2024: 987, 2025: 819. (a) FY2022: +164 (18.5%). (b) FY2019-22: +63 a year (6.8% a year). OPM's safety and hygiene job series at OSHA [P] show a smaller FY2022 gain: +110 (9.6%).
- (d) Three to five years before a new inspector works alone [S].

**Fastest sustained net growth. Wage and Hour: 132 a year (12.5% a year), in FY2008-11. OSHA: 72 a year (3.3% a year) for all staff, FY2007-10.**

## 9. USDA Rural Development

Staff, three Rural Development units combined [P]: 2005: 6,617, 2006: 6,517, 2007: 6,181, 2008: 5,985, 2009: 6,049, 2010: 6,190, 2011: 5,884, 2012: 5,063, 2013: 4,703, 2014: 4,676, 2015: 5,003, 2016: 4,797, 2017: 4,756, 2018: 4,449, 2019: 4,318, 2020: 4,404, 2021: 4,602, 2022: 4,642, 2023: 4,621, 2024: 4,770, 2025: 4,636, 2026: 3,007.

- Rural Development shrank from 6,617 to 4,636, and to 3,007 by September 2026.
- (a) FY2015: +327 (7.0%); 588 hired, 103 transferred in, 356 left.
- (b) FY2019-22: +108 a year (2.4% a year).
- (d) Not found.

**Fastest sustained net growth: 108 a year (2.4% a year), in FY2019-22.**

## 10. Comparators for very fast hiring

**TSA, 2002.** About 55,600 screeners hired between February and December 2002 from 1.7 million applications, about 5,000 a week at the peak [Pt] (https://www.oig.dhs.gov/sites/default/files/assets/Mgmt/OIG-04-08_ReviewofScreenerBackgroundChecks.pdf). The whole agency went from 13 employees to about 65,000 in a year [Pt] (https://www.gao.gov/assets/a110322.html). The same inspector general found background checks incomplete or flawed, and Congress then capped screeners at 45,000. Contractors did the hiring. Since then TSA has hired 4,000 to 14,500 a year just to hold 56,000-65,000 staff [P].

**Veterans Health Administration.** Staff [P]: 2005: 216,731, 2006: 220,842, 2007: 228,904, 2008: 251,389, 2009: 265,707, 2010: 274,368, 2011: 281,651, 2012: 288,957, 2013: 301,493, 2014: 312,098, 2015: 327,957, 2016: 335,130, 2017: 342,150, 2018: 352,360, 2019: 363,146, 2020: 376,390, 2021: 384,333, 2022: 392,063, 2023: 420,013, 2024: 427,915, 2025: 410,359.
- (a) FY2023: +27,950 (7.1%) [P]; VA's figure is +28,233 (7.4%) [Pt]. By percent, FY2008: +22,485 (9.8%).
- (b) FY2007-10: +15,155 a year (6.2% a year).
- (c) FY2023: 67,482 new hires including temporary staff, 59,164 permanent [P]; VA counts 61,942 outside hires against a goal of about 52,000, and a loss rate of 8.4%, down from 11.0% [Pt] (https://department.va.gov/vha-annual-report/). Lower losses did as much as higher hiring.

**Border Patrol.** Agents [Pt] (CBP table, link in CSV): 2004: 10,819, 2005: 11,264, 2006: 12,349, 2007: 14,923, 2008: 17,499, 2009: 20,119, 2010: 20,558, 2011: 21,444.
- (a) FY2009: +2,620 (15.0%); by percent FY2007: +2,574 (20.8%).
- (b) FY2006-09: +2,590 a year (17.7% a year). Whole doubling, FY2004-11: +1,518 a year (10.3% a year).
- (c) FY2007-09: 3,706, 4,353 and 4,506 agents hired a year; 1,154 to 1,669 left [P].
- (d) CBP averaged 278 days to hire in 2013 [Pt].
- FY2026, preliminary: 4,593 hired, net +3,053 (15.4%) [P].

**Whole government.** Staff in OPM data [P]: 2008: 1,938,808; 2010: 2,113,210; 2023: 2,261,016; 2024: 2,313,216; 2025: 2,190,219. New hires a year ranged from 173,671 (FY2013) to 309,275 (FY2009); 306,926 in FY2023. The FY2009 net jump of 99,363 (5.1%) may partly reflect wider data coverage of Defense; I did not check.

**2025 baseline** [P]. January to June 2025: 63,012 new hires government-wide, against 141,113 in the same months of 2024 and 162,638 in 2023. March 2025 was the low: 4,851. Largest hirers in those six months: Homeland Security 10,002, Veterans Affairs 9,987, Interior 7,483 (mostly seasonal). Separations in the same months: 132,216.

## 11. Government-wide time to hire

Average days from "manager confirms the need" to "first day at work". OPM's dashboard is an interactive chart my tools could not read, so most values are [S].

| FY | Days | Marker | FY | Days | Marker |
| --- | --- | --- | --- | --- | --- |
| 2009 | 122 | [S] | 2018 | 98.3 | [S] |
| 2010 | 105 | [S] | 2021 | 97.0 | [S] |
| 2011 | 93 | [S] | 2022 | 100.6 | [S] |
| 2012 | 87 | [S] | 2023 | 101.2 | [S] |
| 2013 | 90 | [Pt] | 2024 | 101.0 | [S] |
| 2017 | 105.8 | [S] | | | |

FY2014-16, 2019-20 and 2025: exact figures not found. OPM says "about 100 days" for FY2016-20 [Pt]. OPM's goal is 80 days. From 2025 the goal is measured to the first job offer, not the first day, so new figures will not compare. URLs are in the CSV.

## What this means for the calendar (my reading)

- Large agencies (IRS, SSA, VHA) have sustained **4-7% a year** net over three years. Best single years are 6-10%.
- Mid-size agencies under a clear mandate (CMS, USCIS, CBP as a whole) have sustained **7-10% a year**.
- Single job types with a dedicated pipeline (Border Patrol agents, immigration judges, asylum officers, wage investigators) have sustained **12-18% a year**, and 20-50% in one year from a small base.
- TSA 2002 is the only case far above this. It used contractors and cut corners on vetting.
- Gross hiring must be roughly two to three times the net target, because 6-11% of staff leave each year.
- Four of the surges were reversed within three years (SSA 2023, IRS 2024, asylum officers 2020, wage investigators 2012). Speed of growth and durability are separate questions.
- New specialist staff take one to five years to become fully productive, and they pull experienced staff off casework to train them.

## Gaps

1. OPM time to hire: no primary reading; FY2014-16, 2019-20 and 2025 missing; no agency-level figures except IRS, EOIR and CBP (2013).
2. Time to hire for SSA, CMS, HUD, USCIS, FEMA, Rural Development, Wage and Hour, OSHA: not found.
3. State DDS total staff by year: not found (the inspector general's charts are images). Only hires, net changes and attrition rates.
4. CMS: no year-by-year CCIIO staff series; the size of the 2011 transfer is inferred, not read.
5. Wage and Hour: the 898 to 1,038 figure is from a law-firm summary; the DOL budget page itself was not retrieved. The 2005-21 investigator series is from a think tank.
6. OSHA inspector counts are from a union report citing OSHA; OSHA's own table was not retrieved.
7. Asylum officers: no official count after June 2023. OPM series 0930 is a proxy and includes other officers.
8. FEMA: OPM data cannot separate CORE from other temporary staff exactly; "not on-call" is my proxy. The 2006-10 permanent growth being mostly conversions is inferred from low hire counts.
9. TSA 2002 is not in OPM's files (they start in 2005); figures come from inspector general and GAO text, and the inspector general says counts disagreed between sources.
10. IRS September 2025: OPM shows 94,953, IRS shows 80,967. My explanation (staff on paid leave before resigning) is a guess.
11. The FY2009 government-wide jump may include a data-coverage change. Not checked.
12. FY2026 figures (EOIR, Border Patrol, all agencies) are preliminary.
13. IRS Data Book head counts before 2024 and the 2009-10 IRS hiring narrative (GAO/TIGTA) were not retrieved; OPM data covers the numbers.
14. No CRS reports or agency budget justifications were read directly. Nothing here has been through the project's source registry or review.
