# Memo R07-R17-P4: trim the plan's ambitions, keep the VAT small

Role: decision memo for Espen. It covers package P4 and its trim menu, asked for after Espen's answers to the R07-R17 page on December 5, 2026. Status: **draft, December 5, 2026: options and recommendations; not decided; nothing booked.** No model input or generated output changes. Every figure is a **quick estimate** (`models/tools/goal_cost.py --estimate`), not a model run. [`R07-R17-P4-trims-pricing.py`](R07-R17-P4-trims-pricing.py), beside this memo, reproduces every figure. Written by `session_01UQzgBswj3nBZHaZPFGygve` on main at `e170bb7`. Each trim is decided on its own (`charter/STANDARDS.md`, "Decision memos").

## The whole federal budget first

As booked, the federal government runs an overall deficit of **$2,303.8B in FY2040 (4.25% of GDP)**. Debt held by the public is **116.0% of GDP in FY2040 and 113.5% in FY2056** ([whole-federal-budget.md](../notes/whole-federal-budget.md)). The goal is under 100% in FY2056 (`DEC-2026-12-03-01`).

Two things raise that before any package:
- the decided but unbooked items (+3.0 points);
- the estimation-bias audit's central corrections (+4.8 points).

Together they take FY2056 to **about 121.3%** ([the unbooked list](../notes/r07-r17-unbooked.md)). The general fund's margin is a separate measure and is not a surplus.

## What Espen asked for

On the December 5 page (memo [R07-R17-packages](R07-R17-packages.md)), Espen answered the package question "other":

> "I'm open to all of this except the VAT reaching these levels. I would prefer looking to cut some of our ambitious slightly instead"

The other answers, which P4 takes as given:
- Q2: **under 95% in FY2056** (a 5-point margin), with the audit's M1 A and contingent steps.
- Q3: (b), a guard for the B3 group, priced in stage 2.
- Q4: the G11 band of $10-50M, with the $50M-$1B tier scored.
- Q5: checkpoints, yes.
- M1 A, M2 A, M3 A and M4 A. On M2, Espen asked to see the list "in another decision sheet with context". This memo's menu is that list.

**P4 keeps P2's top-end measures:**
- the AGI surtax from FY2037, not FY2040;
- a third surtax point from FY2037;
- the G11 band.

With the unbooked list and the corrections, those leave FY2056 debt at about 115.3%. The rest of the way to 95% comes mainly from trims to the plan's own ambitions, at three VAT ceilings.

## 1. The answer at a glance

| VAT ceiling | Trims needed (FY2056 points) | Recommended trims, FY2040 $B | **FY2056 debt** | FY2040 debt | B3 (goal: at most 10%) | A2 (Q1-Q4 workers ahead) | F2 |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | --- |
| **2.88% (booked)** | about 20.3 | about $458B | **about 94.6%** | about 110.0% | **9.9% (met)** | 81.4% | still met |
| **about 4%** | about 17.2 | about $393B | **about 94.2%** | about 109.8% | 10.8% (crossed) | 79.2% | still met |
| **about 5%** | about 14.4 | about $318B | **about 94.6%** | about 109.9% | 11.9% (crossed) | 77.3% | still met |

B3 and A2 come from a scratch run of the household tools. They show the VAT and surtax steps and leave out the trims, whose effects are described in part 4.

**What the menu shows, before any choice:**

1. **The "fewer things well" lines are not enough on their own.**
   - Holding back the placeholders and the lines with no design is worth about **$86B in FY2040 and about 4.7 points**. That is the audit's M2 list plus the other low-design lines.
   - That is a quarter of what even the 5% ceiling needs.
2. **Health provider pay is the deciding lever.**
   - Paying hospitals 1.10 times Medicare instead of 1.15 is worth about 5.3 points.
   - Paying physicians at Medicare's own rate instead of 1.05 times is worth about 7.2 points.
   - **Without any provider-rate trim, the whole rest of the menu reaches only about 97.5% at the 5% ceiling, and about 101.7% at 2.88%** (part 3).
