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
| february | -0.0 | 0.0 | 0.0 | 99.65 | -0.0 |
| april | -73.2 | 21.9 | 0.0 | 99.48 | -155.9 |
| july | -177.4 | 49.2 | 0.0 | 99.24 | -389.2 |
| april_cash_delay | -211.5 | 160.2 | 0.0 | 99.47 | -171.4 |
| april_health_high | -60.7 | 62.6 | 10.3 | 99.67 | 27.2 |
| april_25ba | -70.1 | 33.8 | 7.4 | 99.56 | -84.9 |
| april_50ba | -67.1 | 45.8 | 14.9 | 99.63 | -13.8 |
| april_100ba | -61.0 | 69.6 | 29.7 | 99.78 | 128.2 |
| april_50ba_four_years | -67.1 | 58.0 | 44.8 | 100.05 | 383.2 |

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
| 2031 | 2,375.4 | 1,581.8 | 1,579.6 | 43,263.3 | 42,437.4 | 42,380.1 |
| 2040 | 3,900.5 | 1,993.4 | 1,990.2 | 71,902.5 | 60,382.6 | 60,301.2 |
| 2056 | 9,015.5 | 2,580.8 | 2,574.6 | 172,480.8 | 95,351.0 | 95,195.1 |

Annual working case:

| FY | Revenue | Total spending | Interest | Overall deficit | Public debt |
| --- | ---: | ---: | ---: | ---: | ---: |
| 2029 | 6,461.8 | 8,565.2 | 1,344.4 | 2,103.4 | 38,668.8 |
| 2030 | 7,378.9 | 9,571.4 | 1,453.2 | 2,192.5 | 40,837.5 |
| 2031 | 8,780.2 | 10,359.8 | 1,556.2 | 1,579.6 | 42,380.1 |
| 2032 | 9,319.1 | 11,108.5 | 1,652.5 | 1,789.3 | 44,124.2 |
| 2033 | 10,226.6 | 12,261.2 | 1,739.8 | 2,034.6 | 46,099.7 |
| 2034 | 11,347.9 | 13,203.9 | 1,826.2 | 1,856.0 | 47,886.8 |
| 2035 | 12,755.7 | 14,628.2 | 1,905.3 | 1,872.5 | 49,689.7 |
| 2036 | 13,569.5 | 15,950.4 | 1,998.3 | 2,380.9 | 52,004.4 |
| 2037 | 14,524.8 | 16,624.7 | 2,084.6 | 2,099.9 | 54,055.0 |
| 2038 | 15,159.1 | 17,311.5 | 2,172.4 | 2,152.4 | 56,174.8 |
| 2039 | 15,829.6 | 17,983.6 | 2,260.3 | 2,154.0 | 58,311.3 |
| 2040 | 16,577.9 | 18,568.1 | 2,347.1 | 1,990.2 | 60,301.2 |
| 2041 | 17,293.0 | 19,296.1 | 2,434.3 | 2,003.1 | 62,306.0 |
| 2042 | 18,030.3 | 20,080.4 | 2,526.8 | 2,050.1 | 64,355.8 |
| 2043 | 18,853.8 | 20,849.0 | 2,617.0 | 1,995.2 | 66,351.7 |
| 2044 | 19,630.1 | 21,659.3 | 2,702.0 | 2,029.2 | 68,380.3 |
| 2045 | 20,434.7 | 22,466.0 | 2,787.0 | 2,031.4 | 70,411.4 |
| 2046 | 21,266.1 | 23,303.9 | 2,875.9 | 2,037.8 | 72,449.6 |
| 2047 | 22,156.6 | 24,154.1 | 2,959.7 | 1,997.5 | 74,448.5 |
| 2048 | 23,008.8 | 25,041.8 | 3,041.7 | 2,033.0 | 76,482.3 |
| 2049 | 23,873.6 | 25,946.4 | 3,124.0 | 2,072.8 | 78,555.6 |
| 2050 | 24,767.2 | 26,895.0 | 3,209.8 | 2,127.8 | 80,683.6 |
| 2051 | 25,703.1 | 27,920.1 | 3,299.6 | 2,217.0 | 82,899.9 |
| 2052 | 26,669.5 | 28,988.3 | 3,394.1 | 2,318.7 | 85,218.2 |
| 2053 | 27,658.8 | 30,032.9 | 3,490.4 | 2,374.1 | 87,594.4 |
| 2054 | 28,697.2 | 31,161.4 | 3,588.4 | 2,464.2 | 90,060.0 |
| 2055 | 29,748.3 | 32,309.2 | 3,690.3 | 2,560.9 | 92,620.1 |
| 2056 | 30,930.3 | 33,504.8 | 3,798.5 | 2,574.6 | 95,195.1 |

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
