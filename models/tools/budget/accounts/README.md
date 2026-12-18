# Account-level federal budget ledger and explorer

Role: the account-level layer of the federal budget model (`MOD-budget`): a versioned ledger of federal spending by budget account, with recorded history, CBO's current-law projection, named bridges to the adopted baseline and the booked Project 2050 plan, and a page to explore it. Status: step R24.3b (the OMB-to-CBO account crosswalk; outcome ids and the insights note's program groups) on R24.3's first pass (policy-to-account allocations and multi-account program groups) and R24.2's build (option B of `dossiers/foundations/fair-financing/notes/federal-budget-sources.md`, chosen by Espen on December 1, 2026: "r24 B leading to C"). Ledger version 0.3.0. Since R24.5 (December 9, `MOD-budget` 0.27.0) the ledger is the budget model's base layer: the baseline's outlay categories for FY2010-2036 are its sums, held to CBO's category files by a zero-difference gate ([`CONTRACT.md`](CONTRACT.md), part 7). What this layer, the budget model and the scenario app promise each other is [`CONTRACT.md`](CONTRACT.md) (R24.3a, December 5). It changes no adopted input, baseline or booked figure. The review behind the allocations is `dossiers/foundations/fair-financing/notes/account-mapping-review.md`.

**Open the explorer:** `account-explorer.html` in any browser. No server, no external requests. It shows any account, agency, function, type, baseline category or program group (narrowed by outcome) from FY2010 to FY2036, in dollars, constant FY2026 dollars or shares of GDP, with the level before 2025 beside today's and the projection, and downloads what it shows as CSV or JSON.

## Files

