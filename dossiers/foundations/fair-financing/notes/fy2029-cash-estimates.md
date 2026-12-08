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
| february | -0.0 | 0.0 | 0.0 | 120.12 | -0.0 |
| april | -73.2 | 21.9 | 0.0 | 119.96 | -155.9 |
| july | -177.4 | 49.2 | 0.0 | 119.72 | -389.2 |
| april_cash_delay | -211.5 | 160.2 | 0.0 | 119.94 | -171.4 |
| april_health_high | -60.7 | 62.6 | 10.3 | 120.15 | 27.2 |
| april_25ba | -70.1 | 33.8 | 7.4 | 120.03 | -84.9 |
| april_50ba | -67.1 | 45.8 | 14.9 | 120.11 | -13.8 |
| april_100ba | -61.0 | 69.6 | 29.7 | 120.26 | 128.2 |
| april_50ba_four_years | -67.1 | 58.0 | 44.8 | 120.52 | 383.2 |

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
| 2030 | 2,284.8 | 2,204.1 | 2,223.5 | 40,924.9 | 40,923.7 | 40,868.6 |
| 2031 | 2,375.4 | 1,650.3 | 1,648.1 | 43,263.3 | 42,537.0 | 42,479.7 |
| 2040 | 3,900.5 | 2,529.0 | 2,525.8 | 71,902.5 | 63,734.2 | 63,652.9 |
| 2056 | 9,015.5 | 4,156.4 | 4,150.1 | 172,480.8 | 114,945.9 | 114,790.0 |

Annual working case:

| FY | Revenue | Total spending | Interest | Overall deficit | Public debt |
| --- | ---: | ---: | ---: | ---: | ---: |
| 2029 | 6,461.8 | 8,565.2 | 1,344.4 | 2,103.4 | 38,668.8 |
| 2030 | 7,381.0 | 9,604.5 | 1,453.8 | 2,223.5 | 40,868.6 |
| 2031 | 8,740.5 | 10,388.6 | 1,558.7 | 1,648.1 | 42,479.7 |
| 2032 | 9,279.1 | 11,155.1 | 1,657.9 | 1,876.0 | 44,310.4 |
| 2033 | 10,185.1 | 12,337.9 | 1,749.1 | 2,152.8 | 46,404.2 |
| 2034 | 11,305.0 | 13,318.9 | 1,840.9 | 2,013.9 | 48,349.3 |
| 2035 | 12,711.1 | 14,803.9 | 1,927.3 | 2,092.8 | 50,372.4 |
| 2036 | 13,523.3 | 16,192.5 | 2,030.2 | 2,669.2 | 52,975.4 |
| 2037 | 14,241.9 | 16,908.4 | 2,134.3 | 2,666.5 | 55,592.6 |
| 2038 | 14,865.4 | 17,632.3 | 2,245.7 | 2,766.9 | 58,327.0 |
| 2039 | 15,524.8 | 18,342.6 | 2,359.3 | 2,817.8 | 61,127.3 |
| 2040 | 16,436.4 | 18,962.2 | 2,470.2 | 2,525.8 | 63,652.9 |
| 2041 | 17,146.0 | 19,725.9 | 2,580.1 | 2,579.9 | 66,234.4 |
| 2042 | 17,877.8 | 20,549.3 | 2,697.5 | 2,671.5 | 68,905.6 |
| 2043 | 18,695.5 | 21,358.8 | 2,814.4 | 2,663.3 | 71,569.6 |
| 2044 | 19,465.8 | 22,212.4 | 2,927.8 | 2,746.6 | 74,315.7 |
| 2045 | 20,264.2 | 23,065.6 | 3,043.2 | 2,801.4 | 77,116.8 |
| 2046 | 21,089.3 | 23,952.9 | 3,165.2 | 2,863.6 | 79,980.7 |
| 2047 | 21,973.4 | 24,855.4 | 3,284.2 | 2,882.0 | 82,864.1 |
| 2048 | 22,818.8 | 25,798.4 | 3,403.6 | 2,979.5 | 85,844.5 |
| 2049 | 23,676.8 | 26,761.6 | 3,525.7 | 3,084.8 | 88,929.8 |
| 2050 | 24,563.2 | 27,771.8 | 3,654.4 | 3,208.5 | 92,138.5 |
| 2051 | 25,491.9 | 28,862.0 | 3,790.1 | 3,370.1 | 95,507.9 |
| 2052 | 26,450.9 | 29,998.7 | 3,933.8 | 3,547.9 | 99,055.3 |
| 2053 | 27,432.5 | 31,115.2 | 4,082.1 | 3,682.8 | 102,740.1 |
| 2054 | 28,462.9 | 32,319.5 | 4,235.3 | 3,856.6 | 106,598.1 |
| 2055 | 29,505.8 | 33,547.9 | 4,396.3 | 4,042.1 | 110,639.4 |
| 2056 | 30,679.2 | 34,829.3 | 4,567.8 | 4,150.1 | 114,790.0 |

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
