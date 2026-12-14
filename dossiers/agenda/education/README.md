# Dossier: education (wave two)

Role: the education dossier: K-12 formula funding, special education, school meals, teachers and school staff, paying for college, the Education Department and students' rights, the federal scholarship tax credit, AI in schools and student data, and education research (`charter/PLAN.md` section 6, stage I). Status: **sections 1-9 drafted; Espen decided the memo batch on December 14, 2026 (`DEC-2026-12-14-01` to `-09`), and stage I step I-2 wrote sections 4-9 on those answers.** Level: **L2** for the EDU rows Espen decided (`agenda/agenda.csv`); the L2 milestone review comes next, then booking. Stage I takes the dossier to L3, with priority pieces at L4.

**Not here:** child care and pre-K (care part C), Head Start (restored or folded in, `DEC-2026-12-01-18`), civic education (DEM-16), job training and apprenticeships (the work flagship).

**Agenda items:** EDU-1 to EDU-10 and their options (`agenda/agenda.csv`, `home_dossier` = `agenda/education`).

**Sources built on:** `legacy/domains/domain-education.md` (SRC-0018) and `legacy/sources/education-transforming-education-act-analysis-and-trust-fund.md` (SRC-0107), as evidence, not defaults (`DEC-2026-11-13-15`); their figures are restated as grade D entries EV-EDU-300 to 313. The booked education fund is `models/data/recovery-budget.json` (`education_components`) and `models/tools/recovery-budget/assumptions.json`; EDU-5 and EDU-7 are ledger rows (`models/data/inputs/ledger-bills.csv`, `fiscal-years.csv`).

| Section | Status |
| --- | --- |
| 1. The problem | Draft: `1-problem.md`. Who pays for schools; Title I's targeting; IDEA's 10.9% share; restraint and corporal punishment; test scores and absence; meals; teacher pay (contested) and vacancies; college prices, the Pell shortfall, debt and default, the 2025 law; the scholarship credit; the Department since 2025; the baseline in 2029 |
| 2. What works | Draft: `2-what-works.md`. School money; fungibility; meals and Summer EBT; teacher pay and residencies; counselors; grant aid and price capture; income-driven repayment; vouchers (both views); behavior support; research capacity |
| 3. Design choices | Decided: `3-design.md`. Six memos in `memos/` and twelve points, answered December 14 (`DEC-2026-12-14-01` to `-09`) |
| 4. Specification | Draft: `4-specification.md`, `provisions.json` (31 provisions, EDU-1.01 to EDU-10.04), with the consistency table |
| 5. Delivery | Draft: `5-delivery.md`. Who runs what; the successor department step by step; timeline; remedies; seams with other dossiers |
| 6. Cost | Draft: `6-cost.md`. Each row's quick estimate; about +2.9 points of FY2056 debt (96.6% → about 99.5%), 2.9 of the 3.4 points of room; the credit against a Pell living allowance; toward IDEA's 40% |
| 7. Validation | Draft: `7-validation.md`. The fund's reserve checked against the settlement; benchmarks; objections |
| 8. What would change our minds | Draft: `8-change-our-minds.md` |
| 9. Public case | Draft: `9-public-case.md` |

**Evidence register:** `evidence.json`: EV-EDU-001 to 099 (K-12, staff, meals, the Department), 100 to 199 (higher education, loans, the scholarship credit), 200 to 299 (research on what works), 300 to 399 (project and legacy estimates). Source IDs SRC-6400 to 6599 are reserved for this dossier (`library/reserved-blocks.csv`).

Evidence IDs added in step I-2: EV-EDU-050 to 059 (teacher counts), 060 to 069 (the department), 070 to 079 (IDEA), 150 to 159 (Pell), 160 to 169 (Workforce Pell); sources SRC-6540 to 6589 inside the reserved block.

## Open questions for Espen

1. **Memo 2 B's size.** At NCES's counts the decided supplement reaches about 2.25 million teachers, not 1 million, so it costs about $10.5B a year (+0.6 points) rather than $6B (+0.3). Keep it as decided, or size it down (`6-cost.md`, parts 3 and 7)?
2. **The Pell living allowance** (memo 3 part 2 (c)): as well as the $500 credit (about +0.3 more, to about 99.8%), instead of it, or not (`6-cost.md`, part 5)?
3. **Point 8's other half:** no new price condition on Pell (EDU-5D not taken), not part of Espen's answer; open.
4. **The 180-day right to sue** (EDU-6.04 item 5): a design choice beyond memo 4's text; keep, narrow or drop (`4-specification.md`, "Open for Espen").
5. **The room.** The decided rows use about 2.9 of the 3.4 points; sizing and phasing choices if Espen wants room back are in `6-cost.md`, part 7.

## For the board

- The settlement's education fund text (`dossiers/foundations/fair-financing/2-settlement.md`, part 9: "$46B in FY2040") is stale; booked is about $412B in FY2040 and $2.8T in FY2056. No hidden cost (`7-validation.md`, part 1).
- Seams for other owners (`5-delivery.md`, part 8): health (school-based IEP services paid by the single plan), care (early-learning offices move FY2035), work (LAB-8 and WIOA title I move FY2032), democratic renewal (CAP-10 written here; `4-specification.md:420` there still says nothing is specified; the organic act rides CAP-8), AI-1, DEM-16.
- Four risks proposed for the whole-plan register (`8-change-our-minds.md`): IDEA's cost follows per-pupil spending; memo 2 B's size; community college take-up and cost; the department's delivery.
- EDU-1B, EDU-4B, EDU-4C (its paraprofessional half) and EDU-4D are replaced by Espen's answers but stay status `decided` in `agenda/agenda.csv`: the registry checker (`models/registry/check.py`, the legacy-marks rule) requires any row its legacy domain file marks "decided" to be `decided` or `chosen`, so `alternative` fails the checks. Their notes say "Replaced", but the public site's adopted-items count still includes them. Allowing `alternative` when a `DEC-` entry replaces a legacy choice is a checker change for the lead.
- The outcomes record has no education outcome (attainment, learning, completion); a question for the lead and Espen.
