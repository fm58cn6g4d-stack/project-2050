# HS3 and G6 together: a joint re-estimate

Role: the follow-up the C43/HS3 check handed to the estimation-bias work (#717, [`c43-hs3-check.md`](c43-hs3-check.md) part 4; `DEC-2026-12-03-09`; the audit is [`../../notes/estimation-bias-audit.md`](../../notes/estimation-bias-audit.md), #623). It re-estimates HS3 (gains and dividends taxed as ordinary income above $1M) and G6 (gains taxed at death) as one package, says what that would move, and sets out the plan's options. Status: **decided and booked.** Espen chose option 1 with option 3's risk entry (`DEC-2026-12-17-04`, "Keep it broad"). Part 8's run for heirs below the top fifth found B3 past the B3 guard's line, and Espen then chose a per-person floor (`DEC-2026-12-18-01`; the memo is [`hs3-g6-heirs-memo.md`](hs3-g6-heirs-memo.md)). Espen then chose option D: a floor that phases out, deferral for a surviving spouse and the family home spared up to $500,000 a person (`DEC-2026-12-18-01`), paid for by the estate tax at 50% and a quarter point of the AGI surtax (`DEC-2026-12-18-02`). The booking (`models/bookings/hs3_g6_booking.py`, which reads this note's script and `hs3-g6-option-d.py`) books it; RSK-14 names the low end. Parts 1-7 are the estimate as it went to Espen. Figures: [`hs3-g6-joint.py`](hs3-g6-joint.py). Debt figures are `python3 models/tools/goal_cost.py --estimate` (a rule of thumb, not a model run) against booked FY2056 debt of 99.07% of GDP. Dollar figures are nominal billions in FY2040 unless stated.

## The answer in brief

- **#717's gap is mostly a difference in design, not in yield.** It compared the pair's $136.6B with Treasury's package, about $40B on the model's base. But Treasury's package exempts the first $5M of gains a person at death. **G6 is priced at JCT's score of taxing gains at death with no exemption at all** (CBO's option 51, alternative 2: $536B over 2025-34, $77.3B in FY2034; restated by CRFB as $570B over 2026-35, which is where the ledger's $0.70T comes from). G6's label says "above an exemption", but no exemption is stated anywhere, and the price assumes none.
- **So the pair's yield turns on G6's exemption, a choice nobody has made.** Net of GX's 15%, the pair is booked at $122.9B. Re-estimated jointly:

  | G6 design | Joint estimate (range) | Against booked | FY2056 debt (range) |
  | --- | --- | --- | --- |
  | **As priced: no exemption beyond today's exclusions**, the plan's rates on gains at death | **$110B** (90-142) | **−$13B** | **99.8%** (98.0-100.8) |
  | The same, but gains at death keep the preferential rate | $81B (70-101) | −$42B | 101.3% (100.2-101.9) |
  | $250,000 a person | $95B (77-124) | −$28B | 100.6% (99.0-101.6) |
  | $1M a person (Treasury's 2021 design) | $58B (45-79) | −$65B | 102.6% (101.4-103.3) |
  | **$5M a person, portable (Treasury's design since 2022)** | **$32B** (24-47) | **−$91B** | **104.0%** (103.2-104.4) |

- **HS3 on its own is over-booked, as #717 found.** With G6 in place and the plan's stack counted, HS3 adds about **$3B** (0-10) on gains realized in life, against $45.0B booked. What keeps the pair near its booking in the first row is revenue no row books: **HS3's ordinary rates also reach the gains taxed on a decedent's last return**, about $29B (20-41). G6 was scored at today's 23.8% rate.
- **Recommendation (for Espen; part 6):** specify G6 as it was priced, with no exemption beyond today's exclusions (the home exclusion, with deferral, not exemption, for family farms and businesses), and say that the plan's rates apply to gains taxed at death. Then book the central figure as a re-estimate: −$12.8B in FY2040, about +0.7 point in FY2056 (to about 99.8%). Carry the low end, about +1.8 points, as a named yield risk, with the reserve trims as its backstop. An exemption like Treasury's costs about 4.9 points of FY2056 debt that would have to be found elsewhere.

## 1. What the two rows are and how they were scored

| Row | What | Booked FY2040 / FY2056 | Where the figure came from | Decision |
| --- | --- | --- | --- | --- |
| **G6** (REV-G6) | "Tax capital gains at death above an exemption." The exemption is not stated (`ledger-revenue.csv` G6; `legacy/domains/domain-revenue.md` line 52, "scaled (CBO)") | $91.6B / $161.8B; $77.9B in FY2040 after GX's 15% | CBO's revenue options as restated by CRFB: "Tax capital gains at death above an exemption, $570B, 2026-35 (CBO)", times 1.2 for 2030-39, giving $0.70T (`legacy/sources/revenue-channels-and-full-menu.md`, the general fund menu; `1-audit.md` line 75: "CBO option, scaled; pre-2025 law"). CRFB's $570B is its 2026-35 restatement of CBO option 51's second alternative. That option, estimated by JCT's staff, includes accrued gains in the decedent's last return, deducts the tax from the estate tax, and names **no exemption** | In the base since the legacy ledger (Revenue tab), chosen (`agenda.csv` REV-G6) |
| **HS3** | Gains and qualified dividends taxed at ordinary rates above $1M of income: 40.6%, against 20% plus C18's 2 points | $45.0B / $79.5B | A project estimate, $45B (20-70), "net of G6, C18 and G9" (`health-cost-review.md` 2.2, line 217). No score | `DEC-2026-11-15-17`, from January 2029 (`DEC-2026-12-01-02`) |

**How the two fit.** HS3's base is gains realized in life (IRS data in #717). G6's base is gains held until death. Neither books the other's base, so "net of G6" holds for the bases. Neither, though, books the plan's own rates on gains taxed at death (part 2, item 2).

**G6's price, checked.** JCT's FY2034 figure carried to FY2040 on the booked row's own growth is about **$100B** (93-113). Less the plan's larger estate-tax deduction (item 4 below), it is about $92B, the same as booked. **G6 is booked correctly for the design it was priced on.** The question is whether the plan means that design.

## 2. How the pair interacts with itself and the rest of the stack

1. **Realization at death changes HS3's response.** Today a holder can wait until death and pay nothing, which is why measured realization responses are large (stack note, part 3.2). With G6, waiting only defers. That lowers HS3's response, and it is why #717 calibrated to Treasury's package, which has both. HS3 also raises the reward for waiting, so some gains shift from life to death. Under a design that taxes gains at death at the plan's rates, the shifted gains are caught later. Under a large exemption, most are not.
2. **The plan's rates on gains at death are booked by neither row.** A large deemed sale on a last return puts the decedent above HS3's $1M line, so the gain above the line is taxed at 40.6%. C18's 2 points and H1b's 1.2 points of investment-income tax also reach deemed gains. G6 was scored at 23.8% and HS3 is net of G6, so this revenue appears nowhere. Counted with its own response and the estate-tax deduction, it is about **$29B** (20-41) net of GX under the priced design. SS-2's 12.4% and the income and health contributions would add much more if their bases reach deemed gains. That is a design question no decision answers, and none of it is counted here.
3. **The estate tax.** G6's tax is deductible against the estate tax, as in JCT's option. The plan's estate tax (C35: 45% above a frozen $3.5M, beyond G9's return to about $7M) is larger than JCT's baseline (40% above about $7M, the pre-2025 law), so the deduction costs more: about 5-11% of G6. The added tax in item 2 is mostly in taxable estates, so about 30-40% of it is deducted back. Neither C35 nor E1 is booked net of this.
4. **G11 and GX.** Billionaires' gains are taxed each year under G11, so they have none left at death. GX's 15% haircut on G6 covers that overlap. It is kept at 15% of the re-estimated figures, on both sides of the comparison. Under a large exemption billionaires are a larger share of what is left, so 15% may be too small there, which makes the large-exemption rows slightly favorable.
5. **The stack cap (G4 C1, S04) and the wealth tax (HS2).** For holders above $50M the cap holds the wealth tax plus income taxes to 100% of a 6% imputed return. A deemed sale at death can exceed that in one year, so the cap would forgive at most that year's wealth tax for the decedent. Small. HS2 is booked net of G6.
6. **C38 and C43.** Carried interest is already ordinary income under C38. C43's 45% bracket above $5M reaches deemed gains too; its 4.4 points at death are left out here as small and uncounted either way.
7. **Timing.** Both rows start with the 2029 act. G6's path ramps from a half year in FY2030. HS3's path starts at $31.1B in FY2030 with no dip. Scorers show one: holders sell before the new rate starts, which lifts the year before and lowers the first years after (Penn Wharton 2021: −$4B in the first year even with step-up ended). It does not change FY2040 and moves FY2056 debt by less than 0.1 point. A booking should follow the scorers' shape.
8. **Growth after FY2039.** Both rows grow with individual income tax receipts, faster than GDP. The audit (part 3.2) already sized that for all flat-rate rows; the pair is about a tenth of its $205B. It is not redone here.
9. **Households.** G6's incidence key (`death_gains`) puts all of it in the top fifth, 85% in the top 1%. That fits a large exemption. With no exemption, some heirs below the top fifth pay. Gale, Hall and Sabelhaus find almost nothing below the 80th percentile at a $2.22M exemption; no estimate exists at zero. A household run is needed before the priced design is booked as a re-estimate.

## 3. The sources and their grades

All are analysis (scores and models), not data, except the IRS base. Grades follow `dossiers/TEMPLATE.md`. The three the memo's figures rest on are registered: CBO's option 51 (SRC-6603, EV-FIN-100), CRFB's restatement (SRC-6604, EV-FIN-101) and Gale, Hall and Sabelhaus (SRC-6605, EV-FIN-102). The Penn Wharton analyses feed only HS3's small lifetime part and the timing note; they are cited, not yet registered (part 7).

| Source | What it gives | Grade and context | Corroboration |
| --- | --- | --- | --- |
| CBO, *Options for Reducing the Deficit: 2025 to 2034*, option 51 (December 2024; estimates by JCT staff; SRC-6603, EV-FIN-100) | Gains at death on the last return, no exemption named: $536.1B 2025-34, $77.3B in FY2034. Carryover basis: $196.9B | C, analysis. Legislative-branch, nonpartisan; before the 2025 law (which did not change gains rates; its higher estate exemption would raise the score slightly) | Supported by CRFB's restatement and by Gale, Hall and Sabelhaus's static estimate (below); the JCT tax expenditure for step-up (`item7-tax-candidates.csv`, JCT-086) bounds it from above |
| CRFB, "CBO's Revenue Savings Options" (February 2025; SRC-6604, EV-FIN-101) | The same option for 2026-35: $570B (the ledger's source) | C, analysis. Fiscal-restraint nonprofit, restating CBO | Restates CBO; not independent |
| Treasury, FY2025 Green Book (SRC-6601 table; SRC-1802 pp. 79-80) | Ordinary rates on gains above $1M **plus** realization at death and gift above $5M a person: $288.6B 2025-34; $33.8B in FY2033 | C, analysis. Biden-era executive branch, checked as usual (`DEC-2026-10-30-01`). It scores its own proposal, stacked on its 39.6% and investment-tax proposals | Penn Wharton's score of the same package is lower: $239B |
| Penn Wharton Budget Model, *President Biden's FY2025 Budget Proposal* (May 2024) | The same package: $239B 2025-34; $25-29B a year in FY2032-34 | C, analysis. University model, no stake | Qualifies Treasury, below it |
| Penn Wharton, *Revenue Effects of President Biden's Capital Gains Tax Increase* (April 2021) | Rates to 39.6% above $1M: **−$33B** over 2022-31 with step-up kept; **+$113B** with step-up ended ($16B in FY2031) | C, analysis | The independent finding #717 cited; consistent with CRS and the realization literature (stack note, part 3.2) |
| Penn Wharton, *The Biden Tax Plan* (January 2020) | Stacked: step-up ended $204B, then ordinary rates above $1M $173B (2021-30); $30B and $18B in 2030 | C, analysis | Gives the lifetime share of a package with both: about 0.4 |
| Penn Wharton, *Capital Gains Taxation and Deferral* (March 2022) | Realization at death above $1M with a top gains rate of 40.8-43.4%: $400B over 2022-31; $941B over 2032-41 | C, analysis | Shows a broad death base at high rates is large; a broader rate than HS3's |
| Gale, Hall and Sabelhaus, Brookings (2024 report; January 2025 summary; SRC-6605, EV-FIN-102) | Static revenue in 2021 of taxing gains at death at 23.8%: $59B with no exemption, $27B at $1M, $19B at $2.22M | C, analysis. Working paper on Survey of Consumer Finances data; authors favor the reform | Its no-exemption level fits JCT's (JCT keeps about two thirds of a static figure grown to 2026). Its exemption curve is the only public one, so the exemption rows rest on one source |
| #717's IRS base and calibration (SRC-6214 to -6216; EV-FIN-096 to -099) | Lifetime gains above $1M and the stacked-rate ratios | A, data (IRS); the calibration is D, a project estimate | Built and reviewed in #717; not redone |

## 4. The re-estimate (FY2040, $B, net of GX)

Three parts, each with a range (`hs3-g6-joint.py`):

- **G6 at today's rates.** JCT's FY2034 $77.3B, carried to FY2040 at 3.1-6.5% a year (central: the booked row's own 4.4%), times the share of the base above the exemption, less the larger estate-tax deduction. The exemption share comes from a curve through Gale, Hall and Sabelhaus's points: 46% of the base above $1M, 32% above $2.22M, so about 84% above $250,000, 23% above $5M and 17% above $10M.
- **The plan's rates at death** (part 2, item 2): HS3's 18.6 points on the share above the $1M line, plus 3.2 points on all of it, kept at 70-95% of JCT's yield, less a 30-40% estate-tax deduction. JCT's score is already net of the deduction in its own baseline, so it is first grossed up (divided by 0.76-0.82) and the deduction is taken once.
- **HS3 on gains realized in life,** with G6 in place: the rate part of Treasury's package (0.40-0.55 of #717's $38-40B, from Penn Wharton's 2020 and 2021 splits), less the ordinary-rate premium on Treasury's own deemed gains above $5M (priced as in the line above, at 20.8 points), which that rate part already holds. That leaves about $6B (0-13) before the stack. Then #717's stacked-rate ratio at realization elasticities 0.5 / 0.35 / 0.2 (0.23 / 0.5 / 0.75). The small result fits Penn Wharton's finding that a higher rate on gains realized in life loses money while step-up stays (−$33B over 2022-31).

| G6 design | G6 at today's rates | Rates at death | HS3 in life | **Joint** | Against $122.9B |
| --- | --- | --- | --- | --- | --- |
| As priced (no exemption) | 78.3 (70-91) | 28.8 (20-41) | 3.0 (0-10) | **110.1** (90-142) | −12.8 (−33 to +20) |
| As priced, preferential rate at death | 78.3 (70-91) | 0 | 3.0 (0-10) | 81.3 (70-101) | −41.6 (−53 to −22) |
| $250,000 a person | 66.0 (59-77) | 25.6 (18-37) | 3.0 (0-10) | 94.6 (77-124) | −28.3 (−46 to +1) |
| $1M a person | 35.8 (32-42) | 19.0 (13-27) | 3.0 (0-10) | 57.9 (45-79) | −65.0 (−78 to −44) |
| $5M a person, portable | 17.6 (16-21) | 11.3 (8-16) | 3.0 (0-10) | 31.9 (24-47) | −90.9 (−99 to −76) |
| $10M a couple | 13.0 (12-15) | 8.6 (6-12) | 3.0 (0-10) | 24.6 (18-37) | −98.3 (−105 to −85) |

**Cross-check.** The death parts of the $5M row come from JCT's score alone: about $34B before GX. Treasury's whole package on the model's base is about $40B (#717). The two routes start from different scores, and they leave only about $6B for gains realized in life at today's rates. That fits Penn Wharton: a higher rate on gains realized in life raises little once deaths are taxed, and loses money while they are not. (The lifetime part above is derived from the same difference, so it is not a second, independent check.)

**What this confirms, qualifies and overturns.** It confirms #717 on HS3 alone (over-booked; its central $25-30B was an upper bound that still held G6's help). It qualifies #717's pair comparison: "about a third" held only for Treasury's exemption. It overturns nothing in the audit; it adds G6's unstated exemption as the largest single uncertainty in the unscored-revenue group of part 3.2.

## 5. What a re-estimate would move

`goal_cost.py --estimate yearly:2030:<share of GDP>`; the FY2040 gap is spread as a share of GDP from FY2030.

| If re-estimated to | FY2040 revenue | FY2040 debt | FY2056 debt | Goal |
| --- | --- | --- | --- | --- |
| As priced, central (low / high) | −$12.8B (−32.8 / +19.5) | +0.3 (+0.7 / −0.4) | **99.8%** (100.8% / 98.0%) | Passes at the central figure; fails at the low end |
| As priced, preferential rate at death | −$41.6B | +0.9 | 101.3% | Fails |
| $250,000 a person | −$28.3B | +0.6 | 100.6% | Fails narrowly |
| $1M a person | −$65.0B | +1.4 | 102.6% | Fails |
| $5M a person, portable | −$90.9B | +1.9 | **104.0%** | Fails |

Every row crosses the gate's 0.05-point line in both test years, so any re-estimate goes to Espen (`DEC-2026-12-04-36`). A2, B3 and F2: not estimated here. HS3 falls on the top 1%. G6 does too under an exemption of $1M or more. Under the priced design some heirs below the top fifth pay (part 2, item 9), so a household run comes before that booking.

## 6. Memo for Espen: what G6 taxes, and what the plan does about the gap

This part is the decision memo. When the question goes to Espen, it should go by link to this part, not paraphrased.

**The fork.** G6, the tax on gains at death, was priced as if almost every estate pays it, but its exemption was never decided. That is a choice about who pays, so it is Espen's. The answer sets how much of the pair's $123B in FY2040 is real.

**Option 1. Keep G6 as it was priced, and let the plan's rates reach gains taxed at death (recommended).**
- What it means: no exemption beyond today's exclusions (the $250,000/$500,000 home exclusion and gifts to charity), with tax on family farms and closely held businesses deferred while the family keeps them, not forgiven. Gains on the last return are taxed like any other income, so above $1M they meet HS3's rate. JCT's option names no rule for spouses; deferring the tax to the second death, as Treasury's design does, would lower the early years and is not priced here.
- Cost to the goals: re-estimate −$12.8B in FY2040; FY2040 debt about +0.3 point; FY2056 debt about +0.7 point, to about 99.8% (range 98.0-100.8%). No offset is needed at the central figure; the goal holds with about 0.2 point to spare.
- Burden: many more estates file, and heirs of ordinary savers with large gains pay something. Basis records are the main cost; a default-basis rule (Gale, Hall and Sabelhaus suggest 10% of value) keeps it simple. Canada treats death as a realization event; the United States enacted a milder cousin, carryover basis, in 1976 and repealed it in 1980 before it took effect (both EV-FIN-102). **Not yet measured:** how much heirs below the top fifth would pay. A household run comes before this design is booked (part 2, item 9), so Option 1's effect on A2, B3 and F2 is unknown, though likely small.
- Variant 1b, a $250,000 per person floor to spare small estates the filing: about −$28B, FY2056 about 100.6%, so it needs about $16B more in FY2040 from elsewhere.

**Option 2. Choose a Treasury-style exemption and offset the loss.**
- What it means: $5M a person, portable, as in every Biden Green Book since 2022, or $1M a person, as in 2021 and the STEP Act.
- Cost to the goals: at $5M, −$91B in FY2040; FY2040 debt +1.9 points; FY2056 about 104.0%, so about $80-90B a year in FY2040 must be found elsewhere to hold the goal. At $1M: −$65B; FY2056 about 102.6%.
- What it buys: the tax reaches only large estates, which is simpler and easier to pass. The offset would come from the reserve trims (`DEC-2026-12-08-03`) or another source, at a size not yet matched by anything on the menu.

**Option 3. Book a range and a backstop.**
- What it means: whatever is chosen above, book the central re-estimate now, and carry the gap to the low end as a named yield risk with a backstop, so a shortfall shows up and is answered.
- Cost to the goals: with option 1, the central +0.7 point is booked and a further +1.0 point (to about 100.8%) sits in the risk register; the backstop is the first reserve trims, which the rules already name as the return plan's backups for sized risks.
- What it does not do: it does not settle G6's exemption, so on its own it is incomplete.

**Not an option worth taking: leave the pair as booked.** HS3 alone is about $42B over-booked, and the booking that hides it rests on rates at death no row states.

**Recommendation: option 1 with option 3's risk entry.** The evidence supports it: the booked figure is JCT's own score of the priced design, and the cross-check against Treasury's package holds. Option 2 is a fair choice too, but it is a choice to spend 3½-5 points of FY2056 debt on a smaller tax, and it needs an offset of that size.

**The question for Espen, in plain words:** G6, the tax on gains at death, was counted as if nearly every estate pays it. Should it stay that broad, with family farms and businesses deferred, which keeps the debt goal within reach? Or should it exempt the first $1M or $5M a person, as Biden proposed, which costs about 3½ to 5 points of FY2056 debt that would have to be cut elsewhere?

## 7. Follow-ups (not done here)

1. **Booking: written, waiting on the heirs memo** ([`hs3-g6-heirs-memo.md`](hs3-g6-heirs-memo.md)). After Espen's answer: a re-estimate pair in the debt account (HS3 on life gains, and the rates at death under its own label), with G6 restated to its design, HS3's first years shaped to the scorers' timing, and a household run if the priced design is kept.
2. **Register the remaining sources**: the four Penn Wharton analyses, with #717's owed evidence entries for SRC-6600 to -6602, Agersnap and Zidar and CRS R48562.
3. **Decide whether SS-2 and the income and health contributions reach deemed gains at death.** It is revenue and a rate question at once (the stack cap, G4 C1).
4. **The scenario app's G6 card,** if one is built, should name the exemption the price assumes.
5. **A joint score** of HS3, G6, G11, SS-2, HS2 and the estate tax still settles all of this better than any calibration (#717 part 6, item 3).

## 8. The run for heirs below the top fifth (December 17, before booking)

Part 2, item 9 asked for this run before the priced design was booked. Option 1's tax on gains at death was moved off `death_gains` (all of it in the top fifth, 85% in the top 1%) and onto the capital-income key, so heirs below the top fifth pay a share of it. The tax moved was G6 restated, net of GX, plus the 3.2 points of C18 and H1b that reach every deemed gain: $86.2B in FY2040. HS3's 18.6 points reach only gains above $1M and stay with the top.

The share on the key is 15% (1, 2, 4 and 8% in Q1-Q4). No source estimates it with no exemption (part 2, item 9), so the key is a proxy (grade D, a project estimate). Twice that share is the bracket.

| Run | A2 | B3, FY2030-39 average | B3, worst year | F2, thinnest |
| --- | --- | --- | --- | --- |
| As booked, no share below the top fifth | 81.7% | 7.0% | 10.4% (FY2039) | +$241 (Q4, FY2030) |
| Heirs pay 15%, in D3 itself (`household_distribution.py`) | not rerun | 7.4% | 10.8% (FY2039); over 10.5% in FY2034 and FY2037-39 | +$31 (Q4, FY2030) |
| Heirs pay 15%, as scenario rows (the full run's method, which also gives A2) | 81.4% | 7.3% | not given | +$124 (Q4, FY2031) |
| Heirs pay 30%, as scenario rows | 81.1% | 7.5% | not given | −$36 (Q4, FY2031): **F2 fails** |

The D3 run is the exact one. The scenario rows add the change outside D3's year shapes, which is why they read F2 in another year.

**What it means.**
- At the central share, no average test crosses its line: A2 falls about 0.3 point, B3 rises about 0.4 point, and F2 stays positive.
- But B3 by year goes past 10.5% in four years. That is past the B3 guard's sizing ("10.5% at most", `DEC-2026-12-08-05`, on `DEC-2026-12-08-02`).
- F2's margin all but goes.
- At twice the share, F2 fails.

So the share was **not booked** then (it is now: option D, booked in #730, puts it in D3), and booking 3 waited for Espen: the options, with each one's debt, A2, B3 by year, F2 and checkpoints, are in [`hs3-g6-heirs-memo.md`](hs3-g6-heirs-memo.md). D3 keeps G6, and the new rates-at-death row G6D, on `death_gains`, so no household test moves. The share is carried with the yield risk in RSK-14, for Espen. Two things would shrink it, and weighing them is Espen's, not this note's:
- the spousal rule, deferral to the second death, which is not settled;
- part 6's variant 1b, a $250,000 floor.

**December 18: the floor.** Espen first chose a per-person floor of roughly $150,000-200,000, then option D (`DEC-2026-12-18-01`; the memo, "Option D"). The power-law curve below cannot price a floor that small: it passes 1.0 below about $170,000. So below $1M the script now reads the base as two groups (`kept()`, `heirs_kept()`):
- the estates whose tax reaches heirs below the top fifth, 15% of the base, with gains spread around a mean of about $100,000 (judgment, range $75,000-150,000);
- the rest, a Pareto tail fitted through Gale, Hall and Sabelhaus's $1M and $2.22M points (every estate above about $560,000), each of which also keeps the first $150,000 free.

At $150,000 the joint estimate is $92.8B (75-122), −$30.0B against the booked pair and $17.2B below no exemption. The tables in parts 4-6 are the estimate as it went to Espen on December 17. On this reading, part 6's $250,000 row would be $86.3B (−$36.6B), not $94.6B. The floor's sizing, measured figures and savings are in the memo, "The floor".

## Method and limits

- **Not a model run.** Each part carries a published score to FY2040 and the plan's design with a few ratios. Ranges are judgment, not confidence intervals.
- **The exemption curve** rests on two points from one static study (Gale, Hall and Sabelhaus, 2021 data). The $250,000 row is an extrapolation below them and is the least certain. A score of JCT's option with an exemption would replace it.
- **JCT's option predates the 2025 law** and was scored against an estate tax that then fell to about $7M in 2026. The plan's G9 restores about that level, so the baseline is close.
- **Growth from FY2034 to FY2040** is the widest single input (3.1-6.5% a year). JCT's own path grows 8.3% a year over FY2029-34, so the central 4.4% may be low.
- **The rates at death** assume the plan applies its ordinary rates to the last return, as Treasury's design does. No scorer has scored that with no exemption; the kept share (70-95% of JCT's) is a judgment.
- **The lifetime part of HS3** uses #717's calibration and Penn Wharton's splits. It takes out the ordinary-rate premium on deemed gains that Penn Wharton's and Treasury's rate parts already hold, so that premium is counted once, in the rates-at-death part. Gains below an exemption do not fill HS3's $1M band, so the ordinary rate at death starts at the exemption plus $1M (Codex review of #719).
