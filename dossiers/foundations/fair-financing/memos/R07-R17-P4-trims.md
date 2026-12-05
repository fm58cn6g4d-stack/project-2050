# Memo R07-R17-P4: trim the plan's ambitions, keep the VAT small

Role: decision memo for Espen. It covers package P4 and its trim menu, asked for after Espen's answers to the R07-R17 page on December 5, 2026 (`DEC-2026-12-05-10`). Status: **draft, December 5, 2026: options and recommendations; not decided; nothing booked.** No model input or generated output changes. Every figure is a **quick estimate** (`models/tools/goal_cost.py --estimate`), not a model run. [`R07-R17-P4-trims-pricing.py`](R07-R17-P4-trims-pricing.py), beside this memo, reproduces every figure. Written by `session_01UQzgBswj3nBZHaZPFGygve` on main at `e170bb7`; **revised by `session_01UQzgBtH87cW7xvomJ8s3tP`** to net every trim against the fund that pays for it (the Fable scenario-app review's finding 2, [`../../notes/fable-scenario-app-review.md`](../../notes/fable-scenario-app-review.md); the first author's correction on #627). Each trim is decided on its own (`charter/STANDARDS.md`, "Decision memos").

## The whole federal budget first

As booked, the federal government runs an overall deficit of **$2,303.8B in FY2040 (4.25% of GDP)**. Debt held by the public is **116.0% of GDP in FY2040 and 113.5% in FY2056** ([whole-federal-budget.md](../notes/whole-federal-budget.md)). The goal is under 100% in FY2056 (`DEC-2026-12-03-01`).

Two things raise that before any package:
- the decided but unbooked items (+3.0 points);
- the estimation-bias audit's central corrections (+4.8 points as the audit sized them; +5.3 here, because its correction C4 is a health-fund line and is netted like the trims, part 2).

Together they take FY2056 to **about 121.8%** (121.3% in the first draft; [the unbooked list](../notes/r07-r17-unbooked.md)). The general fund's margin is a separate measure and is not a surplus.

## What Espen asked for

On the December 5 page (memo [R07-R17-packages](R07-R17-packages.md)), Espen answered the package question "other" (`DEC-2026-12-05-10`):

> "I'm open to all of this except the VAT reaching these levels. I would prefer looking to cut some of our ambitious slightly instead"

The other answers, which P4 takes as given:
- Q2: **under 95% in FY2056** (a 5-point margin), with the audit's M1 A and contingent steps (`DEC-2026-12-05-11`).
- Q3: (b), a guard for the B3 group, priced in stage 2 (`DEC-2026-12-05-12`).
- Q4: the G11 band of $10-50M, with the $50M-$1B tier scored (`DEC-2026-12-05-13`).
- Q5: checkpoints, yes (`DEC-2026-12-05-14`).
- M1 A, M2 A, M3 A and M4 A (`DEC-2026-12-05-15` to `-18`). On M2, Espen asked to see the list "in another decision sheet with context". This memo's menu is that list.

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

Netted this way, the first draft's three sets land at **about 100.2% (2.88%), 99.2% (4%) and 98.7% (5%)**, not 94.2-94.6%. Netting the health fund alone gives 97.4%, 96.4% and 95.9%. The first author's quick check (98.2%, 96.8%, 96.1%) took 71% of each provider row in every year. The trims actually count in full in FY2036-39, and that check left out row 13, so it was a little too high.

