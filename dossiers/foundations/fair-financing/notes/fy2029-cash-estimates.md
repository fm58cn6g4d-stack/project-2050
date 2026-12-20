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
| february | -0.0 | 0.0 | 0.0 | 100.65 | -0.0 |
| april | -73.2 | 21.9 | 0.0 | 100.49 | -155.9 |
| july | -177.4 | 49.2 | 0.0 | 100.24 | -389.2 |
| april_cash_delay | -211.5 | 160.2 | 0.0 | 100.47 | -171.4 |
| april_health_high | -60.7 | 62.6 | 10.3 | 100.68 | 27.2 |
| april_25ba | -70.1 | 33.8 | 7.4 | 100.56 | -84.9 |
| april_50ba | -67.1 | 45.8 | 14.9 | 100.64 | -13.8 |
| april_100ba | -61.0 | 69.6 | 29.7 | 100.78 | 128.2 |
| april_50ba_four_years | -67.1 | 58.0 | 44.8 | 101.05 | 383.2 |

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
| 2030 | 2,284.8 | 2,211.6 | 2,231.0 | 40,924.9 | 40,931.2 | 40,876.1 |
| 2031 | 2,375.4 | 1,619.4 | 1,617.2 | 43,263.3 | 42,513.6 | 42,456.3 |
| 2040 | 3,900.5 | 2,020.7 | 2,017.5 | 71,902.5 | 60,770.4 | 60,689.0 |
| 2056 | 9,015.5 | 2,627.5 | 2,621.3 | 172,480.8 | 96,312.7 | 96,156.7 |

Annual working case:

| FY | Revenue | Total spending | Interest | Overall deficit | Public debt |
| --- | ---: | ---: | ---: | ---: | ---: |
| 2029 | 6,461.8 | 8,565.2 | 1,344.4 | 2,103.4 | 38,668.8 |
| 2030 | 7,345.1 | 9,576.2 | 1,454.0 | 2,231.0 | 40,876.1 |
| 2031 | 8,741.0 | 10,358.3 | 1,558.4 | 1,617.2 | 42,456.3 |
| 2032 | 9,281.5 | 11,109.8 | 1,656.1 | 1,828.3 | 44,239.3 |
| 2033 | 10,189.2 | 12,263.6 | 1,744.9 | 2,074.4 | 46,254.7 |
| 2034 | 11,310.8 | 13,207.6 | 1,832.9 | 1,896.9 | 48,082.8 |
| 2035 | 12,718.7 | 14,633.2 | 1,913.6 | 1,914.5 | 49,927.6 |
| 2036 | 13,532.2 | 15,956.7 | 2,008.3 | 2,424.5 | 52,285.9 |
| 2037 | 14,506.7 | 16,632.3 | 2,096.3 | 2,125.6 | 54,362.2 |
| 2038 | 15,141.2 | 17,319.9 | 2,185.1 | 2,178.7 | 56,508.4 |
| 2039 | 15,811.9 | 17,992.8 | 2,274.1 | 2,180.9 | 58,671.8 |
| 2040 | 16,559.8 | 18,577.3 | 2,362.0 | 2,017.5 | 60,689.0 |
| 2041 | 17,274.9 | 19,306.1 | 2,450.4 | 2,031.2 | 62,721.8 |
| 2042 | 18,012.3 | 20,091.3 | 2,544.1 | 2,079.0 | 64,800.6 |
| 2043 | 18,835.7 | 20,860.7 | 2,635.6 | 2,025.0 | 66,826.4 |
| 2044 | 19,611.9 | 21,672.0 | 2,721.8 | 2,060.1 | 68,886.0 |
| 2045 | 20,416.3 | 22,478.3 | 2,808.1 | 2,062.0 | 70,947.7 |
| 2046 | 21,247.5 | 23,317.1 | 2,898.3 | 2,069.6 | 73,017.7 |
| 2047 | 22,137.7 | 24,168.2 | 2,983.5 | 2,030.4 | 75,049.5 |
| 2048 | 22,989.6 | 25,056.8 | 3,066.9 | 2,067.2 | 77,117.5 |
| 2049 | 23,854.1 | 25,962.4 | 3,150.6 | 2,108.3 | 79,226.3 |
| 2050 | 24,747.3 | 26,912.0 | 3,237.9 | 2,164.6 | 81,391.0 |
| 2051 | 25,682.9 | 27,938.2 | 3,329.2 | 2,255.3 | 83,645.7 |
| 2052 | 26,648.8 | 29,007.4 | 3,425.3 | 2,358.6 | 86,003.8 |
| 2053 | 27,637.7 | 30,053.2 | 3,523.3 | 2,415.6 | 88,421.4 |
| 2054 | 28,675.6 | 31,182.9 | 3,623.0 | 2,507.3 | 90,930.1 |
| 2055 | 29,726.2 | 32,331.9 | 3,726.7 | 2,605.7 | 93,535.0 |
| 2056 | 30,907.6 | 33,528.9 | 3,836.9 | 2,621.3 | 96,156.7 |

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
