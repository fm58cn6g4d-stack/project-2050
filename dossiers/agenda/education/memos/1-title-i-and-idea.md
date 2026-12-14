# Memo 1: Title I and special education: how much, and where

Role: decision memo for Espen, fork 1 of the education design (`../3-design.md`). Status: **decided December 14, 2026: A, with a direction to seek cost-effective ways to IDEA's 40% share** (`DEC-2026-12-14-01`); written as provisions EDU-1.01 and EDU-2.01 to 2.03 (`../4-specification.md`). **Text below as sent** (`README.md`). Sources are named in plain text; bracketed tags point to the evidence register (`../evidence.json`). Booked figures come from the budget model's education fund (`models/data/recovery-budget.json`, `education_components`, case `mixed`), nominal dollars by federal fiscal year. Shares of special-education cost are this project's arithmetic, not an official estimate.

**This memo decides the plan's promise to schools on the two big federal formulas:** Title I, which sends money to schools with many children from low-income families, and IDEA Part B, which helps pay for special education.

## What is already settled

- Both formulas are paid from the education fund (EDU-9B), whose contribution is 1.65 points with the general fund's 30% share and its bridge grant through FY2035 (`DEC-2026-11-20-11`, `DEC-2026-12-01-03`). The rate is held at 1.65, so any change in this memo moves debt in full (`DEC-2026-12-06-04`).
- In the P4 trims Espen chose to hold both formulas, from FY2033, to "the agenda's original increase" instead of the fund's larger one, dropping about $23.2 billion for IDEA and $5.5 billion for Title I in FY2040 (`DEC-2026-12-06-02`, row 9). That is what is booked now. Options B and C below would reverse that choice, so they are **commitments** on Espen's sheet, not consent items.

## The question

The fund pays for today's Title I and IDEA grants and adds to them. As booked:

| | FY2030 | FY2033 | FY2036 | FY2040 |
| --- | --- | --- | --- | --- |
| Title I, total paid by the fund ($B) | 30.0 | 30.9 | 34.0 | 38.5 |
| of which current law ($B) | 20.7 | 22.7 | 24.8 | 27.9 |
| IDEA Part B, total ($B) | 21.0 | 43.2 | 47.9 | 54.8 |
| of which current law ($B) | 16.0 | 17.5 | 19.1 | 21.5 |
| IDEA's share of average per-pupil spending (project arithmetic) | about 14% | about 27% | about 27% | about 28% |

IDEA's share: FY2024's $14.2 billion covered about 10.9% of average per-pupil spending (CRS, 2026) [EV-EDU-010], as the legacy work had it [EV-EDU-300]; growing that base 2.5% a year, the midpoint of the legacy session's 2-3% (legacy education session, 2026) [EV-EDU-301], gives the shares above. The law authorizes up to 40% (CRS, 2026) [EV-EDU-010].

Two things in the booked path need fixing whatever Espen picks: Title I dips by about $1.7 billion in FY2033, when the P4 hold takes effect (from $32.6 billion in FY2032 to $30.9 billion); and IDEA's money is booked without the law that makes it arrive (the "hereby appropriated" language, below).

So the question: **keep the booked amounts and decide how they are delivered, or spend more to keep IDEA's 40% promise?**

## The options

**A. The booked amounts, delivered as a promise districts can plan on (recommended).**
- *Title I:* a mandatory amount from the fund, rising from about $30 billion in FY2030 to about $38.5 billion in FY2040, paid through the two Title I formulas that target poverty most (Targeted Grants and the Education Finance Incentive Grants), never below the prior year in dollars (which removes the FY2033 dip). Title I above this stays in annual appropriations, as today.
- *IDEA:* written as "hereby appropriated", like the IDEA Full Funding Act, on a stated path: about 21% of average per-pupil spending in FY2032, about 27% from FY2033 and about 28% by FY2040. The statute states the share, so the money follows actual costs; the booked amounts assume costs grow 2.5% a year, and faster growth would cost more (the risk is in "What would change this").
- *Conditions on the new IDEA money:* the restraint and seclusion rules in section 3, point 3, on the increase only, so a state that declines keeps its current grant (the *NFIB* line).
- *Cost:* as booked, plus about $2.4 billion once to remove the FY2033-34 dip.
- *For whom:* every district with low-income children or students with disabilities; nearly all of them.

**B. Keep IDEA's 40% promise; Title I as booked.**
- IDEA reaches 40% of average per-pupil spending by about FY2036, as the fund's full scope had it; Title I as in A.
- *Cost:* about $18 billion more in FY2036 and $23.2 billion in FY2040 than booked.
- *Why one would:* it keeps a promise Congress has broken for fifty years, and special-education costs fall on every district.

**C. The fund's full scope: IDEA at 40% and Title I's $30 billion floor rising with it.**
- *Cost:* about $28.7 billion more than booked in FY2040 (IDEA $23.2 billion, Title I $5.5 billion), from FY2033.

**D. The same money, moved toward IDEA.**
- Title I's increase above current law ($10.7 billion in FY2040) goes to IDEA instead, raising its share to about 34%; Title I stays at current law.
- *Cost:* as booked.
- *Why one would:* IDEA relieves a cost the federal government imposes; Title I's formulas spread money thinly, Basic Grants not targeted at all on CRS's reading of FY2016 data (CRS, 2018) [EV-EDU-007].
- *Why not:* it gives up the part of the money aimed at poverty, where sustained school spending does most (Jackson, Johnson and Persico, Quarterly Journal of Economics, 2016) [EV-EDU-200].

**Cost to the goals** (quick estimates, `models/tools/goal_cost.py --estimate`; marked as estimates until booked):
- A: $2B cost once in FY2033 and $1B in FY2034 (the $1.7B and $0.7B that remove the dip). About +0.0 points of FY2056 debt (96.6% → about 96.6%). FY2040 debt about +0.0 points.
- B: a rising cost, the fund's full-scope IDEA path (`models/tools/recovery-budget/assumptions.json`) less the booked path: about 0.011% of GDP in FY2034 ($5B), 0.039% in FY2036, 0.043% in FY2040 and 0.052% by FY2056, entered as stacked yearly terms. About +1.1 points of FY2056 debt (96.6% → about 97.7%); gap to under 100%: about −2.3 points. FY2040 debt about +0.2 points.
- C: rising the same way, about 0.007% of GDP in FY2033 ($3B), 0.048% in FY2036, 0.053% in FY2040 and 0.071% by FY2056. About +1.4 points of FY2056 debt (96.6% → about 98.0%); gap to under 100%: about −2.0 points. FY2040 debt about +0.3 points.
- D: none (same money).
Household tests: not estimated here; school money is a service, which A2 does not count.

## Recommendation

**A.** It keeps Espen's P4 choice, fixes the two flaws in the booked path, and turns the money into a promise in law. The debt goal has 3.4 points of room and the 95% aim is missed by 1.6 points (`charter/PROGRESS.md`), so B and C would spend about a third of the room on one line. **If later revenue or savings free room, B is the first claim** in this dossier: the 40% promise is the clearest broken federal commitment in education.

**What would change this:** a CBO baseline showing per-pupil spending growing faster than 2.5% a year (the share falls below 28%); evidence in the first years that districts use the new IDEA money to replace their own (maintenance of effort, point 5, is the check).

## Question for you

**Memo 1.** For Title I and special education: A, the booked amounts as a mandatory promise (recommended); B, IDEA to 40% (about +1.1 points of FY2056 debt); C, the full scope (about +1.4 points); or D, the same money moved toward IDEA?
