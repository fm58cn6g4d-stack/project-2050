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
| february | -0.0 | 0.0 | 0.0 | 99.07 | -0.0 |
| april | -73.2 | 21.9 | 0.0 | 98.91 | -155.9 |
| july | -177.4 | 49.2 | 0.0 | 98.66 | -389.2 |
| april_cash_delay | -211.5 | 160.2 | 0.0 | 98.89 | -171.4 |
| april_health_high | -60.7 | 62.6 | 10.3 | 99.10 | 27.2 |
| april_25ba | -70.1 | 33.8 | 7.4 | 98.98 | -84.9 |
| april_50ba | -67.1 | 45.8 | 14.9 | 99.06 | -13.8 |
| april_100ba | -61.0 | 69.6 | 29.7 | 99.20 | 128.2 |
| april_50ba_four_years | -67.1 | 58.0 | 44.8 | 99.47 | 383.2 |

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
| 2030 | 2,284.8 | 2,173.0 | 2,192.5 | 40,924.9 | 40,892.7 | 40,837.5 |
| 2031 | 2,375.4 | 1,573.7 | 1,571.6 | 43,263.3 | 42,429.4 | 42,372.1 |
| 2040 | 3,900.5 | 1,978.1 | 1,974.9 | 71,902.5 | 60,268.7 | 60,187.4 |
| 2056 | 9,015.5 | 2,539.6 | 2,533.3 | 172,480.8 | 94,800.0 | 94,644.1 |

Annual working case:

| FY | Revenue | Total spending | Interest | Overall deficit | Public debt |
| --- | ---: | ---: | ---: | ---: | ---: |
| 2029 | 6,461.8 | 8,565.2 | 1,344.4 | 2,103.4 | 38,668.8 |
| 2030 | 7,378.9 | 9,571.4 | 1,453.2 | 2,192.5 | 40,837.5 |
| 2031 | 8,780.2 | 10,351.7 | 1,556.0 | 1,571.6 | 42,372.1 |
| 2032 | 9,319.1 | 11,099.8 | 1,652.0 | 1,780.6 | 44,107.4 |
| 2033 | 10,226.6 | 12,251.8 | 1,739.0 | 2,025.2 | 46,073.6 |
| 2034 | 11,347.9 | 13,193.8 | 1,825.0 | 1,845.9 | 47,850.7 |
| 2035 | 12,755.7 | 14,617.4 | 1,903.7 | 1,861.7 | 49,642.8 |
| 2036 | 13,569.5 | 15,938.9 | 1,996.3 | 2,369.3 | 51,945.9 |
| 2037 | 14,524.8 | 16,612.3 | 2,082.0 | 2,087.4 | 53,984.0 |
| 2038 | 15,159.1 | 17,298.1 | 2,169.3 | 2,139.0 | 56,090.5 |
| 2039 | 15,829.6 | 17,969.3 | 2,256.6 | 2,139.7 | 58,212.7 |
| 2040 | 16,577.9 | 18,552.8 | 2,342.8 | 1,974.9 | 60,187.4 |
| 2041 | 17,293.0 | 19,279.7 | 2,429.4 | 1,986.8 | 62,175.8 |
| 2042 | 18,030.3 | 20,062.9 | 2,521.2 | 2,032.6 | 64,208.1 |
| 2043 | 18,853.8 | 20,830.3 | 2,610.7 | 1,976.5 | 66,185.3 |
| 2044 | 19,630.1 | 21,639.4 | 2,694.9 | 2,009.2 | 68,194.0 |
| 2045 | 20,434.7 | 22,444.8 | 2,779.0 | 2,010.1 | 70,203.8 |
| 2046 | 21,266.1 | 23,281.3 | 2,867.0 | 2,015.2 | 72,219.4 |
| 2047 | 22,156.6 | 24,130.0 | 2,949.9 | 1,973.4 | 74,194.1 |
| 2048 | 23,008.8 | 25,016.1 | 3,030.8 | 2,007.3 | 76,202.3 |
| 2049 | 23,873.6 | 25,919.1 | 3,112.0 | 2,045.6 | 78,248.3 |
| 2050 | 24,767.2 | 26,866.0 | 3,196.7 | 2,098.9 | 80,347.3 |
| 2051 | 25,703.1 | 27,889.4 | 3,285.2 | 2,186.3 | 82,532.9 |
| 2052 | 26,669.5 | 28,955.6 | 3,378.4 | 2,286.1 | 84,818.6 |
| 2053 | 27,658.8 | 29,998.3 | 3,473.4 | 2,339.5 | 87,160.2 |
| 2054 | 28,697.2 | 31,124.7 | 3,569.9 | 2,427.5 | 89,589.0 |
| 2055 | 29,748.3 | 32,270.3 | 3,670.2 | 2,522.0 | 92,110.3 |
| 2056 | 30,930.3 | 33,463.6 | 3,776.8 | 2,533.3 | 94,644.1 |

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
