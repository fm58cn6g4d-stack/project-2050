# The scenario app, third version: editing by tax source (R24.6)

Role: what version 3 of the scenario app adds, Espen's "full tax and spend ability" (`DEC-2026-12-06-08`), and what it still approximates. Status: **Opus draft, December 9, 2026**, for review. It books nothing and changes no model input or result. Versions 1 and 2 are in [`scenario-app-v1.md`](scenario-app-v1.md) and [`scenario-app-v2.md`](scenario-app-v2.md); the source and build are in [`models/tools/budget/scenario-app/`](../../../../models/tools/budget/scenario-app/README.md); the receipts data are in [`models/data/budget/receipts/`](../../../../models/data/budget/receipts/README.md).

Until now tax lines changed only through the what-if cases (`DEC-2026-12-04-11`: "tax lines change only through what-if cases until R24.6"). Version 3 lifts that, on the same rules as spending: edits add together, never replace each other.

## What it adds

1. **Two new tabs under "Edit spending and taxes."**
   - **Tax lines:** federal receipts by source under current law, 17 lines that add up exactly to the budget model's five receipt categories (CBO, publication 51138, with the FY2026 actuals). Payroll taxes come by fund (Social Security, Medicare, unemployment, railroad, federal retirement), excise taxes by kind (highway, aviation, alcohol, tobacco, stock buybacks, other), and the rest as CBO publishes them. Customs is shown after the tariff ruling (ADJ-T1, ADJ-T2), so the lines add up to the whole-budget report's current-law receipts.
   - **The plan's taxes:** the booked plan's own tax lines (70 with at least $0.5B in a year), from the VAT (S15) and the surtax (S14, S23) to the wealth tax (HS2), mark-to-market (G11) and the health contribution, each with the receipt category it books to.
2. **Changing a tax line over time.** Six rules, each from a chosen year to FY2056: a percent change; a change by a share of GDP (for example "+0.3% of GDP from FY2031"); held flat in dollars; grown with inflation only; held at its share of GDP; or typed by hand for FY2029-2036, with the FY2036 change kept as a share of GDP afterwards unless the reader stops it (the same choice as for accounts, `DEC-2026-12-01-24`). A tax line has CBO's path to FY2036 and its category's path after, so unlike an account it runs every year.
3. **Scaling the plan's tax lines.** One rule: a percent of the line's booked receipts from a chosen year. So "the VAT at half" or "G11's band at +20%" are one edit each.
4. **The same arithmetic as every other edit.** A tax edit is a change in receipts; it rolls into interest and debt by the engine's rule, adds to every spending edit, what-if and package, and shows its own cost to the goals in the change list. The order edits are made in never matters (tested).
5. **Tax expenditures beside receipts, never in them.** A tax line in the income taxes lists the 15 largest of JCT's tax expenditures for that tax (FY2029), labeled as revenue forgone that is not added to any figure, does not add up and overstates what a repeal raises.
6. **Exports.** "Copy as a run.py reform" gives each tax edit as one revenue row (`tax:ID` or `plantax:ID`), so the full recompute takes it like any other row; "Copy as JSON" and the structured text carry the rules and yearly changes.

## Guards and flags

- **Locked until the full model:** the health contribution's lines (HCU, S06, S03, S18), whose rate the health fund's rule sets (G27 A, `DEC-2026-11-25-31`). An edit is kept and exported but not counted, as for the fund-paid spending lines (Espen's answer B, v2).
- **Counted twice:** a plan tax line edited while a what-if takes the same line out (the VAT case and S15), or a plan tax line edited beside a plan-line edit that already scales the same line's own receipts (FAM-1, CLI-1, HOU-1, the leave and Social Security packages). The change list and the reform's flags say so.
- **Trust funds:** an edit to Social Security, Medicare or railroad payroll taxes moves unified deficits and debt, not the trust fund's balance or its 75-year test (the same flag as a Social Security or Medicare spending edit).
- **Static:** a change to a current-law tax line assumes no response from people or the economy, so a higher rate raises less than shown and a cut loses less. A scaled plan line assumes the booked line's own response, in proportion.
- **The VAT:** scaling S15 leaves its rebate (S16) and price step (S20, S21) as booked; the page says so, and that the package's VAT steps and the what-if "The VAT fails" change the same tax.

## What stays as it was

- The package panel's VAT ceiling and top-end switches still carry memo R07-R17-P4's own priced series, so its ready-made sets reproduce the memo (tested). The tax tabs can now express the same changes as real tax lines (`scenario-app-v2.md`, "Room for R24.6"); use one or the other for the same tax.
- Every booked figure: with no edits the page is the booked plan (FY2056 debt 96.64% of GDP).

## Still approximated

The same as version 2, plus: current-law tax lines after FY2036 hold their FY2036 share of their category (CBO publishes categories only); a tax edit is static; the plan's tax lines are booked to categories, not to the source lines, so "The plan's taxes" and "Tax lines" are two views that add, not one line seen twice.
