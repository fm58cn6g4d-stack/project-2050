# Memo R07-R17: three complete debt packages, and the margin on the debt goal

Role: decision memo for Espen. It covers strategic review R07-R17 as three complete packages (`DEC-2026-12-04-27`). Each package gets debt held by the public under 100% of GDP in FY2056 with everything decided but not yet booked included, and the memo sets out options for the margin on the goal (Open Decisions, December 4, item 18). Status: **stage 1 draft, December 5, 2026: options and a recommendation; not decided; nothing booked.** No model input or generated output changes. Every lever's cost line is a **quick estimate** (`models/tools/goal_cost.py --estimate`), not a model run. Household effects come from a scratch run of the booked household tools ([`R07-R17-packages-pricing.py`](R07-R17-packages-pricing.py), beside this memo). Written by `session_01UQzgBswj3nBZHaZPFGygve` on main at `2af20d1`. Each question is decided on its own (`charter/STANDARDS.md`, "Decision memos").

## The whole federal budget first

As booked, the federal government runs an overall deficit of **$2,303.8B in FY2040 (4.25% of GDP)** and $3,570.2B in FY2056 (3.73%). Debt held by the public is **116.0% of GDP in FY2040 and 113.5% in FY2056** ([whole-federal-budget.md](../notes/whole-federal-budget.md)). The goal is under 100% in FY2056, as booked (`DEC-2026-12-03-01`). The general fund's margin is a separate measure and is not a surplus.

**What is decided but not yet booked adds about 3.0 points** ([the unbooked list](../notes/r07-r17-unbooked.md)). Booking it as it stands takes FY2056 debt to about **116.5%**, or about 118.3% if the holdout states' long-term care gap runs at its upper bound. The states' 10% share is +3.7 points. The long-term care and child care delays save about 1.2. The other fourteen priced items are each under 0.1 point. One more, the clean-heat standard's slower 2032 step (`DEC-2026-12-04-23`), needs a MOD-energy rerun and is not estimated.

**So each package has to move FY2056 debt down about 16.5 points to land at 100%, and about 19.5 points to land at 97%.**
- That is about 0.8% of GDP a year from the mid-2030s: about $430B in FY2040 and $750B in FY2056.
- Fable's 0.54% of GDP a year (`dossiers/foundations/notes/fable-2b-design.md` part 2.1) was for 13.5 points, phased in from FY2032. This memo's figure is larger for three reasons. It covers the unbooked list as well (+3.0 points). It includes a margin (3 points in the recommended case). And no new money reaches the middle class before FY2035 (`DEC-2026-11-24-18`, `DEC-2026-11-25-01`), so most of it starts later.

## The forks at a glance

| # | Question | Options | Recommended |
| --- | --- | --- | --- |
| 1 | Which package | **P1** the VAT re-solved; **P2** top first, then a smaller VAT; **P3** the health fund carries more | **P2** |
| 2 | The margin on the goal | 1 point (99%); **3 points (97%)**; 5 points (95%); each with or without contingent steps for named risks | **3 points, plus contingent steps** |
| 3 | B3, which every package crosses | (a) accept it and read it beside the debt goal; (b) add a guard for the B3 group and pay for it; (c) change B3's line or level | for Espen; the memo leans (b), priced in stage 2 |
| 4 | G11 below billionaires | none; **a bounded band of $10-50M net worth**; to $1M of income | the band, inside P2 |
| 5 | Checkpoints on the way | the chosen package's FY2040 and FY2050 values become checkpoints on the debt account | yes |

Every package includes the whole unbooked list. Its targets were solved at 97%; the 99% and 95% versions are in part 4.

## 1. The levers

Each lever's line is its own quick estimate against the booked path, with no other change. A saving is −. The packages in part 2 combine them with the unbooked list in one run, so their totals differ by a few tenths from a simple sum.

