# FY2029 cash: working estimates for immediate relief

Role: first-year cash decomposition and whole-budget sensitivity. Status: **working scenarios**, not an official score or a completed FY2029 appropriations package. **Two pieces are now booked on February 2029 passage:** the health restoration (enhanced premium credits and the Medicaid repeal) as the general-fund row HLT-1E (`DEC-2026-11-30-01`; `health_booking.early_restoration`), and the child benefit with its delivery lines under memo 8 A as FAM-1E (`DEC-2026-12-01-01`; this tool's `child_flows` and `child_delivery`), both in `fiscal-fy2029.csv` and `fiscal-years.csv`. Every scenario below is measured against the plan with both booked, so each scenario shows only its difference from February and nothing is added twice. The appropriations envelopes below are generic scale checks on top of memo G32 D's booked placeholder (APP-29, `DEC-2026-12-01-04`). Tax rates are unchanged. Amounts are nominal $B; debt means debt held by the public.

## What is being estimated

The April comparison illustration passes R1 in April 2029, with immediate child payments and premium-credit changes for existing enrollees. New health enrollment reaches full take-up over six months. February and July passage, a six-month child-payment delay, and 25% higher health cost are alternatives, not confidence intervals or new policy decisions. No January backdating is assumed. The ledger targets R1 for February 2029; April is a comparison month consistent with the older capacity cash estimate, not a decision to delay R1.

The child benefit uses the existing $1.85T net planning envelope. The household model estimates the displaced TY2029 credit; annual gross benefits are inferred so a full FY2030 of gross payments minus that credit reproduces the booked net amount. Pre-passage months retain a prorated old credit. Refund/credit savings are recognized at filing in FY2030. This also corrects the first-year offset implicit in the old net profile; it is not simply half an annual net cost.

Household model: current-law TY2029 credit $132.4B, including $24.0B refundable and $108.4B nonrefundable. Its own annual AFA gross estimate is $250.9B; the macro planning envelope implies $294.3B instead. These are different calibrations, not interchangeable scores. The newborn amount is not separately simulated by the household rule; this decomposition assumes it is inside the macro benefit envelope. That assumption needs a bottom-up check before booking.

Health uses the existing coverage model, with restoration counts extrapolated to 2029, 2032 representative payer cells retained, and costs backcast with the model’s federal-subsidy growth. Existing ACA credits update immediately; new ACA/Medicaid/marketplace enrollment ramps. Calendar 2030 is full strength, replacing the old first-year amount; the last quarter flows into FY2031 and ends at the single-plan transition. This backcast is a representative-cohort estimate, not a new population-level 2029 score. Its February path is the booked one: FY2029 $75.5B, FY2030 $98.4B, FY2031 $19.9B. Other passage months and the high-cost case show only their difference from it.

## Added primary cost relative to the currently booked plan

The booked plan now includes the February health and child paths, so the February row is zero and other months show only their timing difference.

| Scenario | FY2029 | FY2030 | FY2031 | FY2056 debt, % GDP | FY2056 debt added, $B |
| --- | ---: | ---: | ---: | ---: | ---: |
| february | -0.0 | 0.0 | 0.0 | 113.09 | -0.0 |
| april | -76.1 | 21.9 | 0.0 | 112.92 | -164.8 |
| july | -184.8 | 49.2 | 0.0 | 112.66 | -411.3 |
| april_cash_delay | -223.3 | 169.1 | 0.0 | 112.90 | -181.2 |
| april_health_high | -63.7 | 62.6 | 10.3 | 113.11 | 18.4 |
| april_25ba | -73.1 | 33.8 | 7.4 | 112.99 | -93.7 |
| april_50ba | -70.0 | 45.8 | 14.9 | 113.07 | -22.7 |
| april_100ba | -63.9 | 69.6 | 29.7 | 113.22 | 119.4 |
| april_50ba_four_years | -70.0 | 58.0 | 44.8 | 113.48 | 374.4 |

## April illustration, component changes

| Component | FY2029 | FY2030 | FY2031 |
| --- | ---: | ---: | ---: |
| Child benefit cash/profile correction | 147.2 | 33.1 | 0.0 |
| Child delivery/ID/protection/territories | 3.9 | 2.3 | 0.0 |
| Health restoration, whole path | 49.7 | 98.4 | 19.9 |
| Health, difference from the booked February path | -25.8 | 0.0 | 0.0 |

## Whole-budget April sensitivity

**The added cost increases overall deficits and debt.** The component table shows the whole April health path for reference; only its difference from the booked February path enters these totals. No VAT re-solve is booked, no general-fund margin is described as a federal surplus, and no dedicated-fund reserve is counted as new federal revenue. The existing $5B surge advance is already in the base and is not added again.

This bridge retains the source model’s net-outlay presentation for credits. The gross child-payment and displaced-credit figures above are separately disclosed; the table does not claim a fully reconciled CBO outlay/revenue split. GDP grows using the same path in both cases. Interest is calculated by the canonical fiscal engine’s debt_roll, including half-year interest on new flows.


| FY | Current-law deficit | Booked deficit | Working deficit | Current-law debt | Booked debt | Working debt |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| 2029 | 2,098.5 | 2,186.8 | 2,109.2 | 38,663.9 | 38,752.2 | 38,674.6 |
| 2030 | 2,284.8 | 2,151.1 | 2,170.4 | 40,924.9 | 40,879.5 | 40,821.2 |
| 2031 | 2,375.4 | 1,612.8 | 1,610.6 | 43,263.3 | 42,455.3 | 42,394.8 |
| 2040 | 3,900.5 | 2,292.3 | 2,288.9 | 71,902.5 | 62,779.1 | 62,693.1 |
| 2056 | 9,015.5 | 3,542.5 | 3,535.9 | 172,480.8 | 108,218.1 | 108,053.3 |

Annual working case:

| FY | Revenue | Total spending | Interest | Overall deficit | Public debt |
| --- | ---: | ---: | ---: | ---: | ---: |
| 2029 | 6,461.8 | 8,571.0 | 1,344.5 | 2,109.2 | 38,674.6 |
| 2030 | 7,446.6 | 9,617.0 | 1,453.0 | 2,170.4 | 40,821.2 |
| 2031 | 8,808.4 | 10,418.9 | 1,556.1 | 1,610.6 | 42,394.8 |
| 2032 | 9,349.3 | 11,195.4 | 1,654.1 | 1,846.2 | 44,195.7 |
| 2033 | 10,257.6 | 12,395.3 | 1,744.5 | 2,137.7 | 46,274.4 |
| 2034 | 11,379.2 | 13,375.1 | 1,835.5 | 1,996.0 | 48,201.5 |
| 2035 | 12,751.0 | 14,870.1 | 1,922.1 | 2,119.1 | 50,251.0 |
| 2036 | 13,527.7 | 16,112.6 | 2,023.9 | 2,584.9 | 52,769.7 |
| 2037 | 14,246.2 | 16,781.6 | 2,123.6 | 2,535.4 | 55,255.8 |
| 2038 | 14,869.7 | 17,463.5 | 2,228.9 | 2,593.8 | 57,817.0 |
| 2039 | 15,530.1 | 18,135.0 | 2,334.7 | 2,604.9 | 60,404.4 |
| 2040 | 16,442.6 | 18,731.4 | 2,436.6 | 2,288.9 | 62,693.1 |
| 2041 | 17,162.8 | 19,508.1 | 2,537.0 | 2,345.3 | 65,040.0 |
| 2042 | 17,905.6 | 20,340.3 | 2,644.7 | 2,434.8 | 67,474.6 |
| 2043 | 18,735.4 | 21,154.1 | 2,751.6 | 2,418.6 | 69,893.9 |
| 2044 | 19,516.9 | 22,008.2 | 2,854.8 | 2,491.3 | 72,384.7 |
| 2045 | 20,326.6 | 22,858.5 | 2,959.5 | 2,531.9 | 74,916.3 |
| 2046 | 21,166.2 | 23,742.6 | 3,069.9 | 2,576.3 | 77,493.0 |
| 2047 | 22,065.9 | 24,632.8 | 3,176.5 | 2,566.8 | 80,061.2 |
| 2048 | 22,925.1 | 25,563.1 | 3,282.5 | 2,638.0 | 82,700.1 |
| 2049 | 23,717.7 | 26,510.9 | 3,391.8 | 2,793.2 | 85,493.8 |
| 2050 | 24,614.4 | 27,504.2 | 3,508.0 | 2,889.8 | 88,383.7 |
| 2051 | 25,559.3 | 28,576.4 | 3,629.8 | 3,017.1 | 91,400.1 |
| 2052 | 26,536.8 | 29,693.4 | 3,758.2 | 3,156.6 | 94,556.2 |
| 2053 | 27,535.5 | 30,788.6 | 3,889.6 | 3,253.0 | 97,811.3 |
| 2054 | 28,681.6 | 31,967.6 | 4,022.4 | 3,286.0 | 101,098.7 |
| 2055 | 29,747.6 | 33,166.7 | 4,158.8 | 3,419.1 | 104,517.0 |
| 2056 | 30,881.7 | 34,417.6 | 4,304.8 | 3,535.9 | 108,053.3 |

## Existing-program appropriations: choices, not adopted amounts

The $25/$50/$100B alternatives are incremental FY2029 budget authority **above** the inherited full-year baseline, net of CR funding and overlaps with existing flagship/capacity money. No program allocation is selected. The $50B four-year alternative renews that nominal amount in FY2029–32; the others are one-time. Existing nondefense spend-out shares are normalized to conserve authority; April gets only the remaining half-year of the first-year share, with the rest deferred. This is a generic proxy: benefit administration and housing-assistance payments may spend faster than construction, so each program needs its own path before adoption.

Next, allocate options among existing delivery/benefit administration, housing assistance and health-access programs, reconcile their current funding, and compare household delivery by the 2029 and 2030 elections. No broad-base tax increase or later benefit cut is assumed to pay for these scenarios.

## Limits before adoption

- The child gross/offset decomposition is a calibrated working assumption. Legal tax-year transition rules, newborn costs and the macro/micro discrepancy need reconciliation before a final booking.
- Health enrollment/costs, including the booked February path, are a representative-cohort backcast, not claims-level cash. State payment lags, insurer advance-credit reconciliation and financing-restoration high cases are not fully modeled.
- Capacity’s $5B remains as booked. MOV-29 cash, other enactment-effective items and a program-level full-year appropriation are not completed here; these totals remain partial.
- Debt in 2056 moves above the previous target in these examples. Do not conceal this with an automatic tax-rate solve or call this a new adopted debt goal.
- Unaffected trust-fund balance paths are not re-scored by this general-fund scenario. Do not present an apparent fund-reserve gain from borrowing as additional national resources.

Reproduce: `python3 models/bookings/fy2029_cash.py`. Sources: committed household data/rules; fiscal-components.csv FAM-1/benefit; secure_floor_path.py components; health-coverage model/inputs; spendout-discretionary-cbo.csv; fiscal-baseline.csv and fiscal-model.py debt_roll; recovery-budget.json mixed. Generated JSON includes source hashes.
