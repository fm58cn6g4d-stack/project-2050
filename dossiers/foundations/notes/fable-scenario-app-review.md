# Fable review of the scenario app (R24.4a)

Role: the critique of the Opus draft of the scenario app that Fable 2b planned and never ran ([`fable-2b-design.md`](fable-2b-design.md) line 5; ledger rows WS-071 and WS-149). It asks whether the app does what Espen asked, honestly and usably, and what version 2 should change. Status: review note, December 5, 2026, on main at `e170bb7`. It books nothing and changes no code, input or figure. The app: [`models/tools/budget/scenario-app/`](../../../models/tools/budget/scenario-app/README.md); its own note: [`scenario-app-v1.md`](../fair-financing/notes/scenario-app-v1.md).

## The short answer

- **The arithmetic is sound where the app says what it does.** With no edits it equals the booked budget, and its debt rule is the engine's own rule, not an approximation of it (finding 4).
- **It does not yet help with the decision Espen has in front of them.** The three debt packages in the memo are made of tax levers, and the app cannot change a tax. Espen's December 5 direction, trims instead of a large VAT, moves the decision toward what the app can edit, which makes finding 2 urgent (finding 1).
- **Its easiest route to "reaches the goal" is an artefact.** Shrinking a program while keeping the taxes that pay for it turns the page green in two clicks (finding 2).
- **"Restore to an earlier level", the feature built for Espen's pre-2025 comparisons, works for agency budgets and misleads on benefit programs and anything the plan changes** (finding 3).

A non-programmer can use it: it opens without errors, fits a phone, and explains itself. The problems are what it lets you conclude, not whether it runs.

## How it was checked

- Read the builder, the template and the tests.
- Ran the page's own arithmetic (the `CORE` block of the committed `scenario-app.html`) under Node on the page's embedded data. Every figure below marked "run" comes from that.
- Opened the built page in Chromium at 1280 and 390 pixels wide, applied edits, switched on a what-if, saved and exported.
- Compared it with the packages memo ([`R07-R17-packages.md`](../fair-financing/memos/R07-R17-packages.md)) and the risk register ([`risk/risk-register.md`](../risk/risk-register.md)).

The page was opened from the file, outside Claude, so the artifact's own store was not exercised; the fallback to the browser's storage was.

## Findings, by how much they matter

### 1. The app cannot build or compare the packages Espen is deciding

- **The packages are tax levers.** P1, P2 and P3 differ by the VAT rate (10.85%, 8.58%, 7.91%), the surtax's timing and a third point, the G11 band, and the health contribution's base rate (memo part 2). Only "do fewer things well" (0.1% of GDP) is spending, and it is a size without a list.
- **The app edits spending only.** Receipts change only through the five what-if cases (`DEC-2026-12-04-11`, until R24.6). None of the packages' levers can be entered.
- **The starting point differs.** The app measures everything from the booked 113.5%. The packages start from about 121.3%, after the unbooked list (+3.0 points) and the estimation-bias audit's corrections (+4.8) (memo, "The whole federal budget first"). A scenario that reads 99% in the app is about 107% on the memo's footing.
- **The household goals are absent.** Every package crosses B3 (17-24% against 10%) and lowers A2 by 10-13 points (memo part 3). The app's "cost to the goals" line shows FY2056 debt only. The merge gate watches five things: debt in FY2040 and FY2056, A2, B3 and the 75-year balance (`charter/STANDARDS.md`, "The debt goal").
- **The what-if cases do not move with a package.** The memo says a failed VAT becomes about +24 points under P2 and +30 under P1. The app's VAT case is a fixed series sized at 2.88% and would still say +8.0.