| File | What it is |
| --- | --- |
| `build_ledger.py` | Writes the ledger, the reconciliation table, the policy layer and the manifest to `models/data/budget/accounts/`. `--check` compares instead; `--audit FILE` reads another copy of the plan's audit (run-all.sh passes this run's) |
| `ledger.py` | The loader: `lines()`, `plan_lines()`, `long_rows()` (the schema's long form), `total()`, `account_key()`, `groups()`, `crosswalk()`, `unmatched()` |
| `test_ledger.py` | The reconciliations and identities below, the plan's totals line by line and year by year, the allocations and their reasons, the crosswalk, the program groups and their outcomes, the page. Run by `run-all.sh` (step 8h) |
| `CONTRACT.md`, `test_contract.py` | The model-ledger contract (R24.3a) and its tests: the manifest pins the model version, the baseline and the audit; a scenario app scenario's round trip through `run.py` on the booked plan; decade sums; coverage (every booked line placed or listed, every proposed row's mapping file sound). Run by `run-all.sh` (step 8h3a) |
| `stances.py` | The "existing program stance" row type (ledger WS-044, `DEC-2026-12-11-07`): reads `program-stances.csv` and prices each stance from the ledger, FY2030-36 (`--options` prices keep, restore-to-FY2024 and the FY2024 share of GDP for the unstated rows; `--measure out` prices them on outlays, for comparison; `--estimates` prints each option's `goal_cost.py --estimate` line for the stage I sheet, `dossiers/foundations/notes/program-stances-sheet.md`); `test_stances.py` checks it |
| `mapping.py` | Checks a proposed row's mapping file (`*-accounts.csv` beside its memo: accounts, shares, program group, outcome) and prints what a booking PR adds to `policy-accounts.csv` and `groups.csv` (`check`, `promote`; `CONTRACT.md` part 5) |
| `crosswalk_candidates.py` | Drafts one-to-one crosswalk rows by rule and prints those not yet in `crosswalk.csv`; run by hand, never by the build |
| `fetch_usaspending.py` | Refreshes `usaspending-accounts.csv` from USASpending's API; run by hand |
| `build_explorer.py`, `explorer-template.html` | The page's generator and its template (no figures in the template) |
| `account-explorer.html` | The generated page. Never edit it by hand |
| `insights.py`, `test_insights.py` | Computes every figure in `dossiers/foundations/fair-financing/notes/account-trajectory-insights.md` from the committed ledger and writes its generated blocks (`--write`; `--check`); the test fails if the note is stale. Run by `run-all.sh` (step 8h2) |

Data, in `models/data/budget/accounts/`:

| File | What it holds | Written by |
| --- | --- | --- |
| `ledger.csv` | One row per source line and measure, with the schema's fields and one column per fiscal year, FY2010-2036, in $ millions (to the $1,000). `series_account` is the CBO account an OMB history line continues as (blank: its own federal account) | `build_ledger.py` |
| `crosswalk-unmatched.csv` | Accounts of at least $50M that still start in FY2026 or stop after FY2025 once the crosswalk is applied, with their kind (program account, receipt or pseudo-account, net interest) | `build_ledger.py` |
| `policy-layer.csv` | The booked plan, itemized: one row per plan line and account, proposed new account or receipt category, plus one "unallocated" row per line (or per component) left, FY2026-2056 | `build_ledger.py` |
| `reconciliation.csv` | Per year and category: lines, bridges, ledger total, the adopted baseline and the difference (zero everywhere) | `build_ledger.py` |
| `manifest.json` | Version, the `MOD-budget` version it was built against (`model`), the share of the booked plan placed by account in FY2030, FY2035 and FY2040 (`coverage`), years, line counts and the sha256 of every input | `build_ledger.py` |
| `unplaced-lines.csv` | The booked lines placed on no account in any year, each with its class; any other such line fails `test_contract.py`, and a listed line that has been placed must leave the list (`CONTRACT.md` part 5) | by hand |
| `policy-accounts.csv` | The allocations of plan lines: `policy_id`, `kind` (outlay or receipt), `component` (blank for the whole line), `years` (blank for every year), `account_line` (a CBO account line, a proposed new account, a receipt category `REC-...`, or `UNALLOCATED` with the reason), `share`, `basis` | by hand |
| `new-accounts.csv` | Proposed new accounts: new programs with no existing account, and new mandatory parts of accounts CBO projects only as discretionary, each with its agency, function, category and basis | by hand |
| `usaspending-accounts.csv` | USASpending's obligations and gross outlays by federal account, FY2017-2026: within-account detail and the latest recorded year, never in a total (gross outlays include intragovernmental payments). Downloaded December 1, 2026 from `https://api.usaspending.gov/api/v2/agency/{code}/federal_account/` | `fetch_usaspending.py` (by hand; the build never calls a live host) |
| `program-stances.csv` | One row per outcome-bearing program the plan does not replace: `stance_id`, `program`, `selector` (`group:PRG-...` or `acct:<account>:<category>`), `outcome_id`, `stance` (keep, restore, gdp_share, fold_in, redirect or unstated), `base_year`, `into` (the plan program for fold_in and redirect), `plan_row` (the booked row that carries a costly stance), `status` (decided or for_espen), `decision`, `basis`. Costs are not stored: `stances.py` computes them (an absent cost is not zero, so an unstated row says so) | by hand |
| `groups.csv` | Program groups: labeled groupings of accounts (and proposed accounts) with a share, a basis and `outcome_id` (outcomes from `charter/outcomes.md`, `;` between several, blank allowed) | by hand |
| `crosswalk.csv` | The OMB-to-CBO account crosswalk: `omb_account` (an OMB history account key), `cbo_account` (the CBO account it continues as), `share`, `rule` (same-main-account, same-title, merge, split), `basis`, `source` | by hand (drafted with `crosswalk_candidates.py`) |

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

The explorer joins history to projection on the **federal account** (Treasury agency code and main account, e.g. `075-0512`) plus the BEA category (discretionary, mandatory, net interest). Offsetting-receipt pseudo-accounts and agency-level receipt rows have no federal account in one source or the other, so they are keyed by their own codes.

**The crosswalk (R24.3b).** Where the two sources number the same program differently, `crosswalk.csv` joins them: the OMB line keeps its own identifiers and carries the CBO account in `series_account`, which the key uses. Shares of one OMB account add to exactly 1; a row never changes BEA category; a split line's parts add back to it to the $1,000, so totals by year, category and function are unchanged (tested). Rules: the same main account under another Treasury agency code (OMB files most small independent agencies under 095); the same title and agency (receipt lines, staff offices with no Treasury code in OMB's file); merges (VA's compensation and pensions; the defense working capital funds); and NIH's one OMB account split over CBO's institutes by their FY2026 outlays (NIH's total exact, an institute's earlier mix estimated). The method and counts are in `dossiers/foundations/fair-financing/notes/account-mapping-review.md`; what is left is listed in `crosswalk-unmatched.csv`.

## How it reconciles

Every row of `reconciliation.csv` closes to zero against the adopted baseline (`data.adopted_baseline()`), in every category and year FY2010-2036. What makes it close is named, never spread:

| Years | Lines | Bridge lines (`residual_flag` 1) | What the tests require of the bridge |
| --- | --- | --- | --- |
| FY2027-2036 | CBO's accounts | None for outlays | The accounts alone equal each outlay category to $1 million; discretionary budget authority, defense and nondefense, to $2 million |
| FY2026 | CBO's accounts (still February's projection) | `BRIDGE-FY2026-ACTUAL-<category>`: the preliminary actual less CBO's projection, by category, as the baseline scales them | In total, the Monthly Budget Review's $7,395.986B less CBO's $7,448.619B |
| FY2027-2036, receipts | CBO's receipt categories | `BRIDGE-ADJ-T1-REV_CUSTOMS` and `BRIDGE-ADJ-T2-REV_CUSTOMS`: the tariff adjustments, which the baseline carries in `adj_deficit` and the whole-federal report subtracts from receipts | ADJ-T1 sums to -$650B over FY2027-2036; ADJ-T2 is -$36B in FY2027; receipts then equal `whole-federal-budget.csv` |
| FY2010-2025 | OMB's accounts | `BRIDGE-HIST-OMB-CBO-<category>`: CBO's historical category less OMB's accounts as mapped | Total under 0.6% a year; discretionary defense and nondefense under 0.2%; Social Security and net interest under 0.05%; the two health categories offset each other within 0.3% of outlays (before FY2025 CBO's Medicare category holds CHIP and marketplace subsidies, the seam noted in `categories.csv`) |

