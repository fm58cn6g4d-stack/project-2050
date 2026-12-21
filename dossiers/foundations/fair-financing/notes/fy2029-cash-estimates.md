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
| february | -0.0 | 0.0 | 0.0 | 100.87 | -0.0 |
| april | -73.2 | 21.9 | 0.0 | 100.71 | -155.9 |
| july | -177.4 | 49.2 | 0.0 | 100.46 | -389.2 |
| april_cash_delay | -211.5 | 160.2 | 0.0 | 100.69 | -171.4 |
| april_health_high | -60.7 | 62.6 | 10.3 | 100.90 | 27.2 |
| april_25ba | -70.1 | 33.8 | 7.4 | 100.78 | -84.9 |
| april_50ba | -67.1 | 45.8 | 14.9 | 100.85 | -13.8 |
| april_100ba | -61.0 | 69.6 | 29.7 | 101.00 | 128.2 |
| april_50ba_four_years | -67.1 | 58.0 | 44.8 | 101.27 | 383.2 |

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
| 2029 | 2,098.5 | 2,178.0 | 2,103.4 | 38,663.9 | 38,743.4 | 38,668.8 |
| 2030 | 2,284.8 | 2,212.1 | 2,231.5 | 40,924.9 | 40,931.7 | 40,876.6 |
| 2031 | 2,375.4 | 1,620.7 | 1,618.5 | 43,263.3 | 42,515.4 | 42,458.1 |
| 2040 | 3,900.5 | 2,026.9 | 2,023.7 | 71,902.5 | 60,815.1 | 60,733.7 |
| 2056 | 9,015.5 | 2,642.3 | 2,636.1 | 172,480.8 | 96,521.2 | 96,365.3 |

Annual working case:

| FY | Revenue | Total spending | Interest | Overall deficit | Public debt |
| --- | ---: | ---: | ---: | ---: | ---: |
| 2029 | 6,461.8 | 8,565.2 | 1,344.4 | 2,103.4 | 38,668.8 |
| 2030 | 7,345.1 | 9,576.7 | 1,454.0 | 2,231.5 | 40,876.6 |
| 2031 | 8,741.0 | 10,359.6 | 1,558.4 | 1,618.5 | 42,458.1 |
| 2032 | 9,281.5 | 11,112.3 | 1,656.2 | 1,830.8 | 44,243.7 |
| 2033 | 10,189.2 | 12,267.2 | 1,745.1 | 2,078.0 | 46,262.6 |
| 2034 | 11,310.8 | 13,211.9 | 1,833.3 | 1,901.2 | 48,095.0 |
| 2035 | 12,718.7 | 14,637.8 | 1,914.2 | 1,919.2 | 49,944.5 |
| 2036 | 13,532.2 | 15,961.6 | 2,009.1 | 2,429.4 | 52,307.7 |
| 2037 | 14,506.7 | 16,637.6 | 2,097.2 | 2,130.8 | 54,389.3 |
| 2038 | 15,141.2 | 17,325.4 | 2,186.3 | 2,184.2 | 56,541.0 |
| 2039 | 15,811.9 | 17,998.7 | 2,275.5 | 2,186.8 | 58,710.2 |
| 2040 | 16,559.8 | 18,583.5 | 2,363.7 | 2,023.7 | 60,733.7 |
| 2041 | 17,274.9 | 19,312.7 | 2,452.3 | 2,037.8 | 62,773.1 |
| 2042 | 18,012.3 | 20,098.3 | 2,546.3 | 2,086.0 | 64,858.9 |
| 2043 | 18,835.7 | 20,868.1 | 2,638.1 | 2,032.4 | 66,892.0 |
| 2044 | 19,611.9 | 21,679.8 | 2,724.7 | 2,067.9 | 68,959.4 |
| 2045 | 20,416.3 | 22,486.5 | 2,811.3 | 2,070.3 | 71,029.4 |
| 2046 | 21,247.5 | 23,325.8 | 2,901.8 | 2,078.3 | 73,108.1 |
| 2047 | 22,137.7 | 24,177.4 | 2,987.4 | 2,039.6 | 75,149.1 |
| 2048 | 22,989.6 | 25,066.5 | 3,071.1 | 2,076.9 | 77,226.8 |
| 2049 | 23,854.1 | 25,972.6 | 3,155.2 | 2,118.5 | 79,345.8 |
| 2050 | 24,747.3 | 26,922.8 | 3,243.0 | 2,175.4 | 81,521.4 |
| 2051 | 25,682.9 | 27,949.6 | 3,334.7 | 2,266.7 | 83,787.4 |
| 2052 | 26,648.8 | 29,019.4 | 3,431.4 | 2,370.6 | 86,157.6 |
| 2053 | 27,637.7 | 30,065.9 | 3,529.9 | 2,428.2 | 88,587.9 |
| 2054 | 28,675.6 | 31,196.2 | 3,630.1 | 2,520.6 | 91,109.8 |
| 2055 | 29,726.2 | 32,346.0 | 3,734.4 | 2,619.8 | 93,728.8 |
| 2056 | 30,907.6 | 33,543.6 | 3,845.1 | 2,636.1 | 96,365.3 |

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