3. **The provider-rate trims may overlap the booked health budget cap (D2, −$249B in FY2040).** D2's mechanism is global budgets and fee updates. If D2 already assumes that rate restraint, these trims are not additive, and no ceiling reaches 95% from this menu. The booking run has to settle this before Espen relies on it (part 5).

## 2. The trim menu

Each row is a quick estimate on its own, against the booked path. A saving is −. The type column reads:
- **Fewer** ("do fewer things well", `DEC-2026-12-03-09`): an undesigned, placeholder or contingency line held back or scaled back.
- **Benefits**: lower benefits or fewer people served.
- **Providers**: lower provider pay rates.
- **Timing**: later or slower, mostly one-time savings.

The fund column is where the line is paid:
- **GF**: the general fund.
- **EF**: the education fund. These trims lower debt one-for-one **only while the fund's 1.65-point rate is held** (`DEC-2026-11-20-11`). Otherwise they become a lower rate.
- **HF**: the health fund. The general fund's transfer balances it, so these count one-for-one.
- **LF**: the paid-leave fund. It pays for itself, so its trims lower its contribution rate, not debt.

### Fewer things well (about $86B, about 4.7 points as a set)

| # | ID | Change | FY2040 $B | From | FY2040 / FY2056 points | Who is affected; what is lost | Fund | Reopens |
| --- | --- | --- | ---: | --- | --- | --- | --- | --- |
| 1 | AI-4 | Held out until an AI and work dossier designs it (M2) | −17.7 | FY2031 | −0.3 / −0.9 | Displaced workers. A placeholder; LAB-18 already gives wage insurance | GF | Its "chosen" status (`DEC-2026-11-17-96`) |
| 2 | NSC-10 | Veterans' capacity held out until designed (M2) | −9.3 | FY2030 | −0.2 / −0.5 | Veterans: clinicians, claims, rural care. No design on file | GF | "Chosen" status |
| 3 | EDU-5 | Higher education's repayment piece at the low end of its $0.10-0.30T range (M2) | −10 | FY2030 | −0.2 / −0.5 | Student borrowers | GF (not in the education fund) | "Chosen" status |
| 5 | LAB-10 | At its memo's run rate, $11-12B, not $14.0B (M2) | −2.5 | FY2030 | −0.1 / −0.1 | Nothing designed is lost | GF | The $100B envelope (`DEC-2026-11-12-06`) |
| 24 | CAP-7 | Agency capacity at 0.10% of GDP, not 0.12% (the ledger's own alternative; it includes M2's bottom-up item) | −10.8 | FY2032 | −0.2 / −0.5 | Staffing floors in the agencies that deliver the plan | GF | The October 26 ceilings |
| 7 | CAP-7S | The surge at the review midpoint ($59.8B), not $98B (one-time) | −38 over FY2030-35 | FY2030 | −0.1 / −0.1 | Early rebuild speed | GF | October surge decisions |
| 8 | SAF-10, AI-1, NSC-8, AI-9, EDU-8 | The small L1 lines held until designed | −13.6 | FY2030 | −0.3 / −0.7 | Safety compacts, pandemic preparedness, a local journalism credit | GF | "Chosen" status |
| 10 | Education fund | The teacher floor ($4B) and paraprofessional and mental-health staff ($12B) held until designed | −16 | FY2033 | −0.2 / −0.8 | Schools' staffing | EF | The fund's full-scope adoption |
| 32 | LAB-9 | The national service year halved | −3.4 | FY2030 | −0.1 / −0.2 | Young people | GF | Its "decided" status |
| 34 | MOV-31 | The general fund's draw on the surface program 10% lower | −2.9 | FY2032 | −0.1 / −0.1 | Transit and roads | GF | `DEC-2026-11-12-10` |
| 33 | EDU-5 | Phased in over three years, not full scale in year one (one-time) | −29 over FY2030-31 | FY2030 | −0.1 / −0.1 | Early Pell cohorts | GF | none |
| 25 | CLI-9 | Clean-industry contracts 25% smaller (one-time; ends after FY2040) | −32 over FY2030-40 | FY2030 | −0.1 / −0.1 | Puts the 70% clean-power figure at more risk | GF | Climate package. **Not recommended** |

