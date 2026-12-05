# Memo R07-R17: three complete debt packages, and the margin on the debt goal

Role: decision memo for Espen. It covers strategic review R07-R17 as three complete packages (`DEC-2026-12-04-27`). Each package gets debt held by the public under 100% of GDP in FY2056 with everything decided but not yet booked included, and the memo sets out options for the margin on the goal (Open Decisions, December 4, item 18). Status: **stage 1 draft, December 5, 2026: options and a recommendation; not decided; nothing booked.** No model input or generated output changes. Every lever's cost line is a **quick estimate** (`models/tools/goal_cost.py --estimate`), not a model run. Household effects come from a scratch run of the booked household tools ([`R07-R17-packages-pricing.py`](R07-R17-packages-pricing.py), beside this memo). Written by `session_01UQzgBswj3nBZHaZPFGygve` on main at `2af20d1`; **revised the same day against the estimation-bias audit** (#623, `dossiers/foundations/notes/estimation-bias-audit.md`, `DEC-2026-12-05-05`). Each question is decided on its own (`charter/STANDARDS.md`, "Decision memos").

## The whole federal budget first

As booked, the federal government runs an overall deficit of **$2,303.8B in FY2040 (4.25% of GDP)** and $3,570.2B in FY2056 (3.73%). Debt held by the public is **116.0% of GDP in FY2040 and 113.5% in FY2056** ([whole-federal-budget.md](../notes/whole-federal-budget.md)). The goal is under 100% in FY2056, as booked (`DEC-2026-12-03-01`). The general fund's margin is a separate measure and is not a surplus.

**What is decided but not yet booked adds about 3.0 points** ([the unbooked list](../notes/r07-r17-unbooked.md)). Booking it as it stands takes FY2056 debt to about **116.5%**, or about 118.3% if the holdout states' long-term care gap runs at its upper bound. The states' 10% share is +3.7 points and the holdout gap +0.6 (central). The long-term care and child care delays save about 1.2. The other thirteen priced items are each under 0.1 point. One more, the clean-heat standard's slower 2032 step (`DEC-2026-12-04-23`), needs a MOD-energy rerun and is not estimated.

**The estimation-bias audit's corrections add about 4.8 points more** (C1-C7, its part 4; range about +2 to +9). They are re-estimates of what is already booked, not new commitments, and they are listed with their arguments in [the unbooked list](../notes/r07-r17-unbooked.md). The largest is G1, the corporate-rate row, moved to JCT's score: +3.8 points (its source, CBO publication 60814, is still to be catalogued).

**The starting point is therefore about 121.3% of GDP in FY2056** (about 118.0% in FY2040), and 118.5-125.2% across the corrections' range.

**So each package's own levers must deliver about 24.3 points of FY2056 debt, from about 121.3% down to 97%.** Net of the list and the corrections (+7.8), that is a move of about 16.5 points from today's booked 113.5%. The audit's "nearer 21-22 points" is the distance from the new starting point to 100% (121.3% to 100%: 21.3 points).
- That is about 1.0% of GDP a year from the mid-2030s: about $540-570B in FY2040.
- Fable's 0.54% of GDP a year (`dossiers/foundations/notes/fable-2b-design.md` part 2.1) was for 13.5 points, phased in from FY2032. This memo's figure is about twice that for four reasons:
  - it covers the unbooked list (+3.0 points);
  - it covers the audit's corrections (+4.8);
  - it includes a margin (3 points in the recommended case);
  - no new money reaches the middle class before FY2035 (`DEC-2026-11-24-18`, `DEC-2026-11-25-01`), so most of it starts later.

## The forks at a glance

| # | Question | Options | Recommended |
| --- | --- | --- | --- |
| 1 | Which package | **P1** the VAT re-solved; **P2** top first, then a smaller VAT; **P3** the health fund carries more | **P2** |
| 2 | The margin on the goal | 1 point (99%); 3 points (97%); 5 points (95%); each with or without contingent steps for named risks | **3 points, plus contingent steps; 5 points if Espen adopts the audit's M1 A** (part 4) |
| 3 | B3, which every package crosses (17-24% against the 10% line) | (a) accept it and read it beside the debt goal; (b) add a guard for the B3 group and pay for it; (c) change B3's line or level | for Espen; the memo leans (b), priced in stage 2 |
| 4 | G11 below billionaires | none; **a band of $10-50M net worth**; the band plus $50M-$1B; to $1M of income | the band in every package; **score the $50M-$1B extension** in stage 2 and lean toward adding it (about 0.7 VAT point less) |
| 5 | Checkpoints on the way | the chosen package's FY2040 and FY2050 values become checkpoints on the debt account | yes |

