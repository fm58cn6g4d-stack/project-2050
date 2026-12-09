# The scenario app: what to improve next (version 4 diagnosis)

Role: a ranked list of what makes the scenario app confusing, slow or misleading for Espen, and where it departs from how the real federal budget works, with what to change and why. It is the work list for versions 4 and 5 (Espen's direction of December 9, whose decision entry is in #671; `DEC-2026-12-09-07`). Status: **diagnosis, December 9, 2026**, on main at `86503d5` (app version 3, after #670); **round 2 re-run the same evening on main at `a375421` (app version 0.4.3, after #672-#675)**, in its own section at the end. It books nothing and changes no code, input or figure. Earlier notes: [`scenario-app-v1.md`](scenario-app-v1.md), [`scenario-app-v2.md`](scenario-app-v2.md), [`scenario-app-v3.md`](scenario-app-v3.md); Fable's review: [`../../notes/fable-scenario-app-review.md`](../../notes/fable-scenario-app-review.md).

Espen, December 9: "Make the scenario app more intuitive and user friendly while continuing to improve fidelity to real U.S. financial and federal budget systems."

## How it was checked

- Opened the committed page in Chromium at 1280 pixels wide and on a phone (iPhone 13, 390 pixels), from the file, so the browser's storage stood in for the app's own store.
- Tried four tasks Espen would try, timing each step:
  1. "What if we raise the corporate rate 3 points from 2030?"
  2. "Cut defense 5% and see 2056 debt."
  3. "Compare the plan to current law."
  4. "Save and reload a scenario."
- Read the page's arithmetic (`scenario-template.html`, the `CORE` block), the builder, the funds model (`engine/funds-model.py`), the booked plan's trust-fund paths (`models/data/recovery-budget.json`, case `mixed`) and the health fund's rule (`models/data/inputs/settlement.json`).

## What works

- **It is fast.** Every edit redraws the page in under 0.1 seconds; the page opens in about 2 seconds.
- **No errors.** Nothing failed in the console; on a phone nothing scrolls sideways.
- **The arithmetic is the engine's.** With no edits the page is the booked plan (FY2056 debt 96.64%, FY2040 110.38%, FY2050 101.71%).
- **Saving and reloading work.** A saved scenario reopens with the same FY2056 debt (87.5% for the test scenario).
- **The result stays in view.** The strip at the top keeps FY2056 debt and the last change's effect on screen while editing.

## What the four tasks showed

1. **The corporate rate.** Possible, but only by arithmetic Espen should not have to do. The "Tax lines" tab offers "change by a percent", not "change the rate". A 3-point rise from 21% is +14.3% of receipts if receipts scale with the rate; CBO scores a point at about $15.7B in FY2034 (option 64, conventional, with people's response), which is 2.9% of FY2034 receipts a point, so 3 points is about +8.7%. The page also does not say that the plan already takes the rate to 28% (settlement row G1), so the edit is 28% to 31%, not 21% to 24%.
2. **Defense.** Easy: search "defense", type −5, apply. FY2056 debt falls 3.8 points.
   - The result arrives in the strip, but the editor is about 1,800 pixels below the whole-budget panel on a desktop and 9,000 on a phone.
   - Nothing says how much of the 3.8 points is interest saved.
3. **The plan against current law.** Not possible directly. The debt chart draws current law, but every table compares with the booked plan only, so "what does the plan change?" has no answer on the page.
4. **Saving.** Works. The save button sits among six other buttons, with a developer workflow ("Copy as a run.py reform", "Paste results.json") between it and the saved list.

## Usability, ranked (impact for Espen against effort)

| # | Problem | Change | Impact | Effort |
| --- | --- | --- | --- | --- |
| U1 | **The what-if cases bury the editor.** The section is about 2,300 pixels tall on a desktop and 5,600 on a phone, sits between the result and the editor, and each card repeats risk-register text, decision IDs and source strings. Long unbroken strings ("anchors:2030;2040=…") spill out of their cards and overlap the next one. | Show each case as one line: its switch, its name and its effect on FY2056 debt alone. Put the description, source, risk and backup in a "Details" fold. Let long strings wrap. | High | Low |
| U2 | **No way to change a tax rate.** The common question ("raise the corporate rate 3 points") needs a percentage worked out by hand, and the page does not say what rate the plan already sets. | Add "Change the rate by points" to the lines with one main statutory rate: corporate income (21%; a point as CBO's option 64 scores it), Social Security payroll (12.4%) and Medicare payroll (2.9%), each with its basis shown. Say that the plan takes the corporate rate to 28%. | High | Low |
| U3 | **The first screen does not say what to do.** The opening paragraph lists features in project words; the eyebrow still says "v2"; a reader has to scroll to discover the editor. | A "Start here" box with plain one-click questions that open the editor at the right line with the form filled in: raise the corporate rate, cut defense, restore a program to its 2024 level, compare with current law. A short line of jump links to the page's sections. | High | Low |
| U4 | **"Compared with what?" has one answer.** Tables and cards compare only with the booked plan. | A "Compare with" switch: the booked plan (default) or current law, for the whole-budget table and the cards. | High | Low |
| U5 | **The developer workflow sits in the middle of the scenario panel.** "Full recompute", "Copy as a run.py reform" and the results box come before the change list and the saved list. | Move the recompute into a closed "For Claude: the full recompute" fold below the saved list, keeping every function. | Medium | Low |
| U6 | **The change list does not say where a cost comes from.** "−3.8 pts" for defense is part spending, part interest saved. | Show each edit's FY2056 effect split into its own change and the interest that follows from it. | Medium | Low |
| U7 | **Plan-line names are cut off and carry internal IDs.** "HLT-7: Health VII: Medicare for All Act of 2029, the single plan…", "LINE-MATCHED-DEDICATED-USES-GROSS-PRESENTATIO". | Full plain names, the ID as a small tag. | Medium | Low |
| U8 | **The default selection is confusing.** The program list opens on Medicaid and Medicare, each with a red "replaced by the national health plan" note, and NIH open on the right. | Open with nothing picked and the "Start here" questions instead. | Medium | Low |
| U9 | **Project words are unexplained**: "booked plan", "plan line", "what-if", "footprints", "locked", "recompute". | A short "Words on this page" fold beside "Start here". | Medium | Low |
| U10 | **The debt chart's scale is set by current law's 180%**, so a 2-point scenario change is a hair's width, and the chart is about 440 pixels tall on a desktop. | A "zoom to the plan" switch (80-120%) and a shorter chart. | Medium | Low |
| U11 | **Packages and what-ifs come before the editor**, though most tasks start with an edit. | Order: result, then the editor, then packages and what-ifs (with jump links, U3, the order matters less). | Medium | Medium |

## Fidelity to the real federal budget, ranked

| # | Gap | Change | Impact | Effort |
| --- | --- | --- | --- | --- |
| F1 | **Trust funds (open from R24.6).** A change to Social Security or Medicare payroll taxes, or to their spending, moves unified deficits and debt (correct) but not the trust funds. The page never shows Social Security's reserves, its 75-year balance (one of the five goals the merge gate watches; +0.24% of taxable payroll as booked) or whether reserves run out. | Route those edits to the trust funds with the funds model's own arithmetic: the booked plan's OASDI income and cost rates, reserves and Trustees economics (committed in `recovery-budget.json` and `funds-ss-economics.csv`). Show the change in the 75-year balance, the reserve path and the depletion year, and whether the test still passes. Say that when reserves run out the law pays only what comes in, while the page, like CBO, keeps paying scheduled benefits. Medicare HI folds into the plan's health fund in January 2035, so a Medicare payroll change goes to HI before then and to the health fund after (F2). | High | Medium |
| F2 | **"Needs the full model" lines.** Fifteen spending lines are locked: thirteen (HLT-7, HLT-9, FAM-2, EDU-1 and others, the plan's largest) because a dedicated fund pays for them, two (S05, S16) because another booked line answers them. The package panel already prices trims to the same lines with the funds' own rules: the health fund's contribution pays 29.6% of its spending from FY2040 (G27 A), so 70.4% of a change reaches the general fund; the education fund passes 38.75% from FY2036; paid leave 12.5%. | Apply the same rule to edits of those lines, with a "hold the fund's rate" switch as in the package panel. Count them in the totals, labeled "with the fund's rule", and keep the health contribution's own tax lines (HCU, S06, S03, S18) locked, explaining in plain words what the fund's rule would do. | High | Low-medium |
| F3 | **The budget's structure is hidden.** The page shows outlays, receipts and net interest only. Real budgets are read by mandatory, discretionary and net interest outlays, and receipts by source (CBO's categories; OMB's functions). | A "By category" table: mandatory, discretionary and net interest; receipts by CBO's five categories; current law, the booked plan where its lines are classified, and the scenario's change. Every account already carries mandatory or discretionary, and every tax line its category. | Medium | Medium |
| F4 | **How interest responds to deficits is invisible.** The page uses the engine's rate on new borrowing correctly, but shows interest only inside totals. | Show the interest that follows from the scenario (U6), and in the whole-budget table, net interest's change split into the effect of new borrowing and of a rate what-if. | Medium | Low |
| F5 | **Responses are not shown.** A tax change is static: people and the economy do not respond (labeled). | Beside a tax edit, a labeled range for people's response and the economy's feedback from CBO's and JCT's published conventions. The range is shown, never added to the totals or booked. | Medium | Medium (needs sourcing) |
| F6 | **Payroll taxes and the income-tax offset.** CBO and JCT count about a quarter of a new payroll or excise tax as coming back in lower income taxes. The page counts the gross. | With F1: count the offset in the unified totals and credit the gross to the trust fund, as the official scores do. | Medium | Low |
| F7 | **Budget authority vs outlays** is shown for single accounts only; agency budgets are set in budget authority. | Add budget authority to group views of discretionary programs. | Low | Low |
| F8 | **The national health plan is booked net** (the accounts it replaces show current law). Showing it gross is decided (`DEC-2026-12-01-25`) and waits on the health booking's export. | Not in this round. | | |
| F9 | **The rate what-if has no inflation half** (deferred to the estimation-bias audit). | Not in this round. | | |

## The order of work

1. **First PR (version 4.0): U1-U5, U7-U9 and U2's rate points.** Everything Espen sees first, with no figure moved.
2. **Second PR: F1 and F6, the trust funds,** with U6 and F4 (interest shown).
3. **Third PR: F2, the funds' rules for the locked lines,** and the health contribution's lock explained.
4. **Fourth PR: F3, the budget by category,** then U10, U11 and F5 as there is room.

Each PR keeps the booked plan exactly: with no edits the page shows FY2056 debt 96.64%, FY2040 110.38% and FY2050 101.71% (tested). Nothing here is booked, and none of it changes an adopted input.

## Round 2: version 5 (December 9, evening)

Re-run on main at `a375421` (app version 0.4.3, after #672-#675), the same way: Chromium at 1280 pixels and on an iPhone 13 (390 pixels), from the file wrapped in the page skeleton the artifact host adds (without its viewport line a phone lays the page out 980 pixels wide, which hid most of what follows from round 1).

**What round 1 fixed holds.** No console errors; nothing scrolls sideways; every edit redraws well within a second; with no edits the page is the booked plan (96.64%, 110.38%, 101.71%; Social Security +0.24% of payroll). The four round 1 tasks now take one click each from "Start here" on a desktop: the corporate rate 3 points (−3.3 points of FY2056 debt: −2.0 the change itself, −1.3 interest), defense 5% (−3.8: −2.3 and −1.5), current law (one switch), saving and reopening.

**New tasks tried:** "what is the plan's biggest tax, and what if it raised 10% less?" (the plan's taxes); "do it all on my phone" (a Start here question, apply, find the change, save); "compare two saved scenarios".

### What round 2 found

| # | Problem | Change | Impact | Effort |
| --- | --- | --- | --- | --- |
| N1 | **40 of the plan's 70 tax lines show only a code.** The largest is "HEC" ($1.95T in FY2040), then "HX", "HCU", "HEX", "HCW"; "G1" is the corporate rate. The builder took names only from the bills' rows of `provisions.csv`, not its base revenue rows and options. | Names from every row of `provisions.csv` ("Employer health contribution: 19.3% of pay…", "G1: Corporate rate 21% to 28%"), the code as a small tag. | High | Low |
| N2 | **On a phone a Start here question lands on the list, not the change.** The list sits above the detail, so the filled-in form was about 800 pixels below the screen; picking a line in the list changed nothing the reader could see. | On a narrow screen, go to the filled-in form (a question) or the line's detail (a pick). | High | Low |
| N3 | **The debt chart can't be read on a phone.** Drawn 720 units wide and shrunk to fit, it was 118 pixels tall with text about 5 pixels high; the whole-budget table had eight year columns. On a desktop the chart was 444 pixels tall and, scaled to current law's 180%, drew a 3-point scenario as a hair (U10). | Draw each chart at the width it is shown at (text stays 11 pixels; shorter on a phone); "Zoom to the plan" (on by default) bounds it by the booked plan, the scenarios and the goal lines, naming current law's FY2056 level where it leaves the chart; three year columns on a phone. | High | Low |
| N4 | **The result strip takes an eighth of a phone screen** (105 pixels, four lines). | On a phone: FY2056 debt, the booked plan and the last change only. | Medium | Low |
| N5 | **Stale words.** The glossary still says a fund-paid line is "not counted" (true before #674); the notes point to a "Full recompute" button that now sits in a fold. | The glossary says what the page does now and adds "fund-paid line", "trust funds" and "interest that follows"; the notes name the fold. | Medium | Low |
| N6 | **Small layout faults**: a saved scenario's name runs into its summary ("Corp+defenseDebt FY2056 89.6%"); the description box spills past its panel; the change list squeezes its text beside the figure on a phone; five cards stack one per screen. | Spacing, box sizing, one column for the change list and two for the cards on a phone. | Low | Low |
| N7 | **After "Apply" nothing near the form says what happened**; only the strip changes. | A line under the form: "Applied. FY2056 debt 96.6% → 93.4% (−3.3 points). It is listed under 'Your changes'…". | Medium | Low |
| U11 | (from round 1) **Saving sits below packages and what-ifs.** | Order: result, editor, your changes (save and compare), then packages and what-ifs; the change list before the save box. | Medium | Low |
| F7 | (from round 1) **Budget authority is shown for single accounts only.** Agency budgets are set in budget authority; 459 of the 908 group members carry it in the ledger. | A group's budget authority beside its outlays, from its discretionary accounts, labeled where some members have none. | Low-medium | Low |
| F5 | (from round 1) **How people and the economy respond is not shown.** A tax edit is static, and a scenario's debt is not fed back into interest rates or growth. The repository already holds the sources: the pre-registered dynamic layer (`models/bookings/fiscal_dynamic_params.json`, `dynamic-preregistration.md`: 1-3 basis points on interest rates and 0.01-0.035% of GDP per point of debt), labor-supply elasticities (CBO working paper 2012-12, SRC-6169) and the elasticity of taxable income (Gruber and Saez, EV-CAR-720). | A labeled range beside the static result, never added to the totals: the economy's feedback on the scenario's own debt change (the registered coefficients), and for a tax edit, people's response by tax kind. | Medium | Medium |

### The order of work (round 2)

1. **Version 5.0 (#676): N1-N7 and U10, U11.** No figure moves.
2. **Version 5.1: F7 and F5** (budget authority for groups; how people and the economy respond, as labeled ranges). How F5 is sized, all from the repository:
   - **The economy's feedback:** the symmetric half of the pre-registered dynamic layer (`fiscal_dynamic_params.json`, registered November 24; no amendment touches it). It is applied to the booked plan and to the scenario alike, and the page shows the difference. The page reproduces `fiscal_dynamic.run` (reading A) year by year: the booked plan 96.94% and current law 208.47% in FY2056 at the central end (tested).
   - **People's response to a static payroll or individual income tax edit:** about e × τ/(1 − τ) of the change.
     - τ: 28.0%, CBO's effective marginal tax rate on labor income in 2030 (publication 61882, table 2; SRC-1151).
     - e for payroll edits: 0.1-0.3, the earnings elasticity (CBO working paper 2012-12, SRC-6169), as the registration uses it for N-CONTRIB.
     - e for income tax edits: 0.12-0.40, the elasticity of taxable income, around the project's working 0.25 (`stack-2026-11-16.md` part 3.1; EV-CAR-720 for the top-end view).
   - **Not sized:** the corporate rate in points already counts companies' response (CBO's conventional score), and so do the plan's own lines. A corporate percent edit, customs and excises are left unsized, and the page says so.

Each PR keeps the booked plan exactly (tested) and books nothing.