### Provider pay (health fund)

| # | ID | Change | FY2040 $B | From | FY2040 / FY2056 points | Who is affected; what is lost | Reopens |
| --- | --- | --- | ---: | --- | --- | --- | --- |
| 17 | HLT-7 | Hospitals paid 1.10 times Medicare, not 1.15, after the glide (Urban's single-payer variants use 1.15; Warren's plan 1.10; `dossiers/foundations/health-cost-review.md`) | −126 | FY2036 | −1.2 / −5.3 | Rural and safety-net hospitals, whose margins are thin. CBO's lower-rate case cut supply about 2% | Memo 5 B's glide (`DEC-2026-11-10-09`, `-13`) |
| 17h | HLT-7 | Physicians at 1.025 times Medicare, not 1.05 (half of 17b) | −86 | FY2036 | −0.8 / −3.6 | Specialists; some access risk | The fee-schedule design |
| 17b | HLT-7 | Physicians at Medicare's own rate, 1.00, not 1.05 | −172 | FY2036 | −1.6 / −7.2 | Specialists lose about a quarter of commercial prices; patients' access to specialists | The fee-schedule design |

### Benefits and the number served

| # | ID | Change | FY2040 $B | From | FY2040 / FY2056 points | Who is affected; what is lost | Fund | Reopens |
| --- | --- | --- | ---: | --- | --- | --- | --- | --- |
| 4 | EDU-3 | School meals by community eligibility, not universal (M2; EDU-3B, which the legacy work declined) | −21 | **FY2032** | −0.4 / −1.1 | "Free meals for every child"; mostly Q3-Q5 families. From FY2032 so that F2's thin FY2030 year is untouched (part 4) | EF | The adopted fund scope |
| 9 | EDU-1 | IDEA and Title I held to the agenda's original increase, dropping the fund's added $23.2B and $5.5B | −28.6 | FY2033 | −0.4 / −1.4 | Special education and Title I schools | EF | The fund's full-scope adoption |
| 12 | FAM-2 | Child care and pre-K 10% leaner (a lower federal share or a higher copay line; mechanism not yet priced) | −24.3 | FY2034 | −0.3 / −1.1 | Families with young children | EF | Memos 10 B and 11 A |
| 13 | HLT-9 | Long-term care tiers one to four a further 10% lower | −21 | FY2035 | −0.2 / −0.9 | Home-care users; already the line the audit says may run high (M4 A) | GF | `DEC-2026-11-11-04` |
| 14 | HLT-9.08 | Nursing-home residents pay up to 30% of the care part, not 20% | −5 | FY2035 | −0.1 / −0.2 | Nursing-home residents | GF | same |
| 15 | HLT-4.08 | The state option below the line dropped | −14 | FY2035 | −0.2 / −0.6 | People below the line; fewer served | GF | same |
| 19 | HLT-10 | The care wage floor about 10% lower ($18 not $20) | −5.4 | FY2035 | −0.1 / −0.2 | Care workers, the plan's tightest workforce (#577). **Not recommended** | GF | `DEC-2026-11-11-04` |
| 11 | FAM-1 | The child benefit 5% lower | −11.0 | FY2031 | −0.2 / −0.6 | Every family with children; the 8% child-poverty target (`DEC-2026-12-04-07`) | GF | `DEC-2026-11-12-06` |
| 11b | FAM-1 | The child benefit 10% lower (instead of 11) | −22.0 | FY2031 | −0.4 / −1.1 | same | GF | same |
| 20 | FAM-3 | Paid leave benefits 10% lower | −19.7 | FY2031 | −0.4 / −1.0 (an upper bound; about 0 over time) | New parents and the sick. The fund's rate falls, not debt | LF | `DEC-2026-11-12-06`, `-14` |
| 21 | HOU-4D | Housing stage 2's cap at half its net FY2040 size | −10.8 | FY2035 | −0.1 / −0.5 | About 400,000 fewer extremely low-income families housed | GF | `DEC-2026-11-24-09` (S11) |
| 22 | HOU-4A | 750,000 down-payment awards, not 1,000,000 | −5.6 | FY2031 | −0.1 / −0.3 | About 225,000 renter households | GF | `DEC-2026-11-09`/`-10` series |
| 26 | CLI-5H | The automatic energy bill credit halved | −5.0 | FY2040 | −0.0 / −0.2 | SNAP, SSI and LIHEAP households | GF | Memo 5 B |
| 27 | S19 | The narrow C2 credit for working Medicare enrollees dropped (it ends by 2050) | −21.9 | FY2035 | −0.2 / −0.6 | Working people over 65; their A2 average falls back to about −$278 | GF | **`DEC-2026-12-01-07`** |
| 31 | INC-2B | SNAP's earned income deduction at 32.5%, not 45% | −8.1 | FY2030 | −0.2 / −0.4 | Working SNAP households | GF | `DEC-2026-11-13-03` |
| 18 | HLT-7 | Cost sharing above 200% of poverty, about 2% of the line (an illustration; not priced on file) | −70.6 | FY2031 | −1.3 / −3.7 | Middle- and upper-income patients. **Not recommended:** it reverses the plan's no-copay design | HF | The health design (`DEC-2026-11-10-09`, `-11`) |