**And back (R24.5).** The bridges are measured against the data layer's rebuild of CBO's categories (`data.adopted_baseline()`), and `engine/fiscal-data.py` then computes the baseline's outlay categories for FY2010-2036 as the sums of these lines and bridges, stopping if any differs from CBO's category files by more than $0.5 million (`engine/test_ledger_baseline.py`).

The identities: outlays less receipts equal the baseline's deficit plus its adjustment column, and outlays less net interest equal primary outlays, every year; a ten-year total is the sum of its years. OMB's account rows add to OMB's own Historical Table 3.2 total within $2 billion.

**The account-to-category map** is exact for CBO's file: Social Security, Medicare (with offsetting receipts in subfunction 571), Medicaid plus CHIP (`075-0515`), the premium tax credit (`020-0949`) and risk-adjustment payments (`075-5733`), defense and nondefense discretionary, net interest, and everything else as other mandatory. For OMB's history it is approximate for mandatory programs, which is what the history bridges measure.

## The policy layer

Each line of the plan's audit becomes rows of `policy-layer.csv`, as `policy-accounts.csv` says:

- **On an existing account:** a share of the line (or of one of its components) on a CBO account line, with its source: a spec section, a cost section, a decision, or a labeled assumption. New mandatory money for an account CBO projects only as discretionary goes on that account's **proposed mandatory part** (`new-accounts.csv`, `new_mandatory_part`), so a reconciliation booking never turns into discretionary spending by being allocated.
- **On a proposed new account:** a new program with no existing account (the single health plan, the child care guarantee, the leave fund, the state housing revolving funds and others) gets a named placeholder with its agency and function (`new_program`). Current law has nothing on it.
- **Receipt changes** go to the adopted baseline's five receipt categories, from each booked row's category in `fiscal-profiles.csv` (receipts below the five categories are a later step).
- **Components:** a line booked as components (`fiscal-components.csv`: HLT-4, HLT-7, HLT-9, FAM-1, FAM-2, IMM-1, HOU-1) is split year by year on each component's own path from the long-term model's engine (`row_path`); the components must be listed in full and must add to the line. The capacity trims are split on the three lines they trim (`line:CAP-7S*-0.825` and so on). A `years` range limits a row to some years (HLT-11 goes to the plan from FY2035; before that it stays unallocated).
- **Unallocated:** whatever has no sourced home stays unallocated with `residual_flag` 1, one row per line (or per component, so that components of opposite sign never net out of sight), each with its own reason. Nothing is spread silently.

The rows add back to each audit line in every year FY2026-2056 (`test_every_line_adds_back_to_the_audit_line`), so they still add to the booked plan's primary-outlay and receipt changes (`recovery-budget-paths.csv`, case `mixed`) and to `whole-federal-budget.csv`'s plan-minus-current-law.

