# Education: design choices

Role: section 3 of the education dossier: the baseline in 2029, what is already settled, the real forks with a decision memo for each in `memos/`, and the narrower points as a numbered yes-or-no list. Status: draft (stage I step I-1), **decided by Espen on December 14, 2026** (`DEC-2026-12-14-01` to `-09`, and `-12` for point 8's other half; see "Decided" below each fork and point). Level: the rows Espen decided are at L2 (`agenda/agenda.csv`); sections 4-9 write them (stage I step I-2). Point 8's other half (no new price condition on Pell) was answered yes after step I-2 (`DEC-2026-12-14-12`); nothing here is adopted by silence.

**Two later forks, open** (the L3 close-out, stage I step I-5): memo 7, the evaluation set-aside as a share or a fixed amount (review A-2), and memo 8, whether the repayment fix reaches borrowers already in default (review M-2). Both are in `memos/` with a recommendation; neither is adopted until Espen answers.

## How to read this section

- **One batch.** Six memos and twelve yes-or-no points, so Espen can answer once. Each memo and point is decided on its own (`charter/STANDARDS.md`, "Decision memos").
- **Legacy designs are options** (`DEC-2026-10-30-02`, `DEC-2026-11-13-15`): the October 2026 education file's choices (EDU-1B's $30 billion Title I floor, EDU-2A's 40% IDEA path, EDU-4B's $60,000 teacher floor, EDU-5A's Pell and "SAVE-style" repayment, EDU-6A, EDU-7's repeal, EDU-8 and EDU-10) appear as options, kept, changed or dropped on the evidence.
- **Report, don't gate** (`DEC-2026-11-10-05`): every option's cost is reported, with its quick "cost to the goals" estimate (`models/tools/goal_cost.py --estimate`), marked as an estimate until booked. Five memos (1, 2, 3, 5 and 6) offer options that change booked debt by 0.05 points or more, and memos 2 B, 3 part 2 (b) and 6 B are recommendations that do; memo 4 changes a structural commitment. All six memos sit on the Commitments shelf of Espen's sheet (`memos/README.md`).
- **Guide, don't police** (`DEC-2026-11-09-13`, `DEC-2026-11-13-08`): each recommendation says what burden it adds; the recommended designs use existing formulas, rosters and tax records, with no new application for families, students or teachers.
- **Time frame** (`DEC-2026-10-29-01`): the baseline is the law as it will stand in 2029; recommendations are dated from 2029.

## The baseline in 2029

Section 1, part 9. In short: Title I and IDEA at appropriated levels with IDEA near 11% of per-pupil cost; no federal limit on restraint, seclusion or corporal punishment; meals as today with Summer EBT at $120 a summer in participating states; the 2025 reconciliation law's repayment plan in place, SAVE ended, Graduate PLUS ended, Pell at $7,395 with a projected shortfall; the scholarship tax credit running since 2027; the Education Department's programs spread across other agencies by agreement.

## Already settled (cited, not reopened)

| What | Decision |
| --- | --- |
| The education fund: a payroll contribution of 1.65 points with the general fund's 30% share and its bridge grant through FY2035; the rate held at 1.65, so education trims lower debt in full | `DEC-2026-11-20-11`, `DEC-2026-12-01-03`, `DEC-2026-12-06-04` |
| Title I and IDEA held from FY2033 to the agenda's original increase; the fund's new staffing grants and EDU-8 held until designed (this dossier designs them: memos 1, 2 and 6) | `DEC-2026-12-06-02`, rows 8, 9 and 10 |
| School meals stay universal | `DEC-2026-12-06-06` (row 4) |
| EDU-5 phased in over FY2030-31, with its F2 timing rule, and its repayment piece at the low end | `DEC-2026-12-06-02`, rows 3 and 33; `DEC-2026-12-06-16` |
| EDU-5 addresses college students' costs, including what the dropped $500 credit covered | `DEC-2026-11-12-09`; memo 3, part 2 |
| Child care and pre-K are care part C; the pre-K seam (care keeps birth to five, education K-12) | `DEC-2026-11-11-03`, `DEC-2026-12-04-15`, `DEC-2026-12-11-08` |
| Head Start and other programs without a plan row restored to FY2024 real levels or folded in | `DEC-2026-12-01-18` |
| Civic education is DEM-16 | `DEC-2026-11-17-68` |
| Training and apprenticeships, with completion payments, are the work flagship's (LAB-8) | `DEC-2026-11-17-33` |
| CAP-10, successor architecture for education, as a direction; this dossier writes it (memo 4) | `DEC-2026-11-17-91` |

