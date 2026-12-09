# Should the budget model and the account explorer become one?

Role: a design note answering Espen's question of December 1, 2026: "Is there a world where we should evolve the budget model into something unified with the approps account explorer model? Or at least have a workflow and level of interoperability?" It also specifies the scenario app Espen asked for ("a version of the explorer as an app (maybe an artifact in Claude) that I can edit spending levels over time and plot different combinations as scenarios") and a phased build plan for R24.3 onward. Status: design note for R24, December 1, 2026; options and a recommendation, **the choice is Espen's**. It changes no model number, input or booked figure.

## The short answer

Yes to a workflow and a contract now; yes to making the account ledger the budget model's detailed base later; no to merging everything into one engine. The account ledger already reconciles to the budget model to the dollar, so the two are one model in their numbers and two in their code. The cheap, safe step is to write down and test what each side promises the other (option A). The useful step after that is to let the budget model read its baseline from the account ledger (option B), so a change made at account level reaches deficits, interest and debt through the engine that already computes them. Rewriting the engine around accounts (option C) would cost the most and risk the decided figures for little gain.

## 1. What exists today

| Piece | Files | What it does | Level of detail |
| --- | --- | --- | --- |
| Baseline and data layer | `models/tools/budget/engine/fiscal-data.py`, `models/data/fiscal-baseline.csv`, `models/tools/budget/data.py`, `models/data/budget/categories.csv` | CBO's February 2026 projection with the FY2026 actuals and the tariff adjustments (ADJ-T1, ADJ-T2): the **adopted baseline**. `data.py` is the one place nominal figures become real dollars or shares of GDP | Five receipt and seven outlay categories, FY1962-2056 |
| Agenda ledger | `models/data/inputs/ledger-*.csv`, `fiscal-years.csv`, `fiscal-profiles.csv`, `fiscal-fy2029.csv` (adopted inputs, tier 3); `engine/ledger-build.py` | Every plan row's ten-year cost and yearly profile | One row per policy |
| Fiscal engine (`MOD-budget`) | `engine/fiscal-model.py`, `run.py`, `reforms/` | Plan rows as yearly changes to the baseline; interest on added debt (`marginal_rate`, `debt_roll`: CBO's rates on new borrowing, half a year on the year's own flow); scenarios; the D4 tests | Rows and categories, FY2026-2056 |
| Dedicated funds | `engine/funds-model.py`, `models/data/inputs/funds-*.csv` | Social Security, Medicare HI, paid leave, the carbon channel, on 75 years | Trust funds |
| Recovery budget | `models/tools/recovery-budget/model.py` | The booked plan (case `mixed`): the ledger with stage G's settlement, education and leave funds, capacity accounts; writes the audit (`legacy/sources/recovery-budget-audit.csv`) and paths (`models/data/recovery-budget-paths.csv`) | Plan lines, FY2026-2056 |
| Whole-federal report | `models/tools/whole_federal_report.py`, `models/data/whole-federal-budget.csv` | Current law, the booked plan and the change, interest included; reporting only, never rescoring | Totals |
| Account ledger (R24.2) | `models/tools/budget/accounts/`, `models/data/budget/accounts/` | About 10,000 source lines: OMB actuals FY2010-25 and CBO's account projection FY2026-36, named bridges to the adopted baseline, and the booked plan itemized onto accounts (`policy-layer.csv`, from the recovery audit); the explorer page | Account x BEA category, FY2010-2036 |
| Fiscal viewer | `models/tools/budget/viewer/` | The plan's fiscal path, with every assumption a click away | Totals |

**How they connect now.** Data flows one way: CBO files → adopted baseline → engine and recovery budget → audit → account ledger → explorer. The account ledger *reads* the engine's outputs and checks itself against them (`test_ledger.py`: the accounts plus named bridges equal every baseline category every year; the itemized plan adds to the booked plan's primary outlays and receipts every year FY2026-2056; outlays less receipts equal the baseline's deficit). Nothing flows back: an account-level change can be displayed, but it cannot reach interest, debt or the D4 tests. The explorer's "with the plan" line adds the engine's interest change as a named line, so it shows the whole plan, but a user's edit would not move interest.

