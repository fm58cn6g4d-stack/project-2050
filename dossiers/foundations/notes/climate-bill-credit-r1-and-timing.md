# Moving electric bill assistance to R1, and other climate timing to revisit

Role: the steps and choices for moving electric bill help to R1, and a ranked list of other climate provisions whose timing should be revisited; a working note behind the climate review. Status: superseded as a proposal by Espen's answers of December 22 (`climate-decisions-2026-12-22.md`: the bill credit, bill protection, the worker guarantee and the methane fee all move to R1), which the lead records as decision-log entries dated December 22, numbered from 03 (DEC-2026-12-22, -03 on); kept as the reasoning and the step list for the booking. Written December 17, 2026, from `main` at 8720580; **rechecked against `main` at cce9dc6 (#747), December 22, 2026**: figures and findings corrected in place where they changed, each marked *December 22*. The decisions are in `climate-decisions-2026-12-22.md`, not here.

## First, a correction to my December 14 write-up

Since December 2, **the carbon fee is first charged in January 2031, not 2030** (`DEC-2026-12-02-05`, A3), at the original path's 2031 price, about $36 a ton (`5-delivery.md`). The Climate Dividend, the 20% transition share and the tax offset move with it. Until the fee starts, the general fund pays transition help, sized to need (`DEC-2026-12-02-06`). The clean power delivery timeline already uses January 2031, but the specification still says "$25 a ton in 2030" (REV-C1A.01) and that the dividend goes out in April-June 2030 (CLI-2A.03); my write-up copied the specification. That is a fifth inconsistency for the clean-up list. It also matters for everything below, because the bills the price raises now start a year later.

## Part 1. Moving the bill credit to R1

### What would move

| Provision | What it is | Now | Proposed |
| --- | --- | --- | --- |
| CLI-5H.01 | The automatic energy bill credit: a yearly credit on the energy bill for every household on SNAP, SSI, LIHEAP or FDPIR, with no application, about $12B a year in all | R3 (summer 2030); first credits winter 2030-31 | R1 (about February 2029); first credits winter 2029-30 |
| CLI-5H.02 | Cooling counts like heating; low-income water help made permanent | R3 | R1 |
| CLI-5L.01 | Bill protection for low- and moderate-income households while bills are above their 2029 level, paid as part of the same credit | R2 | R1 (recommended, see below) |

**Why bill protection should move with it.** Today R2 (late 2029) creates bill protection and says it is paid "as part of the same bill credit", but the credit itself only arrives in R3 (summer 2030). So R2 creates a payment that has nothing to ride on for about six months. Moving both to R1 fixes that ordering problem whatever else you decide.

### Why it fits R1

- **Bills are already rising, before any plan policy.** Residential electricity went from 13.15 cents a kWh in 2020 to 17.23 cents in 2025, and EIA forecasts 18.7 cents in 2027 (EV-CLP-001, -002). Data centers and capacity shortfalls are pushing it further (EV-CLP-010 to -022). R1 is the plan's restoration bill, so help with today's bills fits there.
- **R1 already builds what the credit needs.** R1 repeals the 2025 SNAP cuts (INC-2.01) and builds enrollment from records the government already holds (FAM-1.08). The credit matches the same SNAP and SSI rolls.
- **The credit never depended on the carbon fee.** In FY2030-39 its money sits inside the general-fund "add-ons" line (CLI-5); the transition share only starts paying for it in FY2040 (CLI-2A.04). With the fee now starting in 2031, R1 is no worse a home for it than R3.
- **It fits reconciliation.** It is direct spending, with a clear budget effect.

### What it costs