Every package includes the whole unbooked list and the audit's central corrections. Its targets were solved at 97%; the 99% and 95% versions are in part 4. The audit's own choices M1-M4 are shown against each package in part 6, and long-term care's cost exposure as a stress line in part 7.

## 1. The levers

Each lever's line is its own quick estimate against the booked path, with no other change. A saving is −. The packages in part 2 combine them with the unbooked list and the corrections in one run, so their totals differ by a few tenths from a simple sum.

| Lever | Design | FY2040, $B | FY2056 debt (estimate) | FY2040 debt | Basis | Who pays |
| --- | --- | ---: | ---: | ---: | --- | --- |
| **VAT step** | Raise the booked VAT (2.88% from FY2035, G30's rebate; S15, S16) by a point, phased in over FY2035-36 like the booked rate | −64.7 a point | **−2.8 a point** | −0.7 | Net yield a point after the rebate, from the booked lines: $90.3B gross less $25.6B rebate in FY2040 (`models/data/inputs/settlement-paths.csv`; memo [G30](G30-rebate-phase-out.md): $64.7B) | Everyone who spends; the rebate gives back the VAT on the first $15,000 an adult spends, below $60K / $120K of income |
| **Surtax earlier** | G24 B's AGI surtax, 2 points above $100K / $200K (S14), from FY2037 instead of FY2040 (G19 B's first-step year) | none in FY2040 (−170 to −183 a year in FY2037-39) | −1.2 | −1.1 | 0.35% of GDP a year, the booked line's share in FY2040 | Households above $100K / $200K of income |
| **Surtax, a third point** | One more point of the same surtax, from FY2037 | −94.8 | **−3.8** | −0.7 | Half the booked 2-point line ($190B in FY2040, 0.175% of GDP a point; memo [G24](G24-later-revenue-with-a-vat.md): "holds up, at about $190B") | Households above $100K / $200K: about the top quarter |
| **G11 below billionaires** (part 5) | Mark-to-market for holders of $10-50M of net worth, tradable assets yearly, a deferral charge on the rest, from the December 31, 2030 deemed realization | −21.7 (−11 to −38) | **−1.1** (−0.6 to −2.0) | −0.4 | Project assumption, 0.04% of GDP (0.02-0.07%) after the 15% overlap haircut. Extending it to $50M-$1B adds about −2.0 points (part 5) | The top 1%, below the wealth tax's line |
| **Do fewer things well** | An envelope of 0.1% of GDP a year, half from FY2033 and all from FY2035, taken from the plan's own new programs by name before it is booked (`DEC-2026-12-03-09`) | −54.2 | −2.5 | −0.7 | A size, not yet a list. The estimation-bias audit and the dossiers name the items | Depends on the items; the audit's M2 names candidates (part 6) |
| **Health fund share** | The general fund pays a smaller share of the health fund's cost by law (G28 A), so the fund's rate rule sets the base rate 0.75 point higher (4.55%) from FY2040 | −167.6 | **−5.6** | −0.3 | $56B a quarter point in FY2040 (`health-household-contribution.md` section 2; S06). Inside `DEC-2026-11-25-12`: the levy pays only health's costs, and here it replaces general-fund transfers ($538B in FY2040) | Everyone with income above 300% of poverty (D3's exemption), mostly through pay |

**Not used, and why:**
- **Starting the VAT before FY2035** is settled (`DEC-2026-11-25-16`).
- **A larger carbon fee** raises little once its dividend is paid (G24).
- **Defense beyond G10's restructuring** reopens a decided memo (`DEC-2026-11-24-01`).
- **R11's fuel taxes** are unpriced on the current booking, so they stay a stage 2 alternative to part of the VAT step.
- **Social Security's revenue** is closed to this use: its surplus stays inside Social Security (`DEC-2026-12-03-03`).