- **Espen's December 5 direction changes what is needed, not the gap.** Recorded in PR #626's decision page, which is open as this is written (item 10 of December 5; its ID is not on main yet, so it is not cited here): none of P1-P3, no VAT at 7.9-10.9%, and a fourth package (P2's top-end measures plus trims to the plan, at VAT ceilings of 2.88%, about 4% and about 5%) with a trim menu. Trims are spending edits to the plan's lines, which the app can make. Two things follow. The top-end taxes and the VAT ceiling still cannot be entered. And a trim menu is exactly where finding 2 bites: a trim to a line that pays for itself would be overstated.

Why it ranks first: the brief asked that the app help Espen compare packages. As built it cannot show one.

### 2. Spending edits leave the paying taxes in place, so the page can reach the goal by accident

Run, each alone on the booked plan:

| Edit | FY2056 debt | What the page says |
| --- | ---: | --- |
| The national health plan's line (HLT-7) scaled by −10%, the form's default for a plan line | −17.4 points, to 96.1% | "This scenario reaches the goal", in green |
| "Matched dedicated uses (gross presentation proxy)" scaled by −100% | −12.6 | no warning; this row is a presentation gross-up, shown on both sides of the budget |
| Paid leave's contributions and benefits, −100% | −10.1 | no warning; the contributions stay |
| Program group "National Health Plan", restored to its FY2024 level | −175.9 | no warning |
| Every outlay line of the plan, −100% | debt of −150.5% of GDP | no warning |

- **Cause.** A plan-line edit scales the line's outlay parts only (`scenario-template.html`, `makeRecord`, the `plan` branch; the builder's `plan_lines()` reads `policy_outlay` rows only). The plan's FY2040 outlay lines sum to $5,393B and its receipts to $6,765B (run): the app lets the first shrink while the second stays whole.
- **The first row is two clicks from the page's opening state**: the plan-lines tab, then "Apply".
- **The existing warning covers one case.** The accounts the health plan replaces carry a red note (a cut there counts twice). Nothing marks a line that is paid for by its own contribution, a states' payment or a matched receipt.
- The note's list of approximations says the settlement's interactions are left out. That is true, but it reads as a rounding matter. These are 10-to-170-point effects.

### 3. "Restore to an earlier level" misleads outside agency budgets

Espen asked for account- and program-level funding over time "so i can reference pre-trump levels", meaning pre-2025. The restore rule is the app's answer. Run, group restored to its FY2024 level in real terms from FY2029:

| Program group | FY2030 change | Why |
| --- | ---: | --- |
| NIH | +$5.7B | Works as intended |
| FEMA disaster relief | +$11.2B | Works, though FY2024 was a heavy disaster year |
| Public media | +$0.6B | Works: the rescinded money returns |
| Medicaid | −$176.8B | Health costs and enrollment grow faster than prices, so "FY2024 in real terms" is a deep cut, the opposite of undoing the 2025 law |
| Child tax credit | −$119.4B | The restore is measured from the booked plan, so it removes the plan's own child benefit |
| Child care and early education | −$0.1B in FY2030, but −11.1 points of FY2056 debt | The plan's guarantee is removed by FY2036, then held for twenty years |
| Student loans | +$106.9B | FY2024 held a one-time loan re-estimate |

- **Two separate causes.** The rule restores against the booked path (current law plus the plan), not current law. And "real terms" is the wrong yardstick for programs that grow with caseloads or health costs.
- **What the chart shows.** One account or group at a time, in nominal dollars only. The "% of GDP or dollars" switch changes the totals table and nothing else. NIH's line looks flat from FY2024 to FY2030 in nominal dollars, which is a real cut the chart does not show. The vertical axis does not start at zero. There is no reference line for the FY2019 or FY2024 level.
- **Outlays only.** For agency budgets, "funding" is budget authority. The account explorer has it; the app does not.
- **Groups.** The 42 groups have none for defense, Social Security, veterans or international aid. They are reachable by account search only.
- **161 account lines of at least $50M have no FY2024 value** (run). Nearly all are offsetting receipts that net inside their category, and their positive lines total $51B in FY2030. A restore on one sets it to zero. Six sit inside the Medicare group.

### 4. Good news: the debt arithmetic is the engine's

- **No edits equal the booked budget** (tested by the app; confirmed by run: 113.495%).
- **The debt rule reproduces the whole booked plan.** Rolling the booked plan's primary change from current law through the page's rule gives the booked debt change within $1B in every year checked: −$9,044B in FY2040 and −$63,877B in FY2056, both exact (run). So the "illustrative" interest is not the weak point. What a full recompute adds is everything that is not a primary change: the trust funds, the health fund's transfers and the backstops.
- **The what-if cases and the risk register cannot disagree**, because the register reads its sizes from the app's cases (register, "How to read it"). Run: VAT +8.0, half pass-through +6.8, the states' payment +37.5, health's cap +10.0, rates +22.6. All match the register.

### 5. The what-if cases against the risk register

- **Five of the eight sized risks are cases.** Missing: revenue yields short together (RSK-04, +13.5, the third largest), the wealth tax struck (RSK-02, +6.1) and defense growing with the economy (RSK-08, +6.2). RSK-08 can be rebuilt by hand (settlement S07 at −100% gives +6.2, run), but nothing says so.
- **Long-term care's cost exposure is on neither.** The packages memo calls it "the largest cost exposure not on the risk register": about +13.8 points at Urban's estimate (part 7).
- **Cases and edits can count the same money twice.** The VAT case removes the rebate (S16). A plan-line edit of S16 at −100% removes it again: together +4.8 instead of +8.0 (run). The same can happen with the health-cap and states' cases and HLT-7, HLT-9 or S05.
- **Every case assumes nothing replaces what is lost.** Two risks have a backup written into the law and three have a named one (register, "Standing"). The app shows none, so all five on reads 205.2% (run), which no reader should take as a forecast.
- **The rate case is named "Higher inflation, higher interest" but is interest only.** Higher inflation also raises nominal GDP and revenue, which lowers the debt ratio. Espen deferred that half to the estimation-bias audit; the name should not promise it meanwhile.
- **Direction of flow.** Fable 2b's design said the app "should take its what-if inputs from the register once stage 3 exists" (line 323). Today the register takes them from the app. The result is consistent, but a new risk has to be coded in the app's builder before the register can size it.