**The three ceilings re-solved** (every fund netted; the menu in the memo's order: fewer things well, then provider pay, then services, then cash benefits; each set stops at the first step under 95%):

| VAT ceiling | Reaches 95%? | Trims beyond "fewer things well" | Trims, FY2040 | **FY2056 debt** | FY2040 debt | B3 (goal: at most 10%) | A2 (Q1-Q4 ahead) | Smallest added step |
| --- | --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| **2.88% (booked)** | **No** | Every row the memo doesn't rule out, the cash cuts included (hospitals; physicians at 1.00; eight service trims; the energy credit, SNAP, the child benefit 10% lower, paid leave) | about $584B | **about 96.1%** | about 109.3% | 9.4% (met) | 81.4% | Hold the health contribution's rate (about 92.9%; or, with no cash cut, 94.9%), or a VAT 0.42 points higher (about 3.30%) |
| **about 4%** | Yes | Hospitals; physicians at 1.00; meals, IDEA and Title I, child care, long-term care tiers, housing stage 2, the state option, nursing-home residents, down-payment awards, housing stage 3's timing | about $529B | **about 94.9%** | about 109.2% | 10.3% (crossed) | 79.2% | none |
| **about 5%** | Yes | Hospitals; physicians at 1.00; meals; IDEA and Title I | about $434B | **about 94.9%** | about 109.4% | 11.4% (crossed) | 77.3% | none |

FY2040 debt is 116.0% as booked less the package's FY2040 points. B3 and A2 come from a scratch run of the household tools: the VAT and surtax steps, plus the lower education rate a netted trim brings (part 4). The trims' own effects on families are in part 4, not in these two columns. F2 stays met at each ceiling, because the meals trim starts in FY2032, after Q4's thin FY2030 year.

**The rate-hold route** (R07-R17.9 and .8). Holding the health contribution's rate, and the education fund's, makes each fund trim count in full. Holding a rate means not lowering a tax, so households pay for it (part 4). With both rates held and no cash benefit cut:

| VAT ceiling | Trims beyond "fewer things well" | Trims, FY2040 | **FY2056 debt** | B3 | A2 | What the holds keep up (FY2040) |
| --- | --- | ---: | ---: | ---: | ---: | --- |
| **2.88%** | Hospitals; physicians at 1.00; meals; IDEA and Title I; child care; long-term care tiers | about $479B | **about 94.2%** | 9.9% (met) | 81.4% | The health contribution about 0.40 points above the rule's path ($90B), from FY2041; the education rate at 1.65, not about 1.34 ($63B), from FY2036 |
| **about 4%** | Hospitals; physicians at 1.00; meals | about $405B | **about 94.5%** | 10.8% (crossed) | 79.2% | Smaller, on a smaller set |
| **about 5%** | Hospitals; physicians at 1.00 | about $384B | **about 92.8%** | 11.9% (crossed) | 77.3% | Smaller still |

The 2.88% set here is the first draft's recommended set plus row 13. Holding the health rate alone is also enough at 2.88%: with the first eight service trims it lands at about 94.9%.

**What the menu shows, before any choice:**

1. **The "fewer things well" lines are not enough on their own.** Holding back the placeholders and the lines with no design is worth about **$86B in FY2040 and about 4.3 points** netted (4.7 gross: row 10 is an education-fund line). That is about a quarter of what even the 5% ceiling needs.
2. **Health provider pay is still the deciding lever, but it is worth less.**
   - Hospitals at 1.10 times Medicare: about **−4.1 points** netted (−5.3 held).
   - Physicians at Medicare's own rate: about **−5.6** (−7.2 held). At 1.025 times: about −2.8 (−3.6 held).
   - **Physicians at 1.00 is now needed at every ceiling that reaches 95%.** With physicians at 1.025 at most, only the 5% ceiling reaches it, and only with every service trim (94.9%). With no physician trim, no ceiling does (part 3).
3. **The holds are worth as much as a provider trim.** On the 2.88% set, holding the health rate is worth about 3.2 points, and holding the education rate about 2.3.
4. **Five lines the first draft put on the general fund are health-fund lines** (rows 13, 14, 15, 19 and 27: long-term care, the state option, the care wage floor and the narrow C2 credit; `settlement.json`, `health_fund.spending`). They are netted too.
5. **If the provider-rate trims overlap the booked health budget cap (D2), no ceiling reaches 95% from this menu.** Every other row, the cash cuts included, reaches about 105.7%, 102.7% and 99.9% (about 103.1%, 100.0% and 97.2% with both rates held). Closing that from the menu would take a VAT of about 6.8% (about 5.8% with both rates held), above all three ceilings (part 5).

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

| # | ID | Change | FY2040 $B | From | FY2040 / FY2056 points | Who is affected; what is lost | Reopens |
| --- | --- | --- | ---: | --- | --- | --- | --- |
| 17 | HLT-7 | Hospitals paid 1.10 times Medicare, not 1.15, after the glide (Urban's single-payer variants use 1.15; Warren's plan 1.10; `dossiers/foundations/health-cost-review.md`) | −126 | FY2036 | −1.1 / −4.1 (held: −1.2 / −5.3) | Rural and safety-net hospitals, whose margins are thin. CBO's lower-rate case cut supply about 2% | Memo 5 B's glide (`DEC-2026-11-10-09`, `-13`) |
| 17h | HLT-7 | Physicians at 1.025 times Medicare, not 1.05 (half of 17b) | −86 | FY2036 | −0.8 / −2.8 (held: −0.8 / −3.6) | Specialists; some access risk | The fee-schedule design |
| 17b | HLT-7 | Physicians at Medicare's own rate, 1.00, not 1.05 | −172 | FY2036 | −1.5 / −5.6 (held: −1.6 / −7.2) | Specialists lose about a quarter of commercial prices; patients' access to specialists | The fee-schedule design |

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
| **Central: every fund netted** | **96.1%, short** with the whole menu, cash cuts included. Added step: a VAT of about 3.30%, or hold the health rate (92.9%), or the education rate (93.8%), or cost sharing (row 18, not recommended: 93.1%) | **94.9%**: through row 23 (all nine service steps) | **94.9%**: through row 9 |
| Physicians at 1.025 at most | 98.9%, short with the whole menu. Added step: a VAT of about 4.31%, or both holds (94.2%) | 95.8%, short with the whole menu. Added step: a VAT of about 4.31%, or hold the health rate (93.4%) | **94.9%**: through row 23 |
| No physician trim | 101.7%, short. A VAT of about 5.32% | 98.6%, short. The same | 95.8%, short. A VAT of about 5.32%, or hold either rate (94.3% or 93.5%) |
| **The health rate held, no cash cut** | **94.9%**: through row 22 | **94.8%**: through row 9 | **93.2%**: hospitals and physicians at 1.00 only |
| **Both rates held, no cash cut** | **94.2%**: through row 13 | **94.5%**: through row 4 | **92.8%**: hospitals and physicians at 1.00 only |
| The health rate held, physicians at 1.025 at most, no cash cut | 98.4%, short. A VAT of about 4.13%; holding the education rate too reaches only 96.1% | 95.3%, short. A VAT of about 4.13% (0.13 points more), or the education rate held too (93.0%) | **94.2%**: through row 13 |
| No provider-rate trim (if they overlap D2) | 105.7%, short. A VAT of about 6.79% | 102.7%, short. The same | 99.9%, short. The same |
| No provider-rate trim, both rates held | 103.1%, short. A VAT of about 5.82% | 100.0%, short. The same | 97.2%, short. The same |

**The cost lines** (quick estimates, with the list and corrections):
- **Central, 2.88%:** −17.4 points of FY2056 debt (113.5% → about 96.1%); FY2040 debt about −6.7 points.
- **Central, about 4%:** −18.6 points (113.5% → about 94.9%); FY2040 about −6.8 points.
- **Central, about 5%:** −18.6 points (113.5% → about 94.9%); FY2040 about −6.6 points.
- **Both rates held, 2.88%:** −19.3 points (113.5% → about 94.2%); FY2040 about −6.2 points.

**Plainly, by ceiling:**
- **2.88% cannot reach 95% on the menu with the funds netted.** It needs every trim the memo does not rule out, including four cash cuts (a 10% lower child benefit among them), and still lands at about 96.1%. The smallest added steps that close it:
  - hold the health contribution's rate (no VAT change, and no cash cut is needed: 94.9%);
  - a VAT 0.42 points higher (about 3.30%);
  - or accept about 96.1%, a 3.9-point margin.
  - Of the trims the memo does not recommend, only cost sharing (row 18) is large enough alone.
- **About 4% reaches 95% only with physicians at 1.00 and all nine service steps.** It is on the line (94.9%).
- **About 5% reaches 95% with physicians at 1.00, meals, and IDEA and Title I.** Or it can keep physicians at 1.025 and take every service trim instead (94.9%).
- **At 2.88% and 4%, every set that reaches 95% has physicians at 1.00, with or without the holds.** Sparing them there takes a VAT of about 4.1-4.3%. At 5% physicians can stay at 1.025: netted, with all nine service steps (94.9%), or with the health rate held, through row 13 (94.2%).

**Which ceiling.** The choice is Espen's, and it is now a choice of what to hold as well as what to trim:
- **2.88%, both rates held**: the first draft's set plus long-term care tiers. The VAT stays as booked, B3 is met without a guard, and A2 holds at about 81%. Households forgo the lower health and education rates the trims would otherwise bring.
- **4% or 5%, netted**: no hold is needed, and the trims' financing comes back to households as lower rates. In exchange it needs the B3 guard, and A2 falls about 2-4 points. At 4% nearly every service trim is needed.

## 4. Who pays, by household

The household figures are scratch runs of the household tools (as in memo R07-R17-packages), with the ceiling's VAT step, the surtax, and each route's fund rates.

| Ceiling and route | B3 | D3 (FY2030-39, $ a year): Q1 / Q2 / Q3 / Q4 / Q5 | A2, FY2040 | A2 at the health rate the rule reaches |
| --- | ---: | --- | ---: | ---: |
| As booked | 9.65% | +15,827 / +13,447 / +10,861 / +4,089 / −70,648 | 81.6% | — |
| 2.88%, netted | 9.4% | +15,841 / +13,501 / +10,962 / +4,142 / −72,794 | 81.4% | 83.1% (rate about 0.43 points lower) |
| 2.88%, both rates held | 9.9% | +15,827 / +13,447 / +10,854 / +3,958 / −73,211 | 81.4% | 81.4% |
| 4%, netted | 10.3% | +15,781 / +13,363 / +10,715 / +3,740 / −73,413 | 79.2% | 81.1% |
| 4%, both rates held | 10.8% | +15,767 / +13,309 / +10,607 / +3,556 / −73,831 | 79.2% | 79.2% |
| 5%, netted | 11.4% | +15,723 / +13,226 / +10,464 / +3,331 / −74,079 | 77.3% | 79.0% |
| 5%, both rates held | 11.9% | +15,713 / +13,186 / +10,386 / +3,197 / −74,384 | 77.3% | 77.3% |

- **What holding the health rate costs households (A2).** Netted, the fund's rule lowers the health contribution from FY2041, by about 0.4 points on these sets (about $84-96B a year in FY2040 dollars). Holding it keeps the contribution on its booked path. So it is not a new tax, but it is a tax cut forgone. Nothing moves in FY2030-39, so B3 and D3 are unchanged, and A2's own year, FY2040, is unchanged. At the rate the rule would reach, A2 would be about 1.7-1.9 points higher. That is what the hold costs Q1-Q4 workers.
- **What holding the education rate costs households (B3, D3).** Netted, the education rate falls from 1.65 to about 1.34 points from FY2036 on the 2.88% and 4% sets (about $63B in FY2040). Holding it costs:
  - Q4 about $135-185 a year on the decade average, and Q5 about $300-420;
  - B3 about half a point. B3 stays met at 2.88% either way, and is crossed at 4% and 5% either way.
  - A2 does not count the education contribution.
- **B3.** The trims fall on families with children (meals, schools, child care), older and disabled people (long-term care) and providers. None reaches the B3 group in a measurable way. B3 moves with the VAT step and, a little, with the education rate.
- **A2.** The take-home test counts cash and pay, not services. The recommended sets cut no cash benefit, so A2 moves only with the VAT and the health rate. The central 2.88% set does cut cash (the child benefit, SNAP, the energy credit, paid leave); that is not modeled here, and it would lower A2.
- **D3 and F2.**
  - Meals are worth about $239 a year to a Q4 household (FY2030-39 average). Q4's thinnest year is FY2030, at +$133. Trimming meals from FY2030 could push Q4 behind that year, so the menu starts row 4 in FY2032, when Q4's margin is about +$750.
  - Child care 10% leaner is about −$66 a year for a Q4 household from FY2034, when its margin is about +$3,000.
  - Every fifth below the top stays ahead in every year at each ceiling, on this reading.
- **Providers.** Hospital and physician rate trims fall on providers' prices, not on patients' bills. CBO's lower-rate case cut supply about 2%; the review's grade marks rural and safety-net hospitals as the risk.

## 5. What has to be checked before any of this is booked

1. **D2 overlap.** Whether the hospital and physician rate trims (17, 17h, 17b) add to the health budget cap or are part of how it is met. The lead is checking this, and the result comes back to this memo. **Until it does, the central case assumes they add.** If they overlap, no ceiling reaches 95% from the menu (part 3, the last two routes):
   - 105.7%, 102.7% and 99.9%, or 103.1%, 100.0% and 97.2% with both rates held;
   - the smallest step that closes it is a VAT of about 5.8% with both rates held (about 6.8% without), above all three ceilings;
   - or a narrower margin: about 97.2% at 5% with both rates held, a 2.8-point margin.
2. **How the health fund's share is booked.** `settlement_booking.py` writes the share as FY2040's contribution yield at 3.80% over FY2040's spending. Booked with the trims in place, it would re-derive a larger share and hold the rate at its path. So the code's default is the hold, and this memo's central case is the reading where the 28.28% share is fixed. R07-R17.9 asks Espen to choose; the booking must follow the answer, not the code's default.
3. **The rule's steps.** The health rate moves only in quarter points once the reserve leaves its band (15-25% of the contribution's share). A netted trim of $84-96B a year is about 1.5-1.7 steps, so the rate falls in lumps. Until it steps, the trim reaches debt in full. The 71.7% share is the smooth reading.
4. **The education fund's rate and reserve.**
   - The booked fund already ends with about 6.7 years of outlays in reserve. Memo G7 and `DEC-2026-11-20-11` describe a thin reserve, so the two sources disagree; the booking has to reconcile them.
   - If the fund already carries more than it needs, a netted rate cut is more likely, and the hold is worth less than it looks.
