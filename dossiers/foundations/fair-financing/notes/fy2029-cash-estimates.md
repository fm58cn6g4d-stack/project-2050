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
| february | -0.0 | 0.0 | 0.0 | 120.17 | -0.0 |
| april | -73.2 | 21.9 | 0.0 | 120.01 | -155.9 |
| july | -177.4 | 49.2 | 0.0 | 119.76 | -389.2 |
| april_cash_delay | -211.5 | 160.2 | 0.0 | 119.99 | -171.4 |
| april_health_high | -60.7 | 62.6 | 10.3 | 120.20 | 27.2 |
| april_25ba | -70.1 | 33.8 | 7.4 | 120.08 | -84.9 |
| april_50ba | -67.1 | 45.8 | 14.9 | 120.16 | -13.8 |
| april_100ba | -61.0 | 69.6 | 29.7 | 120.30 | 128.2 |
| april_50ba_four_years | -67.1 | 58.0 | 44.8 | 120.57 | 383.2 |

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
| 2030 | 2,284.8 | 2,204.0 | 2,223.4 | 40,924.9 | 40,923.6 | 40,868.5 |
| 2031 | 2,375.4 | 1,649.2 | 1,647.1 | 43,263.3 | 42,535.9 | 42,478.6 |
| 2040 | 3,900.5 | 2,530.6 | 2,527.4 | 71,902.5 | 63,739.6 | 63,658.2 |
| 2056 | 9,015.5 | 4,160.1 | 4,153.8 | 172,480.8 | 114,990.5 | 114,834.6 |

Annual working case:

| FY | Revenue | Total spending | Interest | Overall deficit | Public debt |
| --- | ---: | ---: | ---: | ---: | ---: |
| 2029 | 6,461.8 | 8,565.2 | 1,344.4 | 2,103.4 | 38,668.8 |
| 2030 | 7,380.9 | 9,604.3 | 1,453.8 | 2,223.4 | 40,868.5 |
| 2031 | 8,741.4 | 10,388.5 | 1,558.6 | 1,647.1 | 42,478.6 |
| 2032 | 9,278.9 | 11,155.0 | 1,657.8 | 1,876.1 | 44,309.4 |
| 2033 | 10,184.7 | 12,337.8 | 1,749.1 | 2,153.1 | 46,403.5 |
| 2034 | 11,304.4 | 13,318.8 | 1,840.8 | 2,014.5 | 48,349.1 |
| 2035 | 12,710.4 | 14,803.9 | 1,927.3 | 2,093.5 | 50,372.9 |
| 2036 | 13,522.5 | 16,192.6 | 2,030.3 | 2,670.1 | 52,976.8 |
| 2037 | 14,241.0 | 16,908.4 | 2,134.4 | 2,667.4 | 55,594.9 |
| 2038 | 14,864.5 | 17,632.2 | 2,245.8 | 2,767.7 | 58,330.1 |
| 2039 | 15,523.9 | 18,342.4 | 2,359.4 | 2,818.5 | 61,131.0 |
| 2040 | 16,435.6 | 18,963.0 | 2,470.4 | 2,527.4 | 63,658.2 |
| 2041 | 17,145.1 | 19,726.7 | 2,580.4 | 2,581.6 | 66,241.5 |
| 2042 | 17,876.9 | 20,550.2 | 2,697.8 | 2,673.3 | 68,914.5 |
| 2043 | 18,694.5 | 21,359.6 | 2,814.8 | 2,665.1 | 71,580.3 |
| 2044 | 19,464.8 | 22,213.2 | 2,928.2 | 2,748.4 | 74,328.2 |
| 2045 | 20,263.2 | 23,066.5 | 3,043.8 | 2,803.3 | 77,131.2 |
| 2046 | 21,088.3 | 23,953.9 | 3,165.8 | 2,865.6 | 79,997.1 |
| 2047 | 21,972.3 | 24,856.4 | 3,284.9 | 2,884.1 | 82,882.6 |
| 2048 | 22,817.7 | 25,799.5 | 3,404.4 | 2,981.8 | 85,865.2 |
| 2049 | 23,675.6 | 26,762.8 | 3,526.6 | 3,087.2 | 88,952.9 |
| 2050 | 24,562.0 | 27,773.1 | 3,655.4 | 3,211.1 | 92,164.1 |
| 2051 | 25,490.7 | 28,863.5 | 3,791.2 | 3,372.8 | 95,536.2 |
| 2052 | 26,449.6 | 30,000.3 | 3,935.0 | 3,550.7 | 99,086.5 |
| 2053 | 27,431.1 | 31,117.0 | 4,083.4 | 3,685.8 | 102,774.4 |
| 2054 | 28,461.5 | 32,321.3 | 4,236.8 | 3,859.8 | 106,635.6 |
| 2055 | 29,504.3 | 33,549.9 | 4,397.9 | 4,045.5 | 110,680.4 |
| 2056 | 30,677.7 | 34,831.5 | 4,569.6 | 4,153.8 | 114,834.6 |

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