## 2. The three packages

All three reach 97.0% in FY2056 on the quick estimate, with the central unbooked list and the audit's central corrections included. Household tests are on the booked household model (the FY2030-39 window for B3 and D3, FY2040 for A2), with the package's levers added. "Booked" is today's plan without the unbooked list, whose household effects are not modeled (most of it is timing).

| | Booked | **P1: the VAT re-solved** | **P2: top first, then a smaller VAT (recommended)** | **P3: the health fund carries more** |
| --- | ---: | ---: | ---: | ---: |
| Levers | | Surtax earlier; G11 band; VAT +7.97 points | Surtax earlier and a third point; G11 band; do fewer things well; VAT +5.70 | Surtax earlier; G11 band; do fewer things well; base rate +0.75 from FY2040; VAT +5.03 |
| **VAT rate from FY2035** | 2.88% | **10.85%** | **8.58%** | **7.91%** |
| VAT rate if the corrections run high (+9) / low (+2) | | 12.24% / 9.81% | 9.97% / 7.54% | 9.30% / 6.87% |
| Health contribution's base rate | 3.80% | 3.80% | 3.80% | **4.55% from FY2040** |
| New money in FY2040, $B (% of GDP) | | about 538 (0.99%) | about 540 (1.00%) | about 569 (1.05%) |
| **Debt, FY2040** (list and corrections included) | 116.0% | about 111.1% | about 111.2% | about 112.1% |
| **Debt, FY2056** (list and corrections included) | 113.5% | **about 97.0%** | **about 97.0%** | **about 97.0%** |
| Debt, FY2056, at these rates if the corrections run high / low | | about 100.9% / 94.2% | about 100.9% / 94.2% | about 100.9% / 94.2% |
| B3 (goal: at most 10%; 3% line, FY2030-39) | 9.6% | **24.3%** | **18.8%** | **17.0%** (flattered: the base-rate step falls after FY2039) |
| A2 (FY2040, Q1-Q4 workers ahead) | 81.6% | **68.4%** | **71.5%** | **69.8%** |
| A2's change for the average Q1-Q4 worker, FY2040 | | −$2,275 | −$1,662 | −$1,982 |
| D3, FY2030-39, $ a household a year: Q1 / Q2 / Q3 / Q4 | +15,827 / +13,447 / +10,861 / +4,089 | +15,396 / +12,467 / +9,095 / +1,141 | +15,519 / +12,746 / +9,595 / +1,912 | +15,555 / +12,829 / +9,745 / +2,196 |
| Q5, same | −70,648 | −76,766 | −76,364 | −75,139 |
| F2 (every fifth below the top ahead every year) | met, Q4 FY2030 +$133 | **on the line:** Q4's FY2036 margin about +$100 | still met; about +$1,800 | still met; about +$2,500 |

The cost lines, with the unbooked list and the corrections (quick estimates, not model runs):
- **P1:** −16.4 points of FY2056 debt (113.5% → about 97.0%); FY2040 debt about −4.9 points.
- **P2:** −16.4 points of FY2056 debt (113.5% → about 97.0%); FY2040 debt about −4.8 points.
- **P3:** −16.4 points of FY2056 debt (113.5% → about 97.0%); FY2040 debt about −3.9 points.

Each package's own levers are about −24.3 points of FY2056 debt; the list and the corrections take back +7.8.

**The corrections' range matters more than the margin.** A package sized on the central corrections lands at about 100.9% if they run to the audit's high end: over the line. Sized on the high end, the VAT step rises about 1.4 points more (the row above). This is why part 4 now leans toward 5 points if M1 A is adopted.

**C5 grows with the VAT.** The audit sized the VAT's price step at the booked 2.88% (+1.4 points, low confidence). If it scales with the rate, each VAT point carries part of its own price-step cost. Solved through (`R07-R17-packages-pricing.py 97 1 nohh c5scale`), the 97% rates become about **12.6% (P1), 9.8% (P2) and 9.0% (P3)**. This is shown as a sensitivity, not in the central case: the audit rates C5 low-confidence, and its size depends on how indexed benefits and wages follow a one-time price step (RSK-12). The booking run settles it.

### P1: the VAT re-solved

