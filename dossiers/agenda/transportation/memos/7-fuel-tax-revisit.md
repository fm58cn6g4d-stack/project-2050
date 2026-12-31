# Memo 7: The fuel-tax steps, revisited

Role: decision memo for Espen, the fuel-tax revisit Espen asked for when stage C closed (`DEC-2026-11-10-14`), on memo 1's decision (`DEC-2026-11-10-08`). Status: **decided: A** (`DEC-2026-12-17-03`, Espen, December 17: "Yes to all three"). Booked by the December 17 bookings PR: the transportation model takes each step in three quarters of its first fiscal year (`Design.step_share`), about +0.03 point of FY2056 debt on the full model (the quick estimate below said +0.04). Sources are named in plain text; bracketed tags point to the evidence register (`../evidence.json`). Option costs are this project's estimates on the transportation model (`models/tools/transportation/moving_america.py`, run December 17, 2026; the settings are under "How the figures were made"), not official scores. The model assumes drivers do not cut back when the tax rises, so its receipts are an upper bound [EV-MOV-206].

Espen, closing stage C: "no changes for now, though i suspect we'll revisit gas tax increases at some point (politically, i think this got harder after this midterm election saw a number of dems run on gas tax holidays, and the price of gas due to the war in iran was a major driver of GOP unpopularity)" (`DEC-2026-11-10-14`).

## In short

- **Espen is right that the politics got harder.** The war with Iran pushed gasoline to about $4.50 a gallon in May. The president proposed a federal gas-tax holiday, and several Democrats filed their own. Voters blamed Republicans for prices, and Democrats won both chambers.
- **The money did not get easier.** The plan has 0.93 points of room under the debt goal (99.07% of GDP in FY2056). Dropping the increases costs about 2.9 to 3.4 points, which breaks the goal. A three-year delay costs about 0.5 points.
- **The plan already contains the holiday campaigners' main ask, automatically.** A step waits in any year when gas averages over $4.00 or rose more than 20%. On EIA's figures, 2026 rose about 24% over 2025, so a step due this year would have waited.
- **Recommendation: A, keep the steps, with one small change.** Each step takes effect on January 1 instead of October 1. That puts each step after the November elections and in the cheapest-gas months, for about $18 billion over 15 years (about +0.04 points of FY2056 debt).
- **If the steps are not politically possible,** B (a three-year delay) is the least costly retreat, and it still needs an offset of about 0.5 points from somewhere else.

## What the plan books now

**What was decided** (memo 1 A, `DEC-2026-11-10-08`; agenda rows MR1 and MR2, carried by the 2029 act, MOV-29):
- **Gasoline and diesel taxes.**
  - Made permanent and indexed to prices from FY2030.
  - Ten steps of 3 cents, one a year over FY2030-39.
  - A step waits in any year gas averages over $4.00 or rose over 20%.
