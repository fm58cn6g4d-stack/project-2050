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
| february | -0.0 | 0.0 | 0.0 | 99.09 | -0.0 |
| april | -73.2 | 21.9 | 0.0 | 98.92 | -155.9 |
| july | -177.4 | 49.2 | 0.0 | 98.68 | -389.2 |
| april_cash_delay | -211.5 | 160.2 | 0.0 | 98.91 | -171.4 |
| april_health_high | -60.7 | 62.6 | 10.3 | 99.12 | 27.2 |
| april_25ba | -70.1 | 33.8 | 7.4 | 99.00 | -84.9 |
| april_50ba | -67.1 | 45.8 | 14.9 | 99.07 | -13.8 |
| april_100ba | -61.0 | 69.6 | 29.7 | 99.22 | 128.2 |
| april_50ba_four_years | -67.1 | 58.0 | 44.8 | 99.49 | 383.2 |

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
| 2030 | 2,284.8 | 2,172.1 | 2,191.6 | 40,924.9 | 40,891.8 | 40,836.6 |
| 2031 | 2,375.4 | 1,573.0 | 1,570.9 | 43,263.3 | 42,427.8 | 42,370.5 |
| 2040 | 3,900.5 | 1,979.2 | 1,976.1 | 71,902.5 | 60,278.1 | 60,196.8 |
| 2056 | 9,015.5 | 2,539.6 | 2,533.4 | 172,480.8 | 94,816.0 | 94,660.1 |

Annual working case:

| FY | Revenue | Total spending | Interest | Overall deficit | Public debt |
| --- | ---: | ---: | ---: | ---: | ---: |
| 2029 | 6,461.8 | 8,565.2 | 1,344.4 | 2,103.4 | 38,668.8 |
| 2030 | 7,377.9 | 9,569.5 | 1,453.2 | 2,191.6 | 40,836.6 |
| 2031 | 8,779.1 | 10,350.0 | 1,556.0 | 1,570.9 | 42,370.5 |
| 2032 | 9,318.1 | 11,099.7 | 1,651.9 | 1,781.7 | 44,106.9 |
| 2033 | 10,225.5 | 12,251.8 | 1,739.0 | 2,026.3 | 46,074.2 |
| 2034 | 11,346.7 | 13,193.8 | 1,825.0 | 1,847.1 | 47,852.4 |
| 2035 | 12,754.5 | 14,617.4 | 1,903.8 | 1,862.9 | 49,645.7 |
| 2036 | 13,568.2 | 15,938.8 | 1,996.4 | 2,370.6 | 51,950.1 |
| 2037 | 14,523.5 | 16,612.2 | 2,082.2 | 2,088.7 | 53,989.5 |
| 2038 | 15,157.7 | 17,298.1 | 2,169.5 | 2,140.4 | 56,097.3 |
| 2039 | 15,828.2 | 17,969.3 | 2,256.9 | 2,141.1 | 58,220.9 |
| 2040 | 16,575.9 | 18,552.0 | 2,343.2 | 1,976.1 | 60,196.8 |
| 2041 | 17,290.9 | 19,278.9 | 2,429.8 | 1,988.0 | 62,186.4 |
| 2042 | 18,028.2 | 20,062.1 | 2,521.7 | 2,033.9 | 64,220.0 |
| 2043 | 18,851.6 | 20,829.4 | 2,611.2 | 1,977.8 | 66,198.5 |
| 2044 | 19,627.8 | 21,638.4 | 2,695.4 | 2,010.7 | 68,208.7 |
| 2045 | 20,432.2 | 22,442.5 | 2,779.6 | 2,010.3 | 70,218.7 |
| 2046 | 21,263.6 | 23,278.9 | 2,867.6 | 2,015.3 | 72,234.3 |
| 2047 | 22,154.0 | 24,127.5 | 2,950.5 | 1,973.5 | 74,209.3 |
| 2048 | 23,006.1 | 25,013.6 | 3,031.4 | 2,007.5 | 76,217.6 |
| 2049 | 23,870.8 | 25,916.5 | 3,112.6 | 2,045.7 | 78,263.8 |
| 2050 | 24,764.3 | 26,863.3 | 3,197.4 | 2,099.0 | 80,362.9 |
| 2051 | 25,700.1 | 27,886.5 | 3,285.9 | 2,186.4 | 82,548.6 |
| 2052 | 26,666.4 | 28,952.6 | 3,379.1 | 2,286.2 | 84,834.4 |
| 2053 | 27,655.6 | 29,995.2 | 3,474.0 | 2,339.6 | 87,176.1 |
| 2054 | 28,693.9 | 31,121.5 | 3,570.5 | 2,427.6 | 89,605.0 |
| 2055 | 29,744.9 | 32,266.9 | 3,670.9 | 2,522.0 | 92,126.3 |
| 2056 | 30,926.7 | 33,460.1 | 3,777.5 | 2,533.4 | 94,660.1 |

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