5. **Overlap with the adopted trim.** "Smaller capacity and AI authorizations" (−$35.3B in FY2040) already nets AI-4 and capacity, so rows 1 and 24 may overlap it in part.
6. **Static and constant-share pricing.** Each trim is booked as a fixed share of GDP from its start. That overstates lines that shrink against GDP (the child benefit) and understates those that grow faster (long-term care, child care). The unbooked list's own lines are not re-netted, except C4. Its health and education items fall in years where trims count in full.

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

1. **P4 at the 2.88% ceiling with both fund rates held, if the provider-rate trims survive the D2 check.**
   - Fewer things well, hospitals at 1.10, physicians at 1.00, meals from FY2032, IDEA and Title I at the original increase, child care 10% leaner, and long-term care tiers 10% lower: about $479B in FY2040, about **94.2%** in FY2056.
   - It keeps the VAT where Espen decided it, keeps B3 met without a guard, holds A2 near 81%, and cuts no cash benefit.
   - Its cost to households is the tax cuts the trims would otherwise have paid for: the health contribution about 0.4 points lower from FY2041, and the education rate about 0.3 points lower from FY2036.
   - Its weight falls on providers' prices rather than on people's benefits. The plan's 1.15 times Medicare for hospitals is at the top of the 1.10-1.15 range that outside single-payer designs use.