## The forks at a glance

| Fork | Memo | Options | Recommended | Cost to the goals of the recommendation | Decided |
| --- | --- | --- | --- | --- | --- |
| 1. Title I and special education | `memos/1-title-i-and-idea.md` | A the booked amounts as a mandatory promise; B IDEA to 40%; C the fund's full scope; D the same money moved toward IDEA | **A** | About +0.0 points of FY2056 debt ($2B and $1B once) | **A, with a direction to seek cost-effective ways to IDEA's 40% (`DEC-2026-12-14-01`)** |
| 2. Teachers and school staff | `memos/2-teachers-and-staff.md` | A pipeline only; B pay where it is hardest to staff, plus mental-health staff; C the legacy $60,000 floor through declining grants; D a permanent federal floor | **B** | About +0.3 points | **B (`DEC-2026-12-14-02`); at NCES's counts about +0.6 points, not +0.3 (`6-cost.md` part 3)** |
| 3. Paying for college | `memos/3-college-costs.md` | Part 1: A legacy with a SAVE-style plan; B Pell first, repayment fixed at the bottom; C free community college in place of the repayment piece; D double Pell. Part 2: (a) no credit; (b) the $500 credit for dependent students; (c) a Pell living allowance | **B; (b)** | B as booked; (b) about +0.1 points | **Part 1 B plus free community college; part 2 (b), with (c) compared (`DEC-2026-12-14-03`, `-04`)** |
| 4. The Education Department | `memos/4-education-department.md` | A restore in law with protected core offices; B A plus an independent civil-rights commission; C a new successor department; D accept the moves with guarantees | **A** | None beyond CAP-7's booked line | **C, a successor department meeting A's and B's aims (`DEC-2026-12-14-05`)** |
| 5. The scholarship tax credit | `memos/5-scholarship-tax-credit.md` | A repeal prospectively; B keep it narrowed; C keep it | **A** | As booked | **A (`DEC-2026-12-14-06`)** |
| 6. Research, data and AI | `memos/6-research-data-ai.md` | A rules only; B rules plus a rebuilt research system; C B plus the AI bill's education grants | **B** | About +0.1 points | **C (`DEC-2026-12-14-07`)** |

**As decided** (`6-cost.md`): about +2.9 points of FY2056 debt (96.6% → about 99.5%), point 9 included. **All recommendations together, as sent** (quick estimate, adding memo 2 B, memo 3 part 2 (b) and memo 6 B; memo 1 A's $2 billion once is negligible): about +0.5 points of FY2056 debt, before point 9 below (keeping Pell's maximum whole, about +0.9 points), which is a baseline gap rather than a new benefit.

## What the options cost against outside scores

| Item | This dossier | Outside figure |
| --- | --- | --- |
| IDEA to 40% | about $23 billion a year more than booked by FY2040 (memo 1 B) | Legacy session: $62-67 billion a year of federal increase at 40% (legacy education session, 2026) [EV-EDU-301]; CRS: FY2024's $14.2 billion was 10.9% [EV-EDU-010]. No CBO score of the IDEA Full Funding Act was found |
| $60,000 teacher floor | about $13-26 billion a year in the 2030s (memo 2 C) | Legacy session: $12-20 billion a year [EV-EDU-302]; no score |
| SAVE-style repayment | about $27 billion a year (memo 3 A) | CBO: ending SAVE and the other plans saves about $271 billion over FY2025-34 (via CRS) [EV-EDU-112], inflated by CBO's baseline (Brookings) [EV-EDU-113] |
| Free community college | about $13-15 billion a year (memo 3 C) | The 2021 White House proposal: $109 billion (a proposal price, not a score) [EV-EDU-138] |
| Scholarship credit repeal | about $4 billion a year saved (memo 5 A) | JCT: about $26 billion over FY2025-34 [EV-EDU-111]; Treasury: nearly $26 billion a year of contributions by 2030 [EV-EDU-142] |
| Pell shortfall | about $10-13 billion a year (point 9) | CRFB reading CBO: $104-132 billion over the decade [EV-EDU-128] |

