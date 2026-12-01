# Account-level federal budget ledger and explorer

Role: the account-level layer of the federal budget model (`MOD-budget`): a versioned ledger of federal spending by budget account, with recorded history, CBO's current-law projection, named bridges to the adopted baseline and the booked Project 2050 plan, and a page to explore it. Status: first build, step R24.2 (option B of `dossiers/foundations/fair-financing/notes/federal-budget-sources.md`, chosen by Espen on December 1, 2026: "r24 B leading to C"). Ledger version 0.1.0. It changes no adopted input, baseline or booked figure.

**Open the explorer:** `account-explorer.html` in any browser. No server, no external requests. It shows any account, agency, function, type, baseline category or program group from FY2010 to FY2036, in dollars, constant FY2026 dollars or shares of GDP, with the level before 2025 beside today's and the projection, and downloads what it shows as CSV or JSON.

## Files

| File | What it is |
| --- | --- |
| `build_ledger.py` | Writes the ledger, the reconciliation table, the policy layer and the manifest to `models/data/budget/accounts/`. `--check` compares instead; `--audit FILE` reads another copy of the plan's audit (run-all.sh passes this run's) |
| `ledger.py` | The loader: `lines()`, `plan_lines()`, `long_rows()` (the schema's long form), `total()`, `account_key()`, `groups()` |
| `test_ledger.py` | 30 tests: the reconciliations and identities below, the plan's totals, the allocations, the page. Run by `run-all.sh` (step 8h) |
| `fetch_usaspending.py` | Refreshes `usaspending-accounts.csv` from USASpending's API; run by hand |
| `build_explorer.py`, `explorer-template.html` | The page's generator and its template (no figures in the template) |
| `account-explorer.html` | The generated page. Never edit it by hand |
| `insights.py`, `test_insights.py` | Computes every figure in `dossiers/foundations/fair-financing/notes/account-trajectory-insights.md` from the committed ledger and writes its generated blocks (`--write`; `--check`); the test fails if the note is stale. Run by `run-all.sh` (step 8h2) |

Data, in `models/data/budget/accounts/`:

| File | What it holds | Written by |
| --- | --- | --- |
| `ledger.csv` | One row per source line and measure, with the schema's fields and one column per fiscal year, FY2010-2036, in $ millions (to the $1,000) | `build_ledger.py` |
| `policy-layer.csv` | The booked plan, itemized: one row per plan line and account (or "unallocated"), FY2026-2056 | `build_ledger.py` |
| `reconciliation.csv` | Per year and category: lines, bridges, ledger total, the adopted baseline and the difference (zero everywhere) | `build_ledger.py` |
| `manifest.json` | Version, years, line counts and the sha256 of every input | `build_ledger.py` |
| `policy-accounts.csv` | The explicit allocations of plan lines to accounts, each with its basis | by hand |
| `usaspending-accounts.csv` | USASpending's obligations and gross outlays by federal account, FY2017-2026: within-account detail and the latest recorded year, never in a total (gross outlays include intragovernmental payments). Downloaded December 1, 2026 from `https://api.usaspending.gov/api/v2/agency/{code}/federal_account/` | `fetch_usaspending.py` (by hand; the build never calls a live host) |
| `groups.csv` | Program groups: labeled groupings of whole accounts with a share and a basis (the seed for option C) | by hand |

## Sources

| Years | Source | Status in the ledger |
| --- | --- | --- |
| FY2026-2036 | CBO, *Spending Projections, by Budget Account*, February 2026 baseline (publication 51142; `models/data/cbo/budget_spending_detail_annual_fy_2026-02.csv`): budget authority and outlays for 1,979 account lines | `current_law_projection`. Discretionary lines are `baseline_extrapolation` (CBO extends current appropriations; not enacted law); mandatory and interest lines `permanent_law` |
| FY2010-2025 | OMB, public budget database, FY2027 Budget (April 2026): `outlays_fy2027.xlsx` and `budauth_fy2027.xlsx`, committed in `models/data/budget/omb/` as downloaded on December 1, 2026 from `https://www.whitehouse.gov/wp-content/uploads/2026/04/` (sha256 pinned in `build_ledger.py`). Actual years only; OMB's thousands are converted to millions exactly | `actual`. These are recorded amounts, data rather than the administration's estimates; OMB's FY2026-2031 estimate columns (the President's proposals) are left out (`DEC-2026-10-30-01`) |
| Receipts | The adopted baseline's five receipt categories: CBO's history (FY2010-2025) and February projection (FY2026-2036) | Category level only in this build |
| The plan | `legacy/sources/recovery-budget-audit.csv`, case `mixed`: the booked plan as the recovery-budget model reconciles it, line by line, FY2026-2056 | `booked_plan`, legal status `proposed` |

All are US government works or the project's own outputs. USASpending's figures (FY2017-2026, `usaspending-accounts.csv`) are shown on the explorer beside one account at a time and never added to a total: its outlays are gross, counting intragovernmental payments and not net of offsetting collections (R24.1, "Risks"). They are the only FY2026 figures by account until OMB's FY2028 Budget database.

## The key

