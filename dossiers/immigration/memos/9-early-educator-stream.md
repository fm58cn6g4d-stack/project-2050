# Memo 9: A care-and-education visa stream for early educators

Role: decision memo for Espen, the immigration side of `DEC-2026-12-04-39` ("a care-and-education visa stream is added for early educators"; its size goes to this dossier). Written with the care dossier's part C (child care and pre-K, FAM-2 and FAM-2G). Status: **options for Espen, not decided; books nothing (`DEC-2026-12-04-27`).** The stream itself is decided; this memo sizes it and places it. Every cost is a quick estimate (`models/tools/goal_cost.py --estimate`), for the R07-R17 packages to book. Sources are named in plain text; bracketed tags point to `../evidence.json` or the care register. Where a point rests on judgment or a gap in the register, it says so.

## The question

- **The gap.** Child care and pre-K need about 570,000 more early-education workers; the field's best sustained growth is about 3 points a year above trend, and "every child offered a place" now aims at about 2037-38 on a bet that pay parity, pulled forward, lifts hiring to about 3.4-3.9 points (`DEC-2026-12-04-15`; `dossiers/foundations/delivery-capacity/findings.md`, part 3, FAM-2). The field had about 1.59 million child care workers and preschool teachers in 2025 (Bureau of Labor Statistics projections, 2026; `models/tools/delivery/parameters.csv`, SRC-3330).
- **What exists.** The care route (IMM-2.09) is for direct care occupations: home care, nursing homes, residential care. Its ceiling is 75,000 a year from 2030 (`DEC-2026-12-04-16`), sized to close most of home care's 2037 gap. Early educators are not direct care workers, so no route reaches them today.
- **Who works in the field now.** Immigrants are 30% of direct care workers (KFF, 2024) [EV-CAR-614]; their share among child care workers is not in either register (evidence still needed: a Migration Policy Institute or Center for the Study of Child Care Employment count).
- **The questions.** How many a year, and inside the care route's 75,000 or as its own number?

## What each size does

Each worker stays in early education for the three years before the green card (as IMM-2.09); how many stay after is not known, so the "by 2037" counts are an upper bound.

| Size | Workers by 2037 (arrivals from 2030) | Share of the 570,000 | Added growth a year on a 1.59 million field |
| --- | ---: | ---: | ---: |
| 10,000 a year | up to 80,000 | about 14% | about 0.6 point |
| 25,000 a year | up to 200,000 | about 35% | about 1.6 points |
| 40,000 a year | up to 320,000 | about 56% | about 2.5 points |

(Project arithmetic. The added growth is set against the 0.4-0.9 point the 2037-38 date needs above the central 3.0; `findings.md`, part 3.)

## The options

**A. 10,000 a year inside the care route's 75,000.**
- *What it is:* early educators become an eligible occupation in IMM-2.09; the Labor Department's yearly count (IMM-2.11) sets how the 75,000 splits.
- *What it does:* no new number. Every early educator admitted is a home care worker not admitted, and home care's 2037 gap is the reason the route rose to 75,000.
- *Quick estimate:* no added cost; the route's total is unchanged.
- *Burden:* none new; one more occupation on the Labor Department's count.

**B. 25,000 a year, its own number, from 2030 (recommended).**
- *What it is:* a care-and-education stream beside the care route, on the same terms (IMM-2.09, 2.11, 2.12): portable between early-education employers, a green card after three years, a yearly number from the Labor Department's count of FAM-2's hiring needs up to a 25,000 ceiling, and the same review trigger.
- *Wage floor:* pay on FAM-2G.01's published scale for the role and credential, which is HLT-10.01's floor from 2030-31 and parity with elementary teachers at the end of the scale. The employer attests to the wage and the job, as on every route (IMM-2.12), and Wage and Hour enforces the attestation (IMM-4.16). A state's payment record (FAM-2.04) shows what the provider was funded, not what it paid the worker, so it is a cross-check for enforcement, not the proof. The attestation is one short form with the petition, which a small home-based provider can file.
- *Credentials:* as for anyone else in the field: supported, not mandated (FAM-2G.02). Foreign credentials are recognized through the Office of New Americans (IMM-6.04).
- *What it does:* up to about 200,000 workers by 2037, roughly the added growth the 2037-38 date bets on, without drawing from home care.
- *Quick estimate:* health coverage for the added lawful residents on the single plan's path at two-thirds of its average newly covered person (`DEC-2026-11-13-05`), about 1.5 people a worker (the worker, spouses and children, as IMM-2.09 admits them; judgment, range 1.2-1.8), less about $3,000 a worker of on-budget tax in 2026 dollars: about $1.7 billion in FY2035, $4.3 billion in FY2040, about $16 billion over FY2030-39 (same basis as the care visa's rise to 75,000). Entered in steps, as the care visa's rise was (`goal_cost.py --estimate yearly:2031:0.002 --estimate yearly:2034:0.002 --estimate yearly:2038:0.004`):