2. **If Espen would rather pass the trims back as lower rates: P4 at about 5%, netted.** Hospitals, physicians at 1.00, meals, and IDEA and Title I: about $434B, about 94.9%. It needs the B3 guard (11.4%), and A2 falls to about 77%.
3. **If physicians at Medicare's rate is a step too far:** P4 at about 5% with the health rate held and physicians at 1.025, through long-term care tiers (94.2%). Netted, the same 5% ceiling needs all nine service steps (94.9%). At 2.88% or 4%, sparing physicians takes a VAT of about 4.1-4.3%.
4. **Before booking any ceiling:** the D2 overlap check, the share's derivation in the booking (part 5, point 2), the education fund's reserve, and the current-law C1.

**Rows not recommended at any ceiling:**
- the care wage floor (19);
- cost sharing (18);
- clean-industry contracts (25);
- the reversal of farm decisions (28, 29);
- dropping the narrow C2 credit (27).

Espen kept or chose each of these, or each works against a goal the plan relies on. The cash trims (11, 11b, 26, 31, 20) are on the menu but in no recommended set.

## Questions for Espen

1. **R07-R17.6, the VAT ceiling for P4.** 2.88% (recommended, with both rates held, if the provider-rate trims hold), about 4%, or about 5%?
2. **R07-R17.7, the trims.** For each row in part 2: yes or no. The sets for each ceiling and route are in part 3.
3. **R07-R17.8, the education fund's rate.** Hold it at 1.65 points so that the education trims lower debt in full (recommended; it is the law's default), or let them lower the rate (about 0.3 points)?
4. **R07-R17.9, the health contribution's rate (new).** Hold it on its booked path so that health-fund trims lower debt in full (recommended at 2.88%), or let the fund's rule lower it (about 0.4 points from FY2041) and count 71.7% of each trim?