## Recommended without a memo: twelve yes-or-no points

None is adopted by silence.

1. **Universal meals at the current free rates, indexed, with Summer EBT at $60 a month.** Free breakfast and lunch for every enrolled child from the school year after enactment; the reduced-price and paid tiers end; unpaid meal debt is reimbursed once; reimbursement at the current free-meal rates [EV-EDU-017], indexed, not the omnibus's stale 2023 rates (legacy education session, 2026) [EV-EDU-303]; Summer EBT from $40 to $60 a month, the amount USDA's demonstration tested (Collins and others, 2016) [EV-EDU-209]. *Cost:* as booked (EDU-3). *Burden:* lower than today's: no meal applications. **Recommended: yes.** **Decided: yes (`DEC-2026-12-14-08`).**
2. **A new poverty count for Title I.** Universal meals end the free and reduced-price applications Title I and state formulas use; replace them with direct certification from SNAP and Medicaid records plus Census small-area estimates. *Cost:* none. **Recommended: yes.** **Decided: yes (`DEC-2026-12-14-08`).**
3. **Restraint and seclusion rules as conditions on the new IDEA money only.** Ban prone, supine, mechanical and chemical restraint; allow seclusion only in imminent danger, with time limits, monitoring and documentation; parents told within 24 hours; incident reporting that is checked (the current data undercount: GAO, 2020) [EV-EDU-235]; funded training in positive behavior support, which cut suspensions in a randomized trial (Bradshaw and others, 2010) [EV-EDU-234]; no private right of action in the reconciliation bill. A state that declines loses the increase, not its grant. *Why:* students with disabilities are 15% of enrollment but 73% of those physically restrained (Civil Rights Data Collection, 2023-24) [EV-EDU-012]. *Byrd risk:* the conditions may be struck from a reconciliation bill as incidental; the fallback is the same text in a floor bill or IDEA's reauthorization. **Recommended: yes.** **Decided: yes (`DEC-2026-12-14-08`).**
4. **End corporal punishment in schools that take the fund's new money** (EDU-6B), as a condition on the new money, with no private right of action. Fifteen states still allow it (EdTrust, 2026) [EV-EDU-013]; about 20,000 students were hit in 2023-24 (IDRA, 2026) [EV-EDU-014]. **Recommended: yes.** **Decided: yes (`DEC-2026-12-14-08`).**
5. **Maintenance of effort and of equity on the fund's new K-12 money.** A state may not cut its own school spending, or cut high-poverty districts disproportionately, because federal money rose; checked from the per-pupil spending data states already report. *Why:* federal school money has been offset locally within three years (Gordon, 2004) [EV-EDU-204], or about half of it (Cascio, Gordon and Reber, 2013) [EV-EDU-205]. **Recommended: yes.** **Decided: yes (`DEC-2026-12-14-08`).**
6. **No district's Title I or IDEA money falls in dollars when the fund takes over** (the hold-harmless that removes the booked FY2033 dip in memo 1). **Recommended: yes.** **Decided: yes (`DEC-2026-12-14-08`).**
7. **The omnibus's other mandates stay held for a later ESEA reauthorization** (EDU-1D's accountability changes, the charter for-profit ban, the bullying part, the assessment limits, maintenance of equity beyond point 5, the desegregation program); no first-Congress ESEA bill (EDU-6C not taken). **Recommended: yes.** **Decided: no: the held mandates go into an ESEA reauthorization aimed for the first term (EDU-1.04), so EDU-6C is taken in that form (`DEC-2026-12-14-08`).**
8. **Keep the 2025 law's Workforce Pell and its earnings test** [EV-EDU-107] [EV-EDU-161] (sec. 83002's value-added earnings standard; sec. 84001 [EV-EDU-109] is the separate Direct Loan test for degree programs), coordinated with the work flagship's training lines (LAB-8); no new price-restraint condition on Pell (EDU-5D not taken), since grants to low-income students show the least capture by tuition (Lucca, Nadauld and Shen, 2019) [EV-EDU-224]. **Recommended: yes.** **Decided: keep Workforce Pell, with a looser "earning enough" test (EDU-5.06; `DEC-2026-12-14-09`); and no new price condition on Pell (EDU-5D not taken, `DEC-2026-12-14-12`).**
9. **Keep Pell's maximum whole from 2029.** Close the shortfall CRFB reads in CBO's baseline, $104-132 billion over the decade with full awards at risk from 2028-29 [EV-EDU-128], in the first 2029 bill, so memo 3's increase sits on a funded base. *Cost:* about $10-13 billion a year; about +0.9 points of FY2056 debt (quick estimate: 0.032% of GDP from FY2030), a **Commitments** item. Not booked: the plan's EDU-5 row assumes the base is funded. If a 2027-28 appropriation closes it first, this falls away. **Recommended: yes.** **Decided: yes (`DEC-2026-12-14-08`).**
10. **Accounts are not an education instrument.** Trump Accounts' deposit expires after 2028; any account policy belongs to the secure floor or the revenue work, and the education fund is never described in account terms (legacy file, set aside). **Recommended: yes.** **Decided: yes, and the plan does not recommend removing existing education savings rules such as 529 plans (`DEC-2026-12-14-09`).**
11. **The omnibus's history and civics grants fold into DEM-16** at its next touch (`DEC-2026-11-17-68`), not into this dossier. **Recommended: yes.** **Decided: yes (`DEC-2026-12-14-08`).**
12. **Leave the D.C. Opportunity Scholarship Program to D.C. and the appropriators** (legacy EDU-7B not taken): its own evaluation found no effect on reading or math after three years (Institute of Education Sciences, 2019) [EV-EDU-232], but it is small and a separate fight. **Recommended: yes.** **Decided: yes (`DEC-2026-12-14-08`).**