### Current-law lines (the board's "item 7" candidates) and timing

These cut current-law spending, not the plan's own ambitions (`../notes/account-trajectory-insights.md` part 6).

| # | ID | Change | FY2040 $B | From | FY2040 / FY2056 points | Who is affected | Reopens |
| --- | --- | --- | ---: | --- | --- | --- | --- |
| 28 | Farm commodity payments | The 2025 law's reference-price and crop-insurance increases reversed (G11.1) | −6.5 (3-10) | FY2030 | −0.1 / −0.4 | Farm-state producers | **Reverses `DEC-2026-11-24-03`** (Espen kept them) |
| 29 | Crop insurance | A deeper reform than the booked S09 (illustrative) | −3 | FY2031 | −0.1 / −0.2 | Insured farmers | Against `DEC-2026-11-24-03`'s direction |
| 30 | Homeland Security's 2025 mandatory money | Half of what is unobligated in 2029 rescinded (illustrative; the balance is not known) | −54 once | FY2031 | −0.1 / −0.2 | Immigration enforcement build-out | none |
| 23 | HOU-4.08 | Housing stage 3 two years later | −15 in FY2040, then 0 | FY2039 | −0.0 / −0.1 | Disabled renters | `DEC-2026-11-10-03` |

**Left off the menu, and why:**
- **Holding health spending to its own GDP + 1 cap after FY2039** (about −1.4 points) is the audit's correction C4, already counted in the starting point.
- **The December 4 delays** (child care to 2037-38, long-term care to 2039, the transfer to 2036) are already in the unbooked list.
- **The child benefit's re-estimate** (C7) is a correction, not a trim; rows 11 and 11b come on top of it.

## 3. A recommended set at each ceiling

Each set is P4's top-end measures, the unbooked list and the audit's central corrections, plus the trims named.

| | **At 2.88% (booked VAT)** | **At about 4%** | **At about 5%** |
| --- | --- | --- | --- |
| Fewer things well (rows 1, 2, 3, 5, 7, 8, 10, 24, 32, 33, 34) | yes | yes | yes |
| Hospitals at 1.10 (17) | yes | yes | yes |
| Physicians | at 1.00 (17b) | at 1.025 (17h) | no |
| Meals by community eligibility from FY2032 (4) | yes | yes | yes |
| IDEA and Title I at the original increase (9) | yes | yes | yes |
| Child care and pre-K 10% leaner (12) | yes | yes | yes |
| Long-term care tiers 10% lower (13) | no | yes | yes |
| Housing stage 2 at half (21) | no | no | yes |
| **Trims in FY2040** | **about $458B** | **about $393B** | **about $318B** |
| **FY2056 debt** | **about 94.6%** | **about 94.2%** | **about 94.6%** |
| FY2040 debt | about 110.0% | about 109.8% | about 109.9% |
| B3 | 9.9%, met: **no B3 guard needed** | 10.8%: the guard is needed | 11.9%: the guard is needed |