A CBO line is keyed by its full account code (`tin`, e.g. `075-0512-0-1-551`), discretionary or mandatory, **and CBO's category**. Without the category, 99 keys repeat in the February file (Codex on #533); `test_source_key_needs_cbo_category` checks both counts. OMB lines are keyed by OMB agency, bureau and account code, subfunction, BEA category and on- or off-budget.

The explorer joins history to projection on the **federal account** (Treasury agency code and main account, e.g. `075-0512`) plus the BEA category (discretionary, mandatory, net interest). Offsetting-receipt pseudo-accounts and agency-level receipt rows have no federal account in one source or the other, so they show as separate lines. An account that was renumbered or split shows as a series that stops and another that starts.

## How it reconciles

Every row of `reconciliation.csv` closes to zero against the adopted baseline (`data.adopted_baseline()`), in every category and year FY2010-2036. What makes it close is named, never spread:

| Years | Lines | Bridge lines (`residual_flag` 1) | What the tests require of the bridge |
| --- | --- | --- | --- |
| FY2027-2036 | CBO's accounts | None for outlays | The accounts alone equal each outlay category to $1 million; discretionary budget authority, defense and nondefense, to $2 million |
| FY2026 | CBO's accounts (still February's projection) | `BRIDGE-FY2026-ACTUAL-<category>`: the preliminary actual less CBO's projection, by category, as the baseline scales them | In total, the Monthly Budget Review's $7,395.986B less CBO's $7,448.619B |
| FY2027-2036, receipts | CBO's receipt categories | `BRIDGE-ADJ-T1-REV_CUSTOMS` and `BRIDGE-ADJ-T2-REV_CUSTOMS`: the tariff adjustments, which the baseline carries in `adj_deficit` and the whole-federal report subtracts from receipts | ADJ-T1 sums to -$650B over FY2027-2036; ADJ-T2 is -$36B in FY2027; receipts then equal `whole-federal-budget.csv` |
| FY2010-2025 | OMB's accounts | `BRIDGE-HIST-OMB-CBO-<category>`: CBO's historical category less OMB's accounts as mapped | Total under 0.6% a year; discretionary defense and nondefense under 0.2%; Social Security and net interest under 0.05%; the two health categories offset each other within 0.3% of outlays (before FY2025 CBO's Medicare category holds CHIP and marketplace subsidies, the seam noted in `categories.csv`) |

The identities: outlays less receipts equal the baseline's deficit plus its adjustment column, and outlays less net interest equal primary outlays, every year; a ten-year total is the sum of its years. OMB's account rows add to OMB's own Historical Table 3.2 total within $2 billion.

**The account-to-category map** is exact for CBO's file: Social Security, Medicare (with offsetting receipts in subfunction 571), Medicaid plus CHIP (`075-0515`), the premium tax credit (`020-0949`) and risk-adjustment payments (`075-5733`), defense and nondefense discretionary, net interest, and everything else as other mandatory. For OMB's history it is approximate for mandatory programs, which is what the history bridges measure.

## The policy layer

Each line of the plan's audit becomes one or more rows of `policy-layer.csv`. Where `policy-accounts.csv` names an account, that share of the line sits on the account; the rest of the line stays as one `-UNALLOCATED` row with `residual_flag` 1. Receipt changes stay whole (receipts are at category level). The rows add to the booked plan's primary-outlay and receipt changes in every year FY2026-2056 (`recovery-budget-paths.csv`, case `mixed`) and to `whole-federal-budget.csv`'s plan-minus-current-law.

Seven lines are allocated in this build, each to one account with a stated basis: INC-2 and INC-2B (SNAP), INC-3 (SSI), EDU-3 (child nutrition), HLT-8 (Rural Community Facilities), CRT-20.01 (Legal Services Corporation) and DEM-17.02 (IMLS library grants). Everything else, including the single health plan, the child benefit, Social Security and the settlement items, is a new program, a change spread over several accounts, or a line whose outlay and receipt parts are not split (refundable credits such as INC-1); it stays unallocated and visible. Allocating more is option C's work.

## Program groups (option C's starting point)

`groups.csv` defines a program as a labeled set of (federal account, BEA category, share) rows. A program view is a weighted sum of account lines, never a separate set of numbers. The seed holds eight single-account programs (Medicaid, SNAP, SSI, child nutrition, Head Start's account, Housing Choice Vouchers, LIHEAP, Pell's account). C adds programs that span accounts or share one, with shares from a cited source.

## Not yet in this build

- FY2026 net outlays by account: the accounts carry CBO's projection, with the FY2026 actuals as category bridges. OMB's database adds FY2026 actuals with the FY2028 Budget; meanwhile the explorer shows USASpending's FY2026 obligations and gross outlays per account, as detail.
- Receipts by source below the five categories (CBO's revenue file 51138 is in `library/intake/2026-11-08/cbo/`), and tax expenditures beside them.
- Years after FY2036 by account (CBO projects categories only); program activity and object class (USASpending File B, within-account detail only).
- The June 2026 account vintage: moving the baseline to it is Espen's decision (board question 0c).

## Commands

```bash
python3 models/tools/budget/accounts/build_ledger.py            # rewrite the ledger files
python3 models/tools/budget/accounts/build_explorer.py          # rewrite the page
python3 models/tools/budget/accounts/test_ledger.py             # the tests
bash models/tools/run-all.sh --write                            # everything, as the checks run it
```
