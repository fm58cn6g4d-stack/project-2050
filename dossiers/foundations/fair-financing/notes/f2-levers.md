# F2's three levers, priced (A3)

Role: the pricing of F2's three levers that Espen chose from (Espen, December 2: "price the three options for A3 before i choose."). Status: **decided and frozen.** Espen, December 2: "go with 2 and 3 together for A3/F2" (`DEC-2026-12-02-05`); levers 2 and 3 are booked, and [household-distribution.md](household-distribution.md) and [whole-federal-budget.md](whole-federal-budget.md) carry the booked figures. This note is the pre-decision record: its figures are against the plan as booked before that decision (main at #557), and the script that wrote it (`models/bookings/f2_levers.py`, PR #557) is retired, since its counterfactuals patch the model the booking changed.

**F2** asks that every fifth below the top be ahead in every year from FY2030. On the booked plan Q4 is behind in FY2030 (−$570 a household), because contributions start before the benefits they pay for.

## Results to paste

| Lever | Overall deficit, FY2029-35 cumulative | Debt, % of GDP, FY2040 / FY2056 | Q4 in FY2030 | F2 met (every year FY2030-39)? |
| --- | --- | --- | --- | --- |
| Booked plan | (base) | 115.8 / 113.0 | −$570 | no |
| 1. Exclusion cap from 2031 | $0.0B | 115.8 / 113.0 | −$570 | no |
| 2. Carbon fee from 2031 | −$12.3B | 115.8 / 113.0 | −$400 | no |
| 3. Leave contributions from January 2031 | +$17.2B | 115.9 / 113.1 | −$16 | no |
| Levers 2 and 3 together | +$4.9B | 115.9 / 113.0 | +$154 | yes |

- No single lever meets F2. Lever 3 comes closest (Q4 at −$16 in FY2030); levers 2 and 3 together meet it.
- Lever 1 has nothing to delay: the exclusion cap (C19b) already starts in FY2031 and is not in the booked plan.
- Per dollar of Q4's FY2030 gap closed, lever 2 is cheapest for the budget: −$10.1B of deficit in FY2030 (the fee's receipts and the dividend and transition payments they fund move together, so only the fee's income and payroll tax offset, CX, changes the deficit). It closes +$170; Q1 gives up its FY2030 dividend and transition help net of the fee (−$71). Lever 3 closes the most (+$554) at +$53.1B of FY2030 deficit, about $9.6B for each $100 a Q4 household gains.

## The whole federal budget

The overall deficit's change from the booked plan, $B nominal, interest included (+ = a larger deficit), and public debt as a share of GDP:

| Lever | FY2029 | FY2030 | FY2031 | FY2032 | FY2033 | FY2034 | FY2035 | FY2029-35 | Debt FY2040 | Debt FY2056 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Booked plan, deficit $B | 2186.8 | 2094.2 | 1601.6 | 1858.8 | 2151.3 | 2010.6 | 2134.9 | 14038.1 | 115.8% | 113.0% |
| 1. Exclusion cap from 2031 | $0.0B | $0.0B | $0.0B | $0.0B | $0.0B | $0.0B | $0.0B | $0.0B | 115.85% | 113.03% |
| 2. Carbon fee from 2031 | $0.0B | −$10.1B | −$0.4B | −$0.4B | −$0.4B | −$0.4B | −$0.5B | −$12.3B | 115.82% | 113.00% |
| 3. Leave contributions from January 2031 | $0.0B | +$53.1B | +$11.3B | −$10.3B | −$11.3B | −$12.3B | −$13.3B | +$17.2B | 115.89% | 113.08% |
| Levers 2 and 3 together | $0.0B | +$43.0B | +$10.9B | −$10.7B | −$11.7B | −$12.7B | −$13.8B | +$4.9B | 115.86% | 113.05% |