The decided machinery, run to the new goal. The VAT's rate was always the figure solved to the debt path (G23 B, then 2.88% to 110%), so P1 resolves it to under 100%. The surtax moves to FY2037, G19 B's first-step year, and the G11 band is added.

- **For.** It needs one new decision on a rate. The rebate grows with the rate, so low-income households get back about the same share as now. It spreads the load over consumption, including retirees' and the wealthy's.
- **Against.**
  - A VAT near 11% is above where memo G23 C put "100% by FY2056" (9.8%), a level you passed over for 110% in November.
  - It hits the households the plan helps least. B3 reaches 24%, A2 falls 13 points, and F2 is on the line (Q4 about +$100 in FY2036).
  - The VAT never being enacted (RSK-06) becomes the plan's second-largest risk: about +30 points of FY2056 debt at 10.85%, against +8 today. The risk scales with the rate.
- **Legal and delivery risk.** None legal. Delivery: the same VAT machinery as booked, at three times the rate, from FY2035.

### P2: top first, then a smaller VAT (recommended)

Before raising the VAT, use what reaches the top and the plan's own spending:
- the surtax from FY2037, with a third point;
- the G11 band;
- an envelope of 0.1% of GDP from the plan's own programs, named before booking.

The VAT then rises about 5.7 points, to about 8.58%.

- **For.**
  - It is the best of the three for workers: A2 71.5%. B3 crosses by about 9 points, against 14 under P1.
  - Every fifth below the top stays well ahead.
  - The health contribution keeps its decided path (G16 B, G27 A, G28 A).
  - The surtax runs through the IRS's existing return.
  - It honors "do fewer things well" (`DEC-2026-12-03-09`) without picking the items for you.
- **Against.**
  - It adds to the top-end stack (RSK-04, revenue yields short together, +13.5 points today). Avoidance at the top would eat into the third surtax point first.
  - The envelope is a size, not a list. Until the items are named it is not bookable, and it may come back smaller.
  - The VAT at 8.58% still makes RSK-06 about +24 points.
- **Legal and delivery risk.** The G11 band carries the realization question left open in *Moore* (2024) (`legacy/domains/domain-revenue.md`, REV-G11 legal note), with G11's deferral-charge fallback. Nothing else is new.

### P3: the health fund carries more

The general fund pays a smaller share of health's cost by law (G28 A), so the fund's own rate rule sets the base rate 0.75 point higher from FY2040 (4.55%). The VAT rises about 5.0 points, to about 7.91%.

- **For.** The smallest VAT (7.91%). The health contribution is collected through pay and returns that already exist. It is exempt to 200% of poverty and phased in to 300% (D3), which protects low-income workers better than a VAT's rebate does (G24's finding).
- **Against.**
  - B3's 17.0% looks better only because the base-rate step starts in FY2040, outside B3's FY2030-39 window. The same households pay it from FY2040.
  - A2 falls to 69.8%, below P2.
  - The rate stacks on G13's backstop: if health's budget cap misses (RSK-01), the base rate rises about 1.1 points more, to about 5.65%.
  - It also reverses the step-down that G16 B and G27 A let the trustees make.
- **Legal and delivery risk.** None new. It is the most exposed to RSK-01.

### How each fits the queued R07-R17 items