## How it was priced, and its limits

- Every figure is `goal_cost.py --estimate`'s rule of thumb on the booked path, with no change in GDP or rates. The pricer calls its `estimate()` directly, so a set's "under 95%" is tested on the unrounded figure, as printed to 0.1 point.
- Each trim is a constant share of GDP from its first year, sized on its FY2040 dollars (`build/recovery-budget-audit.csv`, case `mixed`, whose FY2040 lines sum to $5,497.1B) or on its own source where noted.
- Each fund line is netted with the fund's own parameters, read from `models/data/inputs/settlement.json` (the health share, 0.28276, from FY2040) and `models/tools/recovery-budget/assumptions.json` (the education fund's 30% general-fund share from FY2036 and its 12.5% offset; paid leave's 12.5% offset).
- The household figures are scratch runs of the household tools with P4's VAT and surtax steps and each route's fund rates. The education rate's change is applied to its D3 row for FY2036-39, which carry 63% of the decade's contribution. The trims' own household effects are read from the booked D3 rows by fifth, not modeled.
- A menu helper gathered the candidates and their sources. Each row's pricing was re-run and checked, and the two largest (the hospital rate and the education fund's components) were checked against their source files.
- Nothing here changes a booked figure. A chosen set is booked through stage 2 (memo R07-R17-packages, "For the board"), with the D2 check first.