| Lever | Design | FY2040, $B | FY2056 debt (estimate) | FY2040 debt | Basis | Who pays |
| --- | --- | ---: | ---: | ---: | --- | --- |
| **VAT step** | Raise the booked VAT (2.88% from FY2035, G30's rebate; S15, S16) by a point, phased in over FY2035-36 like the booked rate | −64.7 a point | **−2.8 a point** | −0.7 | Net yield a point after the rebate, from the booked lines: $90.3B gross less $25.6B rebate in FY2040 (`models/data/inputs/settlement-paths.csv`; memo [G30](G30-rebate-phase-out.md): $64.7B) | Everyone who spends; the rebate gives back the VAT on the first $15,000 an adult spends, below $60K / $120K of income |
| **Surtax earlier** | G24 B's AGI surtax, 2 points above $100K / $200K (S14), from FY2037 instead of FY2040 (G19 B's first-step year) | none in FY2040 (−170 to −183 a year in FY2037-39) | −1.2 | −1.1 | 0.35% of GDP a year, the booked line's share in FY2040 | Households above $100K / $200K of income |
| **Surtax, a third point** | One more point of the same surtax, from FY2037 | −94.8 | **−3.8** | −0.7 | Half the booked 2-point line ($190B in FY2040, 0.175% of GDP a point; memo [G24](G24-later-revenue-with-a-vat.md): "holds up, at about $190B") | Households above $100K / $200K: about the top quarter |
| **G11 below billionaires** (part 5) | Mark-to-market for holders of $10-50M of net worth, tradable assets yearly, a deferral charge on the rest, from the December 31, 2030 deemed realization | −21.7 (−11 to −38) | **−1.1** (−0.6 to −2.0) | −0.4 | Project assumption, 0.04% of GDP (0.02-0.07%) after the 15% overlap haircut. Above $50M the stack cap absorbs almost all of it (part 5) | The top 1%, below the wealth tax's line |
| **Do fewer things well** | An envelope of 0.1% of GDP a year, half from FY2033 and all from FY2035, taken from the plan's own new programs by name before it is booked (`DEC-2026-12-03-09`) | −54.2 | −2.5 | −0.7 | A size, not yet a list. The estimation-bias audit and the dossiers name the items | Depends on the items; none chosen |
| **Health fund share** | The general fund pays a smaller share of the health fund's cost by law (G28 A), so the fund's rate rule sets the base rate 0.75 point higher (4.55%) from FY2040 | −167.6 | **−5.6** | −0.3 | $56B a quarter point in FY2040 (`health-household-contribution.md` section 2; S06). Inside `DEC-2026-11-25-12`: the levy pays only health's costs, and here it replaces general-fund transfers ($538B in FY2040) | Everyone with income above 300% of poverty (D3's exemption), mostly through pay |

**Not used, and why:**
- **Starting the VAT before FY2035** is settled (`DEC-2026-11-25-16`).
- **A larger carbon fee** raises little once its dividend is paid (G24).
- **Defense beyond G10's restructuring** reopens a decided memo (`DEC-2026-11-24-01`).
- **R11's fuel taxes** are unpriced on the current booking, so they stay a stage 2 alternative to part of the VAT step.
- **Social Security's revenue** is closed to this use: its surplus stays inside Social Security (`DEC-2026-12-03-03`).

## 2. The three packages

All three reach 97.0% in FY2056 on the quick estimate, with the central unbooked list included. Household tests are on the booked household model (the FY2030-39 window for B3 and D3, FY2040 for A2), with the package's levers added. "Booked" is today's plan without the unbooked list, whose household effects are not modeled (most of it is timing).

