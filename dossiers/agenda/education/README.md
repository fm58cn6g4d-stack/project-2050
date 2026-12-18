# Dossier: education (wave two)

Role: the education dossier: K-12 formula funding, special education, school meals, teachers and school staff, paying for college, the Education Department and students' rights, the federal scholarship tax credit, AI in schools and student data, and education research (`charter/PLAN.md` section 6, stage I). Status: **sections 1-9 drafted; Espen decided the memo batch on December 14, 2026 (`DEC-2026-12-14-01` to `-09`), and stage I step I-2 wrote sections 4-9 on those answers. Booked in #710** with Espen's OK (`DEC-2026-12-16-01` to `-03`): FY2056 debt 99.07% of GDP. **L3 close-out: stage I step I-5** ("L3 close-out" below), with two new memos open for Espen (memos 7 and 8). Level: **L3** for the EDU rows Espen decided (`agenda/agenda.csv`), on the L3 re-check of the close-out PR; the L2 milestone review is `review-milestone.md`. Priority pieces at L4 come later in stage I.

**Not here:** child care and pre-K (care part C), Head Start (restored or folded in, `DEC-2026-12-01-18`), civic education (DEM-16), job training and apprenticeships (the work flagship).

**Agenda items:** EDU-1 to EDU-10 and their options (`agenda/agenda.csv`, `home_dossier` = `agenda/education`).

**Sources built on:** `legacy/domains/domain-education.md` (SRC-0018) and `legacy/sources/education-transforming-education-act-analysis-and-trust-fund.md` (SRC-0107), as evidence, not defaults (`DEC-2026-11-13-15`); their figures are restated as grade D entries EV-EDU-300 to 313. The booked education fund is `models/data/recovery-budget.json` (`education_components`) and `models/tools/recovery-budget/assumptions.json`; EDU-5 and EDU-7 are ledger rows (`models/data/inputs/ledger-bills.csv`, `fiscal-years.csv`).

