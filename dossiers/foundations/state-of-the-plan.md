# The plan on one screen

Role: where the plan stands today, for Espen (they/them): the whole budget, the debt goal, the household tests and the largest risks. Status: current; generated at every rebuild by `models/tools/state_of_plan.py`. Do not edit it. Questions waiting on Espen are on the board (`charter/PROGRESS.md`), which the lead keeps.

## The whole federal budget

- **Deficit:** $2,007B in FY2040, 3.7% of GDP (current law: 7.2%).
- **Debt held by the public:** 112.0% of GDP in FY2040 and 100.2% in FY2056 (current law: 180.2% in FY2056).
- The general fund's margin is a separate measure and not a surplus.

## The debt goal: under 100% of GDP in FY2056

- **Not met. The gap is 0.2 points.**
- **What would close it:** about 0.01% of GDP a year in savings or revenue from FY2035 (about $5B in FY2040), by the rules of thumb. Starting later takes more.
- **The aim:** under 95% (a 5-point margin, `DEC-2026-12-05-11`), 5.2 points from today's booked figure.
- **Where the package starts:** the decided but unbooked items and the estimation-bias audit's central corrections take FY2056 to about 121.8% before any package (as of December 5: `dossiers/foundations/fair-financing/notes/r07-r17-unbooked.md`; memo R07-R17-P4, "The whole federal budget first").
- **The debt account:** -10.04 points of FY2056 debt added since the opening figure and not yet offset, over 18 entries (`models/data/debt-account.csv`).

## The other tests

- **Social Security, 75 years:** passes (+0.24% of taxable payroll).
- **A2, the take-home headline:** 81.7% of workers in the bottom four fifths come out ahead.
- **B3:** met; 7.0% of working-age households without children in the bottom four fifths lose more than 3% of income (FY2030-39 average). The goal is no more than 10% by FY2035.
- **F2:** met; the thinnest result of any fifth below the top in any year is +$202 a year.

## The largest risks

What each would add to FY2056 debt if it happened and nothing replaced what was lost (`dossiers/foundations/risk/risk-register.md` has all of them):

| Risk | FY2056 debt, points | Backup | Standing |
| --- | ---: | --- | --- |
| The states' payment into the health plan and long-term care is struck down | +32.3 | None decided: the general fund pays by default (G27 A); the fallbacks (the base rate, a smaller plan, long-term care back in Medicaid, cuts to other grants) are named in states-payment-recheck.md part 4, and the opt-in redesign (DEC-2026-12-04-09) lowers the chance of a ruling; return-plan items: the reserve trims (DEC-2026-12-08-03), the first items a President's return plan under G20 B must consider if measured debt runs above the path; a plan Congress votes on, not a switch | named only |
| Interest rates run one point above CBO's path from FY2035 | +21.1 | The rate-shock watch: a projection, then a plan to Congress (5-budget-process.md 3.5); return-plan items: the reserve trims (DEC-2026-12-08-03), the first items a President's return plan under G20 B must consider if measured debt runs above the path; a plan Congress votes on, not a switch | named only |
| Revenue yields fall short together: the wage stack at the working elasticity and pre-2025 scores 10% low | +14.7 | Return-plan items: the reserve trims (DEC-2026-12-08-03), the first items a President's return plan under G20 B must consider if measured debt runs above the path; a plan Congress votes on, not a switch | named only |
| Long-term care use runs at Urban's estimate, above the booked cost (DEC-2026-12-05-18) | +14.5 | Return-plan items: the reserve trims (DEC-2026-12-08-03), the first items a President's return plan under G20 B must consider if measured debt runs above the path; a plan Congress votes on, not a switch. No revenue step is held in reserve: every step on G20 B's ladder is booked (DEC-2026-12-05-11, -14; settles DEC-2026-12-05-18's step left to stage 2) | named only |
| Health's budget cap (D2) misses: the national health budget's savings never arrive. From R07-R17 stage 2 batch 8 the plan pays hospitals 1.10 and physicians 1.025 times Medicare (DEC-2026-12-06-02, P4 rows 17 and 17h), so D2's growth cap runs from a lower level and is harder to achieve (memo R07-R17-P4, part 5 point 1) | +9.5 | The base rate steps up, by about 1.1 points to cover FY2040 (G13) | in the law |

- 2 of 14 risks have a backup that works without a new decision. 4 are not sized yet.
- 3 backups land on the health contribution's base rate, which is also the largest item in A2.

## Where to look next

- **What governs now:** `charter/rules-in-force.md`.
- **Try a change yourself:** the scenario app, `models/tools/budget/scenario-app/scenario-app.html`.
- **The whole budget year by year:** `dossiers/foundations/fair-financing/notes/whole-federal-budget.md`.
