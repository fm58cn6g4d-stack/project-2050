# Memo 2: Teachers and school staff: what the federal money buys

Role: decision memo for Espen, fork 2 of the education design (`../3-design.md`). Status: **decided December 14, 2026: B** (`DEC-2026-12-14-02`); provisions EDU-4.01 to 4.03. Its eligible group is about 2.25 million teachers, not the 1 million below, so B costs about $10.5B a year, not $6B (`../6-cost.md`, part 3). **Text below as sent** (`README.md`). Sources are named in plain text; bracketed tags point to the evidence register (`../evidence.json`). Booked figures come from the budget model's education fund (`models/data/recovery-budget.json`, `education_components`, case `mixed`), nominal dollars by federal fiscal year. Option costs are this project's estimates, not official scores.

**This memo designs the staffing money Espen held "until designed" in the P4 trims** (`DEC-2026-12-06-02`, row 10): the teacher pay floor and the paraprofessional and school mental-health grants (EDU-4B, EDU-4C), with the teacher pipeline (EDU-4A) and the one-year bridge credit (EDU-4D).

## What is booked now, and why it needs a decision

| $B, nominal | FY2030 | FY2031 | FY2032 | FY2033 | FY2036 | FY2040 |
| --- | --- | --- | --- | --- | --- | --- |
| Teacher pay grants (EDU-4B, with the bridge credit 4D) | 3.0 | 5.3 | 9.5 | 0 | 0 | 0 |
| Paraprofessional and mental-health staff (EDU-4C) | 8.0 | 8.3 | 8.7 | 0 | 0 | 0 |
| Pipeline: residencies, apprenticeships, Grow Your Own (EDU-4A) | 5.0 | 5.0 | 5.0 | 5.0 | 2.0 | 2.0 |

The hold took effect from FY2033, the P4 memo's pricing year, so the booked path pays $42.8 billion of staffing grants over FY2030-32 and then stops. A grant that raises pay for three years and then ends is the worst shape: districts would have to cut pay or staff in 2033. So the choice is what, if anything, replaces it. Before the hold, the fund's full scope paid about $26 billion in FY2033 and $16 billion a year by FY2040 for the floor and the staff grants (`models/tools/recovery-budget/assumptions.json`, `teacher` and `para_mental` anchors).

## What the evidence says, in five lines

1. Teachers' average pay fell in real terms from $72,050 in 2009-10 to $66,397 in 2021-22 (NCES, 2023) [EV-EDU-028]; starting pay averaged $48,112 in 2024-25 (NEA, 2026) [EV-EDU-030]. Whether teachers earn less than similar graduates is contested: 25.2% less on the Economic Policy Institute's reading [EV-EDU-031], less only in high schools once hours are counted (West, 2014) [EV-EDU-032].
2. In October 2024, 35% of public schools had a teaching vacancy, most in special education and other shortage fields (NCES School Pulse Panel, 2024) [EV-EDU-035]; about 8% of teachers leave the profession each year (NCES) [EV-EDU-034].
3. Targeted pay cuts turnover where it is paid: North Carolina's $1,800 bonus by 12% (Clotfelter and others, 2008) [EV-EDU-210]; Florida's loan forgiveness by about 9-10% (Feng and Sass, 2018) [EV-EDU-211]. No large U.S. study estimates what an across-the-board floor buys.
4. Residencies keep teachers longer in the districts that train them (Papay and others, Boston Teacher Residency, 2012) [EV-EDU-215].
5. There is one school counselor per 372 students against a recommended 250 (ASCA, 2025) [EV-EDU-037]; counselors reduce misbehavior and raise attainment (Carrell and Hoekstra, 2014; Mulhern, 2023) [EV-EDU-216] [EV-EDU-218].

## The options

