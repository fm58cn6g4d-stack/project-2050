# Memo R07-R17 stage 2, batch 11: the close-out and the reconciliation

Role: the close-out memo for batch 11 of [the booking plan](R07-R17-stage2-booking-plan.md): the checkpoints on the debt account and G20 B's path moved to them (`DEC-2026-12-05-14`), the contingent steps for the sized risks without a backup (`DEC-2026-12-05-11`), the final reconciliation of stage 2 against the plan's expected 98.6%, and what stage 2 leaves owed. Status: **December 8, 2026. Books no policy: no figure moves.** The checkpoints are in `models/tools/goal_cost.py` and on the debt account's last row for #658; since `DEC-2026-12-08-06` ("Reset the checkpoints to B's path") they are the path with batch 10's option B booked, from the top rebuild of #658's branch (batches 4-11 merged with main at `920ac3b4`). Part 4 found a fork, and Espen answered it and the path after FY2050 on December 8 (`DEC-2026-12-08-03`, `-04`; For the board): the register's backups for seven risks and G20 B's path after FY2050 are updated to match. Written by `session_01UQzgBt7rkeNyN2cU7cDEwN` on `claude/r07-r17-stage2-close`, stacked on batches 3b-10 (base `fab5a62d`); its figures updated for option B and the reset checkpoints on `claude/r07-r17-stage2-states` (#658).

## The whole federal budget first

With stage 2 booked, the B3 guard's option B among it, the federal government runs an overall deficit of **$1,910.2B in FY2040 (3.53% of GDP)**. Debt held by the public is **110.4% of GDP in FY2040, 101.7% in FY2050 and 96.6% in FY2056**: under the goal of 100% (`DEC-2026-12-03-01`), and **1.64 points above the 95% aim** (`DEC-2026-12-05-11`) (`python3 models/tools/goal_cost.py` on #658's branch; [`../notes/whole-federal-budget.md`](../notes/whole-federal-budget.md)). This batch moves none of it.

| | FY2040 deficit | FY2040 debt | FY2050 debt | FY2056 debt |
| --- | ---: | ---: | ---: | ---: |
| Main before stage 2's stack (batch 3, #649) | $2,432.1B | 117.64% | | 116.62% |
| P4 as booked (batches 3b-9, the B3 guard at 0) | $1,874.2B | 110.04% | 100.79% | 95.34% |
| **With the B3 guard, option B (batch 10)** | **$1,910.2B** | **110.38%** | **101.71%** | **96.64%** |
| The booking plan's quick estimate for P4 | | about 111.0% | | about 98.6% |

## Plainly

- **P4 landed 3.3 points better than the plan expected: 95.3%, not 98.6%; with the B3 guard's option B, which the 98.6% carried at only +0.1 to +0.3, 96.6%.** About half of the 3.3 is not the model at all. The $50M-$1B mark-to-market tier (−1.8) was decided after the 98.6% was priced, and C6 (+0.5) was deferred, not booked. The rest, about 1.2 points, is the full model doing better than the quick estimates, mostly because the audit's health correction (C4) and the health trims grow with the health lines rather than with GDP (part 2).
- **Nothing drifted the wrong way.** Each batch's own figure is on the debt account, and the last row matches the model to the hundredth. No batch landed more than about a point worse than its quick estimate; the worst was M1 A, +0.5. Option B landed at +1.29 against its sizing's +1.40.
- **The checkpoints are set on B's path:** 110.38% in FY2040 and 101.71% in FY2050 (`DEC-2026-12-08-06`; 110.04% and 100.79% before option B). G20 B's path for Congress now runs through the same two figures and then keeps falling with the booked line, under 100% from FY2052, to 96.6% in FY2056 (`DEC-2026-12-08-04`; part 3).
- **The contingent steps could not be named without a decision, and Espen chose (a).** Every revenue step on G20 B's ladder is already booked, so there is no step left to hold in reserve, and the rule allows no automatic cuts. For the seven sized risks without a working backup, the reserve trims (about −2.2 points) are now named as the first items a President's return plan must consider, not a switch (`DEC-2026-12-08-03`; part 4).
- **The goals:** under 100% passes; B3 7.0% on the decade average, and 10.5% or under in every year (over 10% in FY2034 and FY2037-39, by 0.46 point at most); A2 81.7%; F2 passes (thinnest +$181); the 75-year test passes at +0.24% of payroll, with main's transfer (`DEC-2026-12-07-01`) merged in (part 5).