| | Booked | **P1: the VAT re-solved** | **P2: top first, then a smaller VAT (recommended)** | **P3: the health fund carries more** |
| --- | ---: | ---: | ---: | ---: |
| Levers | | Surtax earlier; G11 band; VAT +6.23 points | Surtax earlier and a third point; G11 band; do fewer things well; VAT +3.97 | Surtax earlier; G11 band; do fewer things well; base rate +0.75 from FY2040; VAT +3.30 |
| **VAT rate from FY2035** | 2.88% | **9.11%** | **6.85%** | **6.18%** |
| Health contribution's base rate | 3.80% | 3.80% | 3.80% | **4.55% from FY2040** |
| New money in FY2040, $B (% of GDP) | | about 425 (0.78%) | about 428 (0.79%) | about 457 (0.84%) |
| **Debt, FY2040** (with the list) | 116.0% | about 110.2% | about 110.2% | about 111.1% |
| **Debt, FY2056** (with the list) | 113.5% | **about 97.0%** | **about 97.0%** | **about 97.0%** |
| B3 (goal: at most 10%; 3% line, FY2030-39) | 9.6% | **20.1%** | **14.9%** | **13.8%** (flattered: the base-rate step falls after FY2039) |
| A2 (FY2040, Q1-Q4 workers ahead) | 81.6% | **70.7%** | **74.4%** | **72.3%** |
| A2's change for the average Q1-Q4 worker, FY2040 | | −$1,778 | −$1,168 | −$1,488 |
| D3, FY2030-39, $ a household a year: Q1 / Q2 / Q3 / Q4 | +15,827 / +13,447 / +10,861 / +4,089 | +15,490 / +12,681 / +9,480 / +1,766 | +15,613 / +12,959 / +9,977 / +2,533 | +15,649 / +13,041 / +10,127 / +2,817 |
| Q5, same | −70,648 | −75,803 | −75,407 | −74,182 |
| F2 (every fifth below the top ahead every year) | met, Q4 FY2030 +$133 | still met; Q4's FY2036 margin about +$1,500 | still met; about +$3,200 | still met; about +$3,800 |

The cost lines, with the unbooked list (quick estimates, not model runs):
- **P1:** −16.4 points of FY2056 debt (113.5% → about 97.0%); FY2040 debt about −5.7 points.
- **P2:** −16.4 points of FY2056 debt (113.5% → about 97.0%); FY2040 debt about −5.7 points.
- **P3:** −16.4 points of FY2056 debt (113.5% → about 97.0%); FY2040 debt about −4.8 points.

The packages' levers alone, without the list, are −19.5 points each.

### P1: the VAT re-solved

The decided machinery, run to the new goal. The VAT's rate was always the figure solved to the debt path (G23 B, then 2.88% to 110%), so P1 resolves it to under 100%. The surtax moves to FY2037, G19 B's first-step year, and the G11 band is added.

- **For.** It needs one new decision on a rate. The rebate grows with the rate, so low-income households get back about the same share as now. It spreads the load over consumption, including retirees' and the wealthy's.
- **Against.**
  - A VAT above 9% is about where memo G23 C put "100% by FY2056" (9.8%), a level you passed over for 110% in November.
  - It hits the households the plan helps least. B3 doubles to 20%, and A2 falls 11 points.
  - The VAT never being enacted (RSK-06) becomes the plan's second-largest risk: about +25 points of FY2056 debt at 9.1%, against +8 today. The risk scales with the rate.
- **Legal and delivery risk.** None legal. Delivery: the same VAT machinery as booked, at three times the rate, from FY2035.

### P2: top first, then a smaller VAT (recommended)

Before raising the VAT, use what reaches the top and the plan's own spending:
- the surtax from FY2037, with a third point;
- the G11 band;
- an envelope of 0.1% of GDP from the plan's own programs, named before booking.

The VAT then rises about 4 points, to about 6.85%.

- **For.**
  - It is the best of the three for workers: A2 74.4%. B3 crosses by about 5 points, not 10.
  - Every fifth below the top stays well ahead.
  - The health contribution keeps its decided path (G16 B, G27 A, G28 A).
  - The surtax runs through the IRS's existing return.
  - It honors "do fewer things well" (`DEC-2026-12-03-09`) without picking the items for you.
- **Against.**
  - It adds to the top-end stack (RSK-04, revenue yields short together, +13.5 points today). Avoidance at the top would eat into the third surtax point first.
  - The envelope is a size, not a list. Until the items are named it is not bookable, and it may come back smaller.
  - The VAT at 6.85% still makes RSK-06 about +19 points.
- **Legal and delivery risk.** The G11 band carries the realization question left open in *Moore* (2024) (`legacy/domains/domain-revenue.md`, REV-G11 legal note), with G11's deferral-charge fallback. Nothing else is new.

### P3: the health fund carries more

The general fund pays a smaller share of health's cost by law (G28 A), so the fund's own rate rule sets the base rate 0.75 point higher from FY2040 (4.55%). The VAT rises about 3.3 points, to about 6.18%.