**Refundable credits.** The booked plan carries several credits as outlays in full (FAM-1, INC-1, INC-4, HLT-1's premium credits, CLI-1). They are allocated to the Treasury account that pays the refundable part (020-0922, 020-0906, 020-0949, 020-0963, 020-0964, or a proposed one), with a note: on CBO's convention, the part of a credit that offsets tax liability is lower receipts. No dossier gives that split, so none is made; moving it would change the plan's outlay and receipt totals, which is a booking question, not an allocation. Nonrefundable credits booked as outlays (HOU-2D, AI-9, LAB-5, EDU-7, HLT-7's worker transition credit) stay unallocated for the same reason.

Coverage (share of the plan's gross pieces, each allocated or unallocated row counted at its absolute value): outlays 5.7% / 1.5% / 1.3% allocated in FY2030 / FY2035 / FY2040 before R24.3, 75.9% / 87.2% / 88.4% after R24.3 and 76.8% / 87.7% / 89.1% after R24.3c (72.8% / 15.4% / 11.7% on existing accounts or their mandatory parts, the rest on proposed new accounts, nearly all of it the single health plan); receipts 0% before, 91.8% / 96.6% / 97.2% after. The largest unallocated piece is the "matched dedicated uses" gross-up, shown on both sides ($102-259B a year); without it outlays are 85.0% / 91.5% / 92.5% allocated and receipts 100%. R24.3c's sources and the reasons for what stays unallocated are in the account-mapping review. From December 5 the rebuild reports coverage itself (`manifest.json`, `coverage`; the explorer's status line and the app's footer): outlays 78.6% / 87.7% / 89.0%, receipts 95.7% / 96.7% / 97.3% (the bookings since R24.3c moved FY2030 up).

## Program groups

`groups.csv` defines a program as a labeled set of (federal account, BEA category, share) rows; a program view is a weighted sum of account lines, never a separate set of numbers. A share below 1 splits an account a program shares with others, and must cite its source (Head Start's 0.83 of Children and Families Services Programs; Pell's 0.913 of Student financial assistance's discretionary part). Each group names the outcomes it bears on in `outcome_id`, and the page's outcome menu narrows the group list. R24.3 added the programs the plan changes most: Medicare (CBO's Medicare category, tested), the National Health Plan's proposed accounts, ACA premium credits, CHIP, the child tax credit and the EITC (outlay parts), housing assistance, child care and early education, K-12 formula funding, student loans, unemployment insurance, SSI, clean energy and immigration, beside R24.2's seed. R24.3b adds WIC, TANF, the Social Services Block Grant, CDC, NIH, NSF, FEMA's Disaster Relief Fund, the Corps' civil works, public broadcasting, the Universal Service Fund, the immigration courts and the nine outcome footprints of the insights note (`PRG-FOOTPRINT-OUT-01` and so on), which `insights.py` reads from here.

## Not yet in this build

- FY2026 net outlays by account: the accounts carry CBO's projection, with the FY2026 actuals as category bridges. OMB's database adds FY2026 actuals with the FY2028 Budget; meanwhile the explorer shows USASpending's FY2026 obligations and gross outlays per account, as detail.
- Receipts by source below the five categories (CBO's revenue file 51138 is in `library/intake/2026-11-08/cbo/`), and tax expenditures beside them; the outlay and receipt split of refundable credits the plan books as outlays.
- The gross presentation of replacements: the single plan is booked net of the Medicare, Medicaid and premium-credit money it replaces, so those accounts carry no plan change from 2035; showing them falling to zero and the plan's account carrying the gross needs the replaced amounts by account (the review's question 1).
- Years after FY2036 by account (CBO projects categories only); program activity and object class (USASpending File B, within-account detail only).
- The June 2026 account vintage: moving the baseline to it is Espen's decision (board question 0c).

## Commands

```bash
python3 models/tools/budget/accounts/build_ledger.py            # rewrite the ledger files
python3 models/tools/budget/accounts/build_explorer.py          # rewrite the page
python3 models/tools/budget/accounts/test_ledger.py             # the tests
python3 models/tools/budget/accounts/test_contract.py           # the contract's tests (builds the engine; P2050_BUILD=build reuses run-all's)
bash models/tools/run-all.sh --write                            # everything, as the checks run it
```