**Gaps the contract has to close** (from the R24.2 build and [the account trajectory note](account-trajectory-insights.md)):
- Accounts stop at FY2036 (CBO projects categories, not accounts, after that); the engine runs to FY2056.
- FY2026 by account is still CBO's projection; the actuals are category bridges.
- Before R24.3b, 212 accounts of at least $50M appeared only from FY2026 and 340 stopped after FY2025, mostly renumbering between OMB and CBO. The account crosswalk (`models/data/budget/accounts/crosswalk.csv`, R24.3b) now joins 168 OMB accounts to their CBO accounts (renumbered agency codes, renamed receipt lines, VA's compensation and pensions, the defense working capital funds, and NIH's one OMB account split over CBO's institutes), each row with a share, a basis and its sources, and moves no money between years or categories (tested). What it leaves, mostly receipt and interest lines that net within their category and real starts and stops such as the 2025 law's new accounts, is listed in `crosswalk-unmatched.csv` (the insights note, section 7, gives the counts).
- Only seven plan lines are allocated to accounts; everything else is one "unallocated" row per line.
- Receipts are at category level; tax expenditures are absent. (Closed by R24.6's receipts layer, `models/data/budget/receipts/`.)
- The account layer is outside `MOD-budget`'s versioned code hash (its results headers hash the engine and `run.py`, not `accounts/`), so a change there is not a version event. (Closed by R24.5: `run.py` hashes `ledger.csv`.)

## 2. The options

### A. Keep them separate, with an interoperability contract and tests

The budget model stays the only place deficits, interest, debt and the D4 tests are computed. The account ledger stays a reconciled, read-only detail layer. A written contract says what each side guarantees, and tests enforce it. A scenario made at account level is exported as a `rows` reform (the format `run.py` already takes: yearly outlay or revenue changes in $B) and run through the engine for a full recompute.

- **Effort:** low; about 2 sessions (contract and tests; scenario export and round trip).
- **Risk:** low. No booked number moves. The risk is drift between two code bases, which the tests catch.
- **Tests that enforce consistency:** the existing reconciliation tests; plus (1) a manifest pin: the account ledger records the `MOD-budget` version and the sha256 of `fiscal-baseline.csv` and the recovery audit it was built from, and fails when they move without a rebuild; (2) a round trip: a scenario exported from the app and run with `run.py --reform` gives the same primary path the app summed, and the engine's interest; (3) a decade check: the app's ten-year totals equal the sum of its years and the engine's; (4) a reference-scenario check that the app's illustrative interest stays within a stated tolerance of the engine's on three fixed scenarios.
- **Decision routes (tier 3):** unchanged. The app writes scenarios, never `models/data/inputs/`. The booked plan reaches the app only through `policy-layer.csv`, which is generated from the recovery audit. A scenario becomes a commitment only by the usual route: a decision memo, a `DEC-` entry, and a tier-3 booking PR that adds rows to the adopted inputs.

### B. The account ledger becomes the detailed base layer; the aggregate engine keeps interest, debt, GDP and trust funds

The baseline's outlay categories for FY2010-2036 are *computed* from the account ledger (accounts plus the named bridges), instead of read from CBO's category file; after FY2036 the engine's long-term extension continues as now. Plan lines get account allocations, so the booked plan is a set of account changes whose category sums the engine consumes. Interest, debt, GDP, the trust funds and the D4 tests stay in the aggregate engine, which is where they belong: they depend on totals, not accounts.

- **Effort:** medium; about 4-6 sessions after A (the crosswalk, the baseline switch with a zero-difference proof, allocations for the main plan lines, the version bump and card).
- **Risk:** medium, contained by a zero-difference gate: the switch must reproduce every category and every booked result exactly before anything else changes. Real risks: the FY2026 actuals and tariff bridges become part of the base layer and must stay named; a baseline vintage change (CBO's June 2026 file, board question 0c) would then move hundreds of lines at once, which is correct but harder to review; and the build gets slower and the data larger.
- **Tests that enforce consistency:** everything in A; plus (1) the zero-difference gate: `MOD-budget` results before and after the switch are identical (the benchmarks and `test_run.py` unchanged); (2) the category identity runs inside the engine's own tests, not only the ledger's; (3) every plan line is either allocated with shares summing to one or carries an explicit residual row, and the residual's share of the plan is reported and trended down.
- **Decision routes (tier 3):** preserved, with one clarification to write down. The *baseline* remains CBO's data plus named bridges; choosing its vintage stays Espen's decision, as now. Account *allocations* of booked plan lines (`policy-accounts.csv`) stay tier 1 because they move money between accounts inside a line, never the line's total; the test proves it. A change that alters a line's total, or adds a row, is still a tier-3 input change.

### C. Full unification into one engine

One engine computes everything at account level, FY2010-2056: accounts extended beyond FY2036 by rule, plan rows defined as account changes, interest and debt computed from account sums, trust funds as accounts.

- **Effort:** high; about 10-15 sessions, plus a full re-review of the booked plan.
- **Risk:** high. Every booked figure, the settlement and the D4 tests would be rebuilt; differences would have to be explained one by one; and most new programs (the single health plan, the child benefit, the new funds) have no existing account, so "account level" would be invented for them. Accounts after FY2036 would be extrapolations by rule, which is precision the sources do not have (`federal-budget-integration.md`: "rather than inventing precision below the available data").
- **Tests that enforce consistency:** a full regression of every booked result against the current engine, every year to FY2056, plus all of B's.
- **Decision routes (tier 3):** at risk. Adopted inputs and analysis code would share files, so the merge gate's path rules (`.github/merge-policy.json`, itself a tier-3 file) would need rewriting to keep account edits from becoming booked changes by accident.

### Side by side

| | A. Contract | B. Account base layer | C. One engine |
| --- | --- | --- | --- |
| Sessions | about 2 | about 4-6 after A | about 10-15 |
| Risk to booked figures | none | none if the zero-difference gate passes | high |
| Account edits reach interest and debt | by export and a run of `run.py` | yes, inside the model | yes |
| Years by account | FY2010-2036 | FY2010-2036, categories after | FY2010-2056 (extrapolated) |
| Tier-3 routes | unchanged | unchanged, one rule written down | need new gate rules |
| What it unblocks | the scenario app; item 7 options at account level | program-level plan accounting; a single source for the baseline | little beyond B |

## 3. Recommendation

**A now, B as the destination, not C.** A is needed under any choice (the contract and the round trip are B's first steps too), and it is enough to build the scenario app and price item 7's candidates through the engine. B is worth doing once the crosswalk and the main allocations exist, because it makes the account ledger the one place the baseline lives and lets plan accounting reach program level without a second set of numbers. C adds account detail where the sources have none and puts every decided figure at risk. **The choice is Espen's** (question 1 below).

## 4. The scenario app

What Espen asked for: edit spending levels over time, by account or program, save combinations as scenarios and plot them. The brief's rules apply (`federal-budget-integration.md`, "Interface and acceptance"): scenarios are labeled working alternatives, never the adopted plan; a fully recomputed scenario is kept distinct from an illustrative sum; exports agree with every view.

### What it does

1. **Pick a line**: any account, bureau, agency, function, program group or outcome footprint (the explorer's existing selectors, plus outcome groups once they exist).
2. **Edit its trajectory, FY2027-2036**, four ways: type a year's value; set a growth rule (flat nominal, inflation, GDP share held, a percent a year); restore to a reference year's level (FY2019 or FY2024, real or as a share of GDP); or scale the line by a percent from a start year. Edits are stored as rules, not only as numbers, so a rule stays readable ("SNAP held at its FY2024 share of GDP from FY2029").
3. **Combine edits into a named scenario** with a short description; keep several; compare up to four on one chart and in one table (current law, booked plan, each scenario, and each one's change).
4. **See the totals at once**: primary outlays, the deficit, interest and debt, in dollars, FY2026 dollars or share of GDP, every year and over a chosen ten-year window, with the plan-wide totals beside the selected line.
5. **Export**: the scenario as JSON (its rules, the resulting yearly changes, the ledger version and baseline hash it was made on), the displayed table as CSV, and a `rows` reform file for `run.py`.

### Illustrative sum against full recompute

- **Illustrative (in the page).** The change in primary outlays is the sum of the edits. Interest is estimated with the engine's own rule and rates: the page carries the engine's yearly marginal rates (`marginal_rate`) and applies `debt_roll`'s formula to the scenario's primary change, which is exact for the engine's treatment of a new row but leaves out the settlement's interactions, receipts offsets and trust-fund effects. The page labels every such figure "illustrative" and shows the reference-scenario tolerance from test A(4).
- **Full recompute (outside the page).** The exported `rows` reform runs through `run.py --reform` (or, for a change to the booked plan's own lines, through the recovery budget's case), which applies the engine's interest, the D4 tests and the dedicated funds. The result is a `results.json` on the toolkit's schema; the page can load it back and then marks the scenario "recomputed", with the model version and run date. Only recomputed figures go into a memo.
- After FY2036 the page holds each edited line at its FY2036 share of GDP, labeled as an assumption; the recompute uses the engine's long-term extension.

### Delivering it as a Claude artifact

- **Form:** one self-contained HTML page with the data embedded as JSON, the same way `account-explorer.html` is built from `explorer-template.html` today: generated by a script, never edited by hand, no external requests (or only pinned chart libraries from an approved CDN).
- **Size:** the current explorer, with every account's outlays, budget authority and plan arrays for FY2010-2036, is about 1.8 MB. A published artifact page may be up to 16 MB, so there is room for the engine's rate table, program groups, footprints and the USASpending detail. If it ever grows past that, the page can drop budget authority before FY2017 or load account detail as a separate data file of the same artifact.
- **Where scenarios are saved.** Three layers, each labeled on the page:
  - **The browser (local storage)**: automatic, per viewer and per device, convenient for drafts. It can be empty in a private window or after clearing site data, so the page works without it and never treats it as the record.
  - **Downloadable JSON**: the durable record. Download, keep, re-open with "Load scenario", or commit to the repository under a scenarios folder when a scenario should be cited.
  - **The artifact's own stored data (optional)**: claude.ai artifacts can be given a runtime capability that keeps state across devices and viewers. That would let Espen's named scenarios follow them between machines. It is worth deciding when the app is built (question 3), because shared, durable state is a different promise from a private draft.
- **Claude in the loop.** Espen can ask Claude to run a saved scenario's full recompute: the exported JSON is the hand-off, and the result loads back as above.
- **Publishing.** The artifact starts private; sharing it is Espen's decision, and the page carries the "analysis, not an official score" line every model output carries.

### What the app never does

It never edits `models/data/inputs/`, never relabels a scenario as the plan, never sums an illustrative and a recomputed figure in one total, and never spreads an unallocated plan line over accounts.

## 5. Build plan

Session estimates are for one standard working session each, at the tier shown; each step ends with a reviewer's pass.

| Step | Deliverable | Sessions | Tier | Depends on |
| --- | --- | --- | --- | --- |
| **R24.3a** | The interoperability contract (a short `CONTRACT.md` in `models/tools/budget/accounts/`) and its tests: manifest pins, the round trip of a `rows` reform, decade sums. Option A's core. **Built** December 5 (`CONTRACT.md`, `test_contract.py`, run-all step 8h3a; the manifest pins `MOD-budget`'s version). On Espen's December 5 request it also holds coverage: every priced row, booked or proposed, names its accounts, group and outcome (`mapping.py` checks a proposed row's mapping file), and the rebuild reports the share of the plan placed by account | 1 | Most capable | none |
| **R24.3b** | The account crosswalk (OMB history account to CBO projection account, with shares), so lines run unbroken through FY2025; program groups for the outcome footprints and the programs in the insights note; an `outcome_id` column. **Built** (`crosswalk.csv`, `crosswalk-unmatched.csv`, `groups.csv`'s `outcome_id`; the explorer filters groups by outcome) | 1-2 | Standard, checked by Most capable | none |
| **R24.3c** | Policy-to-account allocations for the next tranche of plan lines, starting with R22's FY2029 bridge (APP-29) and the secure floor; the "existing program stance" rows if Espen wants them (insights note, question 2) | 1-2 | Most capable | R24.3b |
| **R24.4a** | The scenario app, first version: editable trajectories by rule, named scenarios in local storage and JSON, comparison charts and tables, the illustrative interest, CSV/JSON/reform exports; browser check at phone and desktop widths | 2 | Most capable (design), Standard (build) | R24.3a |
| **R24.4b** | The full-recompute path: `run.py` reads an app scenario (or its `rows` export), and the app loads the results back and marks the scenario recomputed. **Built** December 5 (`MOD-budget` 0.17.0: a `rows` reform on the booked plan; `scenario-app/scenario_reform.py`; the page's "Load the recompute"). It agrees with the page's arithmetic to rounding for spending edits and does not yet move the trust funds (`CONTRACT.md` part 3) | 1 | Standard | R24.4a |
| **R24.4c** | Publish as a private Claude artifact, after Espen's go-ahead; decide where scenarios are stored (question 3) | 0.5 | Standard | R24.4a |
| **R24.5** (option B, chosen: `DEC-2026-12-01-22`) | The baseline's FY2010-2036 categories computed from the account ledger; the zero-difference gate; the version bump and model card; the CHANGELOG entry. **Built** December 9 (`MOD-budget` 0.27.0: `engine/fiscal-data.py`'s `from_ledger()` sums the ledger into the seven outlay categories and stops on any difference over $0.5 million from CBO's category files; `engine/test_ledger_baseline.py`, run-all step 5c; `CONTRACT.md` part 7; `run.py` hashes the ledger). Nothing moved: the baseline file is byte for byte the same. Receipts stay at category level (R24.6). Routing the scenario app's "needs the full model" lines through the funds is the next step | 2-3 | Most capable | R24.3a-c |
| **R24.6** | Receipts by source below the five categories (CBO's file 51138) and a tax expenditure layer beside them, never in totals; the item 7 tax candidates priced. **Data layer built** December 9 (`models/data/budget/receipts/`: 17 lines that add up exactly to the five categories FY2026-2056, JCT's 181 tax expenditures beside them, item 7's four tax candidates priced or closed); the scenario app's editing by tax source built December 9 too (app version 3, [`scenario-app-v3.md`](scenario-app-v3.md)) | 2 | Most capable | R24.3a |
| **R24.7** | Review, coverage audit and release assessment (the brief's R24.5) | 1-2 | Most capable (a separate reviewer) | the above |

The first three steps (R24.3a-c, about 3-5 sessions) serve every option, and the app can start after R24.3a. Item 7's deficit work can use the app's illustrative sums to explore and the recompute path to price.

## Questions for Espen

1. **Unification.** (A) a contract only, (B) A now and the account ledger as the model's base layer later (recommended), or (C) one engine?
2. **The app's first version.** Edit by account, by program group, or both? The recommendation is both, with program groups as the default view.
3. **Where scenarios live.** Your browser plus downloadable files only, or also stored in the artifact so they follow you between devices?
4. **Years after FY2036.** In the app, should an edited line hold its FY2036 share of GDP (recommended, labeled) or end at FY2036 until the recompute?