The general fund (the agenda's general-fund margin, $B; + = room, − = short; a margin, not a surplus):

| Lever | FY2030 | FY2031 | FY2032 | FY2033 | FY2034 | FY2035 | FY2036 | FY2037 | FY2038 | FY2039 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Booked plan | -51.0 | 0.2 | -64.2 | -6.4 | 89.0 | -28.4 | -239.0 | -124.7 | -84.9 | -13.6 |
| 2. Carbon fee from 2031 | -41.1 | 0.2 | -64.2 | -6.4 | 89.0 | -28.4 | -239.0 | -124.7 | -84.9 | -13.6 |
| 3. Leave contributions from January 2031 | -43.6 | 1.4 | -66.0 | -8.3 | 87.0 | -30.4 | -239.0 | -124.7 | -84.9 | -13.6 |
| Levers 2 and 3 together | -33.6 | 1.4 | -66.0 | -8.3 | 87.0 | -30.4 | -239.0 | -124.7 | -84.9 | -13.6 |

Lever 1 is the booked plan in every line. Lever 2 moves it only through the fee's income and payroll tax offset (CX) in FY2030: the fee's receipts are matched to the dividend and transition payments they fund, and both move with the fee. Lever 3 moves the general fund only through the contribution's income-tax offset.

## The leave fund under lever 3

| FY | Rate, booked | Rate, lever 3 | Contributions, booked | Contributions, lever 3 | Benefits and administration | Reserve less loan, booked | Reserve less loan, lever 3 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 2030 | 0.60% | 0.60% | 59.7 | 0.0 | 3.0 | 56.7 | -3.1 |
| 2031 | 0.60% | 0.70% | 83.1 | 72.7 | 54.1 | 87.8 | 15.4 |
| 2032 | 0.70% | 0.80% | 101.3 | 115.7 | 109.3 | 83.1 | 22.3 |
| 2033 | 0.80% | 0.90% | 120.9 | 136.0 | 149.6 | 57.5 | 9.6 |
| 2034 | 0.90% | 1.00% | 142.0 | 157.8 | 164.5 | 37.3 | 3.2 |
| 2035 | 1.00% | 1.10% | 164.9 | 181.3 | 171.9 | 31.7 | 12.9 |
| 2036 | 1.10% | 1.10% | 188.2 | 188.2 | 178.4 | 43.0 | 23.3 |
| 2037 | 1.10% | 1.10% | 195.4 | 195.4 | 185.2 | 55.1 | 34.5 |
| 2038 | 1.10% | 1.10% | 202.8 | 202.8 | 192.2 | 68.1 | 46.7 |
| 2039 | 1.10% | 1.10% | 210.6 | 210.6 | 199.5 | 82.1 | 59.7 |

- With no contributions in FY2030 the fund borrows its start-up administration (−$3.1B at the end of FY2030) and repays it in FY2031.
- The step rule reacts to the thinner reserve: the rate steps up in 2031 rather than 2032 and reaches the 1.10% ceiling in 2035 (booked: 2036). Contributions are higher in FY2032-35, so the deficit is lower in those years.

## Households

F2, each fifth below the top, $ a household (D3, Q-G; the booked plan's rows re-timed):

| Lever | FY2030 Q1 | Q2 | Q3 | Q4 | FY2031 Q1 | Q2 | Q3 | Q4 | Lowest Q1-Q4, FY2032-39 | F2 (FY2030-39) |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Booked plan | +$8,114 | +$4,094 | +$2,077 | −$570 | +$8,613 | +$5,160 | +$3,398 | +$369 | +$884 (Q4 FY2032) | not met |
| 1. Exclusion cap from 2031 | +$8,114 | +$4,094 | +$2,077 | −$570 | +$8,613 | +$5,160 | +$3,398 | +$369 | +$884 (Q4 FY2032) | not met |
| 2. Carbon fee from 2031 | +$8,043 | +$4,113 | +$2,176 | −$400 | +$8,613 | +$5,160 | +$3,398 | +$369 | +$884 (Q4 FY2032) | not met |
| 3. Leave contributions from January 2031 | +$8,156 | +$4,257 | +$2,402 | −$16 | +$8,621 | +$5,188 | +$3,454 | +$466 | +$750 (Q4 FY2032) | not met |
| Levers 2 and 3 together | +$8,086 | +$4,275 | +$2,502 | +$154 | +$8,621 | +$5,188 | +$3,454 | +$466 | +$750 (Q4 FY2032) | met |

D3, FY2030-39 average, $ a household a year:

| Lever | Q1 | Q2 | Q3 | Q4 | Q5 |
| --- | --- | --- | --- | --- | --- |
| Booked plan | +$15,836 | +$13,445 | +$10,848 | +$4,064 | −$70,690 |
| 1. Exclusion cap from 2031 | +$15,836 | +$13,445 | +$10,848 | +$4,064 | −$70,690 |
| 2. Carbon fee from 2031 | +$15,829 | +$13,447 | +$10,858 | +$4,081 | −$70,661 |
| 3. Leave contributions from January 2031 | +$15,837 | +$13,447 | +$10,852 | +$4,072 | −$70,676 |
| Levers 2 and 3 together | +$15,830 | +$13,449 | +$10,862 | +$4,089 | −$70,648 |

B3 (`DEC-2026-12-01-06`): working-age households without children in Q1-Q4 losing more than 2% of income (FY2030-39 average against FY2034-35 income; goal: no more than 10%), re-run with each lever's rows re-timed: booked 18.4%; 1. Exclusion cap from 2031 18.4%; 2. Carbon fee from 2031 18.2%; 3. Leave contributions from January 2031 18.2%; Levers 2 and 3 together 18.1%. (These are on the 2% line in force when this note was written; since `DEC-2026-12-04-08` B3 is read at 3% of income, where the booked plan is at 9.6%: [household-distribution.md](household-distribution.md).)

- **A2** (FY2040): unchanged by every lever (the leave rate is at its 1.10% ceiling in FY2040 either way).

## Interactions and feasibility

- **Lever 1.** No interaction with C2 or D3: nothing changes. Feasibility: nothing to legislate; the cap is an unbooked option (C19b), from FY2031 if ever booked.
- **Lever 2.** The Climate Dividend and transition payments start with the fee, so the FY2030 dividend (CLI-2) goes too; net of the fee, Q1 loses a little in FY2030 and Q2-Q4 gain. Feasibility: a one-year change to the fee's start date in REV-C1A (D7); the price steps from 2031 are unchanged here.
- **Lever 3.** It interacts only with the leave fund's own rule (above). Feasibility: a date change in FAM-3.04; a January 2031 start lines contributions up with the first benefits and gives employers a year more to set up withholding.

Method: lever 2 zeroes the carbon model's FY2030 fee receipts in the budget (`u.carbon`), the fee's FY2030 tax offset (CX: 24.4% of the fee, as a general-fund adjustment) and D3 rows C1/C1P/C2/CB1/E2d/E2t in FY2030. The budget's process-emissions line (C1P, matched to its uses) is left as booked; being matched, it moves no deficit either way. Lever 3 replaces the leave fund's first-year share (FY2030 none, FY2031 0.75) and scales D3 rows P1/LVc by the fund's contributions each year. The household figures are static and on the survey households, as in [household-distribution.md](household-distribution.md).