- **For.** The smallest VAT (6.18%). The health contribution is collected through pay and returns that already exist. It is exempt to 200% of poverty and phased in to 300% (D3), which protects low-income workers better than a VAT's rebate does (G24's finding).
- **Against.**
  - B3's 13.8% looks better only because the base-rate step starts in FY2040, outside B3's FY2030-39 window. The same households pay it from FY2040.
  - A2 falls to 72.3%, below P2.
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

The options:
- **(a) Accept the crossing, read beside the debt goal.** B3 stays a goal and is reported. The packages run as shown (14.9% under P2).
- **(b) Add a guard for the B3 group and pay for it.** The B3 memo's options were priced on the old 2% line. The worker credit (option 2) cost 0.38% of GDP a year and closed about 8 points there. On the 3% line a smaller version may close the 5 points P2 opens, perhaps 0.15-0.25% of GDP: about 1.3-2 more VAT points, which themselves raise B3. Stage 2 prices it on the 3% line.
- **(c) Change B3's line or level.** For example, read B3 on the after-VAT years only, or raise the 10%. You set both in December; this reopens them.

**Leaning (b), for you to choose.** B3 exists to stop the plan's costs landing on one group, and every package lands its new money there. A guard paid by the top or by more VAT keeps the goal honest. If (b) costs more than about 2 VAT points, (a) is the fallback.

## 4. The margin on the goal

Each point of margin costs about 0.36 points of VAT, or about $23B a year in FY2040 (0.042% of GDP from FY2035).

| Margin | FY2056 target | P1 VAT | **P2 VAT** | P3 VAT | What it covers |
| --- | --- | ---: | ---: | ---: | --- |
| 1 point | under 99% | 8.39% | 6.12% | 5.45% | Bookkeeping only: the debt account's small bookings below 0.05 point, until they reach 0.25 |
| **3 points (recommended)** | **under 97%** | **9.11%** | **6.85%** | **6.18%** | The holdout gap at its bound (+1.9 above central) and estimate error in the unbooked list |
| 5 points | under 95% | 9.84% | 7.57% | 6.90% | About one mid-sized risk: most of the wealth tax struck down (RSK-02, +6.1) or half pass-through (RSK-05, +6.8) |

**Contingent steps, in addition to any row above (recommended).** No margin bought up front covers the large risks: the states' payment struck down (+37.5), rates a point higher (+22.6), revenue short (+13.5). G20 B already has a cancellable revenue ladder for a plan behind its path. The recommendation is to name, in the financing act, which ladder step switches on for each sized risk without a backup ("named only" or "none" in the register: RSK-04, RSK-05, RSK-06, RSK-07, RSK-08). Each step stays off unless measured debt runs above the checkpoints. That moves those rows from "none" toward "in the law" at no booked cost. Writing the steps is stage 2.

**Checkpoints.** Once a package is chosen, its FY2040 and FY2050 values become checkpoints on the debt account (`fable-2b-design.md` part 2.5). Under P2 FY2040 is about 110%; the FY2050 value comes from the package's model run (the quick estimate reads only FY2040 and FY2056). G20 B's path for Congress (`../5-budget-process.md` part 3.1), drawn for 110%, moves to the same line.

## 5. G11 below billionaires: a bounded option, counted after the stack cap

Board item 13 (Espen, December 1: "yes, add it to the queue for item 7").

- **Booked G11** follows Wyden's billionaire design: about $0.65T over ten years after the 15% overlap haircut (JCT's preliminary $557B for 2022-31; `legacy/domains/domain-revenue.md`, REV-G11 and REV-GX).
- **The legacy stress test** with a lower, unspecified threshold raised about $1.1T, without a haircut.