| Section | Status |
| --- | --- |
| 1. The problem | Draft: `1-problem.md`. Who pays for schools; Title I's targeting; IDEA's 10.9% share; restraint and corporal punishment; test scores and absence; meals; teacher pay (contested) and vacancies; college prices, the Pell shortfall, debt and default, the 2025 law; the scholarship credit; the Department since 2025; the baseline in 2029 |
| 2. What works | Draft: `2-what-works.md`. School money; fungibility; meals and Summer EBT; teacher pay and residencies; counselors; grant aid and price capture; income-driven repayment; vouchers (both views); behavior support; research capacity |
| 3. Design choices | Decided: `3-design.md`. Six memos in `memos/` and twelve points, answered December 14 (`DEC-2026-12-14-01` to `-09`); memos 7 and 8 (L3 close-out) open |
| 4. Specification | Draft: `4-specification.md`, `provisions.json` (31 provisions, EDU-1.01 to EDU-10.04), with the consistency table |
| 5. Delivery | Draft: `5-delivery.md`. Who runs what; the successor department step by step; timeline; remedies; seams with other dossiers |
| 6. Cost | Draft: `6-cost.md`. Parts 1-7, the quick estimates the decisions were taken on; part 8, the booking (#710): FY2056 debt 99.07% (+2.43 points), FY2040 111.26%, FY2050 103.55%; the credit against a Pell living allowance; toward IDEA's 40% |
| 7. Validation | Draft: `7-validation.md`. The fund's reserve checked against the settlement; benchmarks; objections |
| 8. What would change our minds | Draft: `8-change-our-minds.md` |
| 9. Public case | Draft: `9-public-case.md` |
| L2 milestone review | `review-milestone.md`: verdicts, findings, the record fixes made, and what must happen before booking. Closed item by item below ("L3 close-out") |

**Evidence register:** `evidence.json`: EV-EDU-001 to 099 (K-12, staff, meals, the Department), 100 to 199 (higher education, loans, the scholarship credit), 200 to 299 (research on what works), 300 to 399 (project and legacy estimates). Source IDs SRC-6400 to 6599 are reserved for this dossier (`library/reserved-blocks.csv`).

Evidence IDs added in step I-2: EV-EDU-050 to 059 (teacher counts), 060 to 069 (the department), 070 to 079 (IDEA), 150 to 159 (Pell), 160 to 169 (Workforce Pell); sources SRC-6540 to 6589 inside the reserved block.

## L3 close-out (stage I step I-5)

How each item the L2 review left for L3 (`review-milestone.md`, "What must happen before booking", step 7) and the #710 review's two notes were closed. Nothing here moves a booked figure.

| Item | How it was closed | Where |
| --- | --- | --- |
| B-1, IDEA's base growth | As booked in #710: nominal GDP, with 2.5% and 4.5% beside it on the full model (98.25%, 99.07%, 99.48% in FY2056). Section 4 now states the booked dollars; sections 7 and 8 drop the 2.5% figures | `6-cost.md` part 8 item 1; `4-specification.md` EDU-2.01; `7-validation.md`; `8-change-our-minds.md` |
| M-2, borrowers in default | A real fork (who a decided benefit reaches, inside a cap that narrows for everyone if exceeded): **memo 8**, recommending an automatic way out of default below 150% of poverty, a step beyond the 2022 Fresh Start (EV-EDU-317, new). Open | `memos/8-borrowers-in-default.md`; EDU-5.03 |
| M-3, students already enrolled; who the match pays for | Working choice: students enrolled when a state joins are covered for the rest of their three years, inside the booked cost; last-dollar already settled the per-student basis (`6-cost.md` part 8 item 2) | EDU-5.04 |
| M-4, Bureau of Indian Education schools | Working choice: their teachers qualify on the same tests and are paid through Interior, as Title I and IDEA already do | EDU-4.01 |
| L-1, the effort check's data lag | Working choice: the check uses the latest final NCES year; a failing state loses the increase in the fiscal year after the finding, with no clawback | EDU-1.03 |
| L-2, restraint reporting | Working choice: incidents recorded locally and checked by OCR; counts in the existing Civil Rights Data Collection, yearly for districts taking the increase; no new incident filing (point 3's "incident reporting that is checked") | EDU-2.02 |
| L-4, the supplement's penalty | Working choice: a district that offsets the supplement loses its Title I increase, not its teachers' supplement; the provision names the penalty's unevenness (little bite in rural or shortage-field districts with small Title I increases) for Espen to weigh | EDU-4.01 |
| O-2, the organic act stalling | Section 8 row added: the Secretary ends the agreements on their own terms as the backup; their termination clauses added to evidence still needed | `8-change-our-minds.md`; `6-cost.md` |
| A-2, cap the evaluation set-aside | A real fork (it changes memo 6 C's decided 0.5%, though it saves under 0.05 point): **memo 7**, recommending $300M a year from FY2031, grown with GDP, on top. Decided B (`DEC-2026-12-17-01`) and booked (December 17 bookings PR, about −0.02 point) | `memos/7-evaluation-set-aside.md`; EDU-10.03 |
| #710 review, note 1 | The part-time and returning-adult gap behind the 48% high end named in part 8 item 2 (+0.06 point if priced there) | `6-cost.md` part 8 item 2 |
| #710 review, note 2 | `DEC-2026-12-14-10` is not added to the #710 booking row: rows on main are history and never edited (`charter/STANDARDS.md`, "The debt goal"). The link is recorded in part 8 instead | `6-cost.md` part 8 |

The working choices are listed for Espen to object to; none changes a recorded decision. Memos 7 and 8 go to Espen; L3 does not wait on them, because each provision is written on both answers and neither moves booked debt by 0.05 point.

## Espen's answers to the step I-2 questions

All five answered as the lead suggested (`DEC-2026-12-14-10` to `-14`): memo 2 B keeps its decided size (about $10.5B a year, +0.6 points); no Pell living allowance for now; no new price condition on Pell; the 180-day right to sue kept; no sizing or phasing choice taken, so the decided rows stand at about 99.5% of GDP in FY2056.

## For the board

- The settlement's education fund text (`dossiers/foundations/fair-financing/2-settlement.md`, part 9: "$46B in FY2040") is stale; booked is about $412B in FY2040 and $2.8T in FY2056. No hidden cost (`7-validation.md`, part 1).
- Seams for other owners (`5-delivery.md`, part 8): health (school-based IEP services paid by the single plan), care (early-learning offices move FY2035), work (LAB-8 and WIOA title I move FY2032), democratic renewal (CAP-10 written here; `4-specification.md:420` there still says nothing is specified; the organic act rides CAP-8), AI-1, DEM-16.
- Four risks proposed for the whole-plan register (`8-change-our-minds.md`): IDEA's cost follows per-pupil spending; memo 2 B's size; community college take-up and cost; the department's delivery.
- EDU-1B, EDU-4B, EDU-4C (its paraprofessional half) and EDU-4D are replaced by Espen's answers but stay status `decided` in `agenda/agenda.csv`: the registry checker (`models/registry/check.py`, the legacy-marks rule) requires any row its legacy domain file marks "decided" to be `decided` or `chosen`, so `alternative` fails the checks. Their notes say "Replaced", but the public site's adopted-items count still includes them. Allowing `alternative` when a `DEC-` entry replaces a legacy choice is a checker change for the lead.
- The outcomes record has no education outcome (attainment, learning, completion); a question for the lead and Espen.