### 6. After FY2036

`DEC-2026-12-01-24` is Espen's and labeled on the page. Two consequences are not:

- **A typed value in FY2036 becomes permanent.** +$10B typed for FY2036 alone costs 0.48 points of FY2056 debt; the same typed for FY2035 alone costs 0.02 (run). The rule holds whatever FY2036 is, forever.
- **Medicare is understated.** The baseline has Medicare rising from 4.22% to 5.45% of GDP between FY2036 and FY2056 (`models/data/fiscal-baseline.csv`). A −10% Medicare edit is −12.1 points held at its FY2036 share and about −13.5 if it grew with the program (run). Every other category stays within 8% of its FY2036 share, so the rule is fair for them.

### 7. Labels and saved scenarios

- **"Reaches the goal" is stated flat.** The design required every illustrative figure to be labeled and a tolerance shown ([`budget-model-unification.md`](../fair-financing/notes/budget-model-unification.md) part 4). The page says "illustrative" once in its opening paragraph and once in a footnote. The headline figures and the green line carry no mark, and there is no tolerance.
- **A saved scenario stores dollar changes, not the rule's result on today's data.** After a rebuild, an opened scenario applies old dollars to a new baseline. The saved list shows the debt figure stored at save time; the comparison table recomputes it. The two can differ with no explanation. The page flags a different ledger version but not a different inputs hash, and the booked plan can move without the ledger version moving.
- **The export is text only and lossy.** Amounts are rounded to $1M, years after FY2036 are left out for account and group edits, and the what-if series are named but not given. The design promised JSON, CSV and a `rows` file (part 4, item 5); `DEC-2026-12-02-02` kept only the text.
- **Small-edit display.** The cost line says "no change" below 0.05 point, while the change list shows "+0.0 pts". A +$1B a year edit is 0.07 points (run), so most single-program edits sit near the threshold.

### 8. Can a non-programmer use it?

Yes, with friction.

- **Works.** No console errors or failed requests. No sideways scrolling at 390 pixels; wide tables scroll inside their own frames. Outside Claude it says plainly that scenarios are saved in this browser only. When the browser blocks copying, it shows the text and selects it.
- **The result is far from the edit.** The page is about 5,700 pixels tall on a desktop and 10,400 on a phone. After "Apply", the budget figures are about 2,100 pixels above the editor and the change list is below it. Nothing on screen shows what the edit did.
- **78 of the plan's 100 lines are labeled only by their ID** ("HLT-7", "FAM-2", "EDU-1").
- **Project words are unexplained**: "booked plan", "plan line", "unallocated", "footprints", "S15".
- **The account list opens on bookkeeping lines.** "Interest on Treasury debt securities (gross)" and "Rcpt of federal contributions to Medicare TFs" are among the first six.
- **Small touches.** The what-if checkboxes are 13 pixels; on the debt chart the "milestone 110%" label sits under the scenario line; the chart's scale is set by current law's 180%, so a 2-point scenario change is barely visible.
- **Ledger housekeeping.** WS-032 says no artifact link is recorded. The link is in `scenario-app-v1.md`'s header; the app's README points there. The row can close once the lead confirms the link opens.

## Changes for version 2

### Small fixes (no decision needed; none moves a booked figure)

1. Mark the headline figures "illustrative" and change the green line to "under 100% on this page's arithmetic; not yet recomputed".
2. Give every plan line a plain name beside its ID, from the dossiers' titles.
3. Keep the result in view: a strip that stays on screen with FY2056 debt and the change since the last edit.
4. Add the unit switch (nominal, FY2026 dollars, % of GDP) to the line chart, start its axis at zero, and draw the FY2019 and FY2024 levels as reference lines.
5. Rename the rate case "Interest rates one point higher" until the inflation half exists.
6. Warn when a what-if case and an edit touch the same line (S15, S16, HLT-7, HLT-9, S05).
7. Stop a single typed FY2036 value becoming permanent: ask "continue after FY2036?" when only the last year is typed.
8. Stamp each saved scenario with the inputs hash, flag a mismatch on opening, and recompute its change from its rule.
9. Hide offsetting-receipt and interest lines from the account list unless searched for.
10. Add groups for defense, Social Security, veterans and international aid.
11. Show budget authority beside outlays for discretionary accounts.
12. Give `build_scenario_app.py` the budget-path argument already owed (RF-534, WS-080).

