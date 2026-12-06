# Memo R07-R17-P4: trim the plan's ambitions, keep the VAT small

Role: decision memo for Espen. It covers package P4 and its trim menu, asked for after Espen's answers to the R07-R17 page on December 5, 2026 (`#626`, December 5 item 1). Status: **draft, December 5, 2026: options and recommendations; not decided; nothing booked.** No model input or generated output changes. Every figure is a **quick estimate** (`models/tools/goal_cost.py --estimate`), not a model run. [`R07-R17-P4-trims-pricing.py`](R07-R17-P4-trims-pricing.py), beside this memo, reproduces every figure. Written by `session_01UQzgBswj3nBZHaZPFGygve` on main at `e170bb7`; **revised by `session_01UQzgBtH87cW7xvomJ8s3tP`** to net every trim against the fund that pays for it (the Fable scenario-app review's finding 2, [`../../notes/fable-scenario-app-review.md`](../../notes/fable-scenario-app-review.md); the first author's correction and the milestone review on #627), to carry the provider-rate trims at 97% after D2 (the lead's check), to put the trims on the household rows for B3 (the Codex finding on #627), and to map every row to the account ledger (part 7). A follow-up after #627 merged fixes three Codex findings: the health-rate hold now counts C4 in full too, rows 9 and 10 come off the fund's new-benefits row, and row 20's contribution cut reaches households. Each trim is decided on its own (`charter/STANDARDS.md`, "Decision memos").

## The whole federal budget first

As booked, the federal government runs an overall deficit of **$2,303.8B in FY2040 (4.25% of GDP)**. Debt held by the public is **116.0% of GDP in FY2040 and 113.5% in FY2056** ([whole-federal-budget.md](../notes/whole-federal-budget.md)). The goal is under 100% in FY2056 (`DEC-2026-12-03-01`).

Two things raise that before any package:
- the decided but unbooked items (+3.0 points);
- the estimation-bias audit's central corrections (+4.8 points as the audit sized them; +5.3 here, because its correction C4 is a health-fund line and is netted like the trims, part 2).

Together they take FY2056 to **about 121.8%** (121.3% in the first draft; [the unbooked list](../notes/r07-r17-unbooked.md)). The general fund's margin is a separate measure and is not a surplus.

## What Espen asked for

On the December 5 page (memo [R07-R17-packages](R07-R17-packages.md)), Espen answered the package question "other" (`#626`, December 5 item 1; its decision ID is not on main yet):

> "I'm open to all of this except the VAT reaching these levels. I would prefer looking to cut some of our ambitious slightly instead"

The other answers, which P4 takes as given:
- Q2: **under 95% in FY2056** (a 5-point margin), with the audit's M1 A and contingent steps (`#626`, item 2).
- Q3: (b), a guard for the B3 group, priced in stage 2 (item 3).
- Q4: the G11 band of $10-50M, with the $50M-$1B tier scored (item 4).
- Q5: checkpoints, yes (item 5).
- M1 A, M2 A, M3 A and M4 A (items 6 to 9). On M2, Espen asked to see the list "in another decision sheet with context". This memo's menu is that list.

**P4 keeps P2's top-end measures:**
- the AGI surtax from FY2037, not FY2040;
- a third surtax point from FY2037;
- the G11 band.

With the unbooked list and the corrections, those leave FY2056 debt at about 115.8%. The rest of the way to 95% comes mainly from trims to the plan's own ambitions, at three VAT ceilings.

## 1. The answer at a glance

**Why this revision.** A trim to a line that a dedicated fund pays for does not all reach debt. Part of it lowers that fund's own tax instead (part 2, "the fund column"):
- **Health fund (HF).** From FY2040 the health contribution pays a fixed 28.3% of the fund's cost (G26 A, G27 A: `DEC-2026-11-25-30`, `-31`). A trim lowers the general fund's transfer by only 71.7%. The fund's rule steps the contribution's rate down for the rest. Before FY2040 the general fund pays the fund's whole shortfall, so trims count in full in those years.
- **Education fund (EF).** From FY2036 the general fund pays a fixed 30% of the fund's outlays. If the 1.65-point rate falls so that the fund's reserve stays as booked, debt keeps about 39% of a trim (30%, plus the income-tax offset on the lower contribution).
- **Paid-leave fund (LF).** It pays for itself. Debt keeps only the 12.5% income-tax offset.

Two more corrections since the first draft:
- **D2.** The provider-rate trims add to the booked health budget cap (D2), at about 97% of their standalone value. D2 is a proportional hold on the plan's gross from FY2037, anchored at FY2036, so a lower rate lowers the base and the capped path together (the lead's check of `models/bookings/health_booking.py` 439-446; part 5). That is a risk to achieving D2, not a double count.
- **B3.** The first draft left the trims out of the household test. AI-4, LAB-9 and LAB-10 are cash rows that the household model spreads by wages and adults, so they reach the B3 group (the Codex finding on #627). With the trims on the household rows, **B3 is crossed at 4% and 5%, and at 2.88% when the education rate is held (10.2%)**; it is met at 2.88% when the education rate falls (9.8%) (part 4).

**The three ceilings re-solved** (every fund netted; the menu in the memo's order: fewer things well, then provider pay, then services, then cash benefits; each set stops at the first step under 95%):

| VAT ceiling | Reaches 95%? | Trims beyond "fewer things well" | Trims, FY2040 | **FY2056 debt** | FY2040 debt | B3 (goal: at most 10%) | A2 (Q1-Q4 ahead) | Smallest added step |
| --- | --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| **2.88% (booked)** | **No** | Every row the memo doesn't rule out, four cash cuts included: hospitals; physicians at 1.00; nine service steps; the energy credit, SNAP's deduction, the child benefit 10% lower, paid leave | about $575B | **about 96.4%** | about 109.4% | 9.8% (met) | 81.4% | Hold the health contribution's rate (92.8%; or 94.8% with no cash cut, through row 22), or the education rate (94.1%), or a VAT 0.53 points higher (about 3.41%) |
| **about 4%** | Yes, with two cash trims | Hospitals; physicians at 1.00; all nine service steps; the energy credit and SNAP's deduction | about $534B | **about 94.6%** | about 109.1% | 10.7% (crossed) | 79.2% | none |
| **about 5%** | Yes | Hospitals; physicians at 1.00; meals; IDEA and Title I; child care | about $449B | **about 94.7%** | about 109.3% | 11.7% (crossed) | 77.3% | none |

FY2040 debt is 116.0% as booked less the package's FY2040 points. B3 and A2 come from a scratch run of the household tools: the VAT and surtax steps, the lower education rate a netted trim brings, and the trims on the household rows that carry them (part 4). A2 does not count services or the rows the trims reach.

**The rate-hold route** (R07-R17.9 and .8). Holding the health contribution's rate, and the education fund's, makes each fund trim count in full. Holding a rate means not lowering a tax, so households pay for it (part 4). With both rates held and no cash benefit cut:

| VAT ceiling | Trims beyond "fewer things well" | Trims, FY2040 | **FY2056 debt** | B3 | A2 | What the holds keep up (FY2040) |
| --- | --- | ---: | ---: | ---: | ---: | --- |
| **2.88%** | Hospitals; physicians at 1.00; meals; IDEA and Title I; child care; long-term care tiers | about $470B | **about 94.1%** | 10.2% (crossed, narrowly) | 81.4% | The health contribution about 0.39 points above the rule's path ($88B), from FY2041; the education rate at 1.65, not about 1.34 ($63B), from FY2036 |
| **about 4%** | Hospitals; physicians at 1.00; meals | about $396B | **about 94.4%** | 11.2% (crossed) | 79.2% | Smaller, on a smaller set |
| **about 5%** | Hospitals; physicians at 1.00 | about $375B | **about 92.7%** | 12.6% (crossed) | 77.3% | Smaller still |

The 2.88% set here is the first draft's recommended set plus row 13. Holding the health rate alone is enough at 2.88%: through row 22 (eight service steps, no cash cut) it lands at about **94.8%**, about $506B, and B3 is about 9.8%, met, because the education rate falls. Holding the health rate also counts the audit's C4 in full, since C4 is a health-fund line (about 0.5 points).

**What the menu shows, before any choice:**

1. **Netted, the first draft's sets land at about 100.5% (2.88%), 99.4% (4%) and 98.9% (5%),** not 94.2-94.6%. Netting the health fund alone gives 97.7%, 96.6% and 96.1%.
   - The first author's quick check (98.2%, 96.8%, 96.1%) took 71% of each provider row in every year.
   - The milestone review's (97.3%, 96.1%, 95.7%) took 29% back from FY2041, on rows 17, 17h and 17b only.
   - This memo uses the booking's own basis: `recovery-budget/model.py`'s `health_fund()` fixes the general fund's share from `share_from` (FY2040) at 1 − 0.28276 (`settlement.json`, written by `settlement_booking.rate_rule()`). It nets row 13 too, and applies D2's 97%. Without D2's 97%, the health-fund-only figures are 97.4%, 96.4% and 95.9%, between the two earlier checks.
2. **"Fewer things well" is worth about $86B in FY2040 and about 4.3 points** netted (4.7 gross: row 10 is an education-fund line). That is about a quarter of what even the 5% ceiling needs.
3. **Health provider pay still decides it, but it is worth less.**
   - Hospitals at 1.10 times Medicare: about **−3.9 points** netted (−5.1 held).
   - Physicians at Medicare's own rate: about **−5.4** (−7.0 held). At 1.025 times: about −2.7 (−3.5 held).
   - **Every set that reaches 95% at 2.88% or 4% has physicians at 1.00,** with or without the holds. Sparing them there takes a VAT of about 4.05-4.4%.
4. **The holds are worth as much as a provider trim.** On the 2.88% set, holding the health rate is worth about 3.6 points (its trims and C4), and holding the education rate about 2.3.
5. **Five lines the first draft put on the general fund are health-fund lines** (rows 13, 14, 15, 19 and 27: long-term care, the state option, the care wage floor and the narrow C2 credit; `settlement.json`, `health_fund.spending`). They are netted too.
6. **B3 needs the stage 2 guard on every route but the 2.88% routes where the education rate falls** (9.8%), on this reading (`#626`, December 5 item 3, already asks for it).
7. **If D2 cannot be met on top of lower provider rates** (its achievability risk, RSK-01), the provider trims would not hold, and no ceiling reaches 95% from the rest of the menu: about 105.7%, 102.7% and 99.9% (102.6%, 99.5% and 96.7% with both rates held). That would take a VAT of about 5.65-6.8% (part 5).

## 2. The trim menu

Each row is a quick estimate on its own, against the booked path. A saving is −. The points column gives FY2040 / FY2056, **netted**; for a fund line, the figure with its rate held follows in brackets. The type column reads:
- **Fewer** ("do fewer things well", `DEC-2026-12-03-09`): an undesigned, placeholder or contingency line held back or scaled back.
- **Benefits**: lower benefits or fewer people served.
- **Providers**: lower provider pay rates.
- **Timing**: later or slower, mostly one-time savings.

The fund column is where the line is paid, and how much of a trim reaches debt:
- **GF**: the general fund. All of it.
- **HF**: the health fund (`settlement.json`, `health_fund.spending`: HLT-1, -2, -4, -6 to -11 and S19).
  - Before FY2040 the general fund pays the fund's whole shortfall (`recovery-budget/model.py`, `health_fund()`), so a trim counts in full.
  - From FY2040 the contribution pays a fixed share of the fund's cost, 28.28% (`health_fund.contribution_share`). The general fund's transfer falls by 71.7% of a trim. The rest goes to the fund's reserve, and the fund's rule steps the rate down a quarter point once the reserve leaves its band (G27 A, point 1).
  - **Held** (R07-R17.9): the rate stays on its booked path, and the trim counts in full.
- **EF**: the education fund.
  - Through its bridge (FY2035) the general fund fills the fund's shortfall, so a trim counts in full.
  - From FY2036 the general fund pays a fixed 30% of outlays (`edu_fund()`, `gf_share_mixed`). Netted, the 1.65-point rate falls so that the fund's reserve is unchanged. Receipts fall by 70% of the trim, less the 12.5% income-tax offset (`tax_offset_fraction`), so debt keeps about 39%.
  - **Held** (R07-R17.8): the fund keeps the rest as reserve, and the trim counts in full. The fund has no rate rule: 1.65 points is in law (`DEC-2026-11-20-11`), so holding is the default unless Espen lowers it.
- **LF**: the paid-leave fund. Its own rate rule (0.6-1.1%) passes a trim through to its rate. Debt keeps only the 12.5% income-tax offset on the lower contribution. Held, it counts in full.

### Fewer things well (about $86B; about 4.3 points as a set, netted)

| # | ID | Change | FY2040 $B | From | FY2040 / FY2056 points | Who is affected; what is lost | Fund | Reopens |
| --- | --- | --- | ---: | --- | --- | --- | --- | --- |
| 1 | AI-4 | Held out until an AI and work dossier designs it (M2) | −17.7 | FY2031 | −0.3 / −0.9 | Displaced workers. A placeholder; LAB-18 already gives wage insurance | GF | Its "chosen" status (`DEC-2026-11-17-96`) |
| 2 | NSC-10 | Veterans' capacity held out until designed (M2) | −9.3 | FY2030 | −0.2 / −0.5 | Veterans: clinicians, claims, rural care. No design on file | GF | "Chosen" status |
| 3 | EDU-5 | Higher education's repayment piece at the low end of its $0.10-0.30T range (M2) | −10 | FY2030 | −0.2 / −0.5 | Student borrowers | GF (not in the education fund) | "Chosen" status |
| 5 | LAB-10 | At its memo's run rate, $11-12B, not $14.0B (M2) | −2.5 | FY2030 | −0.1 / −0.1 | Nothing designed is lost | GF | The $100B envelope (`DEC-2026-11-12-06`) |
| 24 | CAP-7 | Agency capacity at 0.10% of GDP, not 0.12% (the ledger's own alternative; it includes M2's bottom-up item) | −10.8 | FY2032 | −0.2 / −0.5 | Staffing floors in the agencies that deliver the plan | GF | The October 26 ceilings |
| 7 | CAP-7S | The surge at the review midpoint ($59.8B), not $98B (one-time) | −38 over FY2030-35 | FY2030 | −0.1 / −0.1 | Early rebuild speed | GF | October surge decisions |
| 8 | SAF-10, AI-1, NSC-8, AI-9, EDU-8 | The small L1 lines held until designed | −13.6 | FY2030 | −0.3 / −0.7 | Safety compacts, pandemic preparedness, a local journalism credit | GF | "Chosen" status |
| 10 | Education fund | The teacher floor ($4B) and paraprofessional and mental-health staff ($12B) held until designed | −16 | FY2033 | −0.2 / −0.4 (held: −0.2 / −0.8) | Schools' staffing | EF | The fund's full-scope adoption |
| 32 | LAB-9 | The national service year halved | −3.4 | FY2030 | −0.1 / −0.2 | Young people | GF | Its "decided" status |
| 34 | MOV-31 | The general fund's draw on the surface program 10% lower | −2.9 | FY2032 | −0.1 / −0.2 | Transit and roads | GF | `DEC-2026-11-12-10` |
| 33 | EDU-5 | Phased in over three years, not full scale in year one (one-time) | −29 over FY2030-31 | FY2030 | −0.1 / −0.1 | Early Pell cohorts | GF | none |
| 25 | CLI-9 | Clean-industry contracts 25% smaller (one-time; ends after FY2040) | −32 over FY2030-40 | FY2030 | −0.1 / −0.1 | Puts the 70% clean-power figure at more risk | GF | Climate package. **Not recommended** |

### Provider pay (health fund)

Each row's dollars are 97% of its standalone value: D2 holds the plan's gross from a lower FY2036 base (part 5).

| # | ID | Change | FY2040 $B | From | FY2040 / FY2056 points | Who is affected; what is lost | Reopens |
| --- | --- | --- | ---: | --- | --- | --- | --- |
| 17 | HLT-7 | Hospitals paid 1.10 times Medicare, not 1.15, after the glide (Urban's single-payer variants use 1.15; Warren's plan 1.10; `dossiers/foundations/health-cost-review.md`) | −122 (−126 before D2) | FY2036 | −1.1 / −3.9 (held: −1.2 / −5.1) | Rural and safety-net hospitals, whose margins are thin. CBO's lower-rate case cut supply about 2% | Memo 5 B's glide (`DEC-2026-11-10-09`, `-13`) |
| 17h | HLT-7 | Physicians at 1.025 times Medicare, not 1.05 (half of 17b) | −83 (−86 before D2) | FY2036 | −0.8 / −2.7 (held: −0.8 / −3.5) | Specialists; some access risk | The fee-schedule design |
| 17b | HLT-7 | Physicians at Medicare's own rate, 1.00, not 1.05 | −167 (−172 before D2) | FY2036 | −1.5 / −5.4 (held: −1.6 / −7.0) | Specialists lose about a quarter of commercial prices; patients' access to specialists | The fee-schedule design |

### Benefits and the number served

| # | ID | Change | FY2040 $B | From | FY2040 / FY2056 points | Who is affected; what is lost | Fund | Reopens |
| --- | --- | --- | ---: | --- | --- | --- | --- | --- |
| 4 | EDU-3 | School meals by community eligibility, not universal (M2; EDU-3B, which the legacy work declined) | −21 | **FY2032** | −0.2 / −0.5 (held: −0.4 / −1.1) | "Free meals for every child"; mostly Q3-Q5 families. From FY2032 so that F2's thin FY2030 year is untouched (part 4) | EF | The adopted fund scope |
| 9 | EDU-1 | IDEA and Title I held to the agenda's original increase, dropping the fund's added $23.2B and $5.5B | −28.6 | FY2033 | −0.3 / −0.6 (held: −0.4 / −1.4) | Special education and Title I schools | EF | The fund's full-scope adoption |
| 12 | FAM-2 | Child care and pre-K 10% leaner (a lower federal share or a higher copay line; mechanism not yet priced) | −24.3 | FY2034 | −0.2 / −0.5 (held: −0.3 / −1.1) | Families with young children | EF | Memos 10 B and 11 A |
| 13 | HLT-9 | Long-term care tiers one to four a further 10% lower | −21 | FY2035 | −0.2 / −0.7 (held: −0.2 / −0.9) | Home-care users; already the line the audit says may run high (M4 A) | HF | `DEC-2026-11-11-04` |
| 14 | HLT-9.08 | Nursing-home residents pay up to 30% of the care part, not 20% | −5 | FY2035 | −0.1 / −0.2 (held: −0.1 / −0.2) | Nursing-home residents | HF | same |
| 15 | HLT-4.08 | The state option below the line dropped | −14 | FY2035 | −0.2 / −0.5 (held: −0.2 / −0.6) | People below the line; fewer served | HF | same |
| 19 | HLT-10 | The care wage floor about 10% lower ($18 not $20) | −5.4 | FY2035 | −0.1 / −0.2 (held: −0.1 / −0.2) | Care workers, the plan's tightest workforce (#577). **Not recommended** | HF | `DEC-2026-11-11-04` |
| 11 | FAM-1 | The child benefit 5% lower | −11.0 | FY2031 | −0.2 / −0.6 | Every family with children; the 8% child-poverty target (`DEC-2026-12-04-07`) | GF | `DEC-2026-11-12-06` |
| 11b | FAM-1 | The child benefit 10% lower (instead of 11) | −22.0 | FY2031 | −0.4 / −1.2 | same | GF | same |
| 20 | FAM-3 | Paid leave benefits 10% lower | −19.7 | FY2031 | −0.0 / −0.1 (held: −0.4 / −1.0) | New parents and the sick. Netted, the fund's rate falls, not debt | LF | `DEC-2026-11-12-06`, `-14` |
| 21 | HOU-4D | Housing stage 2's cap at half its net FY2040 size | −10.8 | FY2035 | −0.1 / −0.5 | About 400,000 fewer extremely low-income families housed | GF | `DEC-2026-11-24-09` (S11) |
| 22 | HOU-4A | 750,000 down-payment awards, not 1,000,000 | −5.6 | FY2031 | −0.1 / −0.3 | About 225,000 renter households | GF | `DEC-2026-11-09`/`-10` series |
| 26 | CLI-5H | The automatic energy bill credit halved | −5.0 | FY2040 | −0.0 / −0.2 | SNAP, SSI and LIHEAP households | GF | Memo 5 B |
| 27 | S19 | The narrow C2 credit for working Medicare enrollees dropped (it ends by 2050) | −21.9 | FY2035 | −0.2 / −0.5 (held: −0.2 / −0.6) | Working people over 65; their A2 average falls back to about −$278 | HF | **`DEC-2026-12-01-07`** |
| 31 | INC-2B | SNAP's earned income deduction at 32.5%, not 45% | −8.1 | FY2030 | −0.2 / −0.4 | Working SNAP households | GF | `DEC-2026-11-13-03` |
| 18 | HLT-7 | Cost sharing above 200% of poverty, about 2% of the line (an illustration; not priced on file) | −70.6 | FY2031 | −1.3 / −3.0 (held: −1.3 / −3.7) | Middle- and upper-income patients. **Not recommended:** it reverses the plan's no-copay design | HF | The health design (`DEC-2026-11-10-09`, `-11`) |

### Current-law lines (the board's "item 7" candidates) and timing

These cut current-law spending, not the plan's own ambitions (`../notes/account-trajectory-insights.md` part 6). All are general-fund lines.

| # | ID | Change | FY2040 $B | From | FY2040 / FY2056 points | Who is affected | Reopens |
| --- | --- | --- | ---: | --- | --- | --- | --- |
| 28 | Farm commodity payments | The 2025 law's reference-price and crop-insurance increases reversed (G11.1) | −6.5 (3-10) | FY2030 | −0.1 / −0.4 | Farm-state producers | **Reverses `DEC-2026-11-24-03`** (Espen kept them) |
| 29 | Crop insurance | A deeper reform than the booked S09 (illustrative) | −3 | FY2031 | −0.1 / −0.2 | Insured farmers | Against `DEC-2026-11-24-03`'s direction |
| 30 | Homeland Security's 2025 mandatory money | Half of what is unobligated in 2029 rescinded (illustrative; the balance is not known) | −54 once | FY2031 | −0.1 / −0.2 | Immigration enforcement build-out | none |
| 23 | HOU-4.08 | Housing stage 3 two years later | −15 in FY2040, then 0 | FY2039 | −0.0 / −0.1 | Disabled renters | `DEC-2026-11-10-03` |

**Left off the menu, and why:**
- **Holding health spending to its own GDP + 1 cap after FY2039** is the audit's correction C4, already counted in the starting point. It is a health-fund line, so it is netted there too: −1.2 points, not −1.7. That moves the starting point up about 0.5 points.
- **The December 4 delays** (child care to 2037-38, long-term care to 2039, the transfer to 2036) are already in the unbooked list. They fall before FY2036 (education) and FY2040 (health), where trims count in full, so netting does not change them.
- **The child benefit's re-estimate** (C7) is a correction, not a trim; rows 11 and 11b come on top of it.

## 3. The sets at each ceiling

**How they were built.** Each set starts from P4's top-end measures, the unbooked list and the audit's central corrections (C4 netted). The menu is then added in the memo's order:
1. fewer things well (rows 1, 2, 3, 5, 24, 7, 8, 10, 32, 34, 33);
2. provider pay: hospitals (17), physicians at 1.025 (17h), then at 1.00 (17b in place of 17h);
3. the service trims, in the order that spares cash longest: meals (4), IDEA and Title I (9), child care (12), long-term care tiers (13), housing stage 2 (21), the state option (15), nursing-home residents (14), down-payment awards (22), housing stage 3's timing (23);
4. then the cash trims: the energy credit (26), SNAP's deduction (31), the child benefit 5% lower (11), then 10% (11b in place of 11), paid leave (20).

Each set stops at the first step that prints under 95%. The rows the memo does not recommend (18, 19, 25, 27, 28, 29, and 30, which is illustrative) are never in a set. They appear only as a possible added step.

**Each route, FY2056 debt:**

| Route | 2.88% | About 4% | About 5% |
| --- | --- | --- | --- |
| **Central: every fund netted** | **96.4%, short** with the whole menu, cash cuts included. Added step: a VAT of about 3.41%, or hold the health rate (92.8%), or the education rate (94.1%), or cost sharing (row 18, not recommended: 93.4%) | **94.6%**: through row 31 (all nine service steps, the energy credit and SNAP's deduction) | **94.7%**: through row 12 |
| Physicians at 1.025 at most | 99.1%, short with the whole menu. Added step: a VAT of about 4.39%, or both holds (94.0%) | 96.0%, short with the whole menu. Added step: a VAT of about 4.39%, or hold the health rate (93.2%) | **94.5%**: through row 31 |
| No physician trim | 101.8%, short. A VAT of about 5.36% | 98.7%, short. A VAT of about 5.36%, or both holds (94.4%) | 95.9%, short. A VAT of about 5.36%, or hold either rate (93.9% or 93.7%) |
| **The health rate held, no cash cut** | **94.8%**: through row 22 | **94.7%**: through row 9 | **93.1%**: hospitals and physicians at 1.00 only |
| **Both rates held, no cash cut** | **94.1%**: through row 13 | **94.4%**: through row 4 | **92.7%**: hospitals and physicians at 1.00 only |
| The health rate held, physicians at 1.025 at most, no cash cut | 98.2%, short. A VAT of about 4.05%; holding the education rate too reaches only 95.9% | 95.1%, short. A VAT of about 4.05% (0.05 points more), or the education rate held too (92.8%) | **94.9%**: through row 12 |
| No provider-rate trim (if D2 can't be met on top of them) | 105.7%, short. A VAT of about 6.79% | 102.7%, short. The same | 99.9%, short. The same |
| No provider-rate trim, both rates held | 102.6%, short. A VAT of about 5.65% | 99.5%, short. The same | 96.7%, short. The same |

**The cost lines** (quick estimates, with the list and corrections):
- **Central, 2.88%:** −17.1 points of FY2056 debt (113.5% → about 96.4%); FY2040 debt about −6.6 points.
- **Central, about 4%:** −18.9 points (113.5% → about 94.6%); FY2040 about −6.9 points.
- **Central, about 5%:** −18.8 points (113.5% → about 94.7%); FY2040 about −6.7 points.
- **Both rates held, 2.88%:** −19.4 points (113.5% → about 94.1%); FY2040 about −6.1 points.
- **The health rate held, 2.88%:** −18.7 points (113.5% → about 94.8%); FY2040 about −6.1 points.

**Plainly, by ceiling:**
- **2.88% cannot reach 95% on the menu with the funds netted.** It needs every trim the memo does not rule out, including four cash cuts (a 10% lower child benefit among them), and still lands at about 96.4%. The smallest added steps that close it:
  - hold both fund rates (94.1%, through row 13), or the health rate alone (94.8%, through row 22); neither needs a VAT change or a cash cut;
  - a VAT 0.53 points higher with every cash cut (about 3.41%);
  - or accept about 96.4%, a 3.6-point margin.
  - Of the trims the memo does not recommend, only cost sharing (row 18) is large enough alone.
- **About 4% reaches 95% netted only with physicians at 1.00, all nine service steps and two cash trims** (the energy credit and SNAP's deduction). With the health rate held, it needs no cash trim and stops at IDEA and Title I (94.7%).
- **About 5% reaches 95% with physicians at 1.00, meals, IDEA and Title I, and child care.** Or it can keep physicians at 1.025 and take every service step and two cash trims (94.5%), or hold the health rate and stop at child care (94.9%).

**Which ceiling.** The choice is Espen's, and it is now a choice of what to hold as well as what to trim:
- **2.88%, both rates held**: the first draft's set plus long-term care tiers. The VAT stays as booked, A2 holds at about 81%, and no cash benefit is cut. B3 is crossed narrowly (10.2%), so the guard is needed. Households forgo the lower health and education rates the trims would otherwise bring.
- **4% or 5%, netted**: no hold is needed, and the trims' financing comes back to households as lower rates. In exchange B3 is crossed by more (10.7-11.7%), and A2 falls about 2-4 points. At 4% two cash trims are needed.

## 4. Who pays, by household

The household figures are scratch runs of the household tools (as in memo R07-R17-packages), with the ceiling's VAT step, the surtax, each route's fund rates, and **the trims on the household rows that carry them**:
- AI-4 held out (rows E12 and AI4a to zero), veterans' capacity held out (NSC10 to zero), the service year halved (LAB9 at 0.5);
- the other trims take their FY2030-39 dollars off their rows: LAB-10's on-ramps, higher education (EDU, rows 3 and 33), meals, child care, long-term care, housing, SNAP's deduction and the child benefit, where a set includes them;
- the education fund's IDEA and Title I top-ups and staff grants (rows 9 and 10) come off the education part of the fund's new-benefits row (EDUB), not EDU, leaving its child-care part alone. That part ($0.187T over the decade, net of the transfers it replaces) is smaller than the two rows' gross $0.270T, so it is cut to zero and the rest is not counted;
- paid leave's 10% (row 20) comes off its benefits (F3 and LVb together) and, since the fund's rule passes it back through the rate, off its contributions (P1 and LVc), less the 12.5% income-tax offset;
- provider prices and lines with no household row move nothing.

| Ceiling and route | B3 without the trims → with them | D3 with the trims (FY2030-39, $ a year): Q1 / Q2 / Q3 / Q4 / Q5 | A2, FY2040 | A2 at the health rate the rule reaches |
| --- | ---: | --- | ---: | ---: |
| As booked | 9.65% | +15,827 / +13,447 / +10,861 / +4,089 / −70,648 | 81.6% | — |
| 2.88%, netted (short) | 9.4% → 9.8% | +14,471 / +12,337 / +9,963 / +3,439 / −73,088 | 81.4% | 83.0% (rate about 0.42 points lower) |
| 2.88%, the health rate held | 9.4% → 9.8% | +14,803 / +12,629 / +10,188 / +3,552 / −73,170 | 81.4% | 81.4% |
| 2.88%, both rates held | 9.9% → 10.2% | +15,166 / +12,669 / +10,135 / +3,407 / −73,557 | 81.4% | 81.4% |
| 4%, netted | 10.3% → 10.7% | +14,649 / +12,403 / +9,899 / +3,130 / −73,800 | 79.2% | 81.0% |
| 4%, the health rate held | 10.4% → 10.8% | +15,338 / +12,783 / +10,132 / +3,240 / −73,816 | 79.2% | 79.2% |
| 4%, both rates held | 10.8% → 11.2% | +15,401 / +12,824 / +10,121 / +3,158 / −74,087 | 79.2% | 79.2% |
| 5%, netted | 11.2% → 11.7% | +15,165 / +12,544 / +9,835 / +2,874 / −74,278 | 77.3% | 79.0% |
| 5%, the health rate held | 11.9% → 12.4% | +15,388 / +12,808 / +10,050 / +2,958 / −74,474 | 77.3% | 77.3% |
| 5%, both rates held | 11.9% → 12.6% | +15,386 / +12,798 / +10,031 / +2,925 / −74,548 | 77.3% | 77.3% |

Each route's set differs (part 3), so the D3 rows are not a clean comparison of the holds alone.

- **B3.** With the trims on the rows, B3 rises 0.3-0.7 points. It is **met on the two 2.88% routes where the education rate falls** (9.8%), including the health-rate hold that reaches 94.8%, and **crossed everywhere else**. The trims that reach the B3 group are AI-4, LAB-10 and LAB-9, which the model spreads by wages and adults; the others fall mostly on families with children and older people. The stage 2 guard (`#626`, December 5 item 3) is needed on any recommended route.
- **What holding the health rate costs households (A2).** Netted, the fund's rule lowers the health contribution from FY2041, by about 0.36-0.42 points on these sets (about $82-93B a year in FY2040 dollars). Holding it keeps the contribution on its booked path. So it is not a new tax, but it is a tax cut forgone.
  - Nothing moves in FY2030-39, so B3 and D3 are unchanged, and A2's own year, FY2040, is unchanged.
  - At the rate the rule would reach, A2 would be about 1.6-1.8 points higher. That is what the hold costs Q1-Q4 workers.
- **What holding the education rate costs households (B3, D3).** Netted, the education rate falls from 1.65 to about 1.34 points from FY2036 on these sets (about $63B in FY2040). Holding it raises B3 about 0.45-0.65 points (the "without the trims" column) and lowers every fifth's decade average a little. A2 does not count the education contribution.
- **A2.** The take-home test counts cash and pay, not services, and not the cash rows the trims touch. The central 2.88% and 4% sets cut cash (the child benefit, SNAP's deduction, the energy credit, paid leave), which A2 does not see; the hold routes cut none.
- **D3 and F2.**
  - On the decade average every fifth below the top stays ahead on every route; Q4 falls from about +$4,100 to about +$2,900-3,550.
  - **F2 (every fifth ahead in every year) was not re-run by year.** Meals start in FY2032, after Q4's thin FY2030 year (+$133), as before. But rows 2, 3, 5, 32 and 33 (the EDU-5 phase-in takes $19.3B in FY2030 alone) start in FY2030 and reach the household rows. Stage 2 must test FY2030 by year; if Q4 falls behind, row 33 moves to FY2031 or drops.
  - Meals are worth about $239 a year to a Q4 household (FY2030-39 average). Child care 10% leaner is about −$66 a year for a Q4 household from FY2034, when its margin is about +$3,000.
- **Providers.** Hospital and physician rate trims fall on providers' prices, not on patients' bills. CBO's lower-rate case cut supply about 2%; the review's grade marks rural and safety-net hospitals as the risk.

## 5. What has to be checked before any of this is booked

1. **D2 and the provider-rate trims: additive, with an achievability risk.** The lead's check (December 5): the 1.15 and 1.05 rates set the plan's gross before D2 (`models/bookings/health_cost_review.py` 44-48; `dossiers/care/tools/health_path.py` 46-47, the glide to 2036; `health_booking.py` 414-428). D2 is a growth cap from FY2037, a fixed share of whatever gross the rates produce, anchored to the FY2036 level (`health_booking.py` 439-446 and 255-258; `health_financing.py` 844-852). No booked D2 saving comes from rate cuts (`test_fiscal_health_financing.py` 108-111), and `DEC-2026-11-15-08` treats D2 and the payment rate as separate levers.
   - So about 97% of each trim survives: about −$122B of row 17's −$126B, −$83B of 17h's −$86B, −$166B of 17b's −$172B in FY2040. The menu carries them at 97%, before the fund netting.
   - The risk: D2's mechanism (global budgets and the fee update rule) is harder to achieve from a lower level, and D2 has never been achieved anywhere. Lower provider rates raise RSK-01's achievability risk. If D2 slips, the backstop (G13) raises the health contribution's rate, not debt.
2. **How the health fund's share is booked.** `settlement_booking.py` writes the share as FY2040's contribution yield at 3.80% over FY2040's spending. Booked with the trims in place, it would re-derive a larger share and hold the rate at its path. So the code's default is the hold, and this memo's central case is the reading where the 28.28% share is fixed. R07-R17.9 asks Espen to choose; the booking must follow the answer, not the code's default. Either answer reopens G27 A's rule in part: holding means the share is re-founded on the trimmed cost.
3. **The rule's steps.** The health rate moves only in quarter points once the reserve leaves its band (15-25% of the contribution's share). A netted trim of $82-93B a year is about 1.5-1.7 steps, so the rate falls in lumps; until it steps, the trim reaches debt in full. The 71.7% share is the smooth reading. The room down to the 3.25% floor (about $123B in FY2040, the milestone review) is more than these trims need.
4. **The education fund's rate and reserve.**
   - The booked fund already ends with about 6.7 years of outlays in reserve. Memo G7 and `DEC-2026-11-20-11` describe a thin reserve, so the two sources disagree; the booking has to reconcile them.
   - If the fund already carries more than it needs, a netted rate cut is more likely, and the hold is worth less than it looks.
   - The booked case is `mixed_reserve_corridor`, whose excess cuts the general fund's grant before the contribution (the milestone review's stage 2 note). So the 38.75% netting is an approximation; check it with R07-R17.8's reserve reconciliation.
5. **F2 by year** (part 4): the FY2030 trims against Q4's +$133.
6. **Overlap with the adopted trim.** "Smaller capacity and AI authorizations" (−$35.3B in FY2040) already nets AI-4 and capacity (the ledger carries AI-4 at $29.5B and the adopted line keeps 60% of it, about $17.7B, the size of row 1), so rows 1 and 24 may overlap it in part.
7. **Static and constant-share pricing.** Each trim is booked as a fixed share of GDP from its start. That overstates lines that shrink against GDP (the child benefit) and understates those that grow faster (long-term care, child care). The unbooked list's own lines are not re-netted, except C4. Its health and education items fall in years where trims count in full.
8. **The account record** (part 7): meals sit on child nutrition in the ledger but in the education fund in the recovery budget, and several trimmed lines are unallocated today.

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

## 7. The account record

Espen, December 5 (through the lead): the costs estimated here must be "harmonized with the budget account record so we continue improving the amount of the projected budget costed and covered in the scenario app and budget account model/explorer". The companion file [`R07-R17-P4-trims-accounts.csv`](R07-R17-P4-trims-accounts.csv) maps every trim row and P4's top-end measures to the account ledger. It uses the R24 contract's shape (`models/tools/budget/accounts/CONTRACT.md` part 5, on branch `claude/r24-contract-recompute`): `policy_id,kind,component,years,account_line,share,basis,group_id,outcome_id`. Each row's `basis` gives its FY2040 dollars, the ledger's FY2040 figure for the line (`models/data/budget/accounts/policy-layer.csv`; the pricer prints them) and any gap. `mapping.py check` passes on it, run against that branch.

**What the ledger carries today:**
- **Carried, on an account:** AI-4 ($29.5B, the trade adjustment account), EDU-5 ($36.2B, Pell and Direct Loans), LAB-10 ($14.0B), CAP-7 and CAP-7S (by agency), SAF-10 ($4.3B), LAB-9 ($6.7B), CLI-9 ($20.4B), HLT-7 (the national plan's benefits account), EDU-3 ($30.5B, child nutrition), EDU-1 ($44.0B, IDEA and Title I), FAM-2 ($242.8B), HLT-9 and HLT-10 (the long-term care title), the state option (Medicaid), FAM-1 ($91.1B, outlay and its tax-offset part), paid leave (its fund), housing stage 2 ($39.5B less S11's −$18.6B), HOU-1's down-payment and stage 3 parts (rental assistance), CLI-5H ($9.9B), SNAP's deduction ($16.2B), crop insurance (S09) and G11 (individual receipts).
- **Unallocated today:** NSC-10 ($9.3B), AI-1, NSC-8, AI-9 and EDU-8 (row 8's other $9.3B), MOV-31 ($29.0B), S19 ($21.9B), the education fund's new staffing grants (row 10; the fund's grants sit on one unallocated line of $331.1B), and Homeland Security's 2025 balances (row 30).
- **Gaps to reconcile:**
  - row 1's $17.7B is the 60% of AI-4 the adopted capacity trim keeps, not the ledger's gross $29.5B;
  - meals: the ledger places EDU-3 on child nutrition, while the recovery budget pays meals from the education fund; the booking must keep them on one line;
  - row 21's half of housing stage 2 ($10.8B) is about half the ledger's net $20.9B, as it should be.
- **New program groups** the booking would add: `PRG-PAID-LEAVE`, `PRG-FARM-SUPPORT`, `PRG-TOP-END-TAXES` and `PRG-VAT` (receipts are placed on the baseline's receipt categories).

## Recommendation

1. **P4 at the 2.88% ceiling with both fund rates held.**
   - Fewer things well, hospitals at 1.10, physicians at 1.00, meals from FY2032, IDEA and Title I at the original increase, child care 10% leaner, and long-term care tiers 10% lower: about $470B in FY2040, about **94.1%** in FY2056.
   - It keeps the VAT where Espen decided it, holds A2 near 81%, and cuts no cash benefit.
   - B3 is crossed narrowly (10.2%), so it needs the stage 2 guard, as every route does except the health-only hold below.
   - Its cost to households is the tax cuts the trims would otherwise have paid for: the health contribution about 0.4 points lower from FY2041, and the education rate about 0.3 points lower from FY2036.
   - Its weight falls on providers' prices rather than on people's benefits. The plan's 1.15 times Medicare for hospitals is at the top of the 1.10-1.15 range that outside single-payer designs use. Lower rates make D2 harder to achieve (part 5).
   - **An alternative at the same ceiling: hold the health rate only.** Add housing stage 2 at half, the state option, nursing-home residents and down-payment awards (rows 21, 15, 14, 22): about $506B, about 94.8%. The education rate then falls about 0.3 points, and B3 is met (9.8%), so no guard is needed on this reading; the price is four more benefit trims.
2. **If Espen would rather pass the trims back as lower rates: P4 at about 5%, netted.** Hospitals, physicians at 1.00, meals, IDEA and Title I, and child care: about $449B, about 94.7%. B3 is crossed by more (11.7%), and A2 falls to about 77%.
3. **If physicians at Medicare's rate is a step too far:** P4 at about 5% with the health rate held and physicians at 1.025, through child care (94.9%). At 2.88% or 4%, sparing physicians takes a VAT of about 4.05-4.4%.
4. **Before booking any ceiling:** the share's derivation in the booking (part 5, point 2), the education fund's reserve, F2 by year, the B3 guard's design, and the current-law C1.

**Rows not recommended at any ceiling:**
- the care wage floor (19);
- cost sharing (18);
- clean-industry contracts (25);
- the reversal of farm decisions (28, 29);
- dropping the narrow C2 credit (27).

Espen kept or chose each of these, or each works against a goal the plan relies on. The cash trims (11, 11b, 26, 31, 20) are on the menu but in no recommended set.

## Questions for Espen

1. **R07-R17.6, the VAT ceiling for P4.** 2.88% (recommended, with both rates held), about 4%, or about 5%?
2. **R07-R17.7, the trims.** For each row in part 2: yes or no. The sets for each ceiling and route are in part 3.
3. **R07-R17.8, the education fund's rate.** Hold it at 1.65 points so that the education trims lower debt in full (recommended; it is the law's default), or let them lower the rate (about 0.3 points)?
4. **R07-R17.9, the health contribution's rate (new).** Hold it on its booked path so that health-fund trims lower debt in full (recommended at 2.88%; it re-founds G27 A's share on the trimmed cost), or let the fund's rule lower it (about 0.4 points from FY2041) and count 71.7% of each trim?

## How it was priced, and its limits

- Every figure is `goal_cost.py --estimate`'s rule of thumb on the booked path, with no change in GDP or rates. The pricer calls its `estimate()` directly, so a set's "under 95%" is tested on the unrounded figure, as printed to 0.1 point.
- Each trim is a constant share of GDP from its first year, sized on its FY2040 dollars (`build/recovery-budget-audit.csv`, case `mixed`, whose FY2040 lines sum to $5,497.1B) or on its own source where noted. The provider-rate rows carry 97% of their standalone value (D2, part 5).
- Each fund line is netted with the fund's own parameters, read from `models/data/inputs/settlement.json` (the health share, 0.28276, from FY2040) and `models/tools/recovery-budget/assumptions.json` (the education fund's 30% general-fund share from FY2036 and its 12.5% offset; paid leave's 12.5% offset).
- The household figures are scratch runs of the household tools with P4's VAT and surtax steps, each route's fund rates, and the trims on their household rows (part 4; rows 9 and 10 on EDUB's education part, clamped at zero; row 20 on paid leave's benefits and contributions). The education rate's change is applied to its D3 row for FY2036-39, which carry 63% of the decade's contribution. F2 was not re-run by year.
- A menu helper gathered the candidates and their sources. Each row's pricing was re-run and checked, and the two largest (the hospital rate and the education fund's components) were checked against their source files.
- Nothing here changes a booked figure. A chosen set is booked through stage 2 (memo R07-R17-packages, "For the board").
