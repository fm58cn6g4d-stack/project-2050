# Federal budget sources: what each one provides at account and program level

Role: step R24.1 of the [full-budget brief](federal-budget-integration.md). It lists the public sources an account- or program-level federal budget engine could draw on and what each one actually holds. It also sets out the identifier crosswalk, a minimal ledger schema, and how the detail would reconcile to `MOD-budget`'s baseline, and it ends with scope options for Espen. Status: research note, November 30, 2026. It changes no model input, number or baseline. All pages and APIs were read on 2026-11-30 unless a row says otherwise. Espen chose option B leading to C on December 1, 2026; R24.2's first build of the ledger and explorer is `models/tools/budget/accounts/` (#544) (its README gives the bridges and tests this note anticipates).

## What this finds, in brief

1. **CBO's account file is the natural spine for projections.** It covers every budget account for FY2026–36, and its sums already equal the adopted baseline in every year, to the $1 million (`models/data/budget/README.md`, "Accounts"; `test_data.py`). The repository already holds it.
2. **USASpending is an actuals source, not a projection source.** It has account-level budgetary resources, obligations and outlays from FY2017 Q2 on, broken down by program activity and object class. It has no receipts and no projections.
3. **USASpending's outlays are gross, not budget outlays.** For FY2026, HHS shows $2,954.9B of outlays on USASpending against $2,003.8B of net outlays in Treasury's Monthly Treasury Statement. USASpending counts intragovernmental payments, and it does not net out offsetting receipts.
4. **OMB's projections are the President's policy, not current law.** They also stop at FY2031. OMB's public budget database is the best source of *account-level history* (FY1962–2025), not of the baseline.
5. **Treasury's MTS matches the adopted FY2026 actuals.** Receipts are $5,403.3B against the baseline's $5,403.6B, and outlays are $7,395.8B against $7,396.0B.
6. **The identifiers mostly line up at the account level.** Treasury agency code plus main account (e.g. `075-0512`) matches across CBO, OMB and USASpending for 98.8% of CBO's positive FY2026 outlays. Most mismatches are CBO's offsetting-receipt pseudo-accounts.
7. **Below the account, the links are many-to-many.** Program activity and Assistance Listing do not map cleanly to each other or to CBO's program baselines. Program activity codes were also replaced in FY2026 (by "PARK"), which breaks time series.
8. **Program-level projections exist only for about 30 large programs.** These are CBO's "baseline projections for selected programs" (Medicare, Medicaid, SNAP, Pell and others). No public source projects the rest by program.

## Sources at a glance

"Actual" means recorded outcomes; "projected" means a forecast or plan. Vintages are the latest found on 2026-11-30.

| Source (publisher) | Address and endpoint | Finest level | Measures | Actual / projected years | Cadence and latest vintage | Machine-readable, rights | Main gaps |
| --- | --- | --- | --- | --- | --- | --- | --- |
| USASpending account data, Files A–C (Treasury Bureau of the Fiscal Service, from agency DATA Act submissions) | [usaspending.gov](https://www.usaspending.gov/); API `https://api.usaspending.gov/api/v2/` ([endpoint list](https://api.usaspending.gov/docs/endpoints)) | Treasury Account Symbol (TAS), then program activity × object class (File B), then award (File C) | Budgetary resources, obligations, gross outlays | Actual only, FY2017 Q2 on | Monthly since FY2022. FY2026 period 12 was revealed November 17, 2026 (live call) | JSON API, no key; bulk CSV; US government work | No receipts; gross outlays; financing accounts left out; some agencies report to GTAS only; program activity codes changed in FY2026 |
| SF 133 budget execution reports (OMB, from Treasury's GTAS) | [MAX portal SF 133 page](https://portal.max.gov/portal/document/SF133/Budget/FACTS%20II%20-%20SF%20133%20Report%20on%20Budget%20Execution%20and%20Budgetary%20Resources.html) | TAS | Budgetary resources, obligations, outlays, balances | Actual, FY1998 on | Monthly; FY2026 page updated 2026-10-21 | XLSX per agency | Execution only; no program detail; no receipts by source |
| OMB public budget database (OMB) | [Supplemental materials](https://www.whitehouse.gov/omb/information-resources/budget/supplemental-materials/): `outlays_fy2027.xlsx`, `budauth_fy2027.xlsx`, `receipts_fy2027.xlsx`; [user's guide](https://www.whitehouse.gov/wp-content/uploads/2026/04/db_guide_fy2027.pdf) | Account × subfunction × BEA category (and grant/non-grant for outlays) | Budget authority, outlays, offsetting receipts, governmental receipts | Actual FY1962–2025 (BA from FY1976); estimates FY2026–31 | Yearly with the President's budget; FY2027 budget, April 2026 | XLSX; US government work | Estimates are "the proposed Budget only," with no current-services estimates (guide, p. 2); no obligations, object class or program activity |
| Budget Appendix (OMB) | [Appendix page](https://www.whitehouse.gov/omb/information-resources/budget/appendix/); full PDF `appendix_fy2027.pdf` | Account, with obligations by program activity in each Program and Financing schedule | Obligations, budget authority, outlays | Past year actual, current and budget year estimated | Yearly; FY2027, April 2026 | PDF only (1,340 pages) | Not machine-readable; three years only |
| OMB Historical Tables and Analytical Perspectives (OMB) | [Historical tables](https://www.whitehouse.gov/omb/information-resources/budget/historical-tables/); [Analytical Perspectives](https://www.whitehouse.gov/omb/information-resources/budget/analytical-perspectives/) | Function and subfunction; agency; receipts by source | BA, outlays, receipts | Actual to FY2025; estimates to FY2031 | Yearly; FY2027, April 2026 | XLSX; already in `models/data/budget/omb/` | Aggregates; estimates are policy |
| OMB Mid-Session Review (OMB) | [MSR page](https://www.whitehouse.gov/omb/information-resources/budget/mid-session-review/); `MSR_2027.pdf` | Summary tables | Outlays, receipts | Estimates | Transmitted September 4, 2026 | PDF | No account detail |
| Monthly Treasury Statement (Treasury Fiscal Service) | [Dataset page](https://fiscaldata.treasury.gov/datasets/monthly-treasury-statement/); API `.../v1/accounting/mts/mts_table_{1..9}` | Agency and bureau or major account (Table 5); receipt source (Table 4); function and source (Table 9) | Receipts (gross, refunds, net); outlays (gross, offsetting, net) | Actual, October 1980 on | Monthly; data through October 31, 2026; next release December 10, 2026 | JSON API, no key | Not by TAS; no projections |
| Combined Statement of Receipts, Outlays, and Balances (Treasury Fiscal Service) | [Fiscal Service page](https://fiscal.treasury.gov/accounting/combined-statement-of-receipts); [Fiscal Data page](https://fiscaldata.treasury.gov/datasets/combined-statement/) | Account (Part Three: appropriations, outlays and balances); receipts detail (Part Two) | Receipts, appropriations, outlays, balances | Actual, yearly | Yearly. FY2025 is the current report on the Fiscal Service page; Fiscal Data lists a range to 9/30/2026 but the FY2026 file returned an error | PDF | The "official publication of receipts and outlays"; PDF only in what I found |
| CBO 10-year baseline (CBO) | [Budget and economic data](https://www.cbo.gov/data/budget-economic-data): 51118, 51134, 51136, 51138; also [CBO's GitHub repository](https://github.com/US-CBO/cbo-data) | Category (mandatory programs, discretionary, interest, revenue sources) | Outlays, revenues, BA (discretionary), deficit, debt | Projected FY2026–36; history FY1962–2025 | Two or three times a year; February 2026 is the latest 10-year baseline | XLSX and CSV; already in `models/data/cbo/` | No account detail (that is file 51142) |
| CBO spending projections by budget account (CBO) | 51142 on the [data page](https://www.cbo.gov/data/budget-economic-data) | Account (Treasury identification number), with agency, bureau, subfunction, discretionary or mandatory, CBO category | Budget authority, outlays | Projected FY2026–36 | February and June 2026 | XLSX/CSV; both vintages in the repository | No obligations; no program activity; no history |
| CBO baselines for selected programs (CBO) | [Selected programs page](https://www.cbo.gov/data/baseline-projections-selected-programs) | About 30 programs (Medicare, Medicaid, SNAP, SSI, Pell, child nutrition, TANF, unemployment and others) | Outlays, often caseloads and benefit components | Projected 10 years | Mostly February 2026; Highway Trust Fund June 2026; some older (military retirement and PBGC June 2024; GI Bill February 2024; veterans' compensation January 2025) | XLSX and PDF | Only big mandatory programs; layouts differ by program |
| CBO long-term budget outlook (CBO) | 51119 on the [data page](https://www.cbo.gov/data/budget-economic-data) | Category, as shares of GDP | Outlays, revenues, debt | Projected to FY2056 | February 2026 (files of February 11 and 25) | XLSX/CSV; in the repository | No account or program detail after FY2036 |
| SAM.gov Assistance Listings (GSA) | [sam.gov/assistance-listings](https://sam.gov/assistance-listings); API `https://api.sam.gov/assistance-listings/v1/search` ([docs](https://open.gsa.gov/api/assistance-listings-api/)) | Assistance Listing (formerly CFDA) | Obligations by year (actual for past years, estimate for current and budget years) | Actual and agency estimates | Agencies must update yearly | JSON API with a personal key; 10 calls a day without a SAM role | Financial assistance only; lists the funding accounts but gives no split between them |
| Federal Program Inventory (OMB) | [fpi.omb.gov](https://fpi.omb.gov/); [about the data](https://fpi.omb.gov/about/about-the-data) | Program = one Assistance Listing, plus tax expenditures and interest | Obligations (SAM and USASpending); tax expenditure revenue losses | Actual FY2024 | Last pulls January 6, 2025 (SAM and USASpending) and December 30, 2024 (Treasury) | CSV download | Stale; no account split |

Notes on the table:
- **USASpending files.** File A holds "budgetary resources, obligation, and outlay data for all the relevant Treasury Accounts" and "crosswalks with the SF 133 report." File B adds the breakdown by "Program Activity, Object Class, and Disaster Emergency Fund Code." File C breaks File B down by award ([Data Sources PDF](https://www.usaspending.gov/data/data-sources-download.pdf)). Account data start in "the second quarter of Fiscal Year 2017." Monthly reporting has been required for all agencies since FY2022; "any outlay data before this period were optional." Financing accounts "are not published by USAspending.gov." "Some agencies submit financial data directly to GTAS but not to USAspending.gov" ([About the Data PDF](https://www.usaspending.gov/data/about-the-data-download.pdf)).
- **Program activity changed in FY2026.** "Beginning in Fiscal Year 2026, PARK replaced the existing Program Activity Code (PAC) and Program Activity Name (PAN) as the primary identifier." PARK codes "correspond to specific activities or projects detailed in the program and financing schedules" of the budget ([About the Data PDF](https://www.usaspending.gov/data/about-the-data-download.pdf), "Program Activity Reporting Key"). This should make FY2026 onward easier to tie to the Appendix. Series before FY2026 will need a bridge.
- **What USASpending's agency reporting adds.** Treasury's manual requires agencies to report "obligations by program activity, object class, and linkages to awards," and "all TAS (both unexpired and expired) reported in SF-133 … except for Financing Accounts" ([TFM chapter 6000](https://tfx.treasury.gov/tfm/volume1/part2/chapter-6000-agency-reporting-requirements-usaspendinggov)).
- **OMB database limits.** In OMB's words: "These data files do not contain data by object classes, data for program and financing accounts … Account-level details are based on the proposed Budget only and do not include current services estimates." Amounts are in thousands of dollars, but are only precise to the million from FY1995 ([user's guide](https://www.whitehouse.gov/wp-content/uploads/2026/04/db_guide_fy2027.pdf), pp. 1–2). The files' estimate columns end at FY2031, as do the FY2027 Historical Tables (Table 2.1 is "Receipts by Source: 1934–2031").
- **Executive-branch caution.** OMB's estimates for FY2026 on are the second Trump administration's policy projections, so they get extra scrutiny under `DEC-2026-10-30-01`. OMB's *actuals* are recorded data, already cross-checked against CBO's history in `models/data/budget/README.md` ("Which administration").
- **CBO's account file.** CBO describes it as "projections of budget authority and outlays at the budget account level, organized by Treasury Identification Number" ([data page](https://www.cbo.gov/data/budget-economic-data)). The repository's February copy has 1,979 FY2026 rows with these columns: `tin`, title, discretionary or mandatory, eight CBO categories, 134 agencies, 356 bureaus, 76 subfunctions, on/off-budget, BA and outlays (`models/data/cbo/budget_spending_detail_annual_fy_2026-02.csv`).
- **CBO selected programs.** CBO says it "publishes detailed information underlying its 10-year budget projections for selected programs up to three times a year" ([selected programs page](https://www.cbo.gov/data/baseline-projections-selected-programs)).
- **CBO's machine-readable repository.** CBO's data page points programmers to its [GitHub repository](https://github.com/US-CBO/cbo-data/blob/main/README.md), with "a structured catalog … and multiple vintages." The data layer pinned it at commit `284a956`, and the June 2026 account file was not in it on November 8 (`models/data/budget/README.md`). GitHub could not be read today (see "Blocked hosts").
- **Assistance Listings.** Each listing's `financialInformation.accountsIdentificationList[]` gives account codes such as "12-4336-0-3-351." Its `obligations[].values[]` carry a `year`, an `actual` and an `estimate` ([API docs](https://open.gsa.gov/api/assistance-listings-api/)). USASpending also serves listing references without a key (`/api/v2/references/assistance_listing/`, live call returned 200).
- **Federal Program Inventory.** OMB defines "a program" as "an individual assistance listing as submitted by agencies to SAM.gov." It warns that "SAM.gov and USAspending.gov obligation figures may not match" ([about the data](https://fpi.omb.gov/about/about-the-data)). Since 2025 it also lists tax expenditures and interest ([home page](https://fpi.omb.gov/)).
- **Rights.** All of these are US government works. The data layer already records the CBO, OMB and Treasury files it uses as public domain (`models/data/budget/README.md`, "Sources"). I found no license terms on the USASpending, SAM or FPI pages I read.

## Live test calls

All were made on 2026-11-30 from this session.

| Call | Result |
| --- | --- |
| `POST /api/v2/federal_accounts/` with `{"filters":{"fy":"2025"}}` | 200. 2,265 federal accounts. The largest by budgetary resources: `028-8006` OASI trust fund ($1,434.0B), `020-0550` interest on the public debt ($1,215.6B), `075-0580` payments to the health care trust funds ($808.7B), `075-0512` Medicaid grants ($724.4B). So mandatory accounts and interest *are* covered. |
| `GET /api/v2/agency/075/budgetary_resources/` | 200. HHS FY2026: budgetary resources $3,524.3B, obligations $3,178.5B, outlays $2,954.9B, with obligations by period. FY2027 is still empty. |
| `GET /api/v2/agency/075/program_activity/?fiscal_year=2025` | 200. 305 program activities. The top one is "MEDICAID VENDOR PAYMENTS" ($686.2B obligated, $653.1B gross outlays). |
| `GET /api/v2/agency/075/federal_account/?fiscal_year=2025` | 200. `075-0512` splits into TAS `075-X-0512-000` and `075-075-X-0512-009`, so one federal account holds several TAS. |
| `GET /api/v2/agency/075/object_class/` and `/budget_function/` | 200. Obligations and gross outlays by object class (34 classes) and by function and subfunction. |
| `GET /api/v2/references/submission_periods/` | 200. FY2026 period 12 was due and revealed November 17, 2026, which is 48 days after the fiscal year ended. |
| `GET /api/v2/reporting/agencies/overview/?fiscal_year=2026&fiscal_period=12` | 200. 111 agencies. Of the 100 largest, all had a publication date, and 39 TAS were missing from File A in total. For every large agency, the `gtas_obligation_total` field is almost exactly twice `tas_accounts_total` (HHS: $6,357.0B against $3,178.5B). That looks like a double count in the API field, so it should not be used without checking. |
| `GET /api/v2/references/total_budgetary_resources/?fiscal_year=2026&fiscal_period=12` | 200. $14,143.0B. |
| `GET /api/v2/references/cfda/totals/93.778/` | 204 (no content), so this endpoint gave no Medicaid total. |
| Fiscal Data `mts_table_4` and `mts_table_5`, record date 2026-09-30 | 200. FY2026 total receipts $5,403.3B (individual income $2,845.5B; social insurance $1,811.8B); total outlays $7,395.8B; deficit $1,992.5B. Table 5 has 811 rows by agency and bureau, with HHS net outlays of $2,003.8B. |
| `api.sam.gov/assistance-listings/v1/search` without a key | 404. The API needs a key ([docs](https://open.gsa.gov/api/assistance-listings-api/)). |

## The identifier crosswalk problem

Five identifiers matter. In order from the coarsest to the finest:

- **Treasury Account Symbol (TAS)**, e.g. `075-X-0512-000`. It holds the Treasury agency code, the period of availability (X means no-year), the main account and a sub-account; some TAS also carry an allocation-transfer agency. USASpending and the SF 133 use it.
- **Federal account**, e.g. `075-0512`, which is agency plus main account. USASpending rolls TAS up to it, so one federal account holds many TAS (several years of funds, sub-accounts, transfers).
- **OMB budget account identification code**, e.g. `075-0512-0-1-551`, which adds a transmittal code, a fund type and a subfunction. The Appendix uses it (e.g. "Identification code 075–0395–2–1–551" in the HHS chapter, `hhs_fy2027.pdf`). CBO's `tin` column is the same code. OMB's public database keys accounts by OMB agency, bureau and account codes, and also carries the Treasury agency code.
- **Program activity**, which is a line within an account's Program and Financing schedule. From FY2026 it is identified by PARK. It is many-to-one into an account.
- **Assistance Listing number**, e.g. 93.778 for Medicaid. It is a program as agencies describe it to grantees. It covers financial assistance only.

What I tested (scripts in this session's scratchpad; not committed):

| Link | Result |
| --- | --- |
| CBO `tin` → USASpending federal account (first 8 characters) | 1,218 of 1,539 CBO keys match. They carry 98.8% of CBO's positive FY2026 outlays; the unmatched positive accounts total $108.7B of $9,254.3B. Of the 321 unmatched keys, 187 are offsetting-receipt pseudo-accounts (main account `99xx`, e.g. `020-9990`), which do not exist in USASpending. The rest are mostly new or placeholder accounts, such as defense accounts under `097-07xx` that CBO titles "Reconciliation." |
| CBO `tin` → OMB database (Treasury agency code + account code) | 1,219 of 1,539 keys match. |
| USASpending federal accounts → OMB outlays database | 1,500 of 2,265 match. The unmatched accounts hold $971.6B of $13,100.1B of FY2025 budgetary resources. The largest are accounts the budget nets or treats as negative receipts: "Refunding Internal Revenue Collections" (`020-0903`, $368.9B), the Defense Working Capital Fund (`097-4930`), the Employees' Health Benefits Fund (`024-8440`). |
| One account, several rows | 335 of CBO's 1,539 account keys appear in more than one row; 262 of them are split between discretionary and mandatory. In OMB's outlays database, 888 of 3,388 keys have more than one row (split by subfunction or BEA category). |

**Where it is many-to-many:**
- **Account ↔ program activity.** Each account has many activities. An activity name can recur in other accounts, and names and codes changed with PARK in FY2026.
- **Account ↔ Assistance Listing.** One listing can name several funding accounts, and one account can fund several listings (`accountsIdentificationList` is a list). No public source splits a listing's dollars across its accounts. The only link with dollars is award by award: File C carries the TAS and the award, and File D2 carries the award and the listing. USASpending's own docs warn that not all awards link across files ([Data Sources PDF](https://www.usaspending.gov/data/data-sources-download.pdf)).
- **CBO program baseline ↔ accounts.** A CBO program such as Medicare spans several accounts: benefit trust funds, the general-fund payment account `075-0580`, and offsetting premium receipts. A program baseline's outlays need an explicit allocation to accounts before they can sit beside the account file.
- **CBO category ↔ accounts.** Most accounts sit in one category. The 262 accounts split between discretionary and mandatory need both parts kept.
- **Intragovernmental flows.** Payments such as `075-0580` are outlays of one account and receipts of another. USASpending counts them as gross outlays, which is why its agency totals exceed the budget's net outlays.

**Proposed rule.** Key the ledger on CBO's full `tin` plus the discretionary/mandatory split and CBO's `category`, because that is what reconciles to the baseline. Hold TAS, federal account, PARK and Assistance Listing as attributes in separate link tables, each with an explicit allocation share and its source. A program view is then a weighted sum over account rows, never a separate set of numbers. (The category is needed: without it, `(date, tin, disc_or_mand)` repeats 99 times in the February file; Codex on #533. R24.2 keys on all four.)

## Minimal ledger schema

This matches the brief's "Data and model contract." One row is one source line for one fiscal year and one measure.

| Field | Meaning | Example |
| --- | --- | --- |
| `line_id` | Stable ID for the line | `ACC-075-0512-0-1-551-M` |
| `kind` | `outlay`, `budget_authority`, `obligation`, `receipt`, `offsetting_receipt`, `interest` | `outlay` |
| `account_id` | OMB/CBO account code; blank for receipt sources | `075-0512-0-1-551` |
| `federal_account` | USASpending agency-main account | `075-0512` |
| `revenue_source` | For receipts: CBO or OMB source code | `individual_income` |
| `bea_category` | `discretionary`, `mandatory`, `net_interest`, `receipts` | `mandatory` |
| `function`, `subfunction` | Budget function codes | `550`, `551` |
| `agency`, `bureau` | Names as the source gives them | HHS, CMS |
| `mod_category` | One of the twelve `categories.csv` baseline categories | `out_health_other` |
| `fiscal_year` | Federal fiscal year | 2030 |
| `basis` | `fiscal_year` or `calendar_year` (e.g. Trustees, SOI tax years) | `fiscal_year` |
| `value`, `unit` | Number and unit | 812.4, `USD_billion_nominal` |
| `price_basis` | `nominal` or a real-dollar base | `nominal` |
| `status` | `actual`, `enacted`, `current_law_projection`, `proposed`, `scenario` | `current_law_projection` |
| `legal_status` | What law stands behind it: permanent law, annual appropriation, CR, extrapolation | `permanent_law` |
| `source_id`, `source_vintage` | Library ID or URL, and the vintage | CBO 51142, `2026-02` |
| `sign` | The convention: outlays positive; receipts positive; offsetting receipts negative in outlays | `positive_outlay` |
| `policy_id` | Empty for baseline; the ledger row ID for a change | `HLT-1E` |
| `allocation_share` | For a line split from a many-to-many link | 1.0 |
| `provenance` | Script and commit that wrote the row | `build_ledger.py@<sha>` |
| `residual_flag` | True for a computed "unallocated" row that makes a total reconcile | false |

Rules: actuals and projections never share a `status`. A total that does not reconcile gets an explicit `residual_flag` row, shown next to the total. Detail is never spread silently.

## How it would reconcile to `MOD-budget`'s baseline

The adopted baseline is CBO's February 2026 projection, with FY2026 replaced by preliminary actuals and the tariff adjustments ADJ-T1 and ADJ-T2 (`models/tools/budget/MODEL-CARD.md`). The vintages in use are CBO February 2026 (baseline and account file), CBO June 2026 (account file, for comparison only), OMB's FY2027 Historical Tables (April 2026, actual years only), Treasury's Monthly Statement of the Public Debt for September 30, 2026, CBO's Monthly Budget Review for September 2026 (FY2026 actuals) and the 2026 Trustees reports (`models/data/budget/README.md`; `models/tools/budget/MODEL-CARD.md`).

| Years | Detail source | Ties to | Check today |
| --- | --- | --- | --- |
| FY2026–36 | CBO account file, February 2026 | The baseline's outlay categories and discretionary BA | Exact to $1 million every year against CBO's February categories (`test_data.py`). Against the *adopted* baseline it is exact for FY2027–36 outlays; FY2026 needs the actuals bridge, and receipts need the tariff bridges ADJ-T1 and ADJ-T2 (built as named lines in R24.2) |
| FY2026 (actual) | MTS Tables 4, 5 and 9 | The baseline's FY2026 totals | Receipts $5,403.3B against $5,403.6B; outlays $7,395.8B against $7,396.0B (live MTS call) |
| FY2017–2026 (actual) | USASpending File A/B; SF 133 | Account shares within an agency, not totals | Gross outlays: HHS FY2026 is $2,954.9B on USASpending against $2,003.8B net in MTS. Use for *within-account* splits (program activity, object class) only |
| FY1962–2025 (actual) | OMB public budget database | CBO historical totals | FY2025 outlays $7,011.1B (OMB, sum of all rows) against $7,010.0B (baseline); receipts $5,236.4B against $5,234.6B. Small gaps, needing a named bridge row |
| FY2037–56 | None at account level | CBO long-term category shares of GDP | Accounts would have to be extrapolated within category, or the view stays at category level with a labeled residual |
| Revenue, FY2026–36 | CBO revenue file 51138 | The five baseline receipt categories | Its lines (individual, payroll by trust fund, corporate, customs, excise by tax, Federal Reserve, estate and gift, fees) sum to CBO's total; the baseline folds excise, estate and gift and miscellaneous into `rev_other` |

Bridges that will be needed: the FY2026 actuals and the two tariff adjustments (applied by category, so account rows will need a pro-rata or a residual row); February against June 2026 account vintages (a change of vintage is Espen's decision, question 0c); and the OMB against CBO history gap of up to 0.6% a year in FY2020–25, already noted in the data layer.

## Revenue detail sources

| Source (publisher) | Address | Finest level | Years | Latest vintage | Notes |
| --- | --- | --- | --- | --- | --- |
| OMB receipts database and Historical Tables 2.1–2.5 | [Supplemental materials](https://www.whitehouse.gov/omb/information-resources/budget/supplemental-materials/) (`receipts_fy2027.xlsx`); [Historical tables](https://www.whitehouse.gov/omb/information-resources/budget/historical-tables/) | 259 receipt accounts in seven source categories (e.g. 152 "Misc. Governmental Receipts" rows, 39 excise rows) | Actual FY1962–2025; President's estimates FY2026–31 | FY2027 budget, April 2026 | Estimates are policy. Before FY1982 the receipt rows are not "true" account detail (guide, p. 2). Analytical Perspectives chapter 8 covers governmental receipts ([AP page](https://www.whitehouse.gov/omb/information-resources/budget/analytical-perspectives/)) |
| Treasury MTS receipts | [MTS dataset](https://fiscaldata.treasury.gov/datasets/monthly-treasury-statement/), Table 4 (by source, gross, refunds, net) and Table 9 | Source and trust fund (e.g. FICA and SECA for OASI, DI and HI separately; FUTA; state UI deposits) | Monthly from October 1980 | Through October 2026 | The best monthly cash timing; no projections |
| CBO revenue projections by category | 51138 on the [data page](https://www.cbo.gov/data/budget-economic-data); in `library/intake/2026-11-08/cbo/` | Eight sources; payroll by trust fund; excise by tax (highway, aviation, stock buybacks, tobacco, alcohol); individual income tax base by income type (calendar years); legislation effects | FY2025 actual, FY2026–36 projected | February 2026 | The current-law revenue spine; reconciles to the baseline's receipt categories |
| IRS Statistics of Income | [Individual tables by AGI](https://www.irs.gov/statistics/soi-tax-stats-individual-statistical-tables-by-size-of-adjusted-gross-income) | Income class and tax item, by tax year | Tax years; the latest complete tables are TY2023 | Page updated March 27, 2026 | Tax-year basis, not fiscal-year cash; a two to three year lag. Useful for distribution and to calibrate a change, not to build the baseline |
| JCT tax expenditures (Joint Committee on Taxation) | [JCT tax expenditure publications](https://www.jct.gov/publications/?category_name=Tax%20Expenditures) | Provision | FY2025–29 | JCX-45-25, December 3, 2025 | Analysis, not data. Revenue forgone against JCT's benchmark; not additive and not a revenue stream |
| Treasury tax expenditures (Office of Tax Analysis) | [Treasury tax expenditures page](https://home.treasury.gov/policy-issues/tax-policy/tax-expenditures) | Provision | Ten-year window (years not stated on the page) | FY2027 budget (PDF and XLSX) | Analysis by the executive branch, "relative to current law as of July 1" of the release year; extra scrutiny under `DEC-2026-10-30-01` |

Tax expenditures belong beside the ledger, as a separate table of forgone revenue tied to `policy_id`. They never go into revenue totals (the brief, "Revenue coverage").

## Risks

1. **Gross against net.** USASpending outlays and budgetary resources are gross and include intragovernmental payments. Summed, they overstate spending, by about $950B for HHS alone in FY2026.
2. **Mixed vintages.** The detail must stay on CBO's February 2026 baseline. Mixing in June 2026 accounts, OMB estimates or USASpending without a bridge would give totals that match no baseline.
3. **Policy estimates treated as baseline.** OMB's FY2026–31 numbers are the President's proposals, not current law.
4. **Program activity breaks.** The FY2026 switch to PARK means pre-2026 program series need a crosswalk that may not exist publicly.
5. **False precision below the account.** Program-level projections exist for about 30 programs. For everything else, a program-level future is an assumption (a share of an account carried forward) and must be labeled as one.
6. **Account churn.** CBO's June file added 39 accounts and dropped 6 against February (`models/data/budget/README.md`). New accounts also appear, such as CBO's `097-07xx` "Reconciliation" accounts, which USASpending's FY2025 list does not have. Links need yearly upkeep.
7. **Source access.** cbo.gov, GitHub and jct.gov did not serve this session directly. SAM's API needs a key. The engine's build scripts should read committed copies, not live hosts.
8. **Unexplained API fields.** The `gtas_obligation_total` doubling should be checked before any GTAS-based reconciliation relies on it.

## Options for Espen: the engine's first build

Each option is a first build that later steps can extend. Effort is in rough agent sessions for R24.2 (the reconciled ledger), before the explorer (R24.4).

**A. Budget function × agency × discretionary/mandatory, from CBO's account file plus OMB history.**
- Effort: about 2 sessions. All the data is already in the repository.
- What Espen could see and adjust: every agency and budget function year by year to FY2036, discretionary against mandatory, history back to FY1962. Adjustments would be "raise nondefense discretionary in function 500 by x%," or "cut agency Y."
- Reconciliation risk: low. CBO's file already sums exactly to CBO's February baseline; the adopted baseline adds the FY2026-actuals and tariff bridges.
- Limit: no named programs. Medicaid, SNAP and Pell are visible only as parts of their functions or agencies.

**B. Account level (about 1,700 accounts; see the counts below), with CBO's February 2026 projections as the spine, OMB's database for history, and USASpending for actual detail within accounts.**
- Counts, which differ by what is counted: CBO's February file has 1,979 FY2026 rows (an account can have a discretionary and a mandatory row, or rows in two categories); 1,712 distinct account codes (`tin`: the "about 1,700"); 1,539 distinct federal accounts (agency plus main account, the "CBO keys" in the crosswalk table); and 1,658 account codes outside net interest (the count the data layer compares with June's 1,691).
- Effort: about 4–6 sessions. One for the ledger and link tables, one for FY2017–26 actuals from USASpending and MTS, one or two for reconciliation tests and bridges, and one for review.
- What Espen could see and adjust: any appropriation account (for example "Grants to States for Medicaid," "Head Start," "Tenant-based rental assistance"), its budget authority and outlays to FY2036, and, for past years, what it bought by program activity and object class. Changes could be made to a single account's budget authority, with the outlays following CBO's or the model's spend-out.
- Reconciliation risk: medium. The main traps are offsetting-receipt pseudo-accounts, split accounts, and keeping USASpending's gross numbers out of totals. All of them can be tested.
- Note: the task's framing paired USASpending actuals with *OMB* projections. I recommend CBO projections instead, because OMB's are the President's policy and stop at FY2031.

**C. Program level for a priority subset (about 20–30 programs Project 2050 touches), on top of A or B.**
- Effort: about 3–5 sessions beyond A or B, for the program definitions, account allocations and CBO program baselines, with more as programs are added.
- What Espen could see and adjust: named programs with CBO's own caseload and benefit detail where it exists (Medicaid, Medicare, SNAP, SSI, Pell, child nutrition, TANF, unemployment, the premium tax credit). Each Project 2050 policy would show against the program it changes or replaces.
- Reconciliation risk: high. Program-to-account links are many-to-many, outside CBO's ~30 programs there are no program projections, and Assistance Listing dollars do not split cleanly across accounts.

**Recommendation: B, with C added later for the programs Project 2050 changes most.** B is the finest level that still reconciles exactly to the adopted baseline once the FY2026-actuals and tariff bridges are added as named lines, and it is where appropriations are actually made, so it fits "model appropriations adjustments on a fairly fine-grained level." Program views can then be built as labeled groupings of accounts, without a second set of numbers. A is a quick fallback if Espen wants a working view sooner, and it is a subset of B's work, so nothing is wasted. The choice is Espen's.

## Blocked hosts and tools on 2026-11-30

- `www.cbo.gov`: 403 to direct requests (known; `models/data/budget/README.md`). Read through Firecrawl instead.
- `github.com`: 403 to direct page requests and 503 through Firecrawl, so the CBO repository's README and catalog were not re-read. Git push and fetch to this repository worked.
- `www.jct.gov`: 403 to direct requests; read through Firecrawl.
- `datalab.usaspending.gov`: the proxy refused the connection (502).
- `api.sam.gov`: needs an API key, so no live listing call was made.
- The Fiscal Data FY2026 Combined Statement PDF returned 503; the FY2025 file returned 200.
- Exa search and fetch were out of credits, so Firecrawl, WebFetch and direct calls were used (`DEC-2026-11-12-02`).