**A. Pipeline only.**
- *What it is:* keep the pipeline as booked (residencies, registered teaching apprenticeships through the work flagship's LAB-8, Grow Your Own, aimed at special education, bilingual and early-childhood teaching); end the FY2030-32 staffing grants.
- *Cost:* saves $42.8 billion over FY2030-32 against the booking.
- *Risk:* pay is the main reason teachers leave high-poverty schools; preparation slots are not the binding constraint outside a few fields (legacy education session, 2026) [EV-EDU-306].

**B. Pay where it is hardest to staff, and school mental-health staff (recommended).**
- *What it is:* from school year 2030-31, a federal supplement of about $5,000 a year, indexed, for every teacher and certified specialist in a Title I school with 75% or more low-income students, in a rural district, or in a shortage field the state names (special education, bilingual education, science and math); paid through the district on the Title I formula's records, with no application beyond the district's roster. Plus formula grants for school counselors, psychologists and social workers in high-poverty districts, about $1 billion a year, with training. The pipeline stays as booked.
- *Cost:* about $6 billion a year from FY2031 (project estimate: about 1 million eligible staff at $5,000, plus $1 billion), rising with wages; against the booking, about $31 billion less over FY2030-32 and about $6-8 billion a year more from FY2033.
- *Why:* it pays the people the shortages are about, on evidence that targeted pay works; it is permanent, so districts can build salary schedules on it.
- *Burden:* one roster report a year that districts already keep; no individual application.

**C. The legacy design: a $60,000 floor through declining grants, plus paraprofessional and mental-health staff.**
- *What it is:* the American Teacher Act's $60,000 minimum salary, indexed, paid by federal grants covering the gap that decline by design, at least 85% passed to districts, priority to Title I and rural, with a state sustainability plan; paraprofessional raises on the Title I formula; school mental-health staff grants (EDU-4B, 4C, 4D as the fund's full scope had them).
- *Cost:* about $26 billion in FY2033 falling to about $16 billion a year by FY2040, against zero booked (the fund's full scope, row 10's $16 billion in FY2040).
- *Risk:* the floor raises pay mostly in low-pay states, for every teacher there whatever the shortage; the declining grants leave states holding the cost, and a state that does not take it over cuts pay later.

**D. A permanent federal floor, as the bill writes it.**
- *What it is:* the $60,000 floor at "such sums", with no decline: the federal government pays the gap indefinitely.
- *Cost:* about $12-20 billion a year (legacy education session, 2026) [EV-EDU-302], permanent.
- *Risk:* it pays states to keep low salary schedules; no evidence it moves shortages more than B.

**Cost to the goals** (quick estimates against the booking; marked as estimates until booked):
- A: $11B saving once in FY2030; $14B in FY2031; $18B in FY2032. About −0.1 points of FY2056 debt (96.6% → about 96.5%); FY2040 debt about −0.1 points.
- B: $11B, $8B and $12B saved once in FY2030-32; 0.016% of GDP every year from FY2033 (about $7B that year). About +0.3 points of FY2056 debt (96.6% → about 97.0%); gap to under 100%: about −3.0 points. FY2040 debt about +0.0 points.
- C: 0.03% of GDP every year from FY2033 (about $13B that year), plus $14B, $9B and $5B once in FY2033-35. About +0.9 points of FY2056 debt (96.6% → about 97.5%); gap to under 100%: about −2.5 points. FY2040 debt about +0.3 points.
- D: 0.04% of GDP every year from FY2033 (about $17B that year). About +1.0 points of FY2056 debt (96.6% → about 97.7%); gap to under 100%: about −2.3 points. FY2040 debt about +0.3 points.

Household tests: not estimated here; the pay goes to school staff as wages, which the household model does not yet carry for this line.

## Recommendation

**B.** It spends less than the full scope's floor and staff grants (about $6-8 billion a year against $16 billion), aims it where the evidence says pay moves teachers, and does not end in 2033. The floor (C, D) has the louder headline but would pay many teachers in schools that are not short of staff.

**If Espen wants no added cost,** A is the choice: it keeps the pipeline and saves the three-year grants; B costs about 0.3 points of FY2056 debt.

**What would change this:** evidence from the first years that the supplement does not cut turnover in eligible schools (the evaluation in memo 6); a state that asks to fold the supplement into its own salary schedule with the same targeting (allowed, point 5's maintenance of effort applies).

## Question for you

**Memo 2.** For teachers and school staff: A, the pipeline only; B, pay where it is hardest to staff, plus mental-health staff (recommended); C, the legacy $60,000 floor through declining grants; or D, a permanent federal floor?
