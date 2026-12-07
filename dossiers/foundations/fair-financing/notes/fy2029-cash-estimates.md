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
| february | -0.0 | 0.0 | 0.0 | 119.80 | -0.0 |
| april | -73.2 | 21.9 | 0.0 | 119.63 | -155.9 |
| july | -177.4 | 49.2 | 0.0 | 119.39 | -389.2 |
| april_cash_delay | -211.5 | 160.2 | 0.0 | 119.62 | -171.4 |
| april_health_high | -60.7 | 62.6 | 10.3 | 119.83 | 27.2 |
| april_25ba | -70.1 | 33.8 | 7.4 | 119.71 | -84.9 |
| april_50ba | -67.1 | 45.8 | 14.9 | 119.78 | -13.8 |
| april_100ba | -61.0 | 69.6 | 29.7 | 119.93 | 128.2 |
| april_50ba_four_years | -67.1 | 58.0 | 44.8 | 120.20 | 383.2 |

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
| 2029 | 2,098.5 | 2,174.7 | 2,100.1 | 38,663.9 | 38,740.1 | 38,665.6 |
| 2030 | 2,284.8 | 2,202.8 | 2,222.2 | 40,924.9 | 40,919.2 | 40,864.0 |
| 2031 | 2,375.4 | 1,669.1 | 1,666.9 | 43,263.3 | 42,551.2 | 42,494.0 |
| 2040 | 3,900.5 | 2,519.9 | 2,516.7 | 71,902.5 | 63,725.5 | 63,644.1 |
| 2056 | 9,015.5 | 4,099.8 | 4,093.6 | 172,480.8 | 114,634.0 | 114,478.1 |

Annual working case:

| FY | Revenue | Total spending | Interest | Overall deficit | Public debt |
| --- | ---: | ---: | ---: | ---: | ---: |
| 2029 | 6,461.8 | 8,561.9 | 1,344.4 | 2,100.1 | 38,665.6 |
| 2030 | 7,381.0 | 9,603.2 | 1,453.7 | 2,222.2 | 40,864.0 |
| 2031 | 8,740.6 | 10,407.5 | 1,558.8 | 1,666.9 | 42,494.0 |
| 2032 | 9,279.2 | 11,157.5 | 1,658.5 | 1,878.2 | 44,326.9 |
| 2033 | 10,185.4 | 12,342.2 | 1,749.8 | 2,156.8 | 46,424.7 |
| 2034 | 11,305.1 | 13,322.1 | 1,841.7 | 2,017.0 | 48,372.9 |
| 2035 | 12,711.2 | 14,805.6 | 1,928.2 | 2,094.4 | 50,397.6 |
| 2036 | 13,523.4 | 16,188.3 | 2,031.1 | 2,664.9 | 52,996.3 |
| 2037 | 14,242.0 | 16,902.9 | 2,135.1 | 2,660.9 | 55,607.9 |
| 2038 | 14,865.4 | 17,625.5 | 2,246.2 | 2,760.1 | 58,335.4 |
| 2039 | 15,524.8 | 18,334.5 | 2,359.4 | 2,809.7 | 61,127.6 |
| 2040 | 16,436.5 | 18,953.2 | 2,470.1 | 2,516.7 | 63,644.1 |
| 2041 | 17,146.0 | 19,716.3 | 2,579.6 | 2,570.2 | 66,215.9 |
| 2042 | 17,877.9 | 20,538.9 | 2,696.6 | 2,661.1 | 68,876.7 |
| 2043 | 18,695.5 | 21,347.7 | 2,813.0 | 2,652.1 | 71,529.5 |
| 2044 | 19,465.9 | 22,200.4 | 2,925.9 | 2,734.5 | 74,263.6 |
| 2045 | 20,264.3 | 23,052.7 | 3,040.9 | 2,788.4 | 77,051.7 |
| 2046 | 21,089.4 | 23,939.1 | 3,162.3 | 2,849.7 | 79,901.8 |
| 2047 | 21,973.4 | 24,840.6 | 3,280.7 | 2,867.1 | 82,770.3 |
| 2048 | 22,818.9 | 25,782.5 | 3,399.5 | 2,963.6 | 85,734.8 |
| 2049 | 23,676.8 | 26,744.6 | 3,520.9 | 3,067.8 | 88,803.0 |
| 2050 | 24,563.3 | 27,753.7 | 3,648.9 | 3,190.4 | 91,993.5 |
| 2051 | 25,492.0 | 28,842.7 | 3,783.8 | 3,350.7 | 95,343.6 |
| 2052 | 26,451.0 | 29,978.2 | 3,926.7 | 3,527.2 | 98,870.4 |
| 2053 | 27,432.5 | 31,093.3 | 4,074.1 | 3,660.8 | 102,533.2 |
| 2054 | 28,463.0 | 32,296.1 | 4,226.4 | 3,833.1 | 106,367.7 |
| 2055 | 29,505.9 | 33,523.0 | 4,386.3 | 4,017.1 | 110,384.1 |
| 2056 | 30,708.7 | 34,802.3 | 4,556.2 | 4,093.6 | 114,478.1 |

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