## Shared rules this section relies on

From `dossiers/shared-rules.md`; working answers, not decisions of the owners.
- **Rule 3, which immigrants are eligible:** school meals, K-12 programs and IDEA serve every enrolled child regardless of status, as today (*Plyler v. Doe*); Pell and federal loans follow the Higher Education Act's eligible-noncitizen rule unless the immigration flagship's table (IMM-1.20 to 1.36) says otherwise. Owner: immigration.
- **Rule 5, who verifies:** direct certification (point 2), tax records for repayment (memo 3 B) and rosters for teacher pay (memo 2 B) reuse records the government already holds. Owner: democratic renewal.
- **Rule 6, conditions on help:** no condition on students or families; conditions in this section attach to states and districts, on new money only. Owner: work (`DEC-2026-11-17-23`).

## For the board (questions this section raises for others)

- **Checked in step I-2:** the booked education fund's reserve reaches about $412 billion in FY2040 (about one year of outlays) and about $2.8 trillion, four years of outlays, by FY2056, because the rate is held at 1.65 (`models/data/recovery-budget.json`, case `mixed`); the settlement text still gives the earlier $46 billion (`dossiers/foundations/fair-financing/2-settlement.md`, part 9). No cost is hidden (the reserve counts against borrowing); the settlement's sentence is stale (`7-validation.md`, part 1). Not this dossier's to change.
- **Fixed by Espen's answers:** the booked Title I path's FY2033 dip (point 6, EDU-1.01) and the staffing grants' stop after FY2032 (memo 2 B, EDU-4.01 and 4.02); shown in `6-cost.md`, part 2.

## Evidence still needed (for L2)

- A CBO score of the IDEA Full Funding Act or another mandatory IDEA path.
- The IRS count of college-student dependents claimed for the $500 credit (memo 3, part 2).
- A U.S. estimate of what a broad teacher salary floor buys.
- An NCES count of teachers (not students) by school poverty and locale; memo 2 B is now sized at about 2.25 million from student shares (`6-cost.md`, part 3).
