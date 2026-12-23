# Budget data layer

Role: the budget series every piece of the federal budget model reads (workflow piece B2, `models/tools/budget/WORKFLOW.md`). It holds plain CSV series by category and year, the category list, and their sources. Status: current. Read it with `models/tools/budget/data.py`, the loader. That loader holds the only two conversions later pieces may use: `to_real` (nominal to real dollars) and `to_pct_gdp` (nominal to share of GDP).

**There is one baseline.** This layer adds no second one. From these files alone, `data.adopted_baseline()` rebuilds the adopted baseline, `models/data/fiscal-baseline.csv`, for FY1962-2056. Every cell matches: each category, the totals, the FY2026 actuals and the post-February adjustments (ADJ-T1 and ADJ-T2 on customs receipts; ADJ-S1 and ADJ-S2, the 2026 farm bill's SNAP cost-share delay, on other mandatory outlays, which the fiscal model, the account ledger and the scenario page count as outlays). The baseline file stores billions to three decimals, the nearest $1 million, and that is its only rounding. Before rounding, each value is the same floating-point number that `fiscal-data.py` computes, so the match holds to the cent. `models/tools/budget/test_data.py` checks this on every run (`run-all.sh` step 5b). `fiscal-data.py` stays the canonical builder until piece B6, when Codex makes the fiscal model read this layer.

**Units.** Billions of nominal dollars by federal fiscal year, unless a column says otherwise. Shares of GDP are percentages.

## Files

| File | What it holds | Years | Written by |
| --- | --- | --- | --- |
| `categories.csv` | The category list later pieces must use: each category's kind (receipts, mandatory, discretionary or interest), what it measures, how it is built from CBO's variables in each period, and the OMB functions it maps to | — | by hand |
| `post-february.csv` | FY2026 preliminary actuals and the post-February adjustments ADJ-T1, ADJ-T2, ADJ-S1 and ADJ-S2. A copy of `FY2026_ACTUAL` and `ADJUSTMENTS` in `fiscal-data.py`; the test fails if the two differ | FY2026-2056 | by hand |
| `cbo-historical.csv` | CBO historical budget data, the variables the baseline uses | FY1962-2025 | `build_data.py` |
| `cbo-ten-year.csv` | CBO's February 2026 ten-year baseline, including discretionary budget authority, defense and nondefense, base and emergency | FY2025-2036 | `build_data.py` |
| `cbo-long-term.csv` | CBO's February 2026 long-term budget outlook, as shares of GDP, with GDP | FY2026-2056 | `build_data.py` |
| `cbo-economic.csv` | CBO's fiscal-year economic projections: GDP, CPI-U, GDP price index, 3-month bill and 10-year note rates | FY2023-2036 | `build_data.py` |
| `cbo-economic-historical.csv` | CBO's fiscal-year economic history: GDP, CPI-U, GDP price index | FY1950-2025 | `build_data.py` |
| `cbo-long-term-economic.csv` | CBO's long-term economic levels: GDP, CPI-U and GDP price index levels | calendar 1996-2056 | `build_data.py` |
| `deflators.csv` | CPI-U and the GDP price index as one fiscal-year series each (see "Deflators") | FY1950-2056 | `build_data.py` |
| `omb-outlays-by-function.csv` | OMB Historical Table 3.2: outlays by function and subfunction | FY1962-2025 | `build_data.py` |
| `omb-ba-by-function.csv` | OMB Historical Table 5.1: budget authority by function and subfunction | FY1976-2025 | `build_data.py` |
| `omb-discretionary.csv` | OMB Historical Tables 5.6 and 8.7: discretionary budget authority and outlays by program group, defense and nondefense, with ground transportation shown separately | BA FY1976-2025; outlays FY1962-2025 | `build_data.py` |
| `provision-splits.csv` | For a provision enacted through more than one vehicle (method `split`, board 0d): each part's share of the provision's amount and the document that says so. Empty until a dossier decides a split | — | by hand |
| `provisions.csv` | One provision spec per ledger row (piece B3; see "Provision specs") | — | by hand, seeded from the ledger and profile tables |
| `cbo-spending-by-function.csv` | CBO's *Spending Projections, by Budget Account*, February 2026 baseline (1,979 accounts), summed by year, discretionary or mandatory, CBO category and budget function: budget authority, outlays, and outlays of accounts with no budget authority that year (see "Accounts") | FY2026-2036 | `build_data.py` |
| `cbo-spending-2026-06-vs-02.csv` | CBO's June 2026 update of its account-level spending projections against the February baseline, by year, discretionary or mandatory and CBO category, net interest left out (see "CBO uploads"). For comparison only: the baseline stays February's | FY2026-2036 | `build_data.py` |
| `cbo-contract-authority.csv` | Highway, transit and airport contract authority from CBO's account file: transportation accounts with discretionary outlays and no discretionary budget authority, whose budget authority CBO records as mandatory; by year and group (see "Accounts") | FY2026-2036 | `build_data.py` |
| `cbo-rules-of-thumb.csv` | CBO's rules of thumb for slower growth, copied from Table 2 of publication 62257 (April 2026): productivity or labor-force growth 0.1 point slower each year, the change in revenues, mandatory outlays and net interest (lower rates; debt service) and the increase in the deficit. CBO rounds to $1 billion; `*` (under $0.5 billion) is entered as 0. The fiscal model's growth link reads it (`ASM-GROWTH-LINK`) | FY2026-2036 | by hand, from the PDF in Espen's November 8 upload (PR #121) |
| `treasury-maturity.csv` | The maturity structure of Treasury marketable debt at the end of FY2026: by quarter, the amount that matures (floating-rate notes count as repricing at once) and the share still at its old rate. The fiscal model's rate stress phases in on it (`ASM-RATE-ROLLOVER`; see "Maturity structure") | September 30, 2026, 124 quarters | `build_maturity.py` |
| `spendout-discretionary-cbo.csv` | Spend-out of discretionary budget authority: defense at CBO's own rates from three defense acts; nondefense at OMB history's timing, scaled to CBO's projected outlays (see "Spend-out set by CBO's projections") | defense acts FY2014, FY2017, FY2023; history FY1993-2019; calibration FY2029-2036 | `build_data.py` |
| `spendout-discretionary.csv` | Estimated spend-out of discretionary budget authority, defense and nondefense (see "Spend-out") | fit on FY1993-2019 | `build_data.py` |
| `spendout-new-programs.csv` | Placeholder spend-out for a new nondefense program that needs new rules or delivery infrastructure (`ASM-SPENDOUT-NEW`, DEC-2026-11-12-11), with its slow and fast ends (see "Spend-out of new programs") | CBO's ARRA (2009) and IIJA (2021) estimates | by hand |
| `omb/*.xlsx` | The four OMB Historical Tables as published, the source for the OMB files above; and OMB's public budget database (`outlays_fy2027.xlsx`, `budauth_fy2027.xlsx`), the account-level history the account ledger reads | — | downloaded |
| `receipts/` | Receipts by source below the five receipt categories (CBO's publication 51138), adding up exactly to them every year, and JCT's tax expenditures beside them, never in totals (R24.6). See `receipts/README.md` | FY2026-2056; tax expenditures FY2025-2029 | `models/tools/budget/receipts/build_receipts.py` |
| `scenario-app/levers.csv` | The scenario app's lever registry (in a folder of its own, so the budget model's run, which hashes this folder's top-level files as its inputs, does not count it) (round 3, step 1; Espen's December 11 answers to the round 3 design, recorded in #682): one row per policy parameter (the VAT's rate, the child benefit's amounts, each bill line's first year and ramp ...), with its unit, the booked plan's value and current law's, the range the app allows, the booked rows a change moves and how. 25 levers. Every plan value is read from the file that books it, so the registry moves no figure; nothing reads it until the app's step 2 | the booked plan as of the build | `models/tools/budget/scenario-app/levers.py` |
| `accounts/` | The account-level ledger (R24.2): every budget account's outlays and budget authority, FY2010-2025 recorded (OMB) and FY2026-2036 projected (CBO), named bridges to the adopted baseline, and the booked plan itemized by line and account. See `models/tools/budget/accounts/README.md` | FY2010-2036; plan to FY2056 | `models/tools/budget/accounts/build_ledger.py` |

Run `python3 models/tools/budget/build_data.py` to rewrite the generated files. Add `--check` to compare them with the committed copies instead. The CBO values are copied exactly as CBO wrote them. OMB's values are converted from millions to billions exactly. OMB's estimate columns (FY2026 on) are the administration's proposals and are left out: only actual years are kept. Where OMB prints no amount, the cell is blank and `flag` says why (`none`, `under_0.5m` for "$500 thousand or less", `n/a`).

## Sources

| Source | Address | Retrieved | Rights |
| --- | --- | --- | --- |
| CBO, *The Budget and Economic Outlook: 2026 to 2036* and *The Long-Term Budget Outlook: 2026 to 2056* (February 2026), as CBO's standardized CSVs: historical budget, ten-year budget, long-term budget, fiscal-year economic projections, fiscal-year economic history, long-term economic levels | `https://github.com/US-CBO/cbo-data`, files `data/budget/{historical_budget/annual_fy,ten_year_budget/annual_fy,long_term_budget/annual_fy}_2026-02.csv` and `data/economic/{economic_projections/fiscal,historical_economic/annual_fy,long_term_economic/levels}_2026-02.csv` | Cached in `models/data/cbo/` (in the repository since October 28, 2026). On November 8, 2026 all six were byte-identical to the repository's current copies (commit `284a956`, June 12, 2026) | US government work, public domain |
| CBO, *Spending Projections, by Budget Account* (publication 51142, February 2026 baseline), in millions | `https://github.com/US-CBO/cbo-data`, file `data/budget/spending_detail/annual_fy_2026-02.csv`; cached as `models/data/cbo/budget_spending_detail_annual_fy_2026-02.csv` | November 8, 2026 (commit `284a956`) | US government work, public domain |
| CBO, updated spending projections by budget account underlying *An Analysis of Spending Proposals in the President's 2027 Budget* (June 2026; file under publication 51142, report 62385), in millions | Espen's upload, `library/intake/2026-11-08/cbo/51142-2026-06-Spending-Projections.xlsx` (checksum in that folder's `SHA256SUMS`); not in CBO's repository. Extracted by `build_data.py` to `models/data/cbo/budget_spending_detail_annual_fy_2026-06.csv` in the repository's layout | uploaded November 8, 2026 | US government work, public domain |
| CBO, the other 14 files Espen uploaded November 8, 2026 (see "CBO uploads") | `library/intake/2026-11-08/cbo/` | uploaded November 8, 2026 | US government work, public domain |
| OMB, *Historical Tables, Budget of the U.S. Government, Fiscal Year 2027* (April 2026): tables 3.2, 5.1, 5.6, 8.7 | `https://www.whitehouse.gov/wp-content/uploads/2026/04/hist_fy2027.zip` (page: `https://www.whitehouse.gov/omb/information-resources/budget/historical-tables/`); zip SHA-256 `7a5033e6ef074e190442084a1af528fd459040a951e06659432f5bb4ec01ef9d` | November 8, 2026 | US government work, public domain |
| OMB, public budget database, *Budget of the U.S. Government, Fiscal Year 2027* (April 2026): outlays and budget authority by account, actual years only (FY2010-2025 kept) | `https://www.whitehouse.gov/wp-content/uploads/2026/04/outlays_fy2027.xlsx` and `.../budauth_fy2027.xlsx` (page: `https://www.whitehouse.gov/omb/information-resources/budget/supplemental-materials/`); sha256 `d892f224…` and `a8c0d0d9…`, pinned in `build_ledger.py` | December 1, 2026 | US government work, public domain |
| Treasury, *Monthly Statement of the Public Debt*, Table III (detail of marketable Treasury securities outstanding), September 30, 2026 | `https://api.fiscaldata.treasury.gov/services/api/fiscal_service/v1/debt/mspd/mspd_table_3_market?filter=record_date:eq:2026-09-30` | November 8, 2026 | US government work, public domain |
| FY2026 preliminary actuals: CBO *Monthly Budget Review for September 2026*, as reported by AAF and CRFB, October 8, 2026 | as cited in `fiscal-data.py` | carried over from `fiscal-data.py` | cited only |
| ADJ-T1 (CRFB, July 2026) and ADJ-T2 (AAF, October 2026) | as cited in `fiscal-data.py` | carried over from `fiscal-data.py` | cited only; these are analysis (estimates), not data |
| ADJ-S1 and ADJ-S2: H.R. 11270 sec. 4102 (SRC-6619) delays P.L. 119-21's SNAP state benefit share from FY2028 to FY2030; the federal cost is CBO's FY2028 and FY2029 outlays for sec. 10105 in its June 29, 2025 estimate of the Senate substitute (SRC-6621, EV-SEC-720), until CBO scores H.R. 11270 | as cited in `fiscal-data.py` | December 23, 2026 | the law is data; the amounts are analysis (an estimate) |

**Which administration.** The OMB tables come from the FY2027 Budget of the second Trump administration. Only the actual years are used. Those are recorded outlays and budget authority, which is data, not analysis. They are checked against CBO's independent historical series: total outlays are identical through FY2019 and within 0.6% in FY2020-2025, and discretionary defense and nondefense outlays are within 0.2% in every year (`test_data.py`). The FY2020-2025 gap is largest in FY2020 (OMB $36.8 billion lower) and FY2024 ($15.6 billion lower). The layer keeps both series and does not explain the gap; the benchmarks piece (B4) should, before either is used for those years.

**Blocked.** `www.cbo.gov` returns 403 to this session, as the board's "Known gaps" notes. It isn't needed: CBO's standardized CSVs on GitHub carry everything above, including CBO's *Spending Projections, by Budget Account* (publication 51142), which an earlier version of this page wrongly listed as missing. GovInfo was not needed either: OMB's own site served the tables.

## CBO uploads

Espen uploaded 16 original CBO files on November 8, 2026 (`library/intake/2026-11-08/cbo/`, with a README and checksums; never edited here). The layer still reads CBO's machine-readable repository, `github.com/US-CBO/cbo-data`, pinned at commit `284a956` (June 12, 2026, still its latest on November 8). The uploads fill one gap and check the rest. `test_data.py`, class `UploadCrossChecks`, runs these checks on every build:

| Upload | Use | Result |
| --- | --- | --- |
| 51142, February 2026 spending by account | Cross-check | `build_data.py` reads the workbook into exactly the cached CSV, all 21,769 account-years, in order. This also validates the extractor used for June |
| 51142, June 2026 spending by account | **Gap filled** | Not in CBO's repository. Extracted to `models/data/cbo/` in the repository's layout and compared with February in `cbo-spending-2026-06-vs-02.csv` |
| 51118, ten-year budget projections (Table 1-1) | Cross-check | Revenues by source, mandatory, discretionary and net interest outlays, and debt match `cbo-ten-year.csv`, FY2025-2036, to $1.5 million |
| 51119, long-term budget data, February 11 file (reposted February 26 to correct Supplemental Table 1, cell M20) and February 25 file | Cross-check | Every share of GDP and GDP itself match `cbo-long-term.csv`, FY2026-2056, within rounding. The repository has the corrected cell (FY2036 debt, 120.209% of GDP) |
| 51135, economic projections (fiscal-year sheet) | Cross-check | GDP, CPI-U and the GDP price index match `cbo-economic.csv`, FY2023-2036 |
| 51138, revenue projections by source | Cross-check | Read from CBO's repository (`revenue_detail`, cached in `receipts/`) by the receipts layer (`receipts/`, R24.6); every figure the layer uses matches the workbook (`test_receipts.py`) |
| 51134, 51136, 53724, 55022, 57054, 57059, 62044 | Not needed now | Covered by CBO's repository (historical budget, trust funds, tax parameters, historical economics, long-term economics, demographics), or, for 62044, the long-term outlook data the repository's long-term files come from. Available for later pieces |
| 62556, 2026 long-term Social Security projections, and its additional information | Not needed now | Not in CBO's repository; no current piece reads them |

**June against February.** CBO notes that most agencies were still running on a part-year continuing resolution when it finished the February baseline. The June update adds legislation that passed both houses after January 14, 2026 and was enacted by June 10, plus technical adjustments to discretionary spending and the 2026 credit-subsidy reestimates in the President's budget. The June file has no net interest accounts. Against February, non-interest outlays are:

| | FY2026 | FY2027-2036 |
| --- | --- | --- |
| Discretionary defense | +$20.5 billion | +$77.1 billion |
| Discretionary nondefense | -$30.8 billion | -$183.7 billion |
| Mandatory, other spending | -$29.5 billion | +$54.5 billion |
| Medicare, Medicaid, offsetting receipts | +$3.3 billion | -$6.3 billion |
| Social Security | 0 | 0 |
| **Total** | **-$36.5 billion** | **-$58.4 billion** |

The June file has 1,691 accounts, outside net interest, against February's 1,658: 39 new accounts and 6 dropped. Some programs moved between accounts, so account-by-account comparisons are noisy, while the category totals above are not. **The layer and the baseline stay on February.** Moving to the June vintage is part of question 0c, choice 1, on the board, and is Espen's decision.

## Categories

`categories.csv` has twelve baseline categories (`level` = `baseline`). They add up to the totals: five receipts categories, seven outlays categories (four mandatory, two discretionary, one interest). Six detail rows give discretionary budget authority, defense and nondefense, total, base and emergency (`level` = `detail`). The columns `cbo_historical`, `cbo_ten_year` and `cbo_long_term` give each category's recipe in that period: CBO variables added or subtracted left to right, or for FY2037-2056 a share of GDP (`gdp_share:`), with total discretionary split by CBO's FY2036 defense share (`gdp_share_split:`). `omb_functions` maps each outlay category to OMB budget functions. `omb_discretionary` names the OMB discretionary program group for the two discretionary categories. Receipts have no function: OMB reports them by source.

Later pieces use these categories as they are. Adding or splitting one is a change to this file, and every piece reading it must agree (workflow, "Shared interfaces").

## Deflators

`deflators.csv` holds CPI-U (CBO's base, 1982-84 = 100) and the GDP price index (BEA's base, calendar 2017 = 100) by fiscal year:

- FY1950-2025: CBO's fiscal-year economic history (actuals);
- FY2026-2036: CBO's fiscal-year economic projections;
- FY2037-2056: CBO publishes long-term price levels by calendar year only, at three significant decimals. The series continues from FY2036 by each calendar year's growth in CBO's long-term level. The result averages 2.27% a year for CPI-U and 2.00% for the GDP price index over FY2037-2056. CBO's long-term levels are rounded, so single-year growth rates are uneven by a few hundredths of a point.

`to_real(values, base_year, index)` turns nominal into constant dollars of `base_year`. It defaults to the GDP price index and FY2026 dollars (`DEFAULT_INDEX`, `DEFAULT_BASE_YEAR` in `data.py`). Those defaults are proposals for the assumptions register (piece B1), and a later piece can change either one there. `to_pct_gdp(values)` divides by the adopted baseline's GDP series: CBO's historical GDP to FY2024, the fiscal-year economic projection FY2025-2036, the long-term budget file's GDP after that. So a share of GDP here always matches the baseline's own.

The fiscal model's in-code CPI path (`CPI` in `fiscal-model.py`: 2.26% to 2036, 2.3% after) is a rounded version of this series. It is not replaced here: that is B6.

## Spend-out

OMB publishes discretionary budget authority and outlays, but not how fast each year's budget authority is spent. `spendout-discretionary.csv` estimates that from the totals. It fits outlays in year t as shares of budget authority in years t, t-1, t-2 and t-3, by least squares, over FY1993-2019. That window starts after credit reform and ends before the pandemic emergency appropriations. The result:

| | Year 1 | Year 2 | Year 3 | Year 4 | Shares add to | Fit error |
| --- | --- | --- | --- | --- | --- | --- |
| Defense | 44% | 34% | 24% | -4% | 0.98 | 2.2% of mean outlays |
| Nondefense | 27% | 37% | 31% | 15% | 1.10 | 3.6% |

Read these as rough. The defense year-4 share is slightly negative, which is noise in the fit. Nondefense shares add to more than one because nondefense discretionary outlays include highway and transit spending under obligation limitations. That budget authority is mandatory contract authority, so OMB does not count it as discretionary. The provision library does not read these shares; it reads the version below.

## Accounts

`cbo-spending-by-function.csv` sums CBO's account-level projections. Its discretionary defense and nondefense budget authority and outlays, its net interest and its total outlays equal CBO's ten-year baseline in every year FY2026-2036, to the $1 million (`test_data.py`). The full account file stays in the CBO cache, as CBO wrote it, for anyone who needs an account.

The file gives each account's budget authority and outlays by year, not the outlay rates CBO applies to each year's appropriation. So it does not hand B3 spend-out rates directly. It does give CBO's own outlays for any group of discretionary accounts, which a spend-out can be calibrated to. It also shows where most of the gap B4 found comes from (PR #113: B3's spend-out on CBO's nondefense budget authority falls about 11% short of CBO's nondefense outlays in FY2029). About $94 billion a year of discretionary nondefense outlays come from accounts with no discretionary budget authority: `outlays_without_ba`, $87 billion of it in function 400, transportation (federal-aid highways, transit formula grants, airport grants), whose contract authority is mandatory. Any spend-out applied to discretionary budget authority misses that spending unless it is added separately. "Spend-out set by CBO's projections" below uses this.

## Spend-out set by CBO's projections

`spendout-discretionary-cbo.csv` is the spend-out the provision library reads (`ASM-SPENDOUT`). Every share is positive.

1. **Defense: CBO's own rates.** The average of CBO's spend-out of three regular years of defense appropriations, from its cost estimates of the FY2014, FY2017 and FY2023 National Defense Authorization Acts (SRC-2454, SRC-2455, SRC-2456; the base-budget line of each Table 1, which CBO estimates "using historical spend-out rates"). Five years, used as they are: no fit and no scaling. CBO's tables stop at year 5, so the shares add to 0.97; the rest is left out.
2. **Nondefense: OMB history's timing at CBO's level.** The same least-squares fit as `spendout-discretionary.csv`, FY1993-2019, except that ground transportation is taken out of nondefense budget authority and outlays (most of its outlays rest on mandatory contract authority). Then one scale factor, chosen so that the shares, applied to CBO's projected discretionary budget authority (the account file, FY2026-2036), give CBO's projected outlays over FY2029-2036, leaving out accounts with no budget authority in the year (`outlays_without_ba`).

| | Year 1 | Year 2 | Year 3 | Year 4 | Year 5 | Shares add to | Scale | Against CBO's projected outlays |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Defense | 61% | 23% | 8% | 4% | 2% | 0.97 | none | 1.2% of mean outlays, FY2030-36 (a test: nothing fitted) |
| Nondefense, without zero-BA accounts | 25% | 36% | 30% | 10% | | 1.00 | 0.998 | 0.8%, FY2029-36 (the level is fitted) |

**Why defense changed (B6, November 12, 2026).** Defense used to take its timing from the same four-year fit to OMB's history (44%, 34%, 24%, -4%), scaled by 1.009. A fit to yearly totals can't tell the years apart well, because budget authority in neighboring years moves together, and its negative fourth share made a single act "spend" 103% of its money by year 3 (B4's PS-4a). CBO's own rates spend much more in the first year (61% against 44%), and with no fitting they still rebuild CBO's projected FY2030-36 defense outlays within 1.7% in every year, so CBO's baseline now tests the shares instead of setting them (B4's PS-3a). Each act is also within 5.1 points of the other two acts' average in every year (PS-4c). The old fit stays in the file as `history_share`.

**What is still rough.** These are one average per group. A single act's mix of programs can spend much faster or slower: CBO spent the 2024 Israel supplemental's procurement-heavy defense title more slowly (up to 18 points behind the average by year 2) and its State title, 95% Foreign Military Financing, almost at once (B4's PS-4a, bounded under a 20-point ceiling, and PS-4b, a fail, reported as not fully validated by Espen's decision, DEC-2026-11-12-11). Nondefense's timing is still history's shape; no CBO estimate of a regular nondefense act is benchmarked yet. New nondefense programs use the slower placeholder below.

## Spend-out of new programs

`spendout-new-programs.csv` is a placeholder, not a fit (`ASM-SPENDOUT-NEW`; Espen's answer to board question 0r, DEC-2026-11-12-11). The average above is for established programs. CBO expects new ones to spend more slowly: "Developing procedures and criteria, issuing the necessary regulations, and reviewing plans and proposals would make distributing money quickly even more difficult … Throughout the federal government, spending for new programs has frequently been slower than expected and rarely been faster" (CBO, cost estimate for H.R. 1, the American Recovery and Reinvestment Act, January 26, 2009). Two CBO estimates of laws made mostly of new or sharply expanded nondefense programs give the timing; both are cited, not saved:

| Cumulative share spent by the end of year | 1 | 2 | 3 | 4 | 5 | 6 | 7 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| ARRA division A, $311.2B (CBO, conference agreement, February 13, 2009; FY2009 was a part year) | 11% | 47% | 71% | 84% | 91% | 95% | 97% |
| IIJA division J (CBO, Senate Amendment 2137 to H.R. 3684, August 9, 2021, Table 1; one tranche's shares backed out of five tranches of budget authority, assuming each spends alike) | 9% | 26% | 45% | 63% | 80% | 88% | 93% |
| Average of the two, rounded | 10% | 36% | 58% | 74% | 86% | 92% | 95% |
| **Placeholder (central): the average to year 3, then closed by year 5** | **10%** | **36%** | **58%** | **80%** | **100%** | | |
| Fast end: an established program (the nondefense average above) | 25% | 60% | 90% | 100% | | | |

The placeholder has five years, because the model's years start in FY2026, four before the first outlays in FY2030: a longer spend-out would need budget authority before the model begins. So the 14% the two estimates spend after year 5 is brought into years 4 and 5, which leaves the first three years, where new programs differ most from established ones, on the evidence. The slow end is IIJA, the fast end the established average. After the fact, IIJA money spent slowly too: GAO counts about 76% of all IIJA money at four agencies (EPA, Interior, NTIA and DOT, highway formula money included) obligated and 54% of that disbursed by the end of FY2025, about 41% of the budget authority in four years (GAO-26-108434, July 2026). That is a broader mix than division J, and the 2025 funding reviews slowed part of it, so it supports the direction, not a number. The placeholder changes only the timing of a row's budget authority: its shares add to one, so budget authority totals equal outlays as before, and outlays and deficits stay on the ledger's profiles. A row uses it when `provisions.csv` gives it `spendout_group` `nondefense_new` and says why in its notes: a new grant, payment or capital program paid to or through states, localities, candidates or other outside recipients. Established programs and agency staffing lines keep the average.

**Highway, transit and airport grants** have no discretionary budget authority to spend out. Read their outlays directly: `data.cbo_spending("outlays_without_ba", "discretionary", "Nondefense")` gives about $94 billion a year, $87 billion of it in function 400. An account counts here in any year its budget authority is zero, so a few accounts that spend earlier advance appropriations (for example broadband deployment, function 370) are included too.

`spendout-discretionary.csv` is unchanged. Since PR #118, B3 reads this file instead, using the shares as stored (no rescaling to one), and `provisions.cbo_discretionary_outlays()` rebuilds CBO's discretionary outlays from them within 1.7% (defense, FY2030-36) and 1.4% (nondefense, FY2029-36), with the zero-BA outlays added back for nondefense (`test_provisions.py`). The nondefense method is B2's (commit `31c6984`, carried into #118); the defense rates are B6's.

**Contract authority.** `cbo-contract-authority.csv` picks out the highway, transit and airport accounts by rule: transportation (function 400) accounts with discretionary outlays and no discretionary budget authority in any year, whose budget authority CBO records as mandatory under the same account. It finds six Highway Trust Fund accounts (federal-aid highways, transit formula grants, NHTSA and FMCSA programs; group `highway_transit`) and FAA's airport grants (`airports`). CBO's baseline holds their contract authority at the FY2026 level, about $80 billion a year for highways and transit, while their discretionary outlays grow from $78 billion to $89 billion. No ledger row is contract authority: Moving America's renewal top-ups are general-fund appropriations in addition to the trust fund's contract authority (Draft 2 sec. 110; decision A-14). B3 takes no rates from this file; its rebuild of CBO's outlays carries these accounts' outlays on their own.

## Provision specs

`provisions.csv` (piece B3) says how each ledger row's money is enacted and how the library scores it. The ledger keeps the amounts; a spec keeps the rest. The library is `models/tools/budget/provisions.py`, its tests `test_provisions.py`, and `models/tools/budget/provisions.md` summarizes the specs (generated). One row per ledger row: every bill, revenue option, gap-closing option and dynamic-feedback row in `models/data/inputs/ledger-*.csv`, plus one per component of a split bill (`HOU-1/<component>`, from `fiscal-components.csv`).

`unknown` means the repository does not say; nothing is guessed. Until piece B6 the model fields (`category` through `unified`, marked * below) must equal the row's profile in `models/data/inputs/fiscal-profiles.csv` or `fiscal-components.csv`, and the tests fail if they drift. Numbers keep their typed form (`1` and `1.0` differ) for the same reason.

| Column | Values | Meaning |
| --- | --- | --- |
| `id` | ledger ID | the key; a component is `<bill>/<component>` |
| `table` | `bill`, `component`, `base_revenue`, `revenue_option`, `option`, `dynamic` | which ledger table it comes from |
| `parent` | ledger ID | the bill a component belongs to |
| `label` | text | the ledger's description, shortened |
| `in_model` | `yes`, `no` | whether the fiscal model scores the row |
| `category` * | a baseline category of `categories.csv` | the CBO line the row adds to |
| `kind` | `discretionary`, `mandatory`, `revenue`, `transfer`, `none` | what the money is: a discretionary appropriation, mandatory (direct) spending, revenue, an interest-neutral transfer (self-funded, zero on the unified budget), or no direct budget effect. Taken from the category, except `transfer` (unified rule `zero`) and `none` (ledger amount 0; NSC-1 stays discretionary because it reads 0 only against CBO's baseline) |
| `vehicle` | `regular_appropriations`, `supplemental_emergency`, `advance_appropriation`, `reconciliation`, `regular_order`, `none`, `unknown` | the bill that carries it |
| `vehicle_source` | text | where the vehicle comes from: the ledger rail, or the package in `models/data/inputs/votes-bills.csv` |
| `appropriation` | `annual`, `subject_to_appropriation`, `direct_spending`, `multi_year`, `advance`, `none`, `unknown` | how the budget authority is provided |
| `budget_authority` | `spendout`, `outlays`, `on_enactment`, `none`, `unknown` | how the library gets budget authority: estimated from outlays at B2's CBO-calibrated discretionary spend-out (rough); equal to outlays (benefits, entitlements, tax credits), provided in full on enactment (not priced), none, or not known |
| `spendout_group` | `defense`, `nondefense`, `nondefense_new` | which spend-out shares a row's discretionary budget authority uses; `nondefense_new` is the placeholder for a new nondefense program that needs new rules or delivery infrastructure (`spendout-new-programs.csv`) |
| `method` | `profile`, `years`, `components`, `climate`, `dynamic`, `not_scored` | the scoring method (`provisions.py` docstring) |
| `start` * | fiscal year | first year with any effect (the model's default is 2030) |
| `ramp` * | years | years to full phase-in |
| `indexation` * | `gdp`, `cpi`, a baseline category, `special_ss` | the growth index the model uses (health rows track CBO's health spending, a stand-in for enrollment and cost growth; revenue rows their tax base) |
| `indexation_basis` | `stated`, `model`, `unknown` | `stated` where the ledger's text says how the law is indexed (quoted in `notes`); `model` where the growth index is the model's own assumption |
| `expiry` * | fiscal year, `none` | the last year of a time-limited line |
| `expiry_basis` | `stated`, `model`, `unknown` | as for indexation |
| `continues_after_2039` * | share | share of the 2039 run rate that continues after 2039 |
| `fade` * | share a year | how fast the continuing part shrinks after 2039 |
| `unified` * | `same`, `zero`, `net_of_own_revenue` | the unified-budget amount: the general-fund amount, zero (self-funded), or the net of the row's own revenue (SS-1) |
| `asm_ids` | `ASM-` IDs | the assumptions the row's score relies on (`assumptions.csv`) |
| `notes` | text, parts separated by ` \| ` | the profile's basis, quoted evidence, and any conflict between files |

## Maturity structure

`treasury-maturity.csv` is written by `models/tools/budget/build_maturity.py` from the Treasury's *Monthly Statement of the Public Debt* for September 30, 2026, the end of FY2026 (piece B6, item 1). Each security's outstanding amount goes into the quarter after the record date in which it matures; floating-rate notes reset weekly to the 13-week bill rate, so they go into quarter 0. TIPS count by maturity, with their inflation adjustment. The securities sum to $31,831 billion, within $4 billion of Treasury's total line (the difference is the Federal Financing Bank line and matured debt not yet redeemed). On this structure 35% of the debt reprices within a year, 68% within five and 82% within ten; the average time to repricing is 5.9 years. Run `python3 models/tools/budget/build_maturity.py --check` to compare the committed file with Treasury's current answer.

The fiscal model uses the structure for any year's rate shock, which assumes the Treasury keeps roughly today's mix of bills, notes and bonds (`ASM-RATE-ROLLOVER`).