- **The fossil premium.** Five more 2-cent steps in FY2040-44, on gasoline and diesel only.
- **The clean-vehicle per-mile charge.** At what a 40-mpg car pays in fuel tax, from FY2032 (moved a year later with the IRS's per-mile launch, `DEC-2026-12-04-19`).
- **What is not in it.** The carbon fee exempts gasoline and diesel (clean power's memo 1), so these steps are the plan's only price on road fuel.

**Rates and receipts by year** (the transportation model, nominal; "new receipts" are fund receipts above current rates, gross of the income and payroll tax offset):

| FY | Gasoline, cents a gallon | Diesel | Federal fuel tax, 25-mpg car, 12,000 miles | New receipts ($B) | General fund's draw ($B) |
| --- | --- | --- | --- | --- | --- |
| 2029 | 18.4 | 24.4 | $88 | 0.9 | 69.0 |
| 2030 | 21.9 | 28.1 | $105 | 8.6 | 83.1 |
| 2032 | 29.5 | 36.0 | $142 | 29.9 | 80.1 |
| 2036 | 46.8 | 54.0 | $225 | 72.0 | 72.1 |
| 2039 | 62.0 | 69.6 | $297 | 106.6 | 34.1 |
| 2040 | 66.1 | 74.0 | $317 | 115.7 | 29.3 |
| 2044 | 84.6 | 93.3 | $406 | 154.5 | 14.3 |

The $88, $105, $142 and $225 match memo 1 [EV-MOV-201]. Over FY2030-39, new receipts total about $561 billion on the model; the ledger's scores, on the acts' own windows, are $380.4 billion for the fuel steps (MR1) and about $28.6 billion for the clean-vehicle charge (MR2) (`models/data/inputs/ledger-revenue.csv`, `models/tools/budget/engine/ledger-build.py`).

**How the budget model books it.**
- **No revenue line.** MR1 and MR2 are not separate lines in the budget model (`models/data/budget/provisions.csv`: "on the revenue menu, not in the base").
- **The receipts lower the general fund's draw**, which is booked:
  - the 2029 and 2030 acts' renewal top-ups in FY2032-36 (MOV-29, MOV-30);
  - from FY2037, MOV-31's successor line, at 90% of the model's draw after P4's trim (`DEC-2026-11-12-08`, `-11-12-10`, `DEC-2026-12-06-02` row 34). It is $26.3 billion in FY2040 and $12.8 billion in FY2044 (`models/data/inputs/fiscal-after.csv`).
- **The offset (MR6).** The income and payroll tax offset on the new excises is booked on the general fund at JCT's 24.4% ($24.5 billion in FY2040; `6-cost.md`, part 3).
- **So a lower fuel tax raises booked debt by about three-quarters of the receipts lost.** The general fund pays the lost receipts, less a smaller offset.

**What it pays for.**
- **The fund.** The Surface Transportation Trust Fund's highway, transit and rail accounts, which the steps credit by shares (35/50/15, then 45/40/15 from FY2037; memo 3).
- **Repair.** By FY2042-46, users cover 95% of highway renewal and all of transit's and rail's [EV-MOV-200] [EV-MOV-206]; the general fund's draw falls from 0.180% of GDP in FY2032-36 to 0.026% (`6-cost.md`, parts 2 and 4).
- **The current-law cliff.** Under current law the fuel taxes fall to 4.3 cents after September 30, 2028 (Internal Revenue Code) [EV-MOV-016]. The plan's 2028 extension (MOV-28, a 2027-28 exception) carries today's rates to the 2029 act.

**In the household tests.** D3 carries the steps and the clean-vehicle charge as one row (MR), spread by income on a typed gasoline key. Over FY2030-39 it costs a household, on average (`dossiers/foundations/fair-financing/notes/household-reconciliation.md`, part 3):

| Q1 | Q2 | Q3 | Q4 | Q5 |
| --- | --- | --- | --- | --- |
| $139 | $222 | $292 | $348 | $389 |

Every fifth below the top still comes out ahead with it counted (Q1 +$14,836 to Q4 +$4,310 a year, same file, part 4).

## What has changed since November 10

**The war and gas prices.**
- **The war.** It began on February 28, 2026. AAA's national average reached $4.51 a gallon in May, against $3.16 a year earlier (The Hill, 2026) [EV-MOV-021].
- **Oil.** Brent crude futures peaked at $109 a barrel on September 15, with spot prices as high as $132 (EIA, 2026) [EV-MOV-026].
- **On Election Day** gasoline averaged $4.14, 38% above its prewar level (ABC News, citing AAA, 2026) [EV-MOV-022].
- **Now.** By mid-December it was down to $3.393 on EIA's weekly survey, still $0.498 above a year earlier (EIA, 2026) [EV-MOV-024].
- **Forecast.** EIA expects $3.52 in 2027, after $3.84 in 2026 and $3.10 in 2025, above the 2021-2025 average until late 2027. That is EIA's view, and its July forecast, made during a truce, was much lower (EIA, 2026) [EV-MOV-025].

**The holiday politics.**
- **The president.** In May he proposed a moratorium on the 18.4-cent federal tax. Several Democrats filed their own suspension bills; House Democratic leaders opposed one (The Hill, 2026) [EV-MOV-021].
- **No federal holiday was enacted.** None ever has been (Congressional Research Service, 2026) [EV-MOV-019].
- **The states.** About one-third enacted some fuel-tax relief. Georgia suspended its taxes in March, and Ohio suspended its 38.5-cent gasoline tax for the rest of the year, paying roads $725 million from its general fund (Associated Press, 2026) [EV-MOV-020].

**Voters.**
- **Concern.** 69% were concerned about higher fuel prices from the war in April (Pew Research Center, 2026) [EV-MOV-039]. 59% of House voters were very concerned about gas or diesel prices (ABC News Voter Poll, 2026) [EV-MOV-022].
- **Blame.** 65% blamed the president at least some for the rise (Quinnipiac, 2026) [EV-MOV-037]. Voters blamed his tariffs and the war (AP Voter Poll, 2026) [EV-MOV-023].
- **The result.** Democrats won both chambers (Associated Press, 2026) [EV-MOV-040].
- **Holiday polling.** A May poll at the price peak found 68% for suspending the federal tax, and 58% still in favor after hearing what it raises (RMG Research, a right-leaning pollster; one poll) [EV-MOV-038].
- **The plan's own polling, from before the war.** 75% supported a 10-cent increase dedicated to maintenance, against 38% for one spent on "transportation" in general (Mineta Transportation Institute, fielded February 2025) [EV-MOV-134]. No later edition was found, so whether that support survived the war is unknown.

**Congress and the trust fund.**
- **Extended, not reauthorized.** Congress extended the highway program in September, without touching fuel-tax rates or the 2028 step-down (Public Law 119-103, division C) [EV-MOV-031]. A December stopgap (signed December 12, 2026, as [Public Law 119-163](https://www.congress.gov/bill/119th-congress/house-bill/1520/all-info)) carries it to March 19, 2027 (AASHTO Journal, 2026) [EV-MOV-032].
- **The cliff.** The highway account approaches zero in FY2028 (Congressional Research Service, restating CBO, 2026) [EV-MOV-035].
- **What the new Congress inherits.** Reauthorization and the 2028 cliff, both before the plan's first year.
- **Charges on electric vehicles are contested within the Democratic coalition.**
  - A $250 federal EV fee was dropped from the 2025 reconciliation law.
  - The House committee's bill has a $130 fee, rising to $150 [EV-MOV-035].
  - Senate Finance's top Democrat called the House fees "off the table" (E&E News, 2026) [EV-MOV-034].
  - The plan's per-mile charge is pegged to an efficient gas car, not a flat surcharge on EVs, but it will draw the same fire.

**An outside check on the size.** CBO and JCT estimate that 15 cents more on gasoline and 20 on diesel, indexed, cuts deficits by $283.7 billion over ten years, and 30 and 40 cents by $534.4 billion. Both figures are net of the offset and count drivers cutting back (CBO, December 2026) [EV-MOV-033]. The plan reaches 30 cents only by FY2039, so its receipts sit between the two. CBO's figures confirm the order of magnitude, and that the plan's no-response receipts run somewhat high.

## What the evidence says on who pays

**By income.**
- **Spending on gasoline.** In 2025 households in the lowest fifth spent $1,169 on gasoline, about 6.4% of pre-tax income; the highest fifth spent $3,167, about 1.1% (Bureau of Labor Statistics, Consumer Expenditure Survey) [EV-MOV-027].
- **The tax itself.** Today's federal tax costs about $72 a year in the bottom fifth (0.43% of income) and $214 in the top (0.08%), $148 on average (The Budget Lab at Yale, 2026) [EV-MOV-029].
- **What the steps add.** By FY2036 the steps and indexing add about $137 a year for a 25-mpg car [EV-MOV-201]. That is regressive by share of income and small in dollars.

**Rural and urban.**
- **Rural households drive more.** They spent $2,686 on gasoline in 2025 against $2,158 for urban households, on lower average income ($103,470 against $112,648) (BLS) [EV-MOV-028]. That is about 24% more in dollars.
- **States.** Today's federal tax costs about $43 a household in the District of Columbia and $219 in Alabama [EV-MOV-029].
- **What D3 cannot see.** It spreads fuel charges by income within each fifth, so it cannot see this. At twice their fifth's average charge, a rural household in the bottom four fifths would pay a few hundred dollars more a year: small against the plan's gains, but real for a low-income household with a long commute (`household-distribution.md`, part 2).

**Other ways to pay for the fund.**
- **General revenue.**
  - This is what Congress has done since 2008, by repeated transfers into the fund [EV-MOV-035].
  - It works, and it is how the plan already pays for expansion and the first decade's gap.
  - It weakens the "users pay for repair" link, and in this plan the general fund is already at the debt goal's edge.
- **A per-mile charge for every car.**
  - Costs: collecting per-mile fees has cost 5% to 13% of collections, against under a cent per dollar for the fuel tax (Congressional Research Service, 2016) [EV-MOV-036]; Utah projects 14.2% (Utah DOT) [EV-MOV-120].
  - Incidence: one study finds a gas-to-mileage swap modestly progressive and helpful to rural areas (MIT working paper, 2025) [EV-MOV-030]; a 2026 University of California paper finds the reverse for rural households (named in EV-MOV-030's context, not yet an entry of its own), so this is contested.
  - Readiness: no federal system exists, and memo 1 rejected an all-vehicle charge for collection and timing.
  - It can grow from the plan's clean-vehicle charge later, not replace the steps by 2030.
- **Trucks carrying more.** Raising the weight-distance charge from 3 to 4 cents a mile changes little: it covers about a twentieth of what dropping the steps loses (on the model, about $20 billion over FY2030-39 against about $437 billion).

## The options

All four keep the clean-vehicle charge, the truck, rail and aviation charges, and the 2028 extension. Costs are against the booked plan; a positive figure is more debt. Each option holds the program and lets the general fund pay what fuel taxes no longer do. The alternative, cutting repair, is the plan's fallback tiers (`8-change-our-minds.md`).

**A. Keep the steps as decided, moving each step's date to January 1 (recommended).**
- *What it is:* memo 1 A, unchanged, except that each step and premium step takes effect on January 1 instead of October 1.
- *For drivers:* the same path, three months later each year: $142 in FY2032, $225 in FY2036, $317 in FY2040 for a 25-mpg car. The pause still holds back a step in any year gas averages over $4.00 or rose more than 20%.
- *For households:* as booked (Q1 −$139 to Q5 −$389 a year over FY2030-39).
- *For the budget:* each step yields a quarter-year less, about $1.2-1.5 billion a year over FY2030-39 and $0.9 billion over FY2040-44, about $18 billion in all.
- *Burden:* none added; the pause test stays one published price, with no application or rebate.
- *Risk:* the political one Espen named, fully. The answer is the pause, the dedication to repair, and timing the first step for after prices fall.

**B. Delay three years.**
- *What it is:* indexing from FY2030 as decided; the ten steps run FY2033-42 and the premium FY2043-47.
- *For drivers:* $95 in FY2032 (against $142), $173 in FY2036 (against $225), $267 in FY2040 (against $317).
- *For households:* about Q1 +$57, Q2 +$91, Q3 +$119, Q4 +$142, Q5 +$159 a year less cost over FY2030-39, against A.
- *For the budget:* about $208 billion less fund revenue over FY2030-39; about $150 billion more debt over the window after the smaller offset.
- *Why:* the first increases wait until the war's prices have passed and after the first midterm under the plan (2030).
- *Risk:* the steps then land in FY2033, a month before the 2032 presidential election, unless A's January dates are added.
- *A variant:* the same ten years with 2-cent steps (memo 1's option D) costs more, about +0.8 points of FY2056 debt.

**C. Index only; the general fund pays the rest.**
- *What it is:* fuel taxes made permanent and indexed, with no steps and no premium.
- *For drivers:* $105 in FY2036, $116 in FY2040, rising only with prices.
- *For households:* about Q1 +$119, Q2 +$190, Q3 +$250, Q4 +$298, Q5 +$333 a year against A over FY2030-39.
- *For the budget:* about $437 billion less fund revenue over FY2030-39 and about $308 billion more debt over the window. The draw stays near 0.2% of GDP a year instead of falling to about 0.02%.
- *Risk:* it breaks the debt goal unless offset, and highway repair stays dependent on yearly general-fund transfers.

**D. Drop the increase: extend today's rates only.**
- *What it is:* the 2028 extension made permanent at 18.4 and 24.4 cents, with no indexing, steps or premium.
- *For drivers:* $88 a year for a 25-mpg car, falling in real terms.
- *For households:* about Q1 +$137, Q2 +$219, Q3 +$287, Q4 +$343, Q5 +$383 a year against A over FY2030-39: nearly the whole MR row, less the clean-vehicle charge D keeps.
- *For the budget:* about $503 billion less fund revenue over FY2030-39 and about $354 billion more debt over the window.
- *Risk:* as C, larger. CBO scores today's rates, extended, as no change (its baseline assumes them) [EV-MOV-033], so D also gives up the plan's main user-paid repair source.

**Cost to the goals** (quick estimates against the booking, `goal_cost.py --estimate`; marked as estimates until booked):
- **A** (January dates): about $1.2-1.5B a year in FY2030-39 and $0.9B a year in FY2040-44. About +0.0 points of FY2056 debt at the tool's one decimal, about +0.04 points unrounded (99.07% → about 99.11%); gap to under 100%: about −0.9 points. FY2040 debt about +0.03 points unrounded. Under the 0.05-point line, so it needs no separate OK, but it counts toward the 0.25-point sum of small bookings (`charter/STANDARDS.md`, "The debt goal").
- **B:** $5B in FY2030, $10B in FY2031, $16-18B a year in FY2032-39, then falling: $15B in FY2040 to $4B in FY2046. B catches up with the decided path in FY2047, so it costs nothing more a year from then on. About +0.5 points of FY2056 debt (99.1% → about 99.6%); gap to under 100%: about −0.4 points. FY2040 debt about +0.4 points.
- **C:** $5B in FY2030 rising to $56B in FY2039 and $85B in FY2046; 0.1209% of GDP a year from FY2047. About +2.9 points of FY2056 debt (99.1% → about 102.0%); gap to under 100%: about +2.0 points, **the goal fails**. FY2040 debt about +0.8 points.
- **D:** $6B in FY2030 rising to $64B in FY2039 and $100B in FY2046; 0.1423% of GDP a year from FY2047. About +3.4 points of FY2056 debt (99.1% → about 102.5%); gap to under 100%: about +2.5 points, **the goal fails**. FY2040 debt about +0.9 points.
- **Two notes on these figures:**
  - They count the lost receipts in FY2030-31 as debt. The booked lines in those years don't yet credit the receipts, so a booking would show about $20 billion less in those two years, about 0.05 points less.
  - The FY2040 figures for B, C and D are above the checkpoint (111.27%) by 0.4 to 0.9 points, so any of them needs Espen's OK by decision ID and an offset (`DEC-2026-12-05-14`).

Household tests (A2, B3, F2): not run here. Each of B to D lowers what every fifth pays, so each moves A2 and F2 slightly up and B3 slightly down; no goal is near its line on these rows.

## Recommendation

**A, with the January dates.**
- **The money.** The plan sits 0.93 points under its debt goal. Dropping or shrinking the steps either breaks the goal (C, D) or uses most of the room (B), and each needs an offset found elsewhere. One candidate is a larger VAT step, which also falls hardest on lower incomes; the financing settlement weighed later fuel taxes as an alternative to part of that step, the other way round (`fair-financing/memos/R07-R17-packages.md`, R11).
- **The pause.** The design already does what the holiday campaigners asked, without a vote: on EIA's figures a step due in 2026 would have waited [EV-MOV-025].
- **The dedication to repair.** "Fix-It-First" is the framing that polled best before the war [EV-MOV-134].
- **The January dates** put each step after the November elections and in winter, when gas is cheapest. They cost almost nothing.
- **What is judgment.** The politics are judgment, not evidence. No poll since the war tests a dedicated, paused increase. The holiday polls test a cut at the price peak [EV-MOV-038].

**If Espen judges the steps unwinnable in 2029,** B is the reasonable retreat. It keeps indexing and the long-run design, costs about 0.5 points, and should take the January dates too.

**For 2027-28 (a labeled exception, not a 2029 recommendation).** The new Congress writes the next highway law before March 19, 2027 or extends it again [EV-MOV-032]:
- The plan's ask stays MOV-28: extend today's rates past 2028, with no increase and no holiday. Extension scores as no change against CBO's baseline [EV-MOV-033].
- The steps wait for the 2029 act.

**What would change this:**
- prices that stay above the pause trigger into 2029 (the steps then wait on their own, and B's cost shrinks);
- a post-war poll showing a dedicated increase below majority support;
- a cheaper offset Espen prefers for B.

## Question for you

**Memo 7.** For the federal fuel-tax steps:
- **A:** keep them as decided, each step moved to January 1 (recommended; about no cost).
- **B:** delay them three years (about +0.5 points of FY2056 debt, needs an offset).
- **C:** index only, with the general fund paying the rest (about +2.9 points; breaks the debt goal unless offset).
- **D:** extend today's rates only (about +3.4 points; breaks the goal unless offset).

## How the figures were made

The transportation model's `Model(Design(...))`, against `Design()` as decided, run December 17, 2026:
- **B:** `steps={y: 3 for y in range(2033, 2043)}, prem_steps={y: 2 for y in range(2043, 2048)}`.
- **B** adds no yearly cost after FY2046: its last premium step, in FY2047, brings it level with the decided path.
- **B's variant:** `steps={y: 2 for y in range(2030, 2040)}`.
- **C:** `steps={}, prem_steps={}`.
- **D:** `steps={}, prem_steps={}, index_from=9999`.
- **Trucks at 4 cents:** C with `wd=4.0`.
- **A's January dates:** a quarter of each new step's yearly receipts, step by step.

The debt effect in each year is:
- the change in the general fund's draw (`allocate(t)['gf_total']`), times 0.9 from FY2037 as MOV-31 is booked (`MOV31_GF_KEEP`, `ledger-build.py`);
- plus 24.4% of the change in new receipts (`P1(t) − legacy(t)`), the offset;
- carried as % of GDP after FY2046, the model's last year, as `fiscal-after.csv` carries MOV-31.

Household figures scale the MR row (the fuel steps and the clean-vehicle charge) by the share of its receipts each option removes over FY2030-39, on the model: the new gasoline and diesel receipts above current rates plus the clean-vehicle charge (`Revenue.cp(t)`), about $501 billion as decided. D keeps about $8 billion of clean-vehicle charges, so it removes about 98% of the row, not all of it. Driver figures are `Revenue.gr(t)` × 480 gallons.
