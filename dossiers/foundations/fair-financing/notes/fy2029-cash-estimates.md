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
| february | -0.0 | 0.0 | 0.0 | 100.12 | -0.0 |
| april | -73.2 | 21.9 | 0.0 | 99.96 | -155.9 |
| july | -177.4 | 49.2 | 0.0 | 99.72 | -389.2 |
| april_cash_delay | -211.5 | 160.2 | 0.0 | 99.95 | -171.4 |
| april_health_high | -60.7 | 62.6 | 10.3 | 100.15 | 27.2 |
| april_25ba | -70.1 | 33.8 | 7.4 | 100.04 | -84.9 |
| april_50ba | -67.1 | 45.8 | 14.9 | 100.11 | -13.8 |
| april_100ba | -61.0 | 69.6 | 29.7 | 100.26 | 128.2 |
| april_50ba_four_years | -67.1 | 58.0 | 44.8 | 100.52 | 383.2 |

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
| 2030 | 2,284.8 | 2,205.0 | 2,224.5 | 40,924.9 | 40,924.7 | 40,869.5 |
| 2031 | 2,375.4 | 1,613.2 | 1,611.1 | 43,263.3 | 42,500.9 | 42,443.6 |
| 2040 | 3,900.5 | 2,007.9 | 2,004.7 | 71,902.5 | 60,674.0 | 60,592.7 |
| 2056 | 9,015.5 | 2,586.9 | 2,580.7 | 172,480.8 | 95,809.1 | 95,653.2 |

Annual working case:

| FY | Revenue | Total spending | Interest | Overall deficit | Public debt |
| --- | ---: | ---: | ---: | ---: | ---: |
| 2029 | 6,461.8 | 8,565.2 | 1,344.4 | 2,103.4 | 38,668.8 |
| 2030 | 7,345.6 | 9,570.1 | 1,453.8 | 2,224.5 | 40,869.5 |
| 2031 | 8,740.9 | 10,352.0 | 1,558.0 | 1,611.1 | 42,443.6 |
| 2032 | 9,281.7 | 11,103.3 | 1,655.5 | 1,821.6 | 44,220.0 |
| 2033 | 10,189.7 | 12,256.8 | 1,744.0 | 2,067.2 | 46,228.1 |
| 2034 | 11,311.4 | 13,200.5 | 1,831.7 | 1,889.2 | 48,048.4 |
| 2035 | 12,719.4 | 14,625.8 | 1,912.1 | 1,906.4 | 49,885.1 |
| 2036 | 13,533.3 | 15,948.9 | 2,006.5 | 2,415.6 | 52,234.5 |
| 2037 | 14,508.2 | 16,624.0 | 2,094.0 | 2,115.8 | 54,301.1 |
| 2038 | 15,143.1 | 17,311.0 | 2,182.5 | 2,168.0 | 56,436.5 |
| 2039 | 15,814.2 | 17,983.4 | 2,271.0 | 2,169.2 | 58,588.2 |
| 2040 | 16,562.5 | 18,567.2 | 2,358.4 | 2,004.7 | 60,592.7 |
| 2041 | 17,278.0 | 19,295.3 | 2,446.3 | 2,017.4 | 62,611.6 |
| 2042 | 18,015.8 | 20,079.8 | 2,539.4 | 2,064.0 | 64,675.4 |
| 2043 | 18,839.6 | 20,848.4 | 2,630.2 | 2,008.8 | 66,684.9 |
| 2044 | 19,616.2 | 21,658.8 | 2,715.8 | 2,042.5 | 68,726.9 |
| 2045 | 20,421.1 | 22,464.2 | 2,801.3 | 2,043.1 | 70,769.7 |
| 2046 | 21,252.8 | 23,302.0 | 2,890.7 | 2,049.2 | 72,819.3 |
| 2047 | 22,143.5 | 24,152.0 | 2,975.0 | 2,008.5 | 74,829.2 |
| 2048 | 22,995.9 | 25,039.5 | 3,057.4 | 2,043.6 | 76,873.7 |
| 2049 | 23,860.9 | 25,944.0 | 3,140.1 | 2,083.0 | 78,957.2 |
| 2050 | 24,754.7 | 26,892.3 | 3,226.4 | 2,137.6 | 81,094.9 |
| 2051 | 25,690.9 | 27,917.2 | 3,316.5 | 2,226.3 | 83,320.5 |
| 2052 | 26,657.5 | 28,985.0 | 3,411.4 | 2,327.5 | 85,647.6 |
| 2053 | 27,647.0 | 30,029.3 | 3,508.1 | 2,382.3 | 88,032.0 |
| 2054 | 28,685.6 | 31,157.4 | 3,606.4 | 2,471.8 | 90,505.1 |
| 2055 | 29,736.9 | 32,304.7 | 3,708.6 | 2,567.7 | 93,072.1 |
| 2056 | 30,919.1 | 33,499.8 | 3,817.1 | 2,580.7 | 95,653.2 |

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
