# Recovery and Solvency budget: exploratory results

> **Climate scope:** Includes decided domestic Package A, conservative credit savings, O5 and CLI-7C expected cost. The $75–150B contingent reinsurance liability is disclosed, not scored. International purchases and removal purchases are excluded. Annual 2030–50 export flows are extended at constant real 2050 levels to 2056; this is a transparent proxy, not a long-term emissions forecast. See [integration accounting](../sources/climate-ledger-integration.md).

> **Approval implemented:** Espen selected the recommended architecture and working spending changes; [adopted inputs](data/inputs/recovery-adoption.json) feed this model. The preferred architecture is the mixed reserve-corridor case. Its illustrative tax rates, credit and grant parameters remain unselected, and no complete financing schedule is adopted. Read [the assessment](../sources/recovery-and-solvency-budget.md) and [method/source notes](tools/recovery-budget/README.md). Nominal dollars; FY2030–39 window. Existing federal revenue/spending/debt are included; gross-flow, state/local and annual account reconciliation remain incomplete. No D3/D4 or all-fund solvency certification.

| Case | Debt/GDP 2039 | Debt/GDP 2056 | Deficit/GDP 2056 | Stable debt ratio 2045–56? | Broad-income rate needed, total points |
| --- | ---: | ---: | ---: | --- | ---: |
| mixed | 116.4% | 115.6% | 3.93% | False | 0.20 |
| mixed_before_settlement | 125.6% | 162.9% | 8.20% | False | — |
| larger_payroll | 117.7% | 120.9% | 4.34% | False | 0.85 |
| mixed_downside | 121.5% | 131.6% | 5.18% | False | 2.84 |
| mixed_all_debt_rate_plus1 | 123.9% | 145.1% | 6.41% | False | 3.63 |
| mixed_no_macro_translation | 116.3% | 114.6% | 3.81% | True | — |
| mixed_leave_admin_high | 116.5% | 115.9% | 3.95% | False | — |
| mixed_ssa_medicare_all_hi | 116.4% | 115.6% | 3.93% | False | — |
| mixed_ssa_medicare_all_smi | 116.4% | 115.6% | 3.93% | False | — |
| mixed_reserve_corridor | 116.4% | 115.6% | 3.93% | False | — |
| mixed_corridor_downside | 121.5% | 131.6% | 5.18% | False | — |
| mixed_legacy_education_floor | 116.5% | 115.8% | 3.94% | False | — |
| mixed_larger_credit | 130.0% | 167.5% | 8.32% | False | — |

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
| 2029 | 6261 | 7015 | 6462 | 8636 | 1346 | 2175 | 107.6% |
| 2030 | 6534 | 7364 | 7381 | 9584 | 1456 | 2203 | 109.4% |
| 2035 | 7898 | 8732 | 12711 | 14772 | 1928 | 2061 | 111.9% |
| 2039 | 9294 | 10409 | 15525 | 18237 | 2347 | 2713 | 116.4% |
| 2045 | 11831 | 13205 | 20264 | 22895 | 2998 | 2631 | 116.6% |
| 2056 | 17910 | 20097 | 30709 | 34466 | 4405 | 3757 | 115.6% |

Totals above are $B, not $T. The audit CSV exposes every increment and matched gross-up. Internal fund grants do not appear as new external resources.

| Household diagnostic, FY2039 annual net $/household | Q1 | Q2 | Q3 | Q4 | Q5 |
| --- | ---: | ---: | ---: | ---: | ---: |
| mixed | 10,926 | 7,378 | 2,646 | -4,008 | -73,283 |
| larger_payroll | 10,854 | 7,161 | 2,262 | -4,250 | -68,399 |
| mixed_larger_credit | 13,785 | 10,642 | 6,131 | -1,962 | -84,844 |

These are approximate quintile averages including modeled benefits, not a D3 certification or guarantees for individual households. See the assumptions and limits in the assessment.

| Fund, mixed case | Result |
| --- | --- |
| Education | Depletion: None; terminal reserve/outlays 6.85; rising: True |
| Combined OASDI | Depletion: None; conservative model solvency: False; actuarial balance +0.24% payroll |
| HI | Depletion: 2037; terminal reserve/cost -11.32; rising: False |
| Leave, high take-up | Loan repaid 2031; peak loan $3.1B; terminal loan $0.0B |

Combined OASDI has no modeled depletion through 2100; its reserve/cost ratio moves from 242.3% in 2095 to 227.4% in 2100. The final-period decline is 14.89 percentage points: the unchanged maximum-decline test of 0.5 points fails. Sustainability also requires no depletion and a terminal ratio of at least 100%. Actuarial balance: +0.241% of payroll. SSA administration is charged to OASDI in this case.

OASI/DI legal separation, the HI annual-data calibration, HTF beyond 2046, and long-run category/cash mappings remain unresolved. A positive balance in one fund cannot fund a second account without legislation.