| Item | P1 | P2 | P3 |
| --- | --- | --- | --- |
| R07 (smaller or later VAT, debt endpoints) | This is R07's answer: a larger VAT | A medium VAT | The smallest VAT |
| R08 (leave and education bridges) | Not needed; none priced | same | same |
| R09, R10 (health's first wave, overlapping premiums) | No change | No change | Base rate higher from FY2040; transition cohorts unchanged |
| R11 (later fuel taxes) | Could replace part of the VAT step (unpriced) | same | same |
| R12 (childless workers' help) | The B3 fork (part 3) is larger | The B3 fork | The B3 fork, partly hidden by the window |
| R13 (implementation capacity) | The unbooked list's delays (#577) are inside every package | same | same |
| R14 (housing and clean-power supply) | The builder's timing (row 13) is in; the larger re-estimate waits on the demand-responsive model | same | same |
| R16 (no-later-VAT, legal and health contingencies) | Most exposed to RSK-06 | Middle | Least exposed to RSK-06, most to RSK-01 |
| R17 (the rebate and income shocks) | The rebate triples with the rate; R17's design matters most here | Doubles and more | Doubles |
| R20 (the joint tax stack) | Unchanged | A third surtax point and the G11 band: R20 must re-run RSK-04 with them | The G11 band |

## 3. B3: every package crosses the line

B3 (`DEC-2026-12-01-06`, line at 3% since `DEC-2026-12-04-08`) reads 9.6% today against a 10% goal. **One point of VAT alone takes it to 10.5%.** The surtax barely touches it (9.9% for all three points from FY2037), because most of the B3 group earns below $100K. Any broad source that reaches the middle class before FY2040 crosses B3, and crossing a goal line always comes to you (`DEC-2026-12-04-36`).

| | Booked | P1 | P2 | P3 |
| --- | ---: | ---: | ---: | ---: |
| B3, against the 10% line | 9.6% (met) | **24.3% (crossed)** | **18.8% (crossed)** | **17.0% (crossed; the base-rate step is outside the window)** |
| If the corrections run high (larger VAT step) | | higher still | higher still | higher still |

The options:
- **(a) Accept the crossing, read beside the debt goal.** B3 stays a goal and is reported. The packages run as shown (18.8% under P2).
- **(b) Add a guard for the B3 group and pay for it.** The B3 memo's options were priced on the old 2% line. The worker credit (option 2) cost 0.38% of GDP a year and closed about 8 points there. On the 3% line, closing the 9 points P2 opens may take something near option 2's size, perhaps 0.25-0.4% of GDP: about 2-3.5 more VAT points, which themselves raise B3. Stage 2 prices it on the 3% line.
- **(c) Change B3's line or level.** For example, read B3 on the after-VAT years only, or raise the 10%. You set both in December; this reopens them.

**Leaning (b), for you to choose.** B3 exists to stop the plan's costs landing on one group, and every package lands its new money there. A guard paid by the top or by more VAT keeps the goal honest. With the audit's corrections the guard is larger than in the first draft. If it costs more than about 2 VAT points, (a) is the fallback, or (b) paid from the top end rather than the VAT.

## 4. The margin on the goal

Each point of margin costs about 0.36 points of VAT, or about $23B a year in FY2040 (0.042% of GDP from FY2035).

| Margin | FY2056 target | P1 VAT | **P2 VAT** | P3 VAT | What it covers |
| --- | --- | ---: | ---: | ---: | --- |
| 1 point | under 99% | 10.12% | 7.86% | 7.19% | Bookkeeping only: the debt account's small bookings below 0.05 point, until they reach 0.25 |
| **3 points (recommended)** | **under 97%** | **10.85%** | **8.58%** | **7.91%** | The holdout gap at its bound (+1.9 above central) and estimate error in the unbooked list. **Not** the corrections' high end (+3.9 above central) |
| 5 points | under 95% | 11.58% | 9.31% | 8.64% | The corrections' high end, or about one mid-sized risk: most of the wealth tax struck down (RSK-02, +6.1) or half pass-through (RSK-05, +6.8) |

**Which margin, now that the audit is in.** The audit's memo M1 A (book the official scorer first) puts the corrections' high end, about +3.9 points above central, behind the margin; the unscored $753B of revenue sits there too. Three points no longer covers that range; five does. So the recommendation is **3 points if you keep the corrections as central estimates, 5 points if you adopt M1 A**. The 5-point version costs about 0.73 VAT point more.

**Contingent steps, in addition to any row above (recommended).** No margin bought up front covers the large risks: the states' payment struck down (+37.5), rates a point higher (+22.6), revenue short (+13.5). G20 B already has a cancellable revenue ladder for a plan behind its path. The recommendation is to name, in the financing act, which ladder step switches on for each sized risk without a backup ("named only" or "none" in the register: RSK-04, RSK-05, RSK-06, RSK-07, RSK-08). Each step stays off unless measured debt runs above the checkpoints. That moves those rows from "none" toward "in the law" at no booked cost. Writing the steps is stage 2.

**Checkpoints.** Once a package is chosen, its FY2040 and FY2050 values become checkpoints on the debt account (`fable-2b-design.md` part 2.5). Under P2 FY2040 is about 111%; the FY2050 value comes from the package's model run (the quick estimate reads only FY2040 and FY2056). G20 B's path for Congress (`../5-budget-process.md` part 3.1), drawn for 110%, moves to the same line.

## 5. G11 below billionaires: a bounded option, counted after the stack cap

Board item 13 (Espen, December 1: "yes, add it to the queue for item 7").

- **Booked G11** follows Wyden's billionaire design: about $0.65T over ten years after the 15% overlap haircut (JCT's preliminary $557B for 2022-31; `legacy/domains/domain-revenue.md`, REV-G11 and REV-GX).
- **The legacy stress test** with a lower, unspecified threshold raised about $1.1T, without a haircut.

**Where the stack cap binds, and where it does not.**
- The cap (C1) limits the wealth tax plus the federal income taxes on a 6% imputed return to 100% of that return.
- The 105-109% charges in memo [G4](G4-stack-cap.md) are **marginal** charges, on the last dollar of return. They are not every holder's total.
- **On a holder's total, the cap usually does not bind in the 2% tier ($50M to $1B).** G4's own example is a $200M holder in listed shares. On a 6% return ($12M), income taxes are about $8.6M and the wealth tax $3.0M. The total is $11.6M, under the $12M ceiling, so no wealth tax is cut. New accrual tax on that tier is mostly kept, up to each holder's room under the ceiling.
- **The cap binds mainly in the 3% tier, the billionaires.** They are already under G11, so lowering the threshold changes little there.
- (An earlier draft of this memo read the marginal charges as totals and ruled out the $50M-$1B group. A Codex review of #605 found the error.)

| Option | Who | FY2040, $B | FY2056 debt | Notes |
| --- | --- | ---: | ---: | --- |
| None | | 0 | 0 | G11 stays at billionaires |
| **The $10-50M band (in every package)** | Holders between the line where a $10M household sits and the wealth tax's $50M | −22 (−11 to −38) | −1.1 (−0.6 to −2.0) | Tradable assets marked yearly, a deferral charge on the rest. Net of the 15% haircut. A project assumption (grade E), not a score |
| **Also $50M to $1B** (adds to the band) | Wealth-tax filers below the billionaire line | about −38 (−22 to −54) | about −2.0 (−1.1 to −2.8) | Anchored to the legacy stress test's increment over booked G11 (about $1.1T against $0.65T over ten years, unhaircut; `domain-revenue.md`), less the 15% haircut: about 0.07% of GDP from FY2031 (0.04-0.10%). A scenario figure, not a score. Each holder keeps paying up to the cap; where a holder's total reaches it, the wealth tax gives way. **About 0.7 VAT point less** in any package. Low added burden: these filers already value their assets for the wealth tax |
| Down to $1M of income, all holders | The two bands, plus high-income holders below $10M | not estimated | not estimated | Many more filers and valuations, mostly of smaller and less liquid holdings |
- **Who pays.** The top 1% of households, below the wealth tax's line. Nothing reaches Q1-Q4, so A2, B3, D3 and F2 do not move. The household model's top fifth carries it in D3.
- **Legal risk.** The realization question that *Moore v. United States* (2024) left open. Two justices said realization is required and two more signaled doubt (`domain-revenue.md`, REV-G11 legal note). G11's deferral-charge fallback keeps most of the revenue if a yearly tax on tradable assets is struck. Medium-high, as for G11.
- **Valuation risk.** It is low for listed assets. For private holdings the deferral charge collects at sale, so the yearly revenue is smaller and later.
- **Timing, not only new money.** Gains marked each year would otherwise be taxed later, at sale or at death under G6. Over time part of the yield is earlier collection, so the steady-state figure is the low half of the range.

**Evidence still needed** before booking: the band's holdings of tradable assets (the Federal Reserve's Distributional Financial Accounts), and an outside score of a lower-threshold design (JCT or Treasury's billionaire minimum income tax option, read for its threshold).

## 6. The audit's choices, M1-M4, against each package

The estimation-bias audit puts four choices to you (its part 5, decided each on its own). They are yours. This part shows only what each would do to each package's VAT step at 97%. One point of FY2056 debt is about 0.36 VAT point. The rates are quick estimates, with C5 not iterated (part 2).

| Choice | Option | FY2056 debt | P1 VAT (10.85% as drafted) | P2 VAT (8.58%) | P3 VAT (7.91%) |
| --- | --- | ---: | ---: | ---: | ---: |
| **M1, which score a revenue row uses** | A, the official scorer first (the audit's recommendation): C1 and C2, already in the central case | +4.6 (in) | 10.85% | 8.58% | 7.91% |
| | B, A plus a 15% haircut on unscored rows | +6.2 more | about 13.1% | about 10.8% | about 10.1% |
| | C, as now: C1 and C2 not booked | −4.6 | about 9.2% | about 6.9% | about 6.3% |
| **M2, what "do fewer things well" is made of** | A, the audit's named list (school meals to community eligibility, AI-4 and NSC-10 held out, EDU-5 at its low end, CAP-7 to the bottom-up allocation, LAB-10 at its run rate): about $65B in FY2040 | −3.5 | about 9.6% (P1 takes the list; it had no envelope) | about 8.2% (the list replaces the unnamed envelope) | about 7.5% |
| | B, every L1 line held out until designed: about $164B in FY2040 | −8.8 | about 7.7% | about 6.3% | about 5.7% |
| | C, no envelope | 0 | 10.85% | about 9.5% | about 8.8% |
| **M3, the defense path** | A, keep it, restate it, give RSK-08 a backup | 0 | 10.85% | 8.58% | 7.91% |
| | B, index the cap to what defense buys | +1.8 | about 11.5% | about 9.2% | about 8.6% |
| **M4, long-term care** | A, a risk row and a review trigger (part 7) | 0 | 10.85% | 8.58% | 7.91% |
| | B, book the midpoint of the CBO-based and Urban figures, about +$165B in FY2040 | +6.9 | about 13.3% | about 11.0% | about 10.4% |

What the table shows:
- **M2 matters most for which package reads best.** With the named list, P2's VAT is about 8.2% and P1's about 9.6%. With every L1 line held out (M2 B), all three fall by 2-3 points.
- **M2 A's list is not free.** It includes "free meals for every child", which the list trades for community eligibility. The education items need checking against the education fund's own rows before booking (the audit's caution).
- **M1 and M4 move all three packages alike**; they change the size of the job, not the choice between packages.

## 7. Long-term care: a stress line (an upper reading)

The audit finds long-term care (HLT-9, $444B in FY2040) inside the CBO-based range but below the Urban Institute's estimate. At Urban's best guess the program costs about **+$330B more in FY2040, about +14 points of FY2056 debt** (`yearly:2036:0.61`: +13.8 points; FY2040 +3.1). It is the largest cost exposure not on the risk register.

**This is an upper reading.** It was sized before "everyone served" moved to January 2039 (`DEC-2026-12-04-16`, row 2 of the list), which lowers the program's early use. The midpoint (the audit's M4 B) is about +7 points (`yearly:2036:0.305`: +6.9).

| If long-term care runs at… | P1 | P2 | P3 |
| --- | ---: | ---: | ---: |
| The booked estimate | 97.0% | 97.0% | 97.0% |
| The midpoint (+6.9) | about 103.9% in FY2056; absorbing it takes about +2.5 VAT points | same | same |
| Urban's estimate, the upper reading (+13.8) | about 110.8%; about +4.9 VAT points (about 15.8%) | about 110.8%; about 13.5% | about 110.8%; about 12.8% |

- **Every package is exposed about equally** in debt, because none of them changes long-term care.
- **P3 is the one where part of it could land on households through pay.** Under G27 A the health fund's own rate rule can step the base rate when the fund's reserve falls out of its band, if long-term care is paid through the fund.
- **The audit's M4 A adds the risk row with a review trigger on enrollment in the first two years.** That is the cheapest way to see it coming. Its backup should be one of the contingent ladder steps in part 4.

## Recommendation

1. **Package P2**, top first and then a VAT of about 8.6% from FY2035 (about 8.2% if you build its envelope from the audit's M2 list). It reaches 97% with the unbooked list and the audit's central corrections included, keeps the health contribution's decided path, and costs workers least of the three (A2 71.5%). Its envelope has to be named, program by program, before it is booked. If it can't be, the VAT step rises about 0.9 point, toward P1.
2. **A margin of 3 points (under 97% in FY2056), or 5 points (under 95%) if you adopt the audit's M1 A,** plus contingent ladder steps named for each sized risk that has no backup today, long-term care's included. Checkpoints at the package's FY2040 (about 111%) and FY2050 values.
3. **B3:** your call among (a), (b) and (c). Every package crosses: 24.3% (P1), 18.8% (P2), 17.0% (P3), against 10%. The memo leans (b), priced on the 3% line in stage 2, with (a) as the fallback if the guard costs more than about 2 VAT points.
4. **The G11 band at $10-50M** in every package, with its realization risk named, and **the $50M-$1B extension scored in stage 2**: on the legacy stress test it is worth about 2 more points (0.7 VAT point), at little added burden, since those holders already value their assets for the wealth tax.

**What would change this:**
- If the VAT's size matters more than the health contribution's path, then **P3**: the smallest VAT, at a higher base rate from FY2040.
- If no more top-end tax should be added before R20 re-runs the stack, then **P1**, or P2 without the third surtax point (about +1.4 VAT points).
- If you would rather not commit to a spending envelope before its items are named, P2 without it needs about 0.9 VAT points more.

## Questions for Espen

1. **R07-R17.1, the package.** P2, top first and then a VAT of about 8.6% (recommended)? Or P1, the VAT re-solved to about 10.9%? Or P3, the base rate 0.75 point higher from FY2040 and a VAT of about 7.9%? (Rates include the audit's central corrections; part 6 shows how M1-M4 move them.)
2. **R07-R17.2, the margin.** Under 97% in FY2056 (3 points), or under 95% (5 points) if you adopt M1 A, with contingent steps named for each sized risk without a backup (recommended)? Or 1 point, with or without the contingent steps?
3. **R07-R17.3, B3.** Every package crosses B3's 10% line. Accept the crossing and report it (a), add a guard for the B3 group priced in stage 2 (b), or change B3's line or level (c)?
4. **R07-R17.4, G11.** Add mark-to-market for the $10-50M band (recommended)? Add the $50M-$1B tier too, once scored (recommended to score; about 0.7 VAT point less)? Or leave G11 at billionaires, or go down to $1M of income for everyone (not estimated; many more filers)?
5. **R07-R17.5, checkpoints.** Make the chosen package's FY2040 and FY2050 debt values checkpoints on the debt account, and move G20 B's path for Congress to the same line (recommended)? Yes or no.

## How it was priced, and its limits

- **Debt.** Every figure is `goal_cost.py --estimate`'s rule of thumb on the booked path: each cost rolled forward at the model's marginal interest rate, with no change in GDP or rates (`models/data/debt-rules-of-thumb.csv`). The package solve searches the VAT step that lands each package at the target with the unbooked list included. `R07-R17-packages-pricing.py` reproduces it.
- **Households.** The script adds each package's levers to the booked household rows:
  - the VAT and rebate rows scaled to the new rate;
  - the surtax on the household model's surtax key for FY2037-39;
  - the health contribution through the take-home test's own rate input, for A2 only, since the step is after FY2039.
  It reproduces the booked B3 (9.65%) and A2 (81.6%) before any lever is added.
  - F2 is read from the published year path (`household-distribution.md` part 3), with each package's FY2030-39 change placed in FY2035-39, the VAT's years.
  - The G11 band and the envelope are not in the household run. The band reaches no Q1-Q4 household; the envelope's items are not chosen.
- **Static.** No change in work, prices or behavior beyond the models' own conventions. A VAT or base-rate step of this size raises prices once (RSK-12), which the quick estimate does not count.
- **The audit's corrections** are calibrated estimate arguments that reproduce its FY2040 and FY2056 points (`../notes/r07-r17-unbooked.md`); its range is applied by scaling all seven (0.4 for +2, 1.8 for +9). The script takes the scale as an argument.
- **Vintages.** RSK-02 and RSK-04 are still sized on the stage G step 7 figures. Their re-runs (`DEC-2026-12-04-30`) are stage 2's first step and may move the case for the 5-point margin.
- **What a booking would replace.** Each package's booked figures replace these estimates when its PRs run the full model. A difference of more than half a point from this memo goes back to Espen with the booking.
