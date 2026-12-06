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
| february | -0.0 | 0.0 | 0.0 | 118.62 | -0.0 |
| april | -76.1 | 21.9 | 0.0 | 118.45 | -164.8 |
| july | -184.8 | 49.2 | 0.0 | 118.19 | -411.3 |
| april_cash_delay | -223.3 | 169.1 | 0.0 | 118.43 | -181.2 |
| april_health_high | -63.7 | 62.6 | 10.3 | 118.64 | 18.4 |
| april_25ba | -73.1 | 33.8 | 7.4 | 118.52 | -93.7 |
| april_50ba | -70.0 | 45.8 | 14.9 | 118.59 | -22.7 |
| april_100ba | -63.9 | 69.6 | 29.7 | 118.74 | 119.4 |
| april_50ba_four_years | -70.0 | 58.0 | 44.8 | 119.01 | 374.4 |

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
| 2030 | 2,284.8 | 2,221.6 | 2,241.0 | 40,924.9 | 40,950.1 | 40,891.8 |
| 2031 | 2,375.4 | 1,688.9 | 1,686.6 | 43,263.3 | 42,601.9 | 42,541.4 |
| 2040 | 3,900.5 | 2,436.0 | 2,432.6 | 71,902.5 | 63,910.9 | 63,824.9 |
| 2056 | 9,015.5 | 3,935.4 | 3,928.8 | 172,480.8 | 113,504.8 | 113,340.1 |

Annual working case:

| FY | Revenue | Total spending | Interest | Overall deficit | Public debt |
| --- | ---: | ---: | ---: | ---: | ---: |
| 2029 | 6,461.8 | 8,571.0 | 1,344.5 | 2,109.2 | 38,674.6 |
| 2030 | 7,381.0 | 9,622.0 | 1,454.4 | 2,241.0 | 40,891.8 |
| 2031 | 8,740.6 | 10,427.2 | 1,560.3 | 1,686.6 | 42,541.4 |
| 2032 | 9,279.2 | 11,207.1 | 1,661.2 | 1,927.8 | 44,424.0 |
| 2033 | 10,185.4 | 12,410.6 | 1,754.8 | 2,225.2 | 46,590.1 |
| 2034 | 11,305.1 | 13,394.4 | 1,849.4 | 2,089.2 | 48,610.5 |
| 2035 | 12,675.2 | 14,893.6 | 1,939.8 | 2,218.4 | 50,759.3 |
| 2036 | 13,448.6 | 16,140.6 | 2,045.6 | 2,692.0 | 53,385.0 |
| 2037 | 14,164.4 | 16,815.2 | 2,150.3 | 2,650.8 | 55,986.6 |
| 2038 | 14,784.9 | 17,502.5 | 2,260.4 | 2,717.5 | 58,671.5 |
| 2039 | 15,441.3 | 18,179.8 | 2,371.4 | 2,738.5 | 61,392.5 |
| 2040 | 16,349.8 | 18,782.4 | 2,479.0 | 2,432.6 | 63,824.9 |
| 2041 | 17,065.8 | 19,565.4 | 2,585.4 | 2,499.5 | 66,326.1 |
| 2042 | 17,804.8 | 20,404.5 | 2,699.8 | 2,599.7 | 68,925.5 |
| 2043 | 18,630.5 | 21,225.5 | 2,813.8 | 2,595.0 | 71,521.2 |
| 2044 | 19,407.7 | 22,087.3 | 2,924.4 | 2,679.6 | 74,200.3 |
| 2045 | 20,213.0 | 22,945.9 | 3,037.2 | 2,732.9 | 76,932.9 |
| 2046 | 21,047.3 | 23,838.8 | 3,156.3 | 2,791.6 | 79,724.8 |
| 2047 | 21,942.3 | 24,738.4 | 3,272.0 | 2,796.1 | 82,522.3 |
| 2048 | 22,796.7 | 25,678.7 | 3,387.7 | 2,882.0 | 85,405.2 |
| 2049 | 23,584.2 | 26,636.9 | 3,507.2 | 3,052.7 | 88,458.4 |
| 2050 | 24,475.6 | 27,641.4 | 3,634.3 | 3,165.8 | 91,624.3 |
| 2051 | 25,415.4 | 28,725.6 | 3,767.9 | 3,310.2 | 94,933.8 |
| 2052 | 26,387.7 | 29,855.3 | 3,908.7 | 3,467.6 | 98,401.0 |
| 2053 | 27,381.2 | 30,963.9 | 4,053.3 | 3,582.7 | 101,985.8 |
| 2054 | 28,521.8 | 32,157.1 | 4,200.0 | 3,635.3 | 105,622.4 |
| 2055 | 29,582.1 | 33,371.3 | 4,351.2 | 3,789.2 | 109,410.9 |
| 2056 | 30,709.5 | 34,638.3 | 4,513.0 | 3,928.8 | 113,340.1 |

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
