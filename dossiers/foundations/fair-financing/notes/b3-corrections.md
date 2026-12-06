# R07-R17 stage 2, batch 3: the estimation-bias audit's corrections C3, C4, C5 and C7

Role: the method and sources for batch 3's booking, four re-estimates from the estimation-bias audit ([`../../notes/estimation-bias-audit.md`](../../notes/estimation-bias-audit.md), part 4; `DEC-2026-12-05-05`). Status: booked in R07-R17 stage 2, batch 3 (#649), December 6, 2026. Written by `session_01UQzgBxMvCSJatduiihkULC`. The account mapping is [`b3-corrections-accounts.csv`](b3-corrections-accounts.csv). None of the four is a new commitment: each is a `re-estimate` row on the debt account, which needs neither an offset nor a separate OK (`charter/STANDARDS.md`, "The debt goal").

**The whole federal budget first.** With batch 3 booked, the federal government runs an overall deficit of $2,432.1B in FY2040 (4.49% of GDP; $2,436.0B before). Debt held by the public is 117.6% of GDP in FY2040 (118.0% before) and **116.6% in FY2056 (118.6% before)**, against the goal of under 100% (`DEC-2026-12-03-01`) and the aim of under 95% (`DEC-2026-12-05-11`).

## What is booked

| # | Correction | How it is booked | FY2056 points, full model | Quick estimate |
| --- | --- | --- | ---: | ---: |
| C3 | Flat-rate revenue rows grow with GDP after FY2040, not with bracket creep | The rows' growth key becomes `rev_individual>gdp`: CBO's individual receipts through FY2040, GDP after. The rows: the household health contribution (HCU) and HCH, its fold-in of H1b's wage half; the wealth tax (HS2); gains and dividends as ordinary income above $1M (HS3); the investment-income rows H1a and H1b; mark-to-market (G11); gains at death (G6). About $1,217B in FY2040 net. Settlement items that scale with them (S03, S04) follow, and the health fund's rule answers through S06 (below) | +1.65 | +1.5 |
| C4 | The health line held to its own cap after FY2040 | HLT-7's components grow at the lower of CBO's Medicare growth and GDP + 1 each year after FY2040 (`out_medicare_net>lower(out_medicare_net;gdp+1.0)`): plan spending, administration, drug prices, the national budget, the federal-coverage and status-rule corrections, and the states' payment and worker credit, which the inputs grow "as the spending line". The territories keep CBO's other-health growth | −3.47 | −1.7 (in full) |
| C5 | The VAT's price step, net of the offset it replaces | Two settlement items from `fiscal_revision.py`. **S20**: outlays indexed to prices rise once by the 2.88% rate: Social Security's cost-of-living adjustment ($3,144B in FY2040, CBO's long-term baseline), the indexed part of other mandatory spending and the plan's CPI rows, about $4,170B on the audit's formula, grown with GDP: **$120.1B in FY2040**. **S21**: the 25% income and payroll offset S15 is net of goes away when prices rise: **−$86.7B in FY2040**. Net $33.4B, 0.06% of GDP | +1.43 | +1.4 |
| C7 | The child benefit at the outside score, with the ended credit counted | FAM-1's benefit $1.65T over FY2030-39, not $1.85T: the Tax Policy Center's score of the bill moved to the 2030s, $1.6-1.7T (secure-floor `6-cost.md` part 7). Range 1.45-2.05 (the low end is the dossier's static check at full take-up). FAM-1.11, the $500 credit for other dependents ending (`DEC-2026-11-12-09`), is counted: −$6B in tax year 2030, grown with prices, on the filing year (−$59.2B over FY2030-39), a receipts effect booked net in FAM-1's line. FAM-1E's FY2029 cash, inferred from the same envelope, follows: $189.6B, was $201.4B | −1.60 | −1.5 |
| | **Together** | | **−2.00** (FY2040 −0.34) | **−0.3** (C4 in full); +0.2 with C4 netted |

The points per correction are the full model's yearly changes, by line, run through `goal_cost.py`'s rule of thumb; they add to the model's −2.00 (the health fund's rule, S06, counted with C3).

## Full model against the quick estimate

**Batch 3 lands about 1.7 points below its quick figure, all of it in C4.** The quick estimate held each correction at a constant share of GDP from its first year. That is close for C3, C5 and C7. It is not close for C4, because CBO's Medicare category runs 1.0-2.0 points above GDP growth in FY2041-49 and below GDP + 1 only from FY2050. Holding the line to the cap saves most in the 2040s and the saving compounds: about $124B in FY2045, $186B in FY2050 and $239B in FY2056 (0.25% of GDP), against the quick estimate's flat 0.10%. The audit put the gross at about $300B in FY2056 and the net federal share at 0.1-0.2% of GDP; the booking is at the top of that range because the whole HLT-7 line, net of the states' payment, follows the cap.

A plain GDP + 1 key would have made the line grow *faster* than CBO's Medicare category from FY2050, which a cap cannot do; hence `lower(...)`.

**The running total.** P4 was about 99.1% after batch 2 (+0.5 over its quick figure). With C3, C4, C5 and C7 booked, the scenario app reads **Espen's P4 set at about 97.4%** and the lead's recommended way on (physicians at 1.00 and housing stage 2 at half) at **about 93.5%**, under the 95% aim. Cumulatively the full model is now about 1.2 points *below* the quick figures (batch 2 +0.5, batch 3 −1.7). The stop rule's line is about a point; this crosses it in the favorable direction, and is reported to the lead.

## What moves with it

- **The health fund's rate path.** The fund's rule re-derives the contribution's path on the booked case: FY2047-55 at 4.30% and FY2056 at 4.55% (it was 4.30% in FY2047-48 and FY2054-56, 4.05% in FY2049-53). C3 slows the contribution's growth after FY2040 faster than C4 slows the fund's cost in the late 2050s. `DEC-2026-12-06-03` holds the rate "on its booked path"; batch 7 pins that path (question below).
- **The household tests.** C7 is the only correction inside FY2030-39, so D3 falls a little in every fifth below the top: Q1 +$15,534, Q2 +$13,290, Q3 +$10,819, Q4 +$4,284 (was +$4,397). **B3 9.0% → 8.9%**, F2's thinnest year (Q4, FY2030) +$296 (was +$390). A2 81.6%, unchanged.
- **The general fund.** Without G24 B, PH-3 and C5's price step, the plan is short through FY2046 and closes from FY2047 (it was short in every year through FY2056 after M1 A); C4 is the reason.
- **What C5 does not count.** The income-tax brackets, also indexed to prices, would raise less after a price rise (a cost), and the plan's own dollar thresholds would raise more. S20 books Social Security's cost-of-living adjustment as a settlement outlay: it reaches debt in full, but the Social Security trust funds and the 75-year test do not yet see it. The VAT plug rates in `revision-results.md` are priced without their own price step.
- **Models:** budget 0.19.0, household 0.14.0, delivery 0.13.0, with changelogs and recorded runs. The P4 pricer's `BOOKED_CORRECTIONS` now lists C1-C5 and C7; C6 waits for the energy model's rerun.

## Accounts

Every row is mapped in [`b3-corrections-accounts.csv`](b3-corrections-accounts.csv) (`mapping.py check` passes). C3, C4 and C7 change the size or growth of lines already placed. S20 and S21 are new and placed on Social Security's two accounts and on individual and payroll receipts, except **S20's last quarter** (SSI, federal and military retirement, veterans' compensation, SNAP and the plan's CPI rows, $29.5B in FY2040), which the audit's formula does not split, so it is left unallocated.

Coverage (the manifest, FY2030 / 2035 / 2040): **outlays 78.6 / 87.7 / 89.0% → 78.3 / 87.6 / 88.7%**; receipts 95.5 / 96.7 / 97.3% → 95.4 / 96.7 / 97.3%. FY2030's outlay dip is arithmetic (the child benefit, a placed line, is smaller). FY2035-40's is mostly S20's unplaced quarter: a new unplaced line, which Espen's coverage rule (open) may not allow. It can be placed by splitting the indexed base over the accounts it names, if Espen reads the rule that way.

## Not in this batch

The plan put the long-term care and child care delays (unbooked rows 1 and 2, `DEC-2026-12-04-15`, `-16`, `-50`) and RF-493 and RF-496 in batch 3. They are not here. Rows 1 and 2 change the care dossier's phase-in model itself (`dossiers/care/tools/care_bcd_path.py`: child care's and pre-K's maturity year, educators' parity, the long-term care transfer and the new-user schedule), which needs the care dossier's timeline written first; they touch FAM-2 and HLT-9, not the lines batch 3 changes. RF-493 and RF-496 are the restorations' growth and precision. All four go in a batch 3b, next. On the quick estimate rows 1 and 2 save about 1.2 points of FY2056 debt.
