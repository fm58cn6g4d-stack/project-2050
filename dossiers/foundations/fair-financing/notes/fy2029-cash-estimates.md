# FY2029 cash: working estimates for immediate relief

Role: first-year cash decomposition and whole-budget sensitivity. Status: **working scenarios**, not an official score or a completed FY2029 appropriations package. **Two pieces are now booked on February 2029 passage:** the health restoration (enhanced premium credits and the Medicaid repeal) as the general-fund row HLT-1E (`DEC-2026-11-30-01`; `health_booking.early_restoration`), and the child benefit with its delivery lines under memo 8 A as FAM-1E (`DEC-2026-12-01-01`; this tool's `child_flows` and `child_delivery`), both in `fiscal-fy2029.csv` and `fiscal-years.csv`. Every scenario below is measured against the plan with both booked, so each scenario shows only its difference from February and nothing is added twice. The appropriations envelopes below are generic scale checks on top of memo G32 D's booked placeholder (APP-29, `DEC-2026-12-01-04`). Tax rates are unchanged. Amounts are nominal $B; debt means debt held by the public.

## What is being estimated

The April comparison illustration passes R1 in April 2029, with immediate child payments and premium-credit changes for existing enrollees. New health enrollment reaches full take-up over six months. February and July passage, a six-month child-payment delay, and 25% higher health cost are alternatives, not confidence intervals or new policy decisions. No January backdating is assumed. The ledger targets R1 for February 2029; April is a comparison month consistent with the older capacity cash estimate, not a decision to delay R1.

The child benefit uses the existing $1.65T net planning envelope. The household model estimates the displaced TY2029 credit; annual gross benefits are inferred so a full FY2030 of gross payments minus that credit reproduces the booked net amount. Pre-passage months retain a prorated old credit. Refund/credit savings are recognized at filing in FY2030. This also corrects the first-year offset implicit in the old net profile; it is not simply half an annual net cost.

Household model: current-law TY2029 credit $132.4B, including $24.0B refundable and $108.4B nonrefundable. Its own annual AFA gross estimate is $250.9B; the macro planning envelope implies $276.6B instead. These are different calibrations, not interchangeable scores. The newborn amount is not separately simulated by the household rule; this decomposition assumes it is inside the macro benefit envelope. That assumption needs a bottom-up check before booking.

Health uses the existing coverage model, with restoration counts extrapolated to 2029, 2032 representative payer cells retained, and costs backcast with the model’s federal-subsidy growth. Existing ACA credits update immediately; new ACA/Medicaid/marketplace enrollment ramps. Calendar 2030 is full strength, replacing the old first-year amount; the last quarter flows into FY2031 and ends at the single-plan transition. This backcast is a representative-cohort estimate, not a new population-level 2029 score. Its February path is the booked one: FY2029 $75.5B, FY2030 $98.4B, FY2031 $19.9B. Other passage months and the high-cost case show only their difference from it.

## Added primary cost relative to the currently booked plan

The booked plan now includes the February health and child paths, so the February row is zero and other months show only their timing difference.

| Scenario | FY2029 | FY2030 | FY2031 | FY2056 debt, % GDP | FY2056 debt added, $B |
| --- | ---: | ---: | ---: | ---: | ---: |
| february | -0.0 | 0.0 | 0.0 | 100.91 | -0.0 |
| april | -73.2 | 21.9 | 0.0 | 100.75 | -155.9 |
| july | -177.4 | 49.2 | 0.0 | 100.50 | -389.2 |
| april_cash_delay | -211.5 | 160.2 | 0.0 | 100.73 | -171.4 |
| april_health_high | -60.7 | 62.6 | 10.3 | 100.94 | 27.2 |
| april_25ba | -70.1 | 33.8 | 7.4 | 100.82 | -84.9 |
| april_50ba | -67.1 | 45.8 | 14.9 | 100.89 | -13.8 |
| april_100ba | -61.0 | 69.6 | 29.7 | 101.04 | 128.2 |
| april_50ba_four_years | -67.1 | 58.0 | 44.8 | 101.31 | 383.2 |

## April illustration, component changes

| Component | FY2029 | FY2030 | FY2031 |
| --- | ---: | ---: | ---: |
| Child benefit cash/profile correction | 138.3 | 33.1 | 0.0 |
| Child delivery/ID/protection/territories | 3.9 | 2.3 | 0.0 |
| Health restoration, whole path | 49.7 | 98.4 | 19.9 |
| Health, difference from the booked February path | -25.8 | 0.0 | 0.0 |

## Whole-budget April sensitivity

**The added cost increases overall deficits and debt.** The component table shows the whole April health path for reference; only its difference from the booked February path enters these totals. No VAT re-solve is booked, no general-fund margin is described as a federal surplus, and no dedicated-fund reserve is counted as new federal revenue. The existing $5B surge advance is already in the base and is not added again.

This bridge retains the source model’s net-outlay presentation for credits. The gross child-payment and displaced-credit figures above are separately disclosed; the table does not claim a fully reconciled CBO outlay/revenue split. GDP grows using the same path in both cases. Interest is calculated by the canonical fiscal engine’s debt_roll, including half-year interest on new flows.


| FY | Current-law deficit | Booked deficit | Working deficit | Current-law debt | Booked debt | Working debt |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| 2029 | 2,098.5 | 2,178.5 | 2,103.9 | 38,663.9 | 38,743.9 | 38,669.3 |
| 2030 | 2,284.8 | 2,230.4 | 2,249.8 | 40,924.9 | 40,950.5 | 40,895.4 |
| 2031 | 2,375.4 | 1,622.9 | 1,620.7 | 43,263.3 | 42,536.4 | 42,479.1 |
| 2040 | 3,900.5 | 2,029.3 | 2,026.1 | 71,902.5 | 60,841.9 | 60,760.6 |
| 2056 | 9,015.5 | 2,641.9 | 2,635.7 | 172,480.8 | 96,560.2 | 96,404.3 |

Annual working case:

| FY | Revenue | Total spending | Interest | Overall deficit | Public debt |
| --- | ---: | ---: | ---: | ---: | ---: |
| 2029 | 6,461.8 | 8,565.7 | 1,344.4 | 2,103.9 | 38,669.3 |
| 2030 | 7,345.1 | 9,595.0 | 1,454.3 | 2,249.8 | 40,895.4 |
| 2031 | 8,741.0 | 10,361.8 | 1,559.2 | 1,620.7 | 42,479.1 |
| 2032 | 9,282.3 | 11,113.9 | 1,657.0 | 1,831.6 | 44,265.5 |
| 2033 | 10,190.3 | 12,268.9 | 1,746.0 | 2,078.6 | 46,285.0 |
| 2034 | 11,312.1 | 13,213.6 | 1,834.1 | 1,901.5 | 48,117.7 |
| 2035 | 12,720.0 | 14,639.6 | 1,915.1 | 1,919.6 | 49,967.6 |
| 2036 | 13,533.2 | 15,962.8 | 2,010.0 | 2,429.6 | 52,330.9 |
| 2037 | 14,507.5 | 16,638.8 | 2,098.2 | 2,131.3 | 54,413.0 |
| 2038 | 15,141.8 | 17,326.4 | 2,187.2 | 2,184.6 | 56,565.1 |
| 2039 | 15,812.6 | 17,999.7 | 2,276.5 | 2,187.1 | 58,734.7 |
| 2040 | 16,560.7 | 18,586.8 | 2,364.7 | 2,026.1 | 60,760.6 |
| 2041 | 17,275.8 | 19,316.0 | 2,453.5 | 2,040.2 | 62,802.4 |
| 2042 | 18,013.3 | 20,101.7 | 2,547.6 | 2,088.5 | 64,890.6 |
| 2043 | 18,836.7 | 20,871.8 | 2,639.4 | 2,035.1 | 66,926.4 |
| 2044 | 19,612.9 | 21,683.3 | 2,726.1 | 2,070.4 | 68,996.3 |
| 2045 | 20,417.3 | 22,489.3 | 2,812.8 | 2,072.0 | 71,068.0 |
| 2046 | 21,248.6 | 23,327.9 | 2,903.4 | 2,079.3 | 73,147.6 |
| 2047 | 22,138.9 | 24,178.7 | 2,989.0 | 2,039.8 | 75,188.9 |
| 2048 | 22,990.8 | 25,067.8 | 3,072.7 | 2,077.0 | 77,266.7 |
| 2049 | 23,855.4 | 25,974.0 | 3,156.8 | 2,118.6 | 79,385.8 |
| 2050 | 24,748.6 | 26,924.1 | 3,244.6 | 2,175.5 | 81,561.4 |
| 2051 | 25,684.2 | 27,950.9 | 3,336.4 | 2,266.7 | 83,827.4 |
| 2052 | 26,650.2 | 29,020.7 | 3,433.0 | 2,370.5 | 86,197.5 |
| 2053 | 27,639.1 | 30,067.2 | 3,531.5 | 2,428.1 | 88,627.7 |
| 2054 | 28,677.1 | 31,197.5 | 3,631.7 | 2,520.4 | 91,149.4 |
| 2055 | 29,727.7 | 32,347.2 | 3,736.0 | 2,619.5 | 93,768.2 |
| 2056 | 30,909.2 | 33,544.9 | 3,846.7 | 2,635.7 | 96,404.3 |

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
