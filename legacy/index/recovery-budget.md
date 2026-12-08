# Recovery and Solvency budget: exploratory results

> **Climate scope:** Includes decided domestic Package A, conservative credit savings, O5 and CLI-7C expected cost. The $75–150B contingent reinsurance liability is disclosed, not scored. International purchases and removal purchases are excluded. Annual 2030–50 export flows are extended at constant real 2050 levels to 2056; this is a transparent proxy, not a long-term emissions forecast. See [integration accounting](../sources/climate-ledger-integration.md).

> **Approval implemented:** Espen selected the recommended architecture and working spending changes; [adopted inputs](data/inputs/recovery-adoption.json) feed this model. The preferred architecture is the mixed reserve-corridor case. Its illustrative tax rates, credit and grant parameters remain unselected, and no complete financing schedule is adopted. Read [the assessment](../sources/recovery-and-solvency-budget.md) and [method/source notes](tools/recovery-budget/README.md). Nominal dollars; FY2030–39 window. Existing federal revenue/spending/debt are included; gross-flow, state/local and annual account reconciliation remain incomplete. No D3/D4 or all-fund solvency certification.

| Case | Debt/GDP 2039 | Debt/GDP 2056 | Deficit/GDP 2056 | Stable debt ratio 2045–56? | Broad-income rate needed, total points |
| --- | ---: | ---: | ---: | --- | ---: |
| mixed | 110.6% | 95.3% | 2.37% | True | 0.00 |
| mixed_before_settlement | 122.0% | 148.3% | 7.03% | False | — |
| larger_payroll | 111.8% | 100.6% | 2.78% | True | 0.00 |
| mixed_downside | 115.3% | 110.2% | 3.52% | True | 0.00 |
| mixed_all_debt_rate_plus1 | 117.9% | 122.3% | 4.55% | False | 1.02 |
| mixed_no_macro_translation | 110.5% | 94.3% | 2.26% | True | — |
| mixed_leave_admin_high | 110.7% | 95.6% | 2.36% | True | — |
| mixed_ssa_medicare_all_hi | 110.6% | 95.4% | 2.37% | True | — |
| mixed_ssa_medicare_all_smi | 110.6% | 95.3% | 2.37% | True | — |
| mixed_reserve_corridor | 110.6% | 95.3% | 2.37% | True | — |
| mixed_corridor_downside | 115.3% | 110.2% | 3.52% | True | — |
| mixed_legacy_education_floor | 110.7% | 95.5% | 2.38% | True | — |
| mixed_larger_credit | 126.4% | 152.8% | 7.15% | False | — |

The last column is the total broad-tier rate required under this static tax-yield proxy, replacing the proposed two-point broad tier, with the high tier unchanged. It is not a tax score.

| Education component | Full fund $T | Current law moved $T | Increment vs current law $T | Old agenda moved $T | Change vs old agenda $T |
| --- | ---: | ---: | ---: | ---: | ---: |
| meals | 0.707 | 0.432 | 0.274 | 0.270 | 0.004 |
| idea | 0.417 | 0.184 | 0.234 | 0.250 | -0.016 |
| care | 1.149 | 0.000 | 1.149 | 1.149 | 0.000 |
| title_i | 0.332 | 0.238 | 0.094 | 0.080 | 0.014 |
| teacher | 0.018 | 0.000 | 0.018 | 0.000 | 0.018 |
| para_mental | 0.025 | 0.000 | 0.025 | 0.000 | 0.025 |
| pipeline | 0.034 | 0.000 | 0.034 | 0.030 | 0.004 |
| TOTAL | 2.682 | 0.854 | 1.828 | 1.779 | 0.049 |

| Fixed-grant comparison, FY | Current-law revenue | Current-law primary spending | Total revenue | Total spending | Net interest | Deficit | Debt/GDP |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 2029 | 6261 | 7015 | 6462 | 8640 | 1346 | 2178 | 107.6% |
| 2030 | 6534 | 7364 | 7381 | 9548 | 1456 | 2167 | 109.3% |
| 2035 | 7898 | 8732 | 12758 | 14549 | 1900 | 1791 | 110.0% |
| 2039 | 9294 | 10409 | 15832 | 17878 | 2239 | 2046 | 110.6% |
| 2045 | 11831 | 13205 | 20437 | 22309 | 2733 | 1872 | 106.0% |
| 2056 | 17910 | 20097 | 30933 | 33199 | 3643 | 2266 | 95.3% |

Totals above are $B, not $T. The audit CSV exposes every increment and matched gross-up. Internal fund grants do not appear as new external resources.

| Household diagnostic, FY2039 annual net $/household | Q1 | Q2 | Q3 | Q4 | Q5 |
| --- | ---: | ---: | ---: | ---: | ---: |
| mixed | 10,120 | 6,446 | 1,824 | -4,598 | -73,605 |
| larger_payroll | 10,048 | 6,230 | 1,440 | -4,840 | -68,721 |
| mixed_larger_credit | 12,978 | 9,711 | 5,308 | -2,552 | -85,167 |

These are approximate quintile averages including modeled benefits, not a D3 certification or guarantees for individual households. See the assumptions and limits in the assessment.

| Fund, mixed case | Result |
| --- | --- |
| Education | Depletion: None; terminal reserve/outlays 19.06; rising: True |
| Combined OASDI | Depletion: None; conservative model solvency: False; actuarial balance -0.16% payroll |
| HI | Depletion: 2037; terminal reserve/cost -11.32; rising: False |
| Leave, high take-up | Loan repaid 2031; peak loan $3.1B; terminal loan $0.0B |

Combined OASDI has no modeled depletion through 2100; its reserve/cost ratio moves from 61.0% in 2095 to 24.2% in 2100. The final-period decline is 36.81 percentage points: the unchanged maximum-decline test of 0.5 points fails. Sustainability also requires no depletion and a terminal ratio of at least 100%. Actuarial balance: -0.157% of payroll. SSA administration is charged to OASDI in this case.

OASI/DI legal separation, the HI annual-data calibration, HTF beyond 2046, and long-run category/cash mappings remain unresolved. A positive balance in one fund cannot fund a second account without legislation.
