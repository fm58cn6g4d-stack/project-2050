# Memo 9: paid leave from January 2031, rolled out in stages

Role: decision memo of the secure floor dossier, the follow-up `DEC-2026-12-04-17` asks for: paid leave (FAM-3) keeps its January 2031 start, with "roll-out come in stages, though, or some other way to ease build and start timeline". Status: **options for Espen, not decided; books nothing (`DEC-2026-12-04-27`).** Every cost here is a quick estimate (`models/tools/goal_cost.py --estimate`), to be booked with the R07-R17 debt packages.

**Decision line.** Recommended: **C, open the simplest claims first and ease the first year's intake.** Benefits for the birth or arrival of a child (bonding leave, and recovery from pregnancy and childbirth) start in January 2031; leave to care for a family member and for one's own serious illness starts in January 2032. From the first day, claims can be filed up to 90 days after leave begins and are paid back to the start, and SSA may pay on the worker's statement with the certificate following. Quick estimate: **about $34 billion less in deficits over FY2031-32, about −0.1 point of FY2056 debt**: fewer benefits are paid in the first two years, and since contributions now start in January 2031 (`DEC-2026-12-02-05`) the fund's rate rises to its ceiling on the same path either way, so receipts do not change. Evidence: state build times (A Better Balance's table of state dates, 2024, as compiled in the delivery-capacity research); Washington State's claims mix (Washington Employment Security Department, 2025). The staging itself rests on judgment.

## What the start has to carry

- **The decided program.** Twelve weeks a year for a new child, a family member's serious health condition or one's own; three replacement bands; SSA runs it; states that do as well keep their programs and their workers file with the state (FAM-3.01 to 3.08, memo 5 B). Contributions and benefits both start in January 2031 (`DEC-2026-12-02-05`).
- **The booked ramp** (`DEC-2026-12-01-12`; `models/data/inputs/funds-parameters.csv`, `leave_ramp` 0.5/0.8, `leave_ramp_timing` calendar): benefits in calendar 2031 are half of the mature cost, in 2032 80%, full from 2033. Mature benefits are about $140 billion in 2031 and $152 billion in 2033 (`6-cost.md`, part 4, at the booked high take-up).
- **Why it is tight** (#577; `dossiers/foundations/delivery-capacity/findings.md`, part 3, Social Security). Applications open in mid-2030 and benefits in January 2031, about 20 months after enactment. Ten states that built paid leave from nothing took 29.9 to 68.8 months, median 35.8; the four that added leave to an existing disability-insurance program took 5.7 to 21.2 months, median 17.4, and none of those four slipped (A Better Balance, 2024; research rows L15-L17, L21 in `research/data/state_change_history.csv`). Washington opened on time but drew three times the applications it forecast in the first two months, and processing reached ten weeks against a two-week target (Economic Opportunity Institute, 2020; Washington Employment Security Department, 2020; rows L18-L19). SSA is tight on staff (`DEC-2026-12-04-25`).
- **What the stages work with.** In Washington's 2025 paid claims, bonding was 31%, pregnancy and childbirth recovery 15%, care for a family member 15% and one's own serious illness 39%; bonding claims had the highest approval rate, 95% against 85% for own illness and for family care (Washington Employment Security Department, 2025 annual report; **evidence still needed**: a catalogued `SRC-` and `EV-SEC-` entry). Benefit dollars split about evenly between family and medical leave in 2022 (same agency, 2023 overview). A birth or adoption is shown by a record government already holds; illness and caregiving need a medical certificate.

## Options

All four keep benefits from January 2031. Moving the start to January 2032 is not among them: Espen declined it (`DEC-2026-12-04-17`).

**A. Stage by kind of leave.**
- *What it does.* January 2031: leave for a new child (bonding) and recovery from pregnancy and childbirth, about half of claims and of benefit dollars on Washington's mix. January 2032: family care and one's own serious illness. Workers in states that keep their own programs (FAM-3.06, about a third of private workers) are unaffected; they keep their state's full program.
- *What it buys.* The first year's claims are about half as many, and the simplest: a birth record, no medical certificate, the highest approval rate. SSA builds certification and its appeals while the first claims run.
- *Effect on the booked ramp.* Calendar 2031 falls from 0.5 to about 0.25 of the mature cost (half the claim types, at the booked half take-up; judgment); 2032 stays at 0.8 (range 0.7-0.8, since the second group starts from zero); full from 2033. Benefits and administration fall about $36 billion (about $27 billion in FY2031 and $9 billion in FY2032), holding the mature cost fixed. Receipts do not change: with contributions starting in January 2031 (`DEC-2026-12-02-05`), `leave_fund()` raises the rate from 0.7% in 2031 to the 1.10% ceiling in 2035 under both ramps. (The December 1 change, `DEC-2026-12-01-12`, raised the deficit because contributions then started a year before benefits; that no longer holds.) So the deficit falls about $36 billion.
- *Quick estimate (not a model run):* **Cost to the goals** (quick estimate, not a model run): $36B saving once in FY2031. About −0.1 points of FY2056 debt (113.5% → about 113.4%); gap to under 100%: about 13.4 points. FY2040 debt about −0.1 points. Household tests: not estimated here.
- *Burden.* A worker who is ill, or caring for a parent, in 2031 in a state with no program waits a year. Two start dates are one more thing to explain.

**B. One start for every kind of leave, with an eased first year.**
- *What it does.* All leave types from January 2031, as booked. For claims in 2031: a filing window of 90 days after leave begins, paid back to the start, so the first wave spreads out; payment on the worker's statement, with the birth record found by SSA or the certificate following within 60 days and checked on a sample; SSA's paid leave office may contract intake, scanning and call-center work (decisions stay with SSA staff).
- *What it buys.* No one waits a year; the intake peak Washington met is spread over months. It follows the plan's lens: self-attestation and records government already holds (`charter/STANDARDS.md`, "Design lens").
- *Effect on the booked ramp.* None on benefits (0.5/0.8 stand). Added cost: contracted intake (about $0.5-1 billion in 2030-31, from the leave fund's start-up line) and some payments made in error before the certificate arrives (judgment: 1-2% of 2031 benefits, about $1-2 billion).
- *Quick estimate (not a model run):* **Cost to the goals** (quick estimate, not a model run): $2B cost once in FY2031. About +0.0 points of FY2056 debt (113.5% → about 113.5%); gap to under 100%: about 13.5 points. FY2040 debt about +0.0 points. Household tests: not estimated here.
- *Burden.* On the agency: sampling and recovery of a few wrong payments. On workers: almost none. *Risk:* SSA still builds every claim type in 20 months; if it is not ready, the whole program is late, not part of it.

**C. Both: stage by kind of leave, and ease the first year (recommended).**
- *What it does.* A's two starts, with B's 90-day window, statement-first payment and contracted intake for each start.
- *Effect on the booked ramp.* As A: 2031 about 0.25, 2032 0.8, full from 2033.
- *Quick estimate (not a model run):* A's saving less B's added cost of about $2 billion. **Cost to the goals** (quick estimate, not a model run): $34B saving once in FY2031. About −0.1 points of FY2056 debt (113.5% → about 113.4%); gap to under 100%: about 13.4 points. FY2040 debt about −0.1 points. Household tests: not estimated here.
- *Burden.* A's one-year wait for illness and caregiving claims outside the states with programs; B's light sampling.

**D. One start, as booked, no easing.** Benefits for every kind of leave in January 2031 as now written. Costs nothing new. It is the start the delivery work judged the riskiest: no state built from nothing in under 30 months, and SSA has about 20 (judgment from the state cases, not a model test).

## Consequences at a glance

| | A. By kind of leave | B. Eased first year | **C. Both** | D. As written |
| --- | --- | --- | --- | --- |
| January 2031 | New child, pregnancy recovery | Every kind | New child, pregnancy recovery | Every kind |
| January 2032 | Care and own illness added | — | Care and own illness added | — |
| First-year claims SSA builds for | About half, simplest | All | About half, simplest | All |
| Booked ramp, 2031 / 2032 | about 0.25 / 0.8 | 0.5 / 0.8 | about 0.25 / 0.8 | 0.5 / 0.8 |
| Deficit, FY2031-35 (quick estimate) | about −$36B | about +$2B | about −$34B | none |
| Who waits | Ill workers and caregivers outside state programs, one year | No one, if SSA is ready | As A | No one, if SSA is ready |
| Risk of the whole start slipping | Lower | Middle | Lowest | Highest |

## Recommendation: C

- **It keeps the date Espen chose and lowers the chance that the whole program slips.** States that added leave to a working system were quick and on time; the hard part of a new build is certification, appeals and the first wave. Starting with birth-related claims, which a record proves, gives SSA a working system before the claims that need a doctor's certificate (A Better Balance, 2024; Washington Employment Security Department, 2025).
- **It saves a little, and only by timing.** Mature benefits are unchanged; the first two years pay less, so the deficit falls about $34 billion (about −0.1 point of FY2056 debt). The saving is benefits not paid to people who would have claimed them, not efficiency.
- **What it costs in burden:** a worker outside the state programs who is ill or caring for someone in 2031 waits a year. What it buys: a start that is likelier to hold for everyone else.

**What would change this:** SSA's 2029-30 build reports that certification is ready early (then B alone), or that the claims system as a whole is behind (then the lever is the date, which Espen declined, and this memo comes back).

## Stopped on

- **The fund's path under A and C** was checked by running `leave_fund()` in memory with a 0.25/0.8 ramp (nothing saved): the rate path is unchanged and receipts are identical through FY2035. Left to calibrate, the model raises the mature cost slightly (1.012 to 1.038 points of payroll), which gives about −$21 billion over FY2031-35; the estimate above holds the mature cost fixed, as this memo assumes. The booking with the R07-R17 packages should run it properly (a `leave_ramp` of about 0.25/0.8 is an adopted-input change, tier 3).
- **Washington's claims mix** needs a catalogued source and evidence entry before section 4 cites it.

## If you decide

- **Under C:** section 4 amends FAM-3.01 (two start dates by kind of leave; the 90-day filing window with back pay for 2031-32 claims; statement-first payment with certificates checked on a sample) and FAM-3.08 (contracted intake under SSA's decisions); section 5's timeline shows two starts; the leave ramp is rebooked with the R07-R17 packages (`DEC-2026-12-04-27`).
