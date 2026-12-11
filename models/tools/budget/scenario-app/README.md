# Scenario app (R24.4a, version 5)

Role: the scenario app's source and build: a single page where Espen edits federal spending by program group, account or plan line and receipts by tax line (version 3, R24.6), switches on what-if cases, and compares scenarios on the whole federal budget. Status: **first version, an Opus draft** (R24.4a, December 3, 2026) for Fable 2b's critique (`DEC-2026-12-03-11`), with the full-recompute path (R24.4b, December 5) under the model-ledger contract ([`../accounts/CONTRACT.md`](../accounts/CONTRACT.md)). It changes no adopted input, baseline or booked figure, and books nothing. What it does and approximates is in [`scenario-app-v1.md`](../../../../dossiers/foundations/fair-financing/notes/scenario-app-v1.md). **Version 2** (December 6) is described in [`scenario-app-v2.md`](../../../../dossiers/foundations/fair-financing/notes/scenario-app-v2.md). It builds Espen's answers to Fable's review:
- packages (P4, draft, not decided) as levers and ready-made scenarios;
- receipts scaled with a self-paying line;
- fund-paid lines locked until recomputed;
- restores measured from current law;
- every sized register risk as a what-if with backup switches;
- "Copy as JSON";
- the review's small fixes.

**Version 3** (December 9, R24.6) adds editing by tax source: a "Tax lines" tab (current-law receipts by source, from `models/data/budget/receipts/`) and "The plan's taxes" (the booked plan's own tax lines, scaled), on the same additive rules as spending (`DEC-2026-12-04-11`, `DEC-2026-12-06-08`), with JCT's tax expenditures beside receipts and never in totals. It is described in [`scenario-app-v3.md`](../../../../dossiers/foundations/fair-financing/notes/scenario-app-v3.md).

**Version 4** (from December 9; Espen's direction, recorded in #671) works down the ranked list in [`scenario-app-v4-diagnosis.md`](../../../../dossiers/foundations/fair-financing/notes/scenario-app-v4-diagnosis.md). Its first step changes no figure:
- a "Start here" box of plain questions that open the right line with the change filled in, a "Words on this page" fold and jump links;
- the editor moved up, right under the whole budget; the what-if cases shown one line each, details folded;
- "compared with" the booked plan or current law for the cards and the whole-budget table;
- "change the rate by points" on the corporate (21%, a point as CBO's option 64 scores it; the plan's G1 already sets 28%), Social Security (12.4%) and Medicare (2.9%) payroll tax lines;
- plan-line names without their ID in front; the full recompute folded below the saved scenarios; nothing picked when the page opens.

Its second step (0.4.1) adds the trust funds and the offset (diagnosis F1, F6, U6):
- **Social Security's trust funds** under the whole budget: the 75-year balance (one of the five goals; +0.24% of taxable payroll as booked), reserves at the end of 2056 and the year they would run out. The page redoes the funds model's own arithmetic (`engine/funds-model.py`, `run_ss`) on the booked plan's rows (`models/data/recovery-budget.json`, case `mixed`, on `funds-ss-economics.csv`), adding the scenario's change in OASDI income (a Social Security payroll-tax edit, gross) and cost (edits reaching the OASI and DI accounts; the Social Security package line's receipts). After FY2056 a change keeps its FY2056 share of taxable payroll; what-if cases are left out. With no edits it reproduces the booked balance exactly (tested).
- **The income and payroll tax offset**: a payroll, excise or customs edit counts in receipts net of CBO's and JCT's offset (25%); the trust fund keeps the gross.
- **Interest per edit**: the change list splits each edit's FY2056 effect into the change itself and the interest that follows.

Its third step (0.4.2) counts the fund-paid lines (diagnosis F2). The thirteen plan lines a dedicated fund pays for (the health fund's HLT lines and S19; the education fund's EDU-1, EDU-3 and FAM-2), and account or group edits reaching their proposed accounts, are no longer "needs the full model". By default they count in full, because Espen holds both funds' rates (`DEC-2026-12-06-03`: the health contribution on its booked path; `DEC-2026-12-06-04`: the education fund at 1.65 points), so a trim lowers debt in full. As a labeled alternative the reader can let the fund's rule answer, as package P4's memo nets its trims (`p4_data()["net"]`): from the rule's first year the fund's rate answers its share in receipts (29.6% for the health fund from FY2040, G27 A; 61.25% for the education fund from FY2036), carried in the reform as its own revenue row (`kind:id:fund`). S05 and S16, whose payment answers to another booked line, and the health contribution's own tax lines stay locked.

Its fourth step (0.4.3) shows the budget by category (diagnosis F3), in a fold under the whole-budget table: mandatory, discretionary and net interest outlays, and receipts by CBO's five categories, for current law (CBO's categories in `fiscal-baseline.csv`), the booked plan (its lines placed by the accounts and tax lines they reach) and the scenario, for a chosen year. What is not yet placed on an account or a tax line has its own row, so each column adds up exactly to the whole budget (tested).

**Version 5** (December 9, evening) works down round 2 of the same diagnosis (its last section). Its first step (0.5.0) changes no figure:
- every plan line named: the plan's tax lines took names only from the bills' rows of `provisions.csv`, so 40 of 70 showed a bare code (HEC, G1, C38); names now come from every row;
- on a phone, a "Start here" question goes to the filled-in form and a pick goes to the line; the result strip is two lines; the cards sit two to a row; the whole-budget table shows three years;
- every chart is drawn at the width it is shown at, so its text stays legible on a phone; "Zoom to the plan" (on by default) bounds the debt charts by the booked plan, the scenarios and the goal lines, and names current law's FY2056 level where it leaves the chart;
- after "Apply", a line under the form says what the edit did to FY2056 debt;
- the order: result, editor, your changes (the change list, then saving and comparing), then packages and what-ifs; the glossary brought up to date.

Its second step (0.5.1) adds two fidelity items (diagnosis F7, F5), neither of which moves a figure:
- **budget authority for program groups**: a group's chart shows its budget authority (what appropriations provide) beside its outlays, from the discretionary accounts that carry it in the ledger, with those same accounts' outlays where only some members carry it;
- **how people and the economy might respond**, in a box under the result once anything changes, as labeled ranges never added to the figures: people's response to a static payroll or individual income tax edit, about e × τ/(1 − τ) of the change (τ 28%, CBO's effective marginal tax rate on labor income in 2030, SRC-1151; e the earnings elasticity 0.1-0.3, CBO working paper 2012-12, SRC-6169, or the elasticity of taxable income 0.12-0.40, the stack note's range around the project's working 0.25); the corporate rate in points and the plan's own lines already count it, other taxes are left unsized and say so; and the economy's feedback on the scenario's own debt change, the symmetric half of the pre-registered dynamic layer (`models/bookings/fiscal_dynamic.py`, reading A), which the page reproduces year by year (tested).

**Version 6** (December 11, round 3 of the design in [`scenario-app-round3-design.md`](../../../../dossiers/foundations/fair-financing/notes/scenario-app-round3-design.md), `DEC-2026-12-11-13` to `-17`) is built in steps, each moving no figure. Its step 3 (0.6.0) is **one search across everything**: a box above the page, "What do you want to change?", in place of hunting through five tabs (the tabs and their own filters stay).
- **Word edges, not letters inside words**: each typed word must begin a word of the text, so "VAT" finds the VAT and not "Innovation" or "Private Lands", and "child" finds "children". Punctuation separates words ("value-added" is "value added").
- **Levers first, then programs, then accounts.** A lever (from the registry `models/data/budget/scenario-app/levers.csv`, step 1) is found by its name, its parameters' plain names and its `synonyms`, so "VAT", "value-added tax" and "sales tax" find the VAT, and "child tax credit", "CTC" and "AFA" find the child benefit. A lever is listed once however many lines it reaches (the VAT reaches four). Programs are the plan's lines, the plan's taxes, program groups and tax lines, each marked with the lever that moves it; accounts come last. Programs and accounts show their first 25 and say how many more.
- **Bookkeeping folded away**: the presentation lines (`LINE-...`) are not listed on their own; one with a bill shows as that bill's lever (paid leave, the Social Security package, the education fund), and the rest are counted in a note, and stay under "The plan's lines". FAM-1E, HLT-1E and the "FY2029 line" rows are folded into their policy (FAM-1, HLT-1): searching "FAM-1E" shows FAM-1 with "includes FAM-1E". The folds are built in `search_data()` and held in the page's data as `search.fold`.
- **Browse by plan area**: with the box empty, each plan area of the registry (health; families and children; work and pay; housing; education; climate and energy; taxes on top incomes; taxes on everyone; Social Security; then the registry's others) opens to its levers. Defense and the financing settlement have no lever in the first 25, so they are not listed yet.
- **Picking a lever opens it.** Until the lever card (step 2) exists, `openLever()` opens the lever's first moved line in today's editor; step 2 replaces that one function. Picking a program or account opens it in its own tab.
- The matching is `Core.find` and `Core.browse` (CORE block of the template, under Node in the tests); it reads the lists and writes nothing, so no figure moves (tested: the totals are the same before and after a run of searches, and with no edits the page is still the booked plan).

## Files

| File | What it is |
| --- | --- |
| `build_scenario_app.py` | Writes `scenario-app.html` from the template and the committed ledger, whole-budget report, plan audit and fiscal engine. `--check` fails if the page is stale; `--print` lists the what-if cases' effects; `--budget FILE` and `--audit FILE` read a freshly rebuilt whole budget and plan audit (run-all.sh passes its own). It also reads P4's memo and pricing script, the risk register (`risks.csv`, through `risk_register.py`) and `provisions.csv`; all are in the inputs hash |
| `scenario_reform.py` | A saved scenario as a `rows` reform on the booked plan for `run.py` (R24.4b): the page's own arithmetic in Python, one outlay row per edit (and a revenue row where a plan line carries its own receipts), the what-ifs' rows and a package's rows. The rate case and locked edits are listed as not recomputed. `run.py --reform` calls it on a scenario file itself |
| `scenario-template.html` | The page's template (no figures). Its `CORE` script block holds all the arithmetic, so the tests run it under Node |
| `scenario-app.html` | The generated page. Never edit it by hand. Published as a private Claude artifact (link in the note) |
| `levers.py` | Round 3, step 1 (design: [`scenario-app-round3-design.md`](../../../../dossiers/foundations/fair-financing/notes/scenario-app-round3-design.md), part 3): builds and checks the lever registry, `models/data/budget/scenario-app/levers.csv`, the design's first 25 levers (Espen's December 11 answer to its question 3, recorded in #682): twelve policy levers (the VAT's rate and rebate, the surtax's points, the corporate and payroll rates, G11's band and tier, the education fund's rate, the child benefit's amounts, Pell's maximum, SNAP's deduction, paid leave's start, INC-1's upper tier) and thirteen timing levers by plan area that hold every other bill line's first year and ramp. Plan values are read from the files that book them. `--check` fails if the registry is stale, a move is not a booked row, a plan value is off its source, a range misses it, a bill line's start or ramp is missing or doubled, or a change at the plan's values moves anything. `delta()` is a plain reference rule for each response; the page's own arithmetic is step 2. The page does not read the registry yet |
| `test_levers.py` | The registry's tests: it is current and every rule holds; each rule fails when broken; no edits = the booked plan |
| `test_scenario_app.py` | The checks: no edits equal the booked whole budget; the what-if cases reproduce their sources (151.0% and 136.1% in FY2056); the debt rule matches PR #573's rule of thumb; a group edit is stored by account, spread by baseline and the same in both views; shares below 1 count dollars once; edits hold their FY2036 share of GDP; the page is current |

## Decisions it follows

- `DEC-2026-12-01-23`: edit by account and by program group from one shared state, program groups by default; every edit stored by account; a group edit spread over its accounts in proportion to their baseline.
- `DEC-2026-12-01-24`: after FY2036 an edited line holds its FY2036 share of GDP, labeled.
- `DEC-2026-12-02-02`: scenarios stored in the app itself (the artifact's `db` store, collection `scenarios`; owner and editors write), with "copy as structured text".
- `DEC-2026-12-03-01`, `-02`: totals lead with the whole budget and debt against under 100% of GDP by FY2056, with a "cost to the goals" line in FY2056 debt points.
- `DEC-2026-12-03-05`, `-12`: the five what-if cases, labeled as what-ifs, not bookings.
- Espen's answers A-E to Fable's scenario-app review (version 2; `fable-scenario-app-review.md`).
- `DEC-2026-12-01-22`: the contract with the budget model; a scenario returns to the model only as a reform, never as an input.

## The full recompute (R24.4b)

1. In the page, "Copy as a run.py reform" (or take the scenario's document from the app's store).
2. Commit it as `models/data/scenarios/NAME.json` (`run.py` names repository files only) and run `python3 models/tools/budget/run.py --reform models/data/scenarios/NAME.json --out DIR`.
3. Paste `DIR/results.json` into "Load the recompute". The page checks it is the budget model's run of this scenario's rows on the booked plan, marks the scenario recomputed with the model version, and shows the model's debt path beside its own. Saving keeps the mark; changing an edit removes it.

For spending edits the recompute and the page agree to rounding (the same rule on the same booked path; `test_contract.py` holds them within $0.01B a year). The recompute does not yet move the trust funds or the settlement's responses, and it leaves out the rate what-if (`CONTRACT.md`, part 3).

**Version 6, step 4 of round 3** (0.6.1, December 11) adds program groups by appropriation title, built from the ledger's own account names (`TITLE_AGENCIES` in `build_scenario_app.py`; ids `TT-...`). For defense (the Department of Defense--Military Programs): military personnel, operation and maintenance, procurement, research, development, test and evaluation, and military construction and family housing. For the VA: medical care, construction, and compensation, pensions and readjustment benefits. Each group's `basis` says how it was built; its members are spending accounts only (offsetting receipts and interest left out, as the function groups do); within an agency the first matching title wins, so titles never overlap. `meta.title_coverage` gives the share of each agency's FY2026 outlays the titles cover (defense about 89%, the VA about 85%) and what is left over (for example defense health, retiree-health contributions and the Guard and Reserve equipment account). HHS discretionary is not built: its accounts are institute and program names (NIH, CDC, HRSA), not appropriation titles, so they do not sort cleanly. "Cut defense procurement 10%" is one percent-of-path edit on the group; no booked figure moves.

## Commands

```bash
python3 models/tools/budget/scenario-app/build_scenario_app.py          # rebuild the page after the ledger changes
python3 models/tools/budget/scenario-app/test_scenario_app.py           # the checks (needs Node.js)
python3 models/tools/budget/scenario-app/scenario_reform.py SCENARIO.json # a saved scenario as a run.py reform
python3 models/tools/budget/scenario-app/levers.py --check             # the lever registry (round 3, step 1)
```

After a rebuild, republish the page to the same artifact so its link and saved scenarios stay.
