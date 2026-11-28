# Recovery and Solvency budget: exploratory results

> **Climate scope:** Includes decided domestic Package A, conservative credit savings, O5 and CLI-7C expected cost. The $75–150B contingent reinsurance liability is disclosed, not scored. International purchases and removal purchases are excluded. Annual 2030–50 export flows are extended at constant real 2050 levels to 2056; this is a transparent proxy, not a long-term emissions forecast. See [integration accounting](../sources/climate-ledger-integration.md).

> **Approval implemented:** Espen selected the recommended architecture and working spending changes; [adopted inputs](data/inputs/recovery-adoption.json) feed this model. The preferred architecture is the mixed reserve-corridor case. Its illustrative tax rates, credit and grant parameters remain unselected, and no complete financing schedule is adopted. Read [the assessment](../sources/recovery-and-solvency-budget.md) and [method/source notes](tools/recovery-budget/README.md). Nominal dollars; FY2030–39 window. Existing federal revenue/spending/debt are included; gross-flow, state/local and annual account reconciliation remain incomplete. No D3/D4 or all-fund solvency certification.

| Case | Debt/GDP 2039 | Debt/GDP 2056 | Deficit/GDP 2056 | Stable debt ratio 2045–56? | Broad-income rate needed, total points |
| --- | ---: | ---: | ---: | --- | ---: |
| mixed | 114.4% | 109.8% | 3.60% | True | 0.00 |
| mixed_before_settlement | 124.7% | 160.8% | 8.00% | False | — |
| larger_payroll | 115.7% | 115.0% | 4.02% | False | 0.28 |
| mixed_downside | 119.6% | 126.0% | 4.87% | False | 2.14 |
| mixed_all_debt_rate_plus1 | 121.8% | 138.4% | 6.00% | False | 3.01 |
| mixed_no_macro_translation | 114.3% | 108.8% | 3.49% | True | — |
| mixed_leave_admin_high | 114.5% | 110.1% | 3.63% | True | — |
| mixed_ssa_medicare_all_hi | 114.4% | 109.8% | 3.60% | True | — |
| mixed_ssa_medicare_all_smi | 114.4% | 109.8% | 3.60% | True | — |
| mixed_reserve_corridor | 114.4% | 109.8% | 3.60% | True | — |
| mixed_corridor_downside | 119.6% | 126.0% | 4.87% | False | — |
| mixed_legacy_education_floor | 114.5% | 109.9% | 3.61% | True | — |
| mixed_larger_credit | 129.1% | 165.3% | 8.12% | False | — |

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
| 2029 | 6261 | 7015 | 6261 | 8364 | 1344 | 2104 | 107.4% |
| 2030 | 6534 | 7364 | 7575 | 9500 | 1448 | 1925 | 108.5% |
| 2035 | 7898 | 8732 | 12778 | 14847 | 1908 | 2069 | 110.8% |
| 2039 | 9294 | 10409 | 15565 | 18091 | 2310 | 2525 | 114.4% |
| 2045 | 11831 | 13205 | 20373 | 22787 | 2910 | 2414 | 113.1% |
| 2056 | 17910 | 20097 | 30848 | 34297 | 4184 | 3449 | 109.8% |

Totals above are $B, not $T. The audit CSV exposes every increment and matched gross-up. Internal fund grants do not appear as new external resources.

| Household diagnostic, FY2039 annual net $/household | Q1 | Q2 | Q3 | Q4 | Q5 |
| --- | ---: | ---: | ---: | ---: | ---: |
| mixed | 11,664 | 8,095 | 3,245 | -3,923 | -74,783 |
| larger_payroll | 11,592 | 7,878 | 2,861 | -4,165 | -69,899 |
| mixed_larger_credit | 14,522 | 11,359 | 6,730 | -1,877 | -86,344 |

These are approximate quintile averages including modeled benefits, not a D3 certification or guarantees for individual households. See the assumptions and limits in the assessment.

| Fund, mixed case | Result |
| --- | --- |
| Education | Depletion: None; terminal reserve/outlays 6.71; rising: True |
| Combined OASDI | Depletion: 2094; conservative model solvency: False; actuarial balance -0.30% payroll |
| HI | Depletion: 2037; terminal reserve/cost -11.35; rising: False |
| Leave, high take-up | No Treasury loan (peak $0.0B); terminal loan $0.0B |

Combined OASDI has modeled depletion in 2094; its reserve/cost ratio moves from -6.4% in 2095 to -53.4% in 2100. The final-period decline is 46.91 percentage points: the unchanged maximum-decline test of 0.5 points fails. Sustainability also requires no depletion and a terminal ratio of at least 100%. Actuarial balance: -0.302% of payroll. SSA administration is charged to OASDI in this case.

OASI/DI legal separation, the HI annual-data calibration, HTF beyond 2046, and long-run category/cash mappings remain unresolved. A positive balance in one fund cannot fund a second account without legislation.