> **Cost to the goals** (quick estimate, not a model run): 0.002% of GDP cost every year from FY2031 (about $1B that year); 0.002% of GDP cost every year from FY2034 (about $1B that year); 0.004% of GDP cost every year from FY2038 (about $2B that year). About +0.2 points of FY2056 debt (113.5% → about 113.7%); gap to under 100%: about 13.7 points. FY2040 debt about +0.0 points. Household tests: not estimated here.

  **Booked** (R07-R17 stage 2, batch 5, on `DEC-2026-12-05-23`): with the care visa's rise, as IMM-1's `care-streams` component on the model (`immigration_model.care_streams`, MOD-immigration 0.3.0); this stream is about $15 billion over FY2030-39 and $4.2 billion in FY2040, close to the estimate above (`6-cost.md`, part 1).

  The estimate leaves out the child benefit and other universal programs for workers' children (small next to health, judgment), and CBO's net-positive fiscal effect of added workers that memo 3's line counts (which would lower it).
- *Burden:* on employers, the route's one wage-and-job attestation (IMM-2.12); on the Labor Department, one more count in the yearly publication; on USCIS, about 25,000 petitions a year in a route designed to need no new petition for a job change.

**C. 40,000 a year, its own number.**
- *What it does:* up to about 320,000 by 2037, which would make the 2037-38 date likely even if pay parity lifts hiring less than hoped; it could support an earlier date.
- *Quick estimate:* about $2.7 billion in FY2035 and $6.9 billion in FY2040, about $26 billion over FY2030-39 (`--estimate yearly:2031:0.003 --estimate yearly:2034:0.003 --estimate yearly:2038:0.007`):

> **Cost to the goals** (quick estimate, not a model run): 0.003% of GDP cost every year from FY2031 (about $1B that year); 0.003% of GDP cost every year from FY2034 (about $1B that year); 0.007% of GDP cost every year from FY2038 (about $4B that year). About +0.3 points of FY2056 debt (113.5% → about 113.8%); gap to under 100%: about 13.8 points. FY2040 debt about +0.1 points. Household tests: not estimated here.

- *Risk:* the larger the stream, the more it competes with the pay-parity bet for the same openings, and the more the field's growth rests on immigration numbers Congress sets each year.
- *Burden:* as B, at a larger scale.

(For comparison, a 10,000 stream as its own number would cost about $0.7 billion in FY2035 and $1.7 billion in FY2040: **Cost to the goals** (quick estimate, not a model run): 0.003% of GDP cost every year from FY2035 (about $1B that year). About +0.1 points of FY2056 debt (113.5% → about 113.6%); gap to under 100%: about 13.6 points. FY2040 debt about +0.0 points. Household tests: not estimated here.)

## Consequences at a glance

| | A. 10,000 inside the care route | **B. 25,000, its own number** | C. 40,000, its own number |
| --- | --- | --- | --- |
| Early educators by 2037 | up to 80,000 | up to 200,000 | up to 320,000 |
| Effect on home care's route | Takes from it | None | None |
| Support for the 2037-38 date | Small | About what the date bets on | More than the date needs |
| FY2040, quick estimate | none added | about $4.3 billion | about $6.9 billion |

## Recommendation: B

- **It leaves home care's numbers whole.** The care route rose to 75,000 for home care's 2037 gap (`DEC-2026-12-04-16`); sharing it (A) reopens that gap.
- **It is sized to the bet already made.** The 2037-38 date needs about 0.4-0.9 point a year more growth than the field's central pace; 25,000 a year gives about 1.6 points while arrivals last, enough with a margin for workers who leave after the green card (judgment).
- **It uses the route's existing wage rule.** The employer's attestation (IMM-2.12), enforced by Wage and Hour (IMM-4.16) and cross-checked against the state's provider payments (FAM-2.04), adds one form and no new system (`DEC-2026-11-09-13`).

**What would change this:** pay parity lifting hiring faster than 3.9 points a year (A or a smaller B), or a count of immigrants in child care far below direct care's 30% (fewer people abroad in the trade; recruitment would then need more training help).

## Evidence still needed

- Immigrants' share of child care workers and preschool teachers (MPI, or the Center for the Study of Child Care Employment).
- How long care-route workers stay in their field after the green card (no program has run long enough; study it in implementation).

## Questions for you

1. A, B (recommended) or C?
