# FY2029: increases to existing programs after the CR

Role: R22 step 4. It prices options for raising existing programs in the full-year FY2029 appropriation that replaces the CR in early 2029, account by account, for [memo G32](../memos/G32-fy2029-appropriations.md). Status: **option D booked as a placeholder** (`DEC-2026-12-01-04`; row APP-29), to be revisited with the R24 engine. No program-level allocation is adopted; the figures below are as drafted, on the plan before the booking. Nominal $B; "debt" means debt held by the public. Figures come from `models/bookings/fy2029_appropriations.py` on the booked plan (with #529's HLT-1E).

## How the options are counted

- **Baseline first.** CBO's February 2026 baseline (`models/data/cbo/budget_spending_detail_annual_fy_2026-02.csv`) already assumes a full-year FY2029 appropriation for every discretionary account, at its projected level. The CR that runs into early 2029 pays part of that same year. So a full-year bill at the baseline level adds nothing to the booked plan, and **only the amount above the baseline is new** (`federal-budget-integration.md`, "Spending and funding coverage"). CR cash is part of the full year, never added on top.
- **Source lines** are keyed by CBO's `(date, tin, disc_or_mand, category)`. Without `category`, that key has 99 duplicates (`federal-budget-sources.md`); with it, none. The script checks this.
- **Increases are percentages of each account's own FY2029 baseline.** The percentages are sizing choices, not sourced need estimates.
- **Timing.** The central case enacts the bill in April 2029 (after the CR), so six months of FY2029 remain. The part of the first-year spending that can't happen in FY2029 moves to FY2030, as `fy2029_cash.appropriations` does. February is the comparison.
- **Spend-out.** Salaries and per-household payments (delivery and housing) spend 80% in the first year, 17% in the second and 3% in the third; this is an assumption, not a CBO profile. Grants (health, families) follow the repository's CBO-scaled nondefense profile (`spendout-discretionary-cbo.csv`: 25%, 36%, 30%, 10%).
- **One year, or continued.** The central case is one year of increased budget authority (BA). "Continued" renews the same percentage over the baseline through FY2038, R1's ten-year window, as a sensitivity. It overlaps flagship spending from FY2030 (below), so it is an upper reading, not a plan.
- **Defense** stays at CBO's February 2026 path, as G10.2 B decided (`DEC-2026-11-24-02`). No increase is priced.

## The accounts

FY2029 baseline BA in CBO's file, $B. All are discretionary, CBO category Nondefense. FY2029 nondefense discretionary BA is $924.9B in total ($903.5B in FY2028, $866.8B in FY2026).

| Group | Accounts (CBO tin) | FY2029 baseline BA |
| --- | --- | ---: |
| **Benefit delivery and administration** | SSA: SSI administration (028-0406) 4.97; administrative expenses from the OASI (028-8006) 4.21 and DI (028-8007) 2.92 trust funds. IRS: Taxpayer Services (020-0912) 3.10; Technology and Operations Support (020-0919) 4.44. CMS: program management from the HI (075-8005) 3.48 and SMI (075-8004) 4.71 trust funds. DOL: state UI and employment service administration (016-8042, subfunctions 603 and 504) 3.40 and 1.23. USDA: nutrition programs administration (012-3508) 0.18 | **32.6** |
| **Housing assistance** | HUD: tenant-based rental assistance (086-0302) 38.56; project-based rental assistance (086-0303) 18.11; public housing fund (086-0481) 9.37; homeless assistance grants (086-0192) 4.33; housing for the elderly (086-0320) 0.96; for persons with disabilities (086-0237) 0.28. USDA rural rental assistance (012-0137) 1.88 | **73.5** |
| **Health access** | HRSA (075-0350, subfunctions 551 and 552) 7.19 and 1.38; Indian Health Service (075-0390) 5.50; SAMHSA (075-1362) 7.73 | **21.8** |
| **Families** | WIC (012-3510) 8.77; LIHEAP (075-1502) 4.41; child care block grant (075-1515) 9.35; children and families services, mainly Head Start (075-1536) 15.82 | **38.3** |

## The whole federal budget

April enactment, one year of added BA. Overall federal deficit and debt, interest included, on top of the booked plan:

| Option | Added FY2029 BA | Outlays FY2029 / FY2030 / FY2031 | Deficit FY2029 | FY2030 | FY2040 | FY2056 | Debt FY2029 | FY2030 | FY2040 | FY2056, % GDP |
| --- | ---: | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Booked plan | | | 2,180.5 | 2,028.5 | 2,226.4 | 3,504.1 | 107.60 | 108.99 | 115.05 | 110.83 |
| A. Full-year bill at the baseline | 0 | 0 / 0 / 0 | 2,180.5 | 2,028.5 | 2,226.4 | 3,504.1 | 107.60 | 108.99 | 115.05 | 110.83 |
| B. Delivery +15% | 4.9 | 2.0 / 2.8 / 0.1 | 2,182.5 | 2,031.4 | 2,226.7 | 3,504.7 | 107.60 | 109.00 | 115.06 | 110.85 |
| C. B, plus housing and health access +10% | 14.4 | 5.2 / 8.0 / 1.0 | 2,185.8 | 2,036.9 | 2,227.3 | 3,505.8 | 107.61 | 109.02 | 115.09 | 110.88 |
| D. C, plus families +10% | 18.3 | 5.6 / 9.9 / 2.2 | 2,186.2 | 2,038.8 | 2,227.5 | 3,506.2 | 107.61 | 109.03 | 115.10 | 110.89 |

- **February enactment** moves cash earlier: C pays $6.9B in FY2029 and $6.3B in FY2030 instead of $5.2B and $8.0B. Totals are the same.
- **Continued through FY2038** (the same percentage over the baseline every year): total outlays $55.7B (B), $160.1B (C) or $202.1B (D). As drafted, on the plan before R22's booking: FY2056 debt 110.98%, 111.25% or 111.35%; FY2040 deficit $2,229.4B, $2,236.0B or $2,239.8B. On the plan as booked now (with the one-year D as APP-29, netted out): FY2056 debt 111.21%, 111.48% or 111.58%; FY2040 deficit $2,232.1B, $2,238.7B or $2,242.5B (one-year D: 111.12% and $2,230.2B; no increase at all, A: 111.06% and $2,229.1B).
- **Scale.** Even D is about 2% of FY2029 nondefense discretionary BA. The generic $25/$50/$100B envelopes in [the cash estimates](fy2029-cash-estimates.md) are 1.4 to 5.5 times D. They remain a scale check, not program choices.

## Overlaps to net before booking

- **Benefit delivery and the capacity surge.** CAP-7S's surge (`capacity-funding.csv`, about $98B lifetime, available on R1's enactment) already funds agency build-out, and $5B of its cash is booked in FY2029. B's increase is base operations (field offices, phone lines, processing staff), not the surge's systems and one-time hiring. Before booking, each agency's hires must be counted once.
- **Housing.** The housing flagship's vouchers and production rows start in FY2030 (HOU-1 and later rows). A one-year FY2029 increase doesn't overlap them. Continued increases would: from FY2030, renewing extra vouchers belongs inside the flagship's rows, not on top of them.
- **Health access.** Care keeps health centers and residency slots inside HLT-4 from FY2030 (`dossiers/care/6bcd-cost.md`). Same rule: FY2029 only, then inside HLT-4.
- **Families.** The child care block grant is care parts B–D's (FAM-2) territory from FY2030 onward. Head Start's own grant stays outside the flagship by appropriation (FAM-2.07; `dossiers/care/6bcd-cost.md` books it nowhere), as WIC and LIHEAP have no flagship row: continuing any of the three would be a new commitment.
- **Trust-fund administration.** SSA's OASI/DI and CMS's HI/SMI administrative accounts are paid from the trust funds. A 15% increase adds about $1.1B of FY2029 authority drawn on Social Security's funds (off-budget) and $1.2B on Medicare's. The whole-budget figures already count it; the funds' own balances would show it once booked.
- **Not netted, because none is booked:** the child benefit's delivery lines (memo 8; `fy2029_cash.child_delivery`). If memo 8 is booked first, B's SSA and IRS increase is checked against them.

## Limits

- Percent increases on the baseline are a transparent sizing device. They are not a sourced estimate of what each agency needs. A program-by-program case (staffing, waiting lists, unserved households) comes with the FY2030 budget, through R24's account engine.
- The fast spend-out profile is an assumption; vouchers can lease up more slowly than 80% in a year. If they do, more cash moves to FY2030, and the totals stay the same.
- CBO's account baseline is the February 2026 vintage. A move to June 2026 is Espen's question (`federal-budget-sources.md`), and it would shift each base by a few percent.

## Reproduce

```
bash models/tools/run-all.sh        # once, for build/
python3 models/bookings/fy2029_appropriations.py [--json out.json]
```
