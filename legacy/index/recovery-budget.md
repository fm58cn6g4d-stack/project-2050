# Recovery and Solvency budget: exploratory results

> **Climate scope:** Includes decided domestic Package A, conservative credit savings, O5 and CLI-7C expected cost. The $75–150B contingent reinsurance liability is disclosed, not scored. International purchases and removal purchases are excluded. Annual 2030–50 export flows are extended at constant real 2050 levels to 2056; this is a transparent proxy, not a long-term emissions forecast. See [integration accounting](../sources/climate-ledger-integration.md).

> **Approval implemented:** Espen selected the recommended architecture and working spending changes; [adopted inputs](data/inputs/recovery-adoption.json) feed this model. The preferred architecture is the mixed reserve-corridor case. Its illustrative tax rates, credit and grant parameters remain unselected, and no complete financing schedule is adopted. Read [the assessment](../sources/recovery-and-solvency-budget.md) and [method/source notes](tools/recovery-budget/README.md). Nominal dollars; FY2030–39 window. Existing federal revenue/spending/debt are included; gross-flow, state/local and annual account reconciliation remain incomplete. No D3/D4 or all-fund solvency certification.

| Case | Debt/GDP 2039 | Debt/GDP 2056 | Deficit/GDP 2056 | Stable debt ratio 2045–56? | Broad-income rate needed, total points |
| --- | ---: | ---: | ---: | --- | ---: |
| mixed | 117.8% | 118.6% | 4.11% | False | 0.37 |
| mixed_before_settlement | 127.5% | 167.6% | 8.48% | False | — |
| larger_payroll | 119.0% | 123.9% | 4.53% | False | 1.02 |
| mixed_downside | 122.9% | 134.8% | 5.38% | False | 3.02 |
| mixed_all_debt_rate_plus1 | 125.3% | 148.6% | 6.65% | False | 3.81 |
| mixed_no_macro_translation | 117.6% | 117.6% | 4.00% | False | — |
| mixed_leave_admin_high | 117.9% | 118.9% | 4.13% | False | — |
| mixed_ssa_medicare_all_hi | 117.8% | 118.6% | 4.11% | False | — |
| mixed_ssa_medicare_all_smi | 117.8% | 118.6% | 4.11% | False | — |
| mixed_reserve_corridor | 117.8% | 118.6% | 4.11% | False | — |
| mixed_corridor_downside | 122.9% | 134.8% | 5.38% | False | — |
| mixed_legacy_education_floor | 117.8% | 118.8% | 4.12% | False | — |
| mixed_larger_credit | 131.9% | 172.2% | 8.60% | False | — |

The last column is the total broad-tier rate required under this static tax-yield proxy, replacing the proposed two-point broad tier, with the high tier unchanged. It is not a tax score.

| Education component | Full fund $T | Current law moved $T | Increment vs current law $T | Old agenda moved $T | Change vs old agenda $T |
| --- | ---: | ---: | ---: | ---: | ---: |
| meals | 0.707 | 0.432 | 0.274 | 0.270 | 0.004 |
| idea | 0.513 | 0.184 | 0.329 | 0.250 | 0.079 |
| care | 1.484 | 0.000 | 1.484 | 1.484 | 0.000 |
| title_i | 0.361 | 0.238 | 0.123 | 0.080 | 0.043 |
| teacher | 0.076 | 0.000 | 0.076 | 0.000 | 0.076 |
| para_mental | 0.096 | 0.000 | 0.096 | 0.000 | 0.096 |
| pipeline | 0.034 | 0.000 | 0.034 | 0.030 | 0.004 |
| TOTAL | 3.270 | 0.854 | 2.416 | 2.114 | 0.302 |

| Fixed-grant comparison, FY | Current-law revenue | Current-law primary spending | Total revenue | Total spending | Net interest | Deficit | Debt/GDP |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 2029 | 6261 | 7015 | 6462 | 8649 | 1346 | 2187 | 107.6% |
| 2030 | 6534 | 7364 | 7381 | 9603 | 1457 | 2222 | 109.5% |
| 2035 | 7898 | 8732 | 12675 | 14896 | 1942 | 2221 | 112.9% |
| 2039 | 9294 | 10409 | 15441 | 18183 | 2375 | 2742 | 117.8% |
| 2045 | 11831 | 13205 | 20213 | 22950 | 3041 | 2737 | 118.4% |
| 2056 | 17910 | 20097 | 30710 | 34645 | 4520 | 3935 | 118.6% |

Totals above are $B, not $T. The audit CSV exposes every increment and matched gross-up. Internal fund grants do not appear as new external resources.

| Household diagnostic, FY2039 annual net $/household | Q1 | Q2 | Q3 | Q4 | Q5 |
| --- | ---: | ---: | ---: | ---: | ---: |
| mixed | 11,288 | 7,707 | 2,877 | -3,877 | -73,239 |
| larger_payroll | 11,216 | 7,490 | 2,492 | -4,119 | -68,355 |
| mixed_larger_credit | 14,147 | 10,971 | 6,361 | -1,831 | -84,801 |

These are approximate quintile averages including modeled benefits, not a D3 certification or guarantees for individual households. See the assumptions and limits in the assessment.

| Fund, mixed case | Result |
| --- | --- |
| Education | Depletion: None; terminal reserve/outlays 6.67; rising: True |
| Combined OASDI | Depletion: None; conservative model solvency: False; actuarial balance +0.25% payroll |
| HI | Depletion: 2037; terminal reserve/cost -11.32; rising: False |
| Leave, high take-up | Loan repaid 2031; peak loan $3.1B; terminal loan $0.0B |

Combined OASDI has no modeled depletion through 2100; its reserve/cost ratio moves from 247.8% in 2095 to 232.6% in 2100. The final-period decline is 15.19 percentage points: the unchanged maximum-decline test of 0.5 points fails. Sustainability also requires no depletion and a terminal ratio of at least 100%. Actuarial balance: +0.246% of payroll. SSA administration is charged to OASDI in this case.

OASI/DI legal separation, the HI annual-data calibration, HTF beyond 2046, and long-run category/cash mappings remain unresolved. A positive balance in one fund cannot fund a second account without legislation.