## 1. The batches: full model and quick estimate

FY2056 debt, points. "Full" is the debt account's row for the batch (the common rebuild's booked figure); "quick" is the batch's own quick estimate (`goal_cost.py --estimate`), as its row records it. A negative gap means the full model did better.

| Batch | What | Debt account row | Full | Quick | Full less quick | FY2056 after |
| --- | --- | --- | ---: | ---: | ---: | ---: |
| | Main before the stack | #649 | | | | 116.62% |
| 3b | The child care and long-term care delays (rows 1, 2), and the restorations' growth (RF-493, no quick estimate) | #655 (two rows) | −1.02 | −1.2 | +0.19 | 115.60% |
| 4 | The states keep 10%; the holdout states' long-term care (rows 5, 6) | #658 | +4.19 | +4.3 | −0.11 | 119.80% |
| 5 | The other decided items, the clean-heat step (rows 3, 4, 7-12, 15, 16; `-19` to `-23`, `-28`) | #658 | +0.37 | +0.2 | +0.17 | 120.17% |
| 6 | P4's top-end measures, with the $50M-$1B tier | #658 | −7.52 | −7.9 | +0.38 | 112.65% |
| 7 | Trims I, general fund | #658 | −3.59 | −3.91 | +0.32 | 109.06% |
| 8 | Trims II, health fund | #658 | −10.38 | −9.51 | −0.87 | 98.69% |
| 9 | Trims III, education fund | #658 | −3.34 | −3.25 | −0.09 | 95.34% |
| 10 | The B3 guard, option B (`DEC-2026-12-08-05`; first booked at a rate of 0) | #658 | +1.29 | +1.40 | −0.11 | 96.64% |
| 11 | This close-out | #658 | 0.00 | | | 96.64% |
| | **Batches 3b-11** | | **−19.99** | **−19.87** | **−0.12** | |
| | **With batches 2 and 3** (from #562's 113.50%) | | **−16.86** | **−15.57** | **−1.29** | |

Batches 2 and 3 merged before the stack: M1 A (#647) was +5.12 full against +4.6 quick (+0.52), and the audit's other corrections (#649) −2.00 against −0.3 (−1.70). Stage 2 is judged from #562, the last booking before it, because the plan's 98.6% starts there.

- **Full against quick, batch by batch, the stack is level** (−0.12 over batches 3b-11): the trims' growth in batch 8 (−0.87) is offset by the stack cap in batch 6 (+0.38), row 24's smaller base in batch 7 (+0.32) and the others; batch 10's −0.11 is the credit's timing (each tax year paid the next fiscal year).
- **The whole stage's gain over its quick estimates, −1.29, comes mostly from batch 3.** The audit's C4 alone was −3.47 full against −1.7 quick.
- **The batch notes give each gap's cause** (part 2). Where a batch's gap has more than one cause, the notes split it only roughly; the table says which.

## 2. Against the plan's 98.6%, by driver

**The bridge.** The plan's 98.6% (`DEC-2026-12-06-01`) priced P4 before the tier was decided, with C6 in, and with the B3 guard at +0.1 to +0.3. The full model's 96.64% has the tier, not C6, and the guard as option B.

| Step | FY2056 points | FY2056 debt | Source |
| --- | ---: | ---: | --- |
| The plan's quick estimate | | 98.60% | the booking plan, part 3 (`R07-R17-P4-trims-pricing.py`) |
| The batches' own quick estimates for the same items | +0.22 | 98.82% | the batches' rows; mostly the decided list at +3.3 against the plan's +3.0 (batch 5's care streams and `-28`, which the plan did not carry), the rest rounding and the rules of thumb rebuilt on each booked path. **An estimate of the split** |
| The $50M-$1B tier (`DEC-2026-12-06-14`), decided after the 98.6% | −1.80 | 97.02% | batch 6's quick estimate for the tier; the full model books it inside batch 6's −7.52 and does not split it out, so **this line is a quick estimate** |
| C6, deferred (part 7), and row 13's last small lines (−$9.6B) | −0.50 | 96.52% | C6's quick +0.52 (`once:2036:215`) and row 13's −0.02, both in the 98.6% and neither booked |
| The full model against the batches' quick estimates (batches 2-9) | −1.18 | 95.34% | part 1 |
| The B3 guard, option B (`DEC-2026-12-08-05`), sized after the 98.6% to hold B3 in every year (`-08-02`) | +1.29 | **96.64%** | batch 10, full model (its sizing +1.40) |
| **Total** | **−1.96** | **96.64%** | |

**The final reconciliation.** P4 as booked lands at **96.64%** in FY2056: **1.96 points better than the plan's 98.6%**, and **1.64 points above the 95% aim** (`DEC-2026-12-05-11`). Without option B it would be 95.34%, 0.34 above the aim; option B, which Espen chose with its cost in view (`DEC-2026-12-08-05`), is the difference.

**The plan's drivers (its part 3), and what each came to:**

| Driver | Plan expected | Came to | Where |
| --- | --- | ---: | --- |
| The health and care trims grow with their own lines | −0.5 to −1 | **−0.87** | batch 8 |
| C1 re-scored to current law | 0 to +1 | **+0.52** | batch 2 (M1 A) |
| The surtax points against the stack cap (S04), and avoidance | 0 to +0.8 | **+0.38** | batch 6: the cap's netting about +0.3, the rest the model's GDP and rate paths (the note's split) |
| The education trims under `mixed`, if the reserve did not lower borrowing | 0, or up to +2.0 | **−0.09** | batch 9: the fund's reserve counts against borrowing, as expected |
| The B3 guard | +0.1 to +0.3 | **+1.29** | batch 10: option B, sized so B3 reads 10.5% or under in every year (`DEC-2026-12-08-02`, `-05`); first booked at zero on the decade average |
| `-28` and the small decided rows | under +0.1 | **+0.17** | batch 5: the care streams cost about twice the quick estimate |
| `-19`, paid leave staged | about −0.1 | inside batch 5 | not split out |
| The clean-heat step, C6 and the builder's lines | unknown | clean heat inside batch 5; **C6 and the builder deferred** | part 7 |

**Not in the plan's table:**

| Driver | Came to | Where |
| --- | ---: | --- |
| C4, the health line held to its own cap: its shape, not its size | **−1.77** (−3.47 full against −1.7 quick) | batch 3 (`DEC-2026-12-07-02` named it) |
| C3, C5 and C7 against their quick estimates | +0.07 | batch 3 (C3 +0.15 with the health fund's rule, C5 +0.03, C7 −0.10) |
| Row 24 booked against CAP-7 after the adopted capacity trim (check 6) | +0.32 | batch 7: about $6.2B in FY2040, not $10.8B |
| The care delays at the full model; the restorations' growth (RF-493) | +0.19 | batch 3b: the delays +0.11, RF-493 +0.08 (no quick estimate) |
| The states' payment | −0.11 | batch 4 |

**The stop rule.** Nothing in the stack drifted unfavourably by more than about a point from what the batches reported: the debt account's last row matches the model (`goal_cost.py --check`, 0 problems), and the largest unfavourable gap in any batch is +0.52 (M1 A, batch 2). Option B landed 0.11 under its sizing. The top rebuild of #658's branch, with main merged, gave 96.635% in FY2056, the figure batch 10 reported. FY2040 debt is 110.38%, about 0.6 point under the plan's 111.0%.

## 3. The checkpoints, and G20 B's path

`DEC-2026-12-05-14`: "The chosen package's FY2040 and FY2050 debt values become checkpoints on the debt account, and G20 B's path for Congress moves to the same line."

| | FY2040 | FY2050 |
| --- | ---: | ---: |
| **The checkpoints** (`goal_cost.py` `CHECKPOINTS`; reset to B's path, `DEC-2026-12-08-06`) | **110.377%** | **101.710%** |
| The checkpoints before option B (batch 11 as first set) | 110.042% | 100.791% |
| G20 B's path for Congress | 110.4% | 101.7% |

After FY2050 G20 B's path follows the same booked line (`DEC-2026-12-08-04`); these years are the path for Congress, not checkpoints:

| | FY2051 | FY2052 | FY2053 | FY2054 | FY2055 | FY2056 |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| G20 B's path for Congress (the booked plan at the close, with option B) | 100.79% | 99.93% | 99.08% | 98.26% | 97.48% | 96.64% |

- **What the checkpoint check does.** `python3 models/tools/goal_cost.py --check` prints the checkpoints beside the booked figures, and the cost line in each PR reports them beside FY2056. While booked debt runs 0.05 point or more above either checkpoint, a new booking row needs Espen's OK by its decision ID, even if it names an offset: an offset that lands after FY2040 does not bring the path back to the FY2040 checkpoint (`fable-2b-design.md` part 2.5). Re-estimates and offsets are reported against the checkpoints but not stopped, as the account's rules already say. `test_goal_cost.py` checks both the committed figures and the rule.
- **G20 B's path** ([memo G20](G20-debt-path-rule.md); [`../2-settlement.md`](../2-settlement.md) part 10; `../5-budget-process.md` part 3.1): P4's booked line with option B, fixed at the close, from 110.4% in FY2040 to 101.7% in FY2050 and on down to 96.6% in FY2056 (under 100% from FY2052); the ratchet no longer stops at 100% (`DEC-2026-12-08-04`). It replaces G23 B's fall to 110% by FY2056 (`DEC-2026-11-25-13`), drawn before the goal became under 100%. The rule's mechanics do not change.
- **The question this left, answered.** The booked plan goes on below 100% (95.3% in FY2056 before option B, 96.6% with it), but the rule's ratchet stopped at 100%. Espen: "target should be to reduce debt as much as possible while still delivering on plan's goals and government responsibilities, so keep path lowering" (`DEC-2026-12-08-04`, For the board, question 2). The path now follows the booked line toward 95%; what runs below it is still split as before.

## 4. Contingent steps for the sized risks without a backup: a fork, and Espen's answer

`DEC-2026-12-05-11` asks for "contingent steps named for each sized risk without a backup, long-term care's included". The R07-R17 packages memo (part 4) recommended naming, for each such risk, "which ladder step switches on", off unless measured debt runs above the checkpoints. The register leaves the choice for RSK-08 and RSK-13 to stage 2 (`DEC-2026-12-05-17`, `-18`).

**The sized risks without a backup that works without a new decision** (`dossiers/foundations/risk/risks.csv`; FY2056 debt if the risk happens and nothing replaces what is lost). "Before" is the register as this batch found it; "now" is after `DEC-2026-12-08-03`:

| Risk | FY2056 points | Backup in the register, before | Now | Standing now |
| --- | ---: | --- | --- | --- |
| RSK-03, the states' payment struck down | +32.3 | None decided: the general fund pays by default; fallbacks named in `states-payment-recheck.md` part 4 | the same, then return-plan items: the reserve trims | named only |
| RSK-07, rates a point above CBO's path from FY2035 | +20.5 | The rate-shock watch: a projection, then a plan to Congress | the same; return-plan items: the reserve trims | named only |
| RSK-04, revenue yields short together | +14.7 | None | return-plan items: the reserve trims | named only (was none) |
| RSK-13, long-term care use at Urban's estimate | +14.5 | A contingent ladder step; which one is for stage 2 | return-plan items: the reserve trims; no ladder step held back | named only |
| RSK-05, employers pass on half their health savings | +6.8 | None | return-plan items: the reserve trims | named only (was none) |
| RSK-06, the VAT never enacted | +6.5 | The base rate rises to about 4.5% (memo G23) | the same; return-plan items: the reserve trims | named only |
| RSK-08, defense grows with the economy after FY2036 | +6.2 | A contingent ladder step; which one is for stage 2 | return-plan items: the reserve trims; no ladder step held back | named only |

RSK-01 and RSK-02 have backups in the law (G13's base-rate steps). RSK-09 to RSK-12 are not sized.

**Why no step can be named without Espen.**
- **The ladder has no step left to hold back.** G20 B's ladder is G19 B's steps, kept in G24 B: the outside fix (S12) and the deduction limits (S13) from FY2037, and the AGI surtax (S14). P4 then brought the surtax forward to FY2037 and added its third point (S23). All of them are booked and on by default. A contingent step would have to be a new revenue measure, which changes who pays: Espen's decision.
- **The reserve trims cannot be a switch.** Espen kept seven trims in reserve as "the next steps if the package's figures worsen" (`DEC-2026-12-06-05`: housing stage 2 at half, the state option, nursing-home residents' share, down-payment awards, housing stage 3 two years later, SNAP's earned-income deduction, paid leave 10% lower). Together they are worth about **−2.2 points** of FY2056 debt (a quick estimate, the fund rates held as booked; about −0.7 in FY2040). But a trim that switches on when debt runs high is an automatic cut, which G20 B rules out (`DEC-2026-11-25-06`: "no automatic cuts"). They fit the rule only as items for the President's return plan, which Congress votes on.
- **A larger VAT is priced but not decided.** Memo R07-R17-P4 part 3 prices the package at about 4% and about 5%. Espen chose 2.88% and declined a VAT at the packages' levels (`DEC-2026-12-05-10`); a contingent VAT step is a new commitment.
- **The health contribution's base rate is not a ladder step** (G28 A, `DEC-2026-11-25-32`), and it already carries G13's backstop for RSK-01 and RSK-02 and the named backup for RSK-06.

**So this batch named no step and put the choice to Espen** (For the board, question 1). **Espen chose (a)** (`DEC-2026-12-08-03`): "(a) for question on backups for seven risks". The seven reserve trims (`DEC-2026-12-06-05`, about −2.2 points) are named as the first items a President's return plan under G20 B must consider. They are not an automatic switch: the return plan is a plan Congress votes on, as G20 B requires. The register now says so for all seven risks (the table's "now" column), each with standing "named only"; RSK-04 and RSK-05 move up from "none". RSK-08's and RSK-13's "which step is chosen in stage 2" is settled: no revenue step is held back for them, and their backup lands on a later Congress, not on G20 B's ladder. No booked figure moves. As the agent's reading said, (a) needs no new commitment but is not a switched-on step; `DEC-2026-12-08-03` accepts it as the answer to `-11`.

## 5. The goals at the close

| Goal | Value | Passes | Note |
| --- | --- | --- | --- |
| Debt under 100% of GDP in FY2056 (`DEC-2026-12-03-01`) | 96.64% | yes | 3.36 points of room |
| The 95% aim (`DEC-2026-12-05-11`) | 96.64% | **no, by 1.64** | accepted at about 98.6% for now (`DEC-2026-12-06-01`); 0.34 before option B |
| B3: no more than 10% of working-age households without children in Q1-Q4 lose over 3% | 6.97% | yes, on the FY2030-39 average, and 10.5% or under in every year | by year FY2034-39: 10.4%, 8.6%, 9.2%, 10.3%, 10.4%, 10.5%; over 10% in FY2034 and FY2037-39, by 0.46 point at most (memo [b10](R07-R17-stage2-b10-b3-guard.md) part 3; 9.07% on the average and over 10% in every year from FY2034 before option B) |
| A2: workers in Q1-Q4 who come out ahead | 81.7% | reported | |
| F2: every fifth below the top ahead in every year from FY2030 | thinnest +$181 (Q4, FY2030) | yes | |
| Social Security's 75-year balance | +0.24% of taxable payroll | yes | the general fund's transfer for the VAT's price step (`DEC-2026-12-07-01`), merged from main (#655) |

The FY2040 primary balance is a surplus again: **+$418.0B** (`whole-federal-borrowing-bridge.csv`, case `mixed`; +$447.4B before option B). Batch 4 loosened `test_whole_federal_report.py`'s check to "above −$100B" while the costs ran ahead of the offsets; this batch restores it to "above zero", and it passes.

## 6. RF-015: the general fund in FY2035-39

`DEC-2026-12-01-17` sent the FY2035-39 general-fund shortfall to R07-R17. The measure is the agenda's incremental general-fund primary balance against current law (`recovery-budget-paths.csv`, `agenda_gf_primary_bn`, case `mixed`), not the whole budget: the whole budget still runs a deficit in every year.

| $B (a positive figure is a shortfall) | FY2029 | FY2030 | FY2031-34 | FY2035 | FY2036 | FY2037 | FY2038 | FY2039 | FY2040 |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Main before the stack (#649) | 74.8 | 98.4 | short in 3 of 4 | 99.3 | 325.9 | 215.5 | 179.8 | 113.7 | −259.5 |
| P4 as booked, the guard at 0 | 78.0 | 62.7 | margin in all 4 | −248.3 | 41.2 | −302.5 | −339.4 | −403.6 | −615.8 |
| **With option B** | **78.0** | **62.7** | margin in all 4 | **−223.8** | **66.6** | **−276.1** | **−312.0** | **−375.2** | **−586.3** |

- **FY2035-39 now closes in four years of five.** One year is still short: **FY2036, by $66.6B** ($41.2B before option B, whose credit adds $25.4B that year). That year the general fund's transfer to the health fund rises from $138.7B to $517.8B, as the health fund's spending grows by about $584B and the long-term care benefit starts (January 1, 2036), one year before the surtax and its third point start in FY2037 (a reading of the model's lines, not a decomposition).
- **FY2029 and FY2030 are short** ($78.0B and $62.7B), outside RF-015's window. The FY2029 cash items the ledger still carries (RF-068, RF-084) bear on the first of them.
- **RF-015 is reported, not closed.** Whether the one short year needs a booked fix (for instance a surtax start one year earlier) is a decision; nothing here books one.

## 7. Deferred

**C6 and row 13's public-builder half: deferred to the demand-responsive replacement under `DEC-2026-12-04-48`.** Espen: "when replaced. make sure to account for how financing is booked vs how outcomes and their timelines are booked". The results of record credit the public builder's lines about eight years early; that is fixed when the demand-responsive energy model replaces those results, not by a separate booking now. So neither is booked in stage 2 (the lead's decision for batch 5b, option b).
- **C6's range** (FY2056 debt): **+$133B, about +0.3 points,** without the builder's share; **+$273B, about +0.65 points,** with the early credit taken out. **The decided-but-unbooked list's +$215B (`once:2036:215`, +0.52 in the 98.6%) matches neither.**
- **Two records conflict with `DEC-2026-12-04-48`:** the booking plan's batch 5 row (C6 and the builder's lines booked in 5 "or 5b") and the ledger's RF-052 ("booked with R07-R17"). Both are left for whoever next updates the plan and the ledger row; this batch edits neither.

**Ledger rows the plan leaves owed** (booking plan, part 1):
- **RF-070 and RF-071** (credits split on CBO's convention): done for each credit the batches touched; **LAB-5, INC-1, INC-4, HLT-1 and the worker transition credit stay owed.** INC-1's B3 tier (batch 10) is booked at zero, so it is now booked as option B, so its split is owed with the others.
- **RF-072, RF-094 and RF-100** (unpriced items: HLT-7.18, SS-8, the caregiver credit, CLI-7C, HLT-1.03, the corporate fiscal-year filers): stay owed; none was on the decided-but-unbooked list.
- **Outside this package,** as the plan lists them: RF-053 (the energy engine's 2026 batteries, at its next rebuild); RF-084 and RF-068 (FY2029 appropriations and cash, wait for the R24 engine); RF-467 (the A2 base, a design question for Espen); RF-069 (display only).
- **RF-015:** reported in part 6, still open for its FY2036 year.

**Owed from #658's review** (`f857b58`):
- **The stack cap does not net the 2 surtax points G24 B already booked from FY2040 (RF-560, needs a booking).** Batch 6 rules that each surtax point on a capped holder's imputed return cuts the wealth tax by about $7.5B (FY2040), and nets only P4's added points by it (S04 in `settlement.json`). The 2 points G24 B booked from FY2040 are not netted: **about $15B in FY2040, rising to about $26B by FY2056, about +0.4-0.5 points of FY2056 debt** by the batch's own split, now booked as revenue the cap would take back. Not booked here.
- **The specification's CAP-7 allocation has to be re-cut to the trimmed CAP-7.** Since batch 7 (P4 row 24) the budget books CAP-7 at $232.7B over FY2030-39 and **$31.0B in FY2040, below part G's agency-by-agency allocation of $249.5B and $32.5B** (`democratic-renewal/4-specification.md`, CAP-7.01; `6-cost.md`, part 1.3). The allocation no longer fits inside the booking, and memo 10's sustained contingency is gone. The re-cut is owed to democratic renewal's specification; no booked figure moves with it.

**Not booked by decision:** the DHS rescission (`DEC-2026-12-06-07`, about −0.16 if a balance remains); the reserve trims (`-05`); the items left as decided (`-06`).

**The 75-year test passes at +0.24% of taxable payroll** with main's transfer (`DEC-2026-12-07-01`), which moves no booked debt.

## What would change this

- **If the stack is restacked on a main that has moved,** every figure here moves with it. The checkpoints do not: they are fixed at 110.377% and 101.710% (B's path, `DEC-2026-12-08-06`) unless Espen resets them again. A restack that lands above them needs Espen's OK on its booking rows.
- **If Espen later enacts a contingent revenue step** (question 1's option b), the register's backups for the seven risks change again and the scenario app's switches follow (`DEC-2026-12-06-11`); no booked figure moves, since such a step is off unless debt runs above the path.
- **If C6 is booked when the energy model is replaced,** FY2056 debt rises by about 0.3 to 0.65 points, to about 96.9-97.3%, and FY2050 by part of that, so above its checkpoint: that booking would need Espen's OK.

## For the board

- **Done:** R07-R17 stage 2's close-out. P4 as booked with the B3 guard's option B: FY2056 debt 96.64% (goal under 100% passes; the 95% aim missed by 1.64), FY2040 110.38%, FY2050 101.71%; FY2040 deficit $1,910.2B (3.53% of GDP). The full model landed 1.96 points better than the plan's 98.6%: the tier decided later (−1.80), C6 deferred (−0.50), the full model (−1.18, mostly C4's shape), less +0.22 of quick-estimate drift and option B's +1.29. Checkpoints reset to B's path at 110.38% and 101.71% (`DEC-2026-12-08-06`); G20 B's path moved to them and, after FY2050, follows the booked line to 96.6% in FY2056 (`DEC-2026-12-08-04`). The seven sized risks without a working backup name the reserve trims as return-plan items (`DEC-2026-12-08-03`). FY2040 primary balance test back to a surplus (+$418.0B).
- **Next:** #658 carries batches 4-11 to main as one tier-3 PR.
- **Questions for Espen (1 and 2 answered December 8):**
  1. **Answered: (a)** (`DEC-2026-12-08-03`; Espen: "(a) for question on backups for seven risks"). **The contingent steps (`DEC-2026-12-05-11`).** No unbooked ladder step is left, and G20 B allows no automatic cuts. Seven sized risks have no working backup (part 4). Options: (a) name the reserve trims (`DEC-2026-12-06-05`, about −2.2 points) as the items a return plan must consider first, not a switch; (b) enact a contingent revenue step, such as a VAT step above 2.88% (priced at about 4% and 5% in memo R07-R17-P4), off unless measured debt runs a point above the path for two years; (c) leave the seven risks as reported, without backups, and rely on the return plan and the 4.66 points under 100%. The agent's reading: (a) is the only one that needs no new commitment, but it does not meet `-11`'s "contingent steps" on its own.
  2. **Answered: follow the booked line** (`DEC-2026-12-08-04`; Espen: "target should be to reduce debt as much as possible while still delivering on plan's goals and government responsibilities, so keep path lowering"). **G20 B's path below 100%.** The path stopped at 100% from FY2051 (the ratchet); the booked plan runs to 95.3% in FY2056. Keep the stop, or let the path follow the booked line toward the 95% aim? The path now follows it: with option B, 100.79% in FY2051 to 96.64% in FY2056 (part 3).
  3. **Answered since:** B3 read over 10% in every year from FY2034 with the guard at zero; Espen chose option B (`DEC-2026-12-08-02`, `-05`) and reset the checkpoints to its path (`-06`). B3 is now 7.0% on the average and 10.5% or under in every year. RF-015 leaves FY2036 short by $66.6B.

## How it was measured, and its limits

- **The figures** are the common rebuild's: `models/data/whole-federal-budget.csv` (booked plan), `models/data/goals.csv` and `models/data/debt-account.csv`, read by `python3 models/tools/goal_cost.py` and `--check` on this branch.
- **The quick estimates** are the batches' own, as their debt-account rows record them; the plan's 98.6% and the leftover C6 and row 13 arguments are from `R07-R17-P4-trims-pricing.py` as it stands on this branch. The reserve trims' −2.2 points are that script's `trims()` with the health and education rates held, run in scratch; nothing is committed from it.
- **The bridge's splits are estimates** where marked: the tier's −1.80 is a quick estimate inside batch 6's full figure, and the +0.22 is what is left between the plan's table and the batches' quick estimates.
- Project arithmetic on the project's exploratory models, not official scores.