**The stack cap decides where a lower threshold can raise money.**
- Above $50M of net worth, anyone taxed on the return every year already faces a combined charge of 105-109% before the cap (memo [G4](G4-stack-cap.md); stack note 2.4).
- So the C1 ceiling binds for them. Each new dollar of G11 tax on a holder above $50M cuts that holder's wealth tax by a dollar until it reaches zero.
- A threshold at $100M (the Biden-era billionaire minimum tax's line) would therefore raise almost nothing net under C1.

| Option | Who | FY2040, $B | FY2056 debt | Notes |
| --- | --- | ---: | ---: | --- |
| None | | 0 | 0 | G11 stays at billionaires |
| **The $10-50M band (in every package)** | Holders between the line where a $10M household sits and the wealth tax's $50M | −22 (−11 to −38) | −1.1 (−0.6 to −2.0) | Tradable assets marked yearly, a deferral charge on the rest. Net of the 15% haircut. A project assumption (grade E), not a score |
| Down to $1M of income or $10M of net worth, all holders | The band plus everyone above $50M | about the same as the band | about the same | Above $50M the cap absorbs it. More filers and more valuation work for little more money |

- **Who pays.** The top 1% of households, below the wealth tax's line. Nothing reaches Q1-Q4, so A2, B3, D3 and F2 do not move. The household model's top fifth carries it in D3.
- **Legal risk.** The realization question that *Moore v. United States* (2024) left open. Two justices said realization is required and two more signaled doubt (`domain-revenue.md`, REV-G11 legal note). G11's deferral-charge fallback keeps most of the revenue if a yearly tax on tradable assets is struck. Medium-high, as for G11.
- **Valuation risk.** It is low for listed assets. For private holdings the deferral charge collects at sale, so the yearly revenue is smaller and later.
- **Timing, not only new money.** Gains marked each year would otherwise be taxed later, at sale or at death under G6. Over time part of the yield is earlier collection, so the steady-state figure is the low half of the range.

**Evidence still needed** before booking: the band's holdings of tradable assets (the Federal Reserve's Distributional Financial Accounts), and an outside score of a lower-threshold design (JCT or Treasury's billionaire minimum income tax option, read for its threshold).

## Recommendation

1. **Package P2**, top first and then a VAT of about 6.85% from FY2035. It reaches 97% with the unbooked list included, keeps the health contribution's decided path, and costs workers least of the three (A2 74.4%). Its envelope of 0.1% of GDP has to be named, program by program, before it is booked. If it can't be, the VAT step rises about 0.9 point, toward P1.
2. **A margin of 3 points (under 97% in FY2056),** plus contingent ladder steps named for each sized risk that has no backup today. Checkpoints at the package's FY2040 (about 110%) and FY2050 values.
3. **B3:** your call among (a), (b) and (c). The memo leans (b), priced on the 3% line in stage 2, with (a) as the fallback if the guard costs more than about 2 VAT points.
4. **The G11 band at $10-50M,** inside P2, with its realization risk named.

**What would change this:**
- If the VAT's size matters more than the health contribution's path, then **P3**: the smallest VAT, at a higher base rate from FY2040.
- If no more top-end tax should be added before R20 re-runs the stack, then **P1**, or P2 without the third surtax point (about +1.4 VAT points).
- If you would rather not commit to a spending envelope before its items are named, P2 without it needs about 0.9 VAT points more.

## Questions for Espen

1. **R07-R17.1, the package.** P2, top first and then a VAT of about 6.85% (recommended)? Or P1, the VAT re-solved to about 9.1%? Or P3, the base rate 0.75 point higher from FY2040 and a VAT of about 6.2%?
2. **R07-R17.2, the margin.** Under 97% in FY2056 (3 points), with contingent steps named for each sized risk without a backup (recommended)? Or 1 point, or 5 points, with or without the contingent steps?
3. **R07-R17.3, B3.** Every package crosses B3's 10% line. Accept the crossing and report it (a), add a guard for the B3 group priced in stage 2 (b), or change B3's line or level (c)?
4. **R07-R17.4, G11.** Add mark-to-market for the $10-50M band (recommended, inside P2)? Or leave G11 at billionaires, or go down to $1M of income for everyone (about the same money, more filers)?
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
- **The estimation-bias audit** (`DEC-2026-12-05-05`) runs now and finishes before you choose. Costs booked too high or revenue scored too high come back as re-estimate rows that move the 116.5% starting point, and with it each package's VAT step: about 0.36 VAT points for each point of debt.
- **Vintages.** RSK-02 and RSK-04 are still sized on the stage G step 7 figures. Their re-runs (`DEC-2026-12-04-30`) are stage 2's first step and may move the case for the 5-point margin.
- **What a booking would replace.** Each package's booked figures replace these estimates when its PRs run the full model. A difference of more than half a point from this memo goes back to Espen with the booking.
