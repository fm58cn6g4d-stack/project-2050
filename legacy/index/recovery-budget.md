# Recovery and Solvency budget: exploratory results

> **Climate scope:** Includes decided domestic Package A, conservative credit savings, O5 and CLI-7C expected cost. The $75–150B contingent reinsurance liability is disclosed, not scored. International purchases and removal purchases are excluded. Annual 2030–50 export flows are extended at constant real 2050 levels to 2056; this is a transparent proxy, not a long-term emissions forecast. See [integration accounting](../sources/climate-ledger-integration.md).

> **Approval implemented:** Espen selected the recommended architecture and working spending changes; [adopted inputs](data/inputs/recovery-adoption.json) feed this model. The preferred architecture is the mixed reserve-corridor case. Its illustrative tax rates, credit and grant parameters remain unselected, and no complete financing schedule is adopted. Read [the assessment](../sources/recovery-and-solvency-budget.md) and [method/source notes](tools/recovery-budget/README.md). Nominal dollars; FY2030–39 window. Existing federal revenue/spending/debt are included; gross-flow, state/local and annual account reconciliation remain incomplete. No D3/D4 or all-fund solvency certification.

| Case | Debt/GDP 2039 | Debt/GDP 2056 | Deficit/GDP 2056 | Stable debt ratio 2045–56? | Broad-income rate needed, total points |
| --- | ---: | ---: | ---: | --- | ---: |
| mixed | 112.5% | 101.1% | 2.79% | True | 0.00 |
| mixed_before_settlement | 123.9% | 154.0% | 7.45% | False | — |
| larger_payroll | 113.7% | 106.3% | 3.20% | True | 0.00 |
| mixed_downside | 117.5% | 116.8% | 4.01% | False | 0.30 |
| mixed_all_debt_rate_plus1 | 119.8% | 128.8% | 5.06% | False | 1.70 |
| mixed_no_macro_translation | 112.4% | 100.0% | 2.68% | True | — |
| mixed_leave_admin_high | 112.6% | 101.3% | 2.78% | True | — |
| mixed_ssa_medicare_all_hi | 112.5% | 101.1% | 2.79% | True | — |
| mixed_ssa_medicare_all_smi | 112.5% | 101.1% | 2.79% | True | — |
| mixed_reserve_corridor | 112.5% | 101.1% | 2.79% | True | — |
| mixed_corridor_downside | 117.5% | 116.8% | 4.01% | False | — |
| mixed_legacy_education_floor | 112.5% | 101.2% | 2.80% | True | — |
| mixed_larger_credit | 128.3% | 158.5% | 7.57% | False | — |

The last column is the total broad-tier rate required under this static tax-yield proxy, replacing the proposed two-point broad tier, with the high tier unchanged. It is not a tax score.

| Education component | Full fund $T | Current law moved $T | Increment vs current law $T | Old agenda moved $T | Change vs old agenda $T |
| --- | ---: | ---: | ---: | ---: | ---: |
| meals | 0.707 | 0.432 | 0.274 | 0.270 | 0.004 |
| idea | 0.496 | 0.184 | 0.312 | 0.250 | 0.062 |
| care | 1.149 | 0.000 | 1.149 | 1.149 | 0.000 |
| title_i | 0.335 | 0.238 | 0.097 | 0.080 | 0.017 |
| teacher | 0.000 | 0.000 | 0.000 | 0.000 | 0.000 |
| para_mental | 0.000 | 0.000 | 0.000 | 0.000 | 0.000 |
| staff | 0.109 | 0.000 | 0.109 | 0.000 | 0.109 |
| pipeline | 0.034 | 0.000 | 0.034 | 0.030 | 0.004 |
| TOTAL | 2.829 | 0.854 | 1.975 | 1.779 | 0.196 |

| Fixed-grant comparison, FY | Current-law revenue | Current-law primary spending | Total revenue | Total spending | Net interest | Deficit | Debt/GDP |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 2029 | 6261 | 7015 | 6462 | 8640 | 1346 | 2178 | 107.6% |
| 2030 | 6534 | 7364 | 7346 | 9551 | 1456 | 2205 | 109.5% |
| 2035 | 7898 | 8732 | 12720 | 14628 | 1915 | 1908 | 111.0% |
| 2039 | 9294 | 10409 | 15794 | 17988 | 2276 | 2194 | 112.5% |
| 2045 | 11831 | 13205 | 20392 | 22477 | 2814 | 2085 | 109.3% |
| 2056 | 17910 | 20097 | 30872 | 33541 | 3859 | 2669 | 101.1% |

Totals above are $B, not $T. The audit CSV exposes every increment and matched gross-up. Internal fund grants do not appear as new external resources.

| Household diagnostic, FY2039 annual net $/household | Q1 | Q2 | Q3 | Q4 | Q5 |
| --- | ---: | ---: | ---: | ---: | ---: |
| mixed | 10,358 | 6,709 | 2,122 | -3,895 | -72,358 |
| larger_payroll | 10,286 | 6,493 | 1,737 | -4,137 | -67,474 |
| mixed_larger_credit | 13,216 | 9,974 | 5,606 | -1,849 | -83,920 |

These are approximate quintile averages including modeled benefits, not a D3 certification or guarantees for individual households. See the assumptions and limits in the assessment.

| Fund, mixed case | Result |
| --- | --- |
| Education | Depletion: None; terminal reserve/outlays 13.67; rising: True |
| Combined OASDI | Depletion: None; conservative model solvency: False; actuarial balance +0.24% payroll |
| HI | Depletion: 2037; terminal reserve/cost -11.32; rising: False |
| Leave, high take-up | Loan repaid 2031; peak loan $3.1B; terminal loan $0.0B |

Combined OASDI has no modeled depletion through 2100; its reserve/cost ratio moves from 242.3% in 2095 to 227.4% in 2100. The final-period decline is 14.89 percentage points: the unchanged maximum-decline test of 0.5 points fails. Sustainability also requires no depletion and a terminal ratio of at least 100%. Actuarial balance: +0.241% of payroll. SSA administration is charged to OASDI in this case.

OASI/DI legal separation, the HI annual-data calibration, HTF beyond 2046, and long-run category/cash mappings remain unresolved. A positive balance in one fund cannot fund a second account without legislation.