The cost lines (quick estimates, with the list and corrections):
- **2.88%:** −18.9 points of FY2056 debt (113.5% → about 94.6%); FY2040 debt about −6.0 points.
- **4%:** −19.3 points (113.5% → about 94.2%); FY2040 about −6.2 points.
- **5%:** −18.9 points (113.5% → about 94.6%); FY2040 about −6.1 points.

**At 4%, an alternative without physicians' pay:** add the deeper benefit trims instead (rows 21, 11, 15, 31, 22, 14 and 26). That lands at about 95.0%, on the line. With the 10% child benefit cut (11b) in place of the 5% cut (11), it lands at about 94.4%. It cuts benefits for about seven groups to spare specialists' fees.

**Without any provider-rate trim** the menu falls short:
- at 5%, about 97.5% with every benefit trim but the reopened decisions;
- at 2.88%, about 101.7% with everything, including the 10% child benefit cut and the three reopened decisions.

**How the sets were built.** Fewer things well first, then the trim that costs people least per point (hospital rates), then benefit trims in the order that spares cash benefits longest. The B3 group (working-age households without children) is barely touched by any recommended trim: B3 moves only with the VAT.

**Which ceiling.** The three are Espen's to weigh:
- **2.88%** asks the most of provider pay. In exchange it keeps the VAT as booked, keeps B3 met (so the stage 2 guard is not needed), and holds A2 at about 81%.
- **5%** asks least of providers and spares physicians. In exchange it needs the B3 guard, and A2 falls about 4 points.
- **4%** sits between.

If the provider-rate trims turn out to overlap D2, only a higher VAT or a smaller margin closes what they were meant to.

## 4. Who pays, by household

- **B3.** The recommended trims fall on families with children (meals, schools, child care), older and disabled people (long-term care) and providers. None reaches the B3 group in a measurable way, so B3 is set by the VAT step: 9.9%, 10.8% and 11.9%.
- **A2.** The take-home test counts cash and pay, not services. The recommended sets cut no cash benefit, so A2 moves only with the VAT: 81.4%, 79.2%, 77.3%. The benefits route at 4% (with the child benefit 5% lower) would lower A2 a little more; that is not modeled here.
- **D3 and F2.**
  - Meals are worth about $239 a year to a Q4 household (FY2030-39 average). Q4's thinnest year is FY2030, at +$133. Trimming meals from FY2030 could push Q4 behind that year, so the menu starts row 4 in FY2032, when Q4's margin is about +$750.
  - Child care 10% leaner is about −$66 a year for a Q4 household from FY2034, when its margin is about +$3,000.
  - Every fifth below the top stays ahead in every year at each ceiling, on this reading.
- **Providers.** Hospital and physician rate trims fall on providers' prices, not on patients' bills. CBO's lower-rate case cut supply about 2%; the review's grade marks rural and safety-net hospitals as the risk.

## 5. What has to be checked before any of this is booked

1. **D2 overlap.** Whether the hospital and physician rate trims (17, 17h, 17b) add to the health budget cap or are part of how it is met. This decides whether every ceiling is reachable. It is a health booking run, stage 2's first job for P4.
2. **The education fund's rate.**
   - Rows 4, 9, 10 and 12 lower debt one-for-one only while the fund's 1.65-point rate holds.
   - The booked fund already ends with about 6.7 years of outlays in reserve. Memo G7 and `DEC-2026-11-20-11` describe a thin reserve, so the two sources disagree; the booking has to reconcile them.
   - Without a held rate, these trims become a lower education rate, not lower debt.