- **About $8-12 billion once, in FY2030:** one extra winter of credits. ($8B is the added amount above today's LIHEAP; $12B is the whole credit.) After that, the yearly cost is unchanged.
- **Cost to the goals** (the project's quick estimate, `goal_cost.py --estimate`; not a model run): *December 22:* booked FY2056 debt is now **100.87%** (over the 100% goal, accepted for now up to about 100.9%: `DEC-2026-12-18-02`, `-19-03`, `-20-02`). $8B once in FY2030 is about **+0.02 point** (rounds to +0.0 at one decimal); the whole $12B about +0.04. FY2040 about the same.
- That is under the 0.05-point line, so the cost needs no separate approval of its own (STANDARDS, the debt account). It still adds a cost, so its row needs either an offset or your OK, and small additions count toward the 0.25-point batch that goes to you as one item. *December 22:* with booked debt at 100.87%, about 0.03 point is left under the 100.9% Espen accepted, and public broadcasting's +0.04 is already queued for AI-10 (board owed item 3), so any cost here goes past that line and needs Espen's OK either way.

### The steps

**A. Your decisions**

1. Move the bill credit (CLI-5H.01, .02) from R3 to R1.
2. Move bill protection (CLI-5L.01) from R2 to R1 with it (recommended).
3. Choose the first payment:
   - **(a) Winter 2029-30, recommended.** Matched from the 2028 rolls, so about nine months from enactment to the first credits.
   - **(b) A summer 2029 cooling credit as well.** Only about four months after enactment, and states would not have their matches ready. Not recommended.
   - **(c) Keep winter 2030-31.** Enact it in R1 for certainty, but start the same winter as today.
4. Say whether the first year is the full $12 billion or a partial first winter that grows to full size by winter 2030-31.

The lead records your answers as `DEC-` entries in a tier-3 PR, as usual.

**B. How it is paid**

5. **Before the carbon fee starts in January 2031, the general fund pays,** as for other transition help (`DEC-2026-12-02-06`). From then on, nothing changes.
6. **The booking separates the credit from the add-ons line.** The credit gets its own ledger row (CLI-5H) on R1 with its FY2030-39 amounts, and the add-ons line (CLI-5) drops by the same amount, so nothing is counted twice. That also corrects the ledger, which books CLI-5H on R2.

**C. Procedure (to verify, not settled)**

7. **R1's budget instructions must reach the right committees.** LIHEAP sits with Senate HELP and House Energy and Commerce. R1 already carries health and apprenticeship provisions from those committees, and SNAP from Agriculture, so the instructions likely exist. But the scenario dossier already says R1's instructions need procedural verification (D5, `DEC-2026-11-28-02`), and the credit joins that check.
8. **Byrd rule.** The credit's eligibility rule and the records match are what determine its outlays, so they ride with the money; this follows the milestone review's rule that money travels with its terms (B-2).

**D. Delivery**

9. **The 2027-28 preparation match becomes essential, not optional.** Today it only sizes the credit (`5-delivery.md`, part 3). With a winter 2029-30 start, it is the dry run.
10. **HHS guidance to states by spring 2029.** States file their FY2030 LIHEAP plans by September 1, 2029, with the automatic credit written in. Tribes that run their own LIHEAP grants do the same.
11. **States match records.** Each state matches its 2028 SNAP rolls and SSA's SSI data, and tribes their FDPIR rolls, then pays through the vendor agreements states already use. That covers delivered fuels like propane and heating oil too.
12. **Fallback.** A state that is not ready for winter 2029-30 pays that winter on applications, as LIHEAP does now, and switches to automatic payment for winter 2030-31.

**E. Fitting it with LIHEAP's other money**

13. **The LIHEAP block grant keeps its own path.** That is the FY2029 increase (`DEC-2026-12-01-04`) and the restoration to FY2024 real levels (`DEC-2026-12-01-18`). The credit is added on top, as memo 5 B assumed ("$12 billion a year against LIHEAP's $4 billion").

**F. Files to change** (in the PR that books it)

14. Clean power: `4-specification.md` (vehicles table, CLI-5H.01, CLI-5L.01), `5-delivery.md` (timeline: R1 enactment, first credits winter 2029-30), `6-cost.md` (memo 5 B: the money starts in FY2030), and `provisions.json` (rebuilt).
15. Models: `models/data/inputs/ledger-bills.csv` (CLI-5H row and rail), `fiscal-years.csv` (CLI-5 net of CLI-5H), `votes-bills.csv` (R1's contents).
16. Accounting: the debt-account row, the cost-to-the-goals line, and the household tests rerun. The tests should improve: the bottom fifths get more in FY2030, the year where the "every fifth ahead from the first year" test (F2) is thinnest (`DEC-2026-12-02-05`: Q4's margin was +$133 in FY2030).
17. Then the full checks, the reviewer's review, and your `espen-approved` label.

## Part 2. Other climate provisions to revisit for timing

Ranked by how much they matter. Each is a question for you, not a fix I'd make on my own.

| # | Provision | The timing problem | Options | Rough cost to the goals |
| --- | --- | --- | --- | --- |
| 1 | **Clean energy credits** (CLI-1A.01), R2, "from tax year 2030" | Under the 2025 law, wind and solar projects lose 45Y and 48E unless they began construction by July 4, 2026 or are in service by the end of 2027 (EV-CLP-220). That leaves **2028 and 2029 with no credit**, and R2 restores it only from 2030. Developers stop starting projects in the gap, which works against the plan's own build goal of about 70 GW in 2030 (CLI-14.03) and against today's rising bills. | (a) Restore the power and storage credits in R1, from enactment in 2029. (b) R1 restores them only for projects starting construction from enactment, so 2029 starts count, with the household and vehicle credits still in R2. (c) Keep tax year 2030. | Not modeled. My rough guess is $20-40B for the extra year, **about +0.1 point** of FY2056 debt (quick estimate). That is above 0.05, so it would go on the commitments shelf. *December 22:* that guess covered all power and storage credits, but storage, nuclear and geothermal keep full credits under the 2025 law for construction starting through 2033 (EV-CLP-222), so only wind and solar are in the gap. The engine also finds grid access, not price, limits wind and solar building (`models/tools/energy/results.md:54`), which narrows what an earlier credit adds to the 2030 build. Revised rough estimate: about $5-15B for wind and solar finished in calendar 2029, about +0.02 to +0.05 point (central about +0.03); and nearly zero for a version that only enacts R2's restoration earlier, in R1. Espen decided (answer 3) for power and storage credits on projects starting after R1's enactment; the energy model prices that at about $13B, about +0.04 point (range $13-54B): `climate-r1-power-credits-pricing.md`. |
| 2 | **The worker transition guarantee** (CLI-11), R3 (*December 22:* the ledger books it on R2, `ledger-bills.csv`), covering job losses **from January 1, 2030** | Coal closures are already scheduled (172 GW in May 2025, falling to 145 GW by the end of 2028, EV-CLP-508), and some retirements are being held back by federal emergency orders (EV-CLP-506, -511). Workers laid off in 2029 get only wage insurance. R1 already writes the guarantee into wage insurance's rules (LAB-18.07) before the guarantee exists. | (a) Enact the guarantee in R1, covering losses from enactment in 2029. (b) Keep it in R3 but date coverage back to R1's enactment. (c) Keep January 2030. | Small. It is booked at $0.73B in FY2030; an extra year of coverage is likely under $1B, about +0.0 point (*December 22:* about +0.003 point). The general fund pays before the fee starts (`DEC-2026-12-02-06`). |
| 3 | **The methane fee** (REV-C3.01), R3 (summer 2030), "applies from 2030" | Enacting it mid-2030 and charging it on emissions from January 2030 makes it **partly retroactive**, a legal and fairness question. It also no longer matches the carbon fee's January 2031 start. | (a) Move it to R2, enacted before 2030, starting in 2030 as decided. (b) Keep it in R3 and start it in January 2031 with the carbon fee. | (a) none. (b) loses one year of fee receipts. That isn't computed here, but at $1,200 a ton it is likely a few billion dollars. *December 22:* on the revenue menu's $22B over FY2030-39 (`ledger-revenue.csv`, C3), with exemptions rising from 20% to 80% by 2035, the 2030 charge is about $4B, about $3B after the 24.4% tax offset: about +0.01 point. |
| 4 | **Bill protection** (CLI-5L.01), R2 | Paid through a credit that only arrives in R3 (Part 1). Its purpose, help while the standard and the price raise bills, now starts a year later, since the price begins in 2031. | Move it with the credit (Part 1), or wherever the credit lands. | Inside the booked $7.2B. |
| 5 | **The carbon price and the dividend** (REV-C1A.01, CLI-2A.03), R2 | Not a problem now, but the documents are stale. The fee starts January 2031 (`DEC-2026-12-02-05`), so R2 (by January 2030) gives a full year's lead time, and the first dividend goes out in the last quarter of 2030. The specification (REV-C1A.01, CLI-2A.03), the README, the public case (`9-public-case.md`) and my write-up still say 2030; the delivery timeline is already updated. | Update the documents to January 2031 (a consistency fix, no decision needed). | None. |
| 6 | **The border adjustment** (REV-C2.01), R3 | The 2031 fee start fixes the old gap: R3 (summer 2030) now passes before the price begins. It needs an effective date of January 2031 written in so it starts with the price. | State January 2031 in the specification. | None. |
| 7 | **NFIP's reauthorization** (CLI-7N.01), R2 | NFIP lives on short extensions. If the 2027-28 attempt fails, the program needs an extension carried in the FY2029 full-year appropriations (early 2029) to bridge to R2. I haven't checked its current expiry date. | Add an NFIP extension to the FY2029 appropriations list if 2027-28 fails. | None. |

**Checked and fine as they are:** heat pumps through Weatherization (from 2031); the first grid tranche (R2); the second grid tranche (R3, released on milestones); the clean electricity standard, the Clean Air Act authority and the clean-heat standard (regular order 2029-30, starting from each supplier's 2029 share or in 2032; the clean-heat schedule itself changed, see the inconsistency list); the heat standard (day-one executive action, then the labor act).

*Corrected December 17:* transportation's dates are not fine as written. The fuel-tax steps now take effect each January 1 (`DEC-2026-12-17-03`), and the per-mile charges moved to October 1, 2031 (`DEC-2026-12-04-19`); its specification still says October 2029 and October 2030. See `climate-inconsistencies-2026-12-17.md`.

## The inconsistency list, updated

The four from December 14, plus:

5. The clean power specification, README and public case still start the carbon fee in 2030 (the delivery timeline is updated); it starts in January 2031 (`DEC-2026-12-02-05`).
6. Bill protection (R2) is paid through a credit enacted later (R3).
