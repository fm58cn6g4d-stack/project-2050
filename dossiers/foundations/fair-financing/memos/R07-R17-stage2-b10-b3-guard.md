# Memo R07-R17 stage 2, batch 10: the B3 guard, booked as option B

Role: the booking memo for batch 10 of [the booking plan](R07-R17-stage2-booking-plan.md): the B3 guard as Espen chose and shaped it (`DEC-2026-12-06-13`, then `DEC-2026-12-08-02`, `-08-05` and `-08-06`), sized and booked. Status: **booked, December 8, 2026: INC-1's upper tier at 5.09% of pay between $70K and $100K, from tax year 2034; full model run.** Figures are from this branch's full rebuild; the top rebuild of the combined batches 4-11 branch (#658, with main) gave the same debt figures to the thousandth and the same B3 by year to a tenth. [`R07-R17-stage2-b10-b3-guard-pricing.py`](R07-R17-stage2-b10-b3-guard-pricing.py) reproduces part 3's B3 readings; [`R07-R17-stage2-b10-sizing/`](R07-R17-stage2-b10-sizing/README.md) holds the sizing scripts and `options.json` behind part 2. Written by `session_01UQzgBt7rkeNyN2cU7cDEwN` on `claude/r07-r17-stage2-b3-guard`.

## The whole federal budget first

With batches 2-10 booked, the federal government runs an overall deficit of **$1,910.2B in FY2040 (3.53% of GDP)**. Debt held by the public is **110.38% of GDP in FY2040, 101.71% in FY2050 and 96.64% in FY2056**, under the goal of 100% (`DEC-2026-12-03-01`) and 1.6 points above the 95% aim (`DEC-2026-12-05-11`) (`python3 models/tools/goal_cost.py` on this branch).

| Item | FY2040 debt | FY2050 debt | FY2056 debt |
| --- | ---: | ---: | ---: |
| Booked through batch 9 | 110.04% | 100.79% | 95.34% |
| The B3 guard, option B, as booked (full model) | **+0.34** | **+0.92** | **+1.29** |
| After batch 10 | **110.377%** | **101.710%** | **96.635%** |
| The same in batch 10's static sizing | 110.448% | 101.806% | 96.75% |

`DEC-2026-12-08-06` resets the FY2040 and FY2050 checkpoints to this path, with no offset: **110.377% and 101.710%** on this rebuild (batch 11 holds the checkpoints).

## Plainly

- **B3 now holds in nearly every year.** Read year by year, it is 10.5% or under in every year FY2030-39, and over 10% only in FY2034 and FY2037-39, each by 0.5 point or less. On the decade average it falls from 9.1% to 7.0%.
- **What it costs.** About $29.4B in FY2040 (0.054% of GDP) and +1.29 points of FY2056 debt, a little under the sizing's $30.6B and +1.40, mostly because the model pays each tax year's credit in the next fiscal year.
- **Who gets it.** About 22.6 million tax units, workers without children with pay over $70K. It is aimed at the households over B3's line, but it cannot pick them out: it reaches 90% of them, and 24% of its money lands on them.
- **What it brings with it.** Refund holds and audit exposure of the EITC kind for those 22.6 million filers, and a phase-out that takes about 5 cents of each dollar of AGI between $100K and $130K (part 5).

## 1. The decision trail

1. **`DEC-2026-12-06-13`**: the B3 guard through the earned income credit (option A of memo R07-R17-stage2-b3-g11): an upper tier of INC-1's childless credit, about 0.5% of pay up to $20K, phased out at $90-130K, from 2035, sized on the booked rows. On the booked rows B3 read 9.07% on the decade average, so batch 10 first booked it at a rate of 0.
2. **`DEC-2026-12-08-02`**: "hold it to every year if possible, or nearly every year". Read each year, B3 was over 10% in every year from FY2034 (13.7% in FY2034, 14.2% in FY2039), because the health contribution's waves peak in FY2034.
3. **`DEC-2026-12-08-05`**: "Go with B for 10% line". The tier is reshaped to aim at the households over the line (part 2's option B).
4. **`DEC-2026-12-08-06`**: "Reset the checkpoints to B's path". No offset is sought; the FY2040 and FY2050 checkpoints follow the path with B booked.

## 2. The options Espen chose from

Batch 10's sizing (static: the household model's rule on the 2029 tax units at full take-up, each year's B3 read on that year's rows, the debt by `fiscal_path.py`'s roll-forward of the booked path; tax year counted as fiscal year). Figures from `options.json`; B'+timing from `t13.py`. Debt points are against the booked path through batch 9 (FY2056 95.34%).

| Option | Design | Rate (most a worker gets, 2026 $) | B3 FY2034-39 | Years over 10% | B3 average | Cost FY2040 | FY2040 / FY2050 / FY2056 debt | FY2056 change |
| --- | --- | ---: | --- | --- | ---: | ---: | --- | ---: |
| 1 | `-06-13`'s shape (pay to $20K, phase-out $90-130K), every year, from TY2034 | 4.52% ($904) | 8.3, 8.1, 8.9, 9.7, 9.9, 10.0 | none | 7.1% | $103.2B (0.19%) | 111.41 / 104.21 / 100.08 | +4.74 |
| 1b | the same, each year 10.5% or under | 3.81% ($762) | 9.1, 8.6, 9.3, 10.2, 10.4, 10.5 | 2037-39 | 7.5% | $86.9B (0.16%) | 111.20 / 103.67 / 99.33 | +3.99 |
| A | pay $70-100K, phase-out $100-130K, every year, from TY2034 | 6.52% ($1,956) | 10.0, 8.1, 8.3, 9.5, 9.6, 9.8 | none | 6.4% | $39.2B (0.072%) | 110.56 / 102.09 / 97.14 | +1.80 |
| A-path | A's shape at each year's own rate | 0-6.52% by year | 10.0 in each year | none | 7.0% | $36.3B (0.067%) | 110.46 / 101.93 / 96.94 | +1.60 |
| **B (chosen)** | **A's shape, each year 10.5% or under** | **5.09% ($1,527)** | **10.4, 8.6, 9.3, 10.3, 10.4, 10.5** | **2034, 2037-39** | **7.0%** | **$30.6B (0.056%)** | **110.45 / 101.81 / 96.75** | **+1.40** |
| B' | A's shape from TY2035, every year but FY2034 | 6.04% ($1,812) | 13.7, 8.2, 8.6, 9.8, 10.0, 10.0 | 2034 | 7.0% | $36.3B (0.067%) | 110.46 / 101.92 / 96.93 | +1.59 |
| B'+timing | B' with the health contribution's FY2034 wave ($253B) collected in FY2031-33 instead | 6.04% ($1,812) | 10.0, 8.2, 8.6, 9.8, 10.0, 10.0 | none | 7.0% | $36.3B (0.067%) | 110.41 / 101.87 / 96.88 | +1.54 |

FY2030-33 read 0.2, 0.3, 0.5 and 4.5% under every option except B'+timing, where the earlier collection raises FY2031-33 to 0.5, 0.8 and 6.6%.

- **Why the shape matters.** `-06-13`'s shape pays 71 million tax units, mostly below the households that lose; it needs $100B a year and takes FY2056 debt to 100.08%. Aiming the tier at pay of $70-100K and phasing it out at $100-130K reaches the losers for about a third of the cost.
- **Not chosen:** A (every year, +1.80); A-path (every year, but the rate changes each year, which the credit cannot do cleanly); B' and B'+timing (the timing alternative, below); `-06-13`'s shape (every year, FY2056 at 100.08%); and leaving B3 on the decade average.
- **The timing alternative, recorded as not chosen.** The FY2034 peak is the health contribution's wave (row HCUwg) landing a year before the full contribution and the VAT. Collecting 57% of FY2034's wave in FY2031-33 instead brings FY2034 to 10% with no credit in that year and lowers FY2056 debt by about 0.05 points; deferring it to FY2035 pushes FY2035 to 15.1%, and waiving it costs +0.65 points (`t10.py`). It changes the health contribution's path (`DEC-2026-12-06-03`), so it stays Espen's call. `-08-05` records the every-year version with this timing ("B+") at about +1.42 points; this branch's rerun gives +1.54 with B' at a uniform rate and +1.46 with B' at each year's rate (`t13.py`).

## 3. Option B as booked, and what the full model gives

**Where it is booked.**

| Piece | File | As booked |
| --- | --- | --- |
| The rule | `models/tools/household/rules.py`, `INC1_UPPER`, `inc1_upper_tier` (MOD-household 0.18.0) | `rate` 0.0509 of each worker's pay (head and spouse each) between `pay_floor` $70,000 and `pay_cap` $100,000; phase-out `po_start` $100,000 to `po_end` $130,000 of AGI, doubled on a joint return; `first_tax_year` 2034; 2026 dollars indexed as the EITC's (chained CPI-U, $10 steps); working-age units (no head or spouse 65 or over) with no qualifying child; refundable, on the EITC's line and Schedule EIC, with W-2 matching |
| The budget line | INC-1U in `ledger-bills.csv` (rail R1, general fund), `fiscal-years.csv`, `fiscal-profiles.csv` (GDP after FY2039, all continuing), `provisions.csv`; outlay on the EITC's account (`policy-accounts.csv`) | Each tax year's credit paid in the next fiscal year, as INC-1's credit is: $24.5B in FY2035 (tax year 2034) rising to $28.4B in FY2039 and **$29.4B in FY2040**; $0.132T over FY2030-39 (range $0.112-0.145T) |
| The household row | INC1U in `incidence-rows.csv` with its profile in `incidence-phase-in.csv`; key `inc1_upper` (`keys.csv`, measured on the rule; typed shares in `incidence-keys.csv`) | Tax years 2034-39 in D3's years FY2034-39 ($0.160T), each year grown as the B3 test grows income |
| The derivation | `models/bookings/b3_guard_booking.py` (`--write`, `--check`; `run-all.sh` runs the check) | The ledger row, the household row, its profile and the key from the rule |
| The debt account | `#658` (batch 10's row), kind booking | +1.29 points of FY2056 debt; Espen's OK `DEC-2026-12-08-05`. No new offset was sought for option B: `DEC-2026-12-08-06` resets the checkpoints to B's path instead. On the debt account the row is summed into #658's one booking row, whose `offset` cell names #658's own offset row (batches 6-9), so the PR's bookings are covered inside it |

**The full model against the sizing.**

| | Static sizing | Full model (this branch) |
| --- | ---: | ---: |
| Cost FY2040 | $30.6B (0.056% of GDP) | $29.4B (0.054%) |
| FY2040 debt | 110.448 (+0.41) | 110.377 (+0.34) |
| FY2050 debt | 101.806 | 101.710 |
| FY2056 debt | 96.75 (+1.40) | 96.635 (+1.29) |
| Tax units paid | 22.6M | 22.6M |
| Over-line households reached (FY2039) | 90%, 24% of the cost on them | 90%, 24% of the cost on them |
| B3, decade average | 7.0% | 7.0% (6.99%) |

The difference is the credit's timing. The sizing counted tax year 2034's credit in FY2034; the model pays it in the filing season after, so FY2040 carries tax year 2039 ($29.4B, not tax year 2040's $30.6B), and every year's payment is a year later. That lowers the debt effect by about 0.1 point. The household side counts the tax year, so B3 by year is unaffected.

**B3 by year, before and after** (each row reweighted by its own year path, the 3% line drawn on that year's income; the pricer beside this memo):

| FY | 2030 | 2031 | 2032 | 2033 | 2034 | 2035 | 2036 | 2037 | 2038 | 2039 | Average |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Before (tier at 0) | 0.2% | 0.3% | 0.5% | 4.5% | 13.7% | 11.2% | 12.2% | 13.5% | 13.9% | 14.2% | 9.1% |
| **After (option B)** | 0.2% | 0.3% | 0.5% | 4.5% | **10.4%** | **8.6%** | **9.3%** | **10.3%** | **10.4%** | **10.5%** | **7.0%** |
| Sizing | 0.2% | 0.3% | 0.5% | 4.5% | 10.4% | 8.6% | 9.3% | 10.3% | 10.4% | 10.5% | 7.0% |

The full model matches the sizing to a tenth in every year. Read on FY2035-39 alone, B3 is 10.1% (13.2% before).

## 4. Who loses, and why the EITC cannot aim better

The households over the line in FY2034-39 are mostly working-age people without children in the third and fourth fifths, with middle pay, who have **thin or no employer coverage today**. The single plan's health contribution (rows HCUwg and HCUg) takes a share of their pay, but they gain little from the end of employee premiums (row H7w), because they pay few premiums now. Households with the same pay and employer coverage come out ahead.

The EITC sees pay and AGI on the return. It does not see whether a worker had employer coverage. So a tier aimed by pay and income reaches the losers only by reaching everyone in their pay band: 90% of the over-line households get it, but 76% of its money goes to households that were not over the line, and 46% to households outside the B3 group (mostly in the top fifth). A credit keyed to prior coverage would aim better, but it needs a record the IRS does not hold and a new test on the return. That is the opposite of the design lens (`DEC-2026-11-09-13`), and it was not among the options.

## 5. What this route costs in burden

Running the guard through the earned income credit uses machinery that exists (`DEC-2026-11-13-08`): the same return line, Schedule EIC, W-2 matching and no new form. It also brings that machinery's review to filers it has never reached.

- **Refund holds and audit exposure for about 22.6 million tax units with pay over $70K.** A tier claimed on the EITC's line falls inside the IRS's EITC screens, including the PATH Act's pre-refund hold: refunds on returns claiming the credit are held until mid-February. EITC claims are among the IRS's most-examined, mostly by correspondence audit. Under option B, filers up to $130,000 ($260,000 joint) would see their whole refund held for a credit of at most about $1,527 a worker.
- **A phase-out marginal rate of about 5 cents per dollar of AGI between $100K and $130K** ($1,527 withdrawn over $30,000 for one worker; $3,054 over $60,000 for a couple who both earn $100K or more). Option A's 6.52% rate would have made it 6.5 cents.
- **The EITC's record.** Treasury estimates that **27.3% of EITC payments in FY2024 were improper, $15.9B of $58.4B**, after 32.0% in FY2022 and 34.3% in FY2023 (Treasury, Agency Financial Report FY2024, https://home.treasury.gov/system/files/266/Treasury-FY-2024-AFR-111524.pdf). The Treasury Inspector General for Tax Administration restates the figures and notes that the rate "has been consistently above 22 percent despite the IRS's efforts" (TIGTA, OIG-25-027, June 2025, https://oig.treasury.gov/system/files/2025-06/OIG-25-027-%28Web-copy%2C-508%29.pdf). The estimate is Biden-era executive-branch analysis, checked as usual (`DEC-2026-10-30-01`), and the independent inspector general supports it. An "improper" payment includes claims that could not be documented, not only overpayments.
- **What limits it.** The tier has no qualifying-child test, the credit's main documentation problem. Its amount rests on pay the IRS already sees on W-2s, and on AGI. The risk that remains is self-employment earnings, which no W-2 confirms, and the phase-out band, where misreported AGI moves the amount.
- **The design lens** (`DEC-2026-11-09-13`: guide, don't police). A credit for middle-income workers that draws the EITC's policing is a poor trade under that lens. **The tier should not trigger the PATH Act hold or EITC-specific examination on its own**, or else be counted on W-2 wages only. Either is a design choice for the bill's drafting; neither changes the booked cost, and neither is booked here.

## What would change this

- **B3 moving again.** Batch 11's reconciliation, or a later booking that touches the health contribution's rows, the VAT or the trims, moves each year's reading. The tier's rate was set on FY2039, the binding year; a change there would change the rate needed.
- **Take-up.** The booking is static at full take-up. The ledger's range runs from about 85% take-up to pay growing 10% faster than the price-indexed band.
- **Timing.** The FY2034 reading depends on the health contribution's FY2034 wave; part 2's timing alternative would remove it.
- **Sampling.** B3 counts survey households across a line; no sampling interval is computed, and a few tenths of a point may be within the survey's noise for this group.

## How it was measured, and its limits

- **The full model**: the common rebuild on this branch (`run-all.sh --write`, the settlement booking rerun to a fixed point, the notes), read with `goal_cost.py`. B3 by year and the reach figures: the pricer beside this memo, after the rebuild.
- **The sizing**: `R07-R17-stage2-b10-sizing/`, run on commit `fab5a62d` (the booked rows with the tier at 0). Its README says how to rerun it; it reproduced `options.json` byte for byte.
- The budget line is booked as an outlay in full, as INC-1 is; for workers with pay of $70-100K much of the credit would offset tax liability (a receipt effect). The split moves no total.