3. **Overlap with the adopted trim.** "Smaller capacity and AI authorizations" (−$35.3B in FY2040) already nets AI-4 and capacity, so rows 1 and 24 may overlap it in part.
4. **Static and constant-share pricing.** Each trim is booked as a fixed share of GDP from its start. That overstates lines that shrink against GDP (the child benefit) and understates those that grow faster (long-term care, child care).

## 6. M1 A, as Espen meant it

Espen's note on M1 A: "Make sure this means official scorer methodology or official scores adjusted for the future and for the circumstances, since pure official scores pulled from published numbers in the past are sometimes outdated".

**Restated:** a revenue row uses the **official scorers' method** (JCT and CBO's conventions on behavior, baseline and timing), **carried forward to the plan's own years and to current law, including the 2025 law**. It does not use a published dollar figure from an earlier window. In practice:
- **Where JCT or CBO scored the same proposal,** start from their score. Move it to FY2030-39 with the scorer's own projection of the base, not a flat multiplier. Then adjust for law that has changed since.
- **Where no official scorer has looked,** the row says so, sits at its range's midpoint, and counts toward the margin, as before.
- **What it does to the audit's corrections.**
  - C1 (G1, the corporate rate) took JCT's $881B and moved it with a ×1.2 multiplier.
  - Under Espen's reading the 2025 law matters too: it narrowed the corporate base (permanent expensing, a looser interest limit). Each point of the rate probably raises less than JCT's pre-2025 score, so C1 may grow, not shrink.
  - The independent $1.0T gives +2.8 points; JCT ×1.2 gives +3.8. The current-law version is owed in stage 2 (the audit's "corporate rows against the 2025 law").
  - Until then P4 carries C1 at +3.8, labeled as pending that update. Its source (CBO publication 60814) is still to be catalogued.

## Recommendation

1. **P4 at the 2.88% ceiling, if the provider-rate trims survive the D2 check.** It keeps the VAT where Espen decided it, keeps B3 met without a guard, holds A2 near 81%, and lands at about 94.6%. Its weight falls on providers' prices rather than on people's benefits. The plan's 1.15 times Medicare for hospitals is at the top of the 1.10-1.15 range that outside single-payer designs use.
2. **If physicians' pay at Medicare's rate is a step too far, P4 at about 4%** with physicians at 1.025.
3. **Before booking any ceiling:** the D2 overlap check, the education fund's rate, and the current-law C1.

**Rows not recommended at any ceiling:**
- the care wage floor (19);
- cost sharing (18);
- clean-industry contracts (25);
- the reversal of farm decisions (28, 29);
- dropping the narrow C2 credit (27).

Espen kept or chose each of these, or each works against a goal the plan relies on.

## Questions for Espen

1. **R07-R17.6, the VAT ceiling for P4.** 2.88% (recommended if the provider-rate trims hold), about 4%, or about 5%?
2. **R07-R17.7, the trims.** For each row in part 2: yes or no. The recommended set for the chosen ceiling is in part 3.
3. **R07-R17.8, the education fund's rate.** Hold it at 1.65 points so that the education trims lower debt (recommended), or let them lower the rate?

## How it was priced, and its limits

- Every figure is `goal_cost.py --estimate`'s rule of thumb on the booked path, with no change in GDP or rates.
- Each trim is a constant share of GDP from its first year, sized on its FY2040 dollars (`build/recovery-budget-audit.csv`, case `mixed`, whose FY2040 lines sum to $5,497.1B) or on its own source where noted.
- The household figures are from the scratch run behind memo R07-R17-packages, with P4's VAT and surtax steps. The trims' household effects are read from the booked D3 rows by fifth, not modeled.
- A menu helper gathered the candidates and their sources. Each row's pricing was re-run and checked, and the two largest (the hospital rate and the education fund's components) were checked against their source files.
- Nothing here changes a booked figure. A chosen set is booked through stage 2 (memo R07-R17-packages, "For the board"), with the D2 check first.
