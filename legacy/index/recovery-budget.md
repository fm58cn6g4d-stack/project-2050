# Recovery and Solvency budget: exploratory results

> **Climate scope:** Includes decided domestic Package A, conservative credit savings, O5 and CLI-7C expected cost. The $75–150B contingent reinsurance liability is disclosed, not scored. International purchases and removal purchases are excluded. Annual 2030–50 export flows are extended at constant real 2050 levels to 2056; this is a transparent proxy, not a long-term emissions forecast. See [integration accounting](../sources/climate-ledger-integration.md).

> **Approval implemented:** Espen selected the recommended architecture and working spending changes; [adopted inputs](data/inputs/recovery-adoption.json) feed this model. The preferred architecture is the mixed reserve-corridor case. Its illustrative tax rates, credit and grant parameters remain unselected, and no complete financing schedule is adopted. Read [the assessment](../sources/recovery-and-solvency-budget.md) and [method/source notes](tools/recovery-budget/README.md). Nominal dollars; FY2030–39 window. Existing federal revenue/spending/debt are included; gross-flow, state/local and annual account reconciliation remain incomplete. No D3/D4 or all-fund solvency certification.

| Case | Debt/GDP 2039 | Debt/GDP 2056 | Deficit/GDP 2056 | Stable debt ratio 2045–56? | Broad-income rate needed, total points |
| --- | ---: | ---: | ---: | --- | ---: |
| mixed | 117.3% | 120.1% | 4.34% | False | 0.84 |
| mixed_before_settlement | 126.2% | 165.5% | 8.44% | False | — |
| larger_payroll | 118.5% | 125.4% | 4.76% | False | 1.49 |
| mixed_downside | 122.3% | 136.2% | 5.60% | False | 3.69 |
| mixed_all_debt_rate_plus1 | 124.7% | 150.1% | 6.90% | False | 4.28 |
| mixed_no_macro_translation | 117.1% | 119.1% | 4.23% | False | — |
| mixed_leave_admin_high | 117.3% | 120.4% | 4.33% | False | — |
| mixed_ssa_medicare_all_hi | 117.3% | 120.1% | 4.34% | False | — |
| mixed_ssa_medicare_all_smi | 117.3% | 120.1% | 4.34% | False | — |
| mixed_reserve_corridor | 117.3% | 120.1% | 4.34% | False | — |
| mixed_corridor_downside | 122.3% | 136.2% | 5.60% | False | — |
| mixed_legacy_education_floor | 117.3% | 120.3% | 4.35% | False | — |
| mixed_larger_credit | 130.6% | 170.1% | 8.56% | False | — |

The last column is the total broad-tier rate required under this static tax-yield proxy, replacing the proposed two-point broad tier, with the high tier unchanged. It is not a tax score.

| Education component | Full fund $T | Current law moved $T | Increment vs current law $T | Old agenda moved $T | Change vs old agenda $T |
| --- | ---: | ---: | ---: | ---: | ---: |
| meals | 0.707 | 0.432 | 0.274 | 0.270 | 0.004 |
| idea | 0.513 | 0.184 | 0.329 | 0.250 | 0.079 |
| care | 1.255 | 0.000 | 1.255 | 1.255 | 0.000 |
| title_i | 0.361 | 0.238 | 0.123 | 0.080 | 0.043 |
| teacher | 0.076 | 0.000 | 0.076 | 0.000 | 0.076 |
| para_mental | 0.096 | 0.000 | 0.096 | 0.000 | 0.096 |
| pipeline | 0.034 | 0.000 | 0.034 | 0.030 | 0.004 |
| TOTAL | 3.041 | 0.854 | 2.187 | 1.885 | 0.302 |

| Fixed-grant comparison, FY | Current-law revenue | Current-law primary spending | Total revenue | Total spending | Net interest | Deficit | Debt/GDP |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 2029 | 6261 | 7015 | 6462 | 8640 | 1346 | 2178 | 107.6% |
| 2030 | 6534 | 7364 | 7381 | 9585 | 1456 | 2204 | 109.4% |
| 2035 | 7898 | 8732 | 12711 | 14806 | 1930 | 2095 | 112.1% |
| 2039 | 9294 | 10409 | 15525 | 18346 | 2362 | 2821 | 117.3% |
| 2045 | 11831 | 13205 | 20264 | 23070 | 3047 | 2805 | 118.6% |
| 2056 | 17910 | 20097 | 30679 | 34836 | 4574 | 4156 | 120.1% |

Totals above are $B, not $T. The audit CSV exposes every increment and matched gross-up. Internal fund grants do not appear as new external resources.

| Household diagnostic, FY2039 annual net $/household | Q1 | Q2 | Q3 | Q4 | Q5 |
| --- | ---: | ---: | ---: | ---: | ---: |
| mixed | 10,922 | 7,373 | 2,643 | -4,011 | -73,284 |
| larger_payroll | 10,850 | 7,157 | 2,258 | -4,254 | -68,400 |
| mixed_larger_credit | 13,781 | 10,638 | 6,127 | -1,965 | -84,846 |

These are approximate quintile averages including modeled benefits, not a D3 certification or guarantees for individual households. See the assumptions and limits in the assessment.

| Fund, mixed case | Result |
| --- | --- |
| Education | Depletion: None; terminal reserve/outlays 6.86; rising: True |
| Combined OASDI | Depletion: None; conservative model solvency: False; actuarial balance -0.16% payroll |
| HI | Depletion: 2037; terminal reserve/cost -11.32; rising: False |
| Leave, high take-up | Loan repaid 2031; peak loan $3.1B; terminal loan $0.0B |

Combined OASDI has no modeled depletion through 2100; its reserve/cost ratio moves from 61.0% in 2095 to 24.2% in 2100. The final-period decline is 36.81 percentage points: the unchanged maximum-decline test of 0.5 points fails. Sustainability also requires no depletion and a terminal ratio of at least 100%. Actuarial balance: -0.157% of payroll. SSA administration is charged to OASDI in this case.

OASI/DI legal separation, the HI annual-data calibration, HTF beyond 2046, and long-run category/cash mappings remain unresolved. A positive balance in one fund cannot fund a second account without legislation.
