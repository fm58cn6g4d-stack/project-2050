# The scenario app, second version

Role: what version 2 of the scenario app adds after Espen's answers to Fable's review (`dossiers/foundations/notes/fable-scenario-app-review.md`), and what it still approximates. Status: **Opus draft, December 6, 2026**, for review. It books nothing and changes no model input or result. Version 1 is described in [`scenario-app-v1.md`](scenario-app-v1.md). The source and build are in [`models/tools/budget/scenario-app/`](../../../../models/tools/budget/scenario-app/README.md).

Espen chose the review's recommendation on all five questions (A to E). Version 2 builds each one, and also the review's small fixes.

## A. Package comparison first

A new panel, **"Packages to close the gap"**, carries package P4 as booked on main (#634, memo `R07-R17-P4-trims.md`). Every package is labeled **"Draft, not decided"**, because Espen is still choosing how to close the gap from 98.6%.

- **The levers:**
  - the VAT ceiling (each step uses the memo's own VAT series);
  - P2's top-end measures;
  - "with the unbooked list and the audit's corrections" against "from the booked plan" (the review's footing switch);
  - a hold switch for each fund (health and education). A held fund counts the trim in full; otherwise each trim is netted for the fund that pays it, as the memo prices it;
  - P4's trim menu, grouped as in the memo. Trims marked not recommended or illustrative are tagged, and 17b/17h and 11b/11 replace each other.
- **Ready-made scenarios.** Each set reproduces the pricing script's `goal_cost` estimate exactly (tested within 0.01 points):

| Set | FY2056 debt, page arithmetic |
| --- | ---: |
| P4 at a VAT of 2.88%, every fund netted (short of 95%) | 96.41% |
| P4 at a VAT of about 4%, every fund netted | 94.60% |
| P4 at a VAT of about 5%, every fund netted | 94.66% |
| P4 at the booked VAT, both fund rates held, no cash cut | 94.07% |
| Espen's choices (rows 1, 2, 3, 5, 24, 7, 8, 10, 32, 34, 33, 17, 17h, 9, 12, 13; meals kept universal), booked VAT, both fund rates held; row 30 off | 98.60% |
| The recommended way on toward 95%: Espen's choices with physicians at 1.00 (17b in place of 17h) and reserve row 21 (housing stage 2 at half); row 30 off | 94.65% |

- **Row 30 is uncertain.** Espen chose the booked 2.88% VAT with both rates held (the lead, December 6). Row 30, the DHS rescission, is Espen's choice but marked uncertain ("if there's any left"), so it has its own switch, tagged uncertain, and is off in the ready-made sets. Switched on, it brings Espen's set to 98.44%. Espen is still choosing how to close the gap to 95%.
- **Households.** The household table (memo part 1) sits beside the packages, because the page cannot compute it.
- **Room for R24.6.** The levers are shaped as receipt and outlay series, so R24.6's editing by tax source can replace the VAT and top-end switches with real tax lines. Built in version 3 ([`scenario-app-v3.md`](scenario-app-v3.md)): the tax tabs express the same changes as tax lines; the package keeps the memo's priced series.
- **In a recompute,** a package goes to `run.py` as rows: the starting point and each netted trim as outlays, and the top-end and VAT steps as receipts.

## B. A program that pays for itself

- **Lines that carry their own receipts.** A plan-line edit scales the line's own receipts with its spending, where the booked line carries both (paid leave, the matched dedicated uses, FAM-1's credit, HOU-1, CLI-1, the Social Security package, the education replacement line). The reform gets a revenue row beside the outlay row.
- **Lines that are locked.** These are kept in the scenario but are not added to the page's figures or the reform:
  - every line a dedicated fund pays for: the health fund's lines, the education fund's EDU-1, EDU-3 and FAM-2, the VAT rebate S16 and the states' long-term care payment S05;
  - any account or group edit that reaches one of those lines' proposed accounts.

  They are listed under `not_recomputed` and shown as **"needs the full model"** until the funds are modeled (planned with R24.5; R24.5 built the ledger base layer, and routing these lines through the funds is the next step).

## C. What "restore" restores

- **From current law.** A restore now brings the current-law program back to its FY2019 or FY2024 level and keeps the plan's own change on top, so it never undoes the plan's additions.
- **Default yardstick.** Benefit programs (mandatory) default to a share of GDP and agency budgets (discretionary) to real terms. A group follows the larger of the two.
- **Missing reference year.** A line with nothing in the reference year is left unchanged.

## D. Every sized risk is a what-if

The cases now come from the risk register (`dossiers/foundations/risk/risks.csv`).

- **The five existing cases** carry their register id and backup.
- **Four new cases** are sized by the register's own code:

| Risk | Deficit FY2040 | Debt FY2056 |
| --- | ---: | ---: |
| RSK-02: the wealth tax (HS2) is struck down ($110B of receipts in FY2040) | 4.54% | 119.6% |
| RSK-04: revenue yields fall short together ($254B in FY2040) | 4.90% | 127.0% |
| RSK-08: defense grows with the economy after FY2036 (S07 lost) | 4.34% | 119.7% |
| RSK-13: long-term care use runs at Urban's estimate (+$330B in FY2040; added to the register in #639) | 5.00% | 128.0% |

- **Backup switches.** A backup that the register says covers its risk through receipts has a switch under its risk: the base rate for RSK-01, RSK-02 and RSK-06. The switch counts only while its risk is on.
  - **It is priced as covering the risk's first-round cost in full.** That is an upper bound on what the backup does. Who pays for it is in the register.
  - **No switch** where the register gives no fiscal backup: none, undecided, later starts, or a plan to Congress.
- **Unchanged pages.** The register's page is unchanged, and the register still reads its sizes from the app.

## E. Copy as JSON

**"Copy as JSON"** sits beside the text export. It gives:
- the rules;
- each edit's exact yearly change to FY2056, in total and by account;
- the what-ifs, the package and the inputs hash;
- the page's totals.

It keeps the scenario's `records`, so `scenario_reform.py` and `run.py --reform` read it as a scenario.

## Small fixes from the review

1. **Labels.** The headline figures say "illustrative". The green line says "under 100% on this page's arithmetic; not yet recomputed".
2. **Plan-line names.** Every plan line has a plain name beside its ID, from `provisions.csv`.
3. **Result in view.** A strip at the top keeps FY2056 debt and the last change's effect on screen.
4. **The line chart:**
   - a unit switch (nominal, FY2026 dollars, % of GDP);
   - an axis from zero;
   - the FY2019 and FY2024 levels drawn as reference lines;
   - year labels that no longer crowd the ends.
5. **Rate case name.** The rate case is now "Interest rates one point higher".
6. **Double counting.** The page warns where a what-if and an edit change the same line.
7. **A single typed FY2036 value** asks whether to continue after FY2036. The answer is stored with the rule, and the reform follows it.
8. **Scenarios made on other inputs** are flagged on opening and their edits remade from their rules. A recompute made on the old inputs is dropped.
9. **Hidden accounts.** Net interest and offsetting-receipt accounts show only when searched for.
10. **New groups:** defense (050), Social Security (650), veterans (700) and international affairs (150). Each is every spending account in its function, without offsetting receipts.
11. **Budget authority.** Discretionary accounts show budget authority beside outlays.
12. **Budget-path argument.** `build_scenario_app.py` already had the budget-path argument (`--budget`).

## Bug fixed on the way

"Copy as a run.py reform" and "Load the recompute" did not pass the package. A scenario with a package therefore could never match its recompute. Both buttons now pass it.

## Still approximated

These are the same as in version 1, plus:
- **Package figures** are the memo's quick estimates (`goal_cost`), not a recompute.
- **Locked lines** wait for the funds model.
- **Backup switches** are full offsets.