### Design choices for Espen

None of these costs the goals anything; they are tool behavior.

**A. What the next version is for.**
1. **Package comparison first (recommended).** Add the packages' own levers as controls (VAT rate, surtax timing and points, G11 band, base rate, the spending envelope), using the same quick-estimate rule as the memo, with the packages then on the table as ready-made scenarios (P4 and its trim menu, if PR #626's package direction merges as written; choice B has to land with it) and a switch between "from the booked plan" and "with the unbooked list and corrections". Show A2 and B3 from the packages' household run as a table beside them, since the page cannot compute them.
2. Wait for receipts by source (R24.6) and build tax editing properly. Better in the end; too late for this decision.
3. Leave the app as a spending explorer and compare packages in memos only.

**B. Edits to a program that pays for itself.**
1. **Scale the paying receipts with the spending where the booked line carries both, and lock the rest until recomputed (recommended).** A locked line can still be edited, but its effect is shown as "needs the full model", not added to the debt figure.
2. Warn only, as the replaced accounts do today.
3. Remove settlement and financing rows from the plan-line list.

**C. What "restore" restores.**
1. **Measure from current law, and default to "share of GDP" for benefit programs (recommended).** A restore then never removes the plan's own additions, and Medicaid is compared on a yardstick that grows with the economy. Keep "real terms" as the default for agency budgets.
2. Keep it as built and add a warning on plan-changed lines.
3. Add a third reference, CBO's last projection before the 2025 law, by account. This is the truest "what was undone" measure. It needs a data step the ledger does not have.

**D. The what-if cases.**
1. **Every sized risk in the register becomes a case, each with a switch for its written backup, and the register becomes the source (recommended).** That adds RSK-02, RSK-04 and RSK-08, and long-term care once it has a row.
2. Keep the five.

**E. Machine-readable export.**
1. **Add "copy as JSON" beside the text (recommended)**: rules, exact changes for every year to FY2056, what-ifs on, inputs hash. The recompute path needs it (below). It refines `DEC-2026-12-02-02`, which chose text because the page cannot download files; copying JSON has the same limit.
2. Have the recompute read the app's store directly, with no export.

## For the recompute worker (R24.3a and R24.4b), through the lead

1. **Expect a near-zero difference for plain primary rows.** The page's rule is the engine's rule (finding 4). A round-trip test can require agreement to about $1B for a row that touches no fund. Any larger gap is a fund or settlement response and should be reported by name, not folded into a tolerance.
2. **Read the saved record, not the copied text.** The text rounds to $1M and omits years. In a saved scenario, `records[].parts[].d` is in $ millions: eight values (FY2029-2036) for account and group edits, 28 (FY2029-2056) for plan-line edits. Years after FY2036 follow `fullDelta`: the FY2036 change times GDP over FY2036 GDP, on the booked plan's GDP.
3. **Parts keyed `UNALLOC:<policy id>`** are a plan line's unallocated share and have no account.
4. **Plan-line edits scale outlays only** (finding 2). Through the recovery budget's case, scale the line's receipts with it, or report that the page did not.
5. **What-if cases are series in the page's data** (`whatifs[].rev`, `.out`, `.int`, in $B, FY2029-2056), not in the saved scenario, which stores their ids. The rate case also raises the rate on the scenario's own new borrowing (`shift`, `shift_from`).
6. **Double counts to catch**: a what-if with an edit to S15, S16, HLT-7, HLT-9 or S05; any edit to the replaced accounts (`replaced` in the page's data) after the switch years.
7. **Refuse or flag a scenario whose `inputs_sha256` is not the current build's.** Its dollar changes were measured on another baseline.
8. **Mark results by what moved**: the page should be able to show, per recomputed scenario, debt on the full model beside the page's figure, and the fund tests the page never showed.

## Questions for Espen

1. **App, A.** Make version 2 a package comparison first (recommended), wait for tax editing in R24.6, or keep it a spending explorer?
2. **App, B.** When an edit shrinks a program that pays for itself, scale its receipts where the line carries both and lock the rest until recomputed (recommended), warn only, or hide those rows?
3. **App, C.** Should "restore" measure from current law, with share of GDP as the default for benefit programs (recommended), stay as built with a warning, or wait for a pre-2025-law projection by account?
4. **App, D.** Every sized register risk as a what-if with its backup switch (recommended), or keep the five?
5. **App, E.** Add "copy as JSON" beside the text export (recommended), or have the recompute read the app's store?
