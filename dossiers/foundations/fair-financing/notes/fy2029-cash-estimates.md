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
| february | -0.0 | 0.0 | 0.0 | 100.20 | -0.0 |
| april | -73.2 | 21.9 | 0.0 | 100.04 | -155.9 |
| july | -177.4 | 49.2 | 0.0 | 99.79 | -389.2 |
| april_cash_delay | -211.5 | 160.2 | 0.0 | 100.02 | -171.4 |
| april_health_high | -60.7 | 62.6 | 10.3 | 100.23 | 27.2 |
| april_25ba | -70.1 | 33.8 | 7.4 | 100.11 | -84.9 |
| april_50ba | -67.1 | 45.8 | 14.9 | 100.19 | -13.8 |
| april_100ba | -61.0 | 69.6 | 29.7 | 100.33 | 128.2 |
| april_50ba_four_years | -67.1 | 58.0 | 44.8 | 100.60 | 383.2 |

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
| 2030 | 2,284.8 | 2,204.9 | 2,224.3 | 40,924.9 | 40,924.5 | 40,869.3 |
| 2031 | 2,375.4 | 1,612.8 | 1,610.6 | 43,263.3 | 42,500.3 | 42,443.0 |
| 2040 | 3,900.5 | 2,006.7 | 2,003.6 | 71,902.5 | 60,665.7 | 60,584.4 |
| 2056 | 9,015.5 | 2,597.8 | 2,591.6 | 172,480.8 | 95,882.3 | 95,726.4 |

Annual working case:

| FY | Revenue | Total spending | Interest | Overall deficit | Public debt |
| --- | ---: | ---: | ---: | ---: | ---: |
| 2029 | 6,461.8 | 8,565.2 | 1,344.4 | 2,103.4 | 38,668.8 |
| 2030 | 7,345.8 | 9,570.1 | 1,453.8 | 2,224.3 | 40,869.3 |
| 2031 | 8,741.4 | 10,352.0 | 1,558.0 | 1,610.6 | 42,443.0 |
| 2032 | 9,282.2 | 11,103.2 | 1,655.4 | 1,821.0 | 44,218.7 |
| 2033 | 10,190.2 | 12,256.8 | 1,744.0 | 2,066.6 | 46,226.3 |
| 2034 | 11,312.0 | 13,200.4 | 1,831.6 | 1,888.5 | 48,045.9 |
| 2035 | 12,720.0 | 14,625.6 | 1,912.0 | 1,905.6 | 49,881.8 |
| 2036 | 13,534.0 | 15,948.8 | 2,006.4 | 2,414.8 | 52,230.4 |
| 2037 | 14,508.9 | 16,623.8 | 2,093.9 | 2,114.9 | 54,296.1 |
| 2038 | 15,143.9 | 17,310.8 | 2,182.2 | 2,167.0 | 56,430.5 |
| 2039 | 15,815.0 | 17,983.1 | 2,270.8 | 2,168.1 | 58,581.0 |
| 2040 | 16,563.4 | 18,566.9 | 2,358.1 | 2,003.6 | 60,584.4 |
| 2041 | 17,278.0 | 19,295.0 | 2,445.9 | 2,017.0 | 62,602.9 |
| 2042 | 18,015.1 | 20,079.4 | 2,539.0 | 2,064.4 | 64,667.0 |
| 2043 | 18,838.2 | 20,848.1 | 2,629.9 | 2,009.9 | 66,677.6 |
| 2044 | 19,614.2 | 21,658.5 | 2,715.5 | 2,044.3 | 68,721.4 |
| 2045 | 20,418.4 | 22,464.0 | 2,801.1 | 2,045.6 | 70,766.8 |
| 2046 | 21,249.5 | 23,301.9 | 2,890.6 | 2,052.4 | 72,819.6 |
| 2047 | 22,139.7 | 24,152.1 | 2,975.1 | 2,012.4 | 74,833.4 |
| 2048 | 22,991.5 | 25,039.8 | 3,057.7 | 2,048.3 | 76,882.5 |
| 2049 | 23,856.0 | 25,944.4 | 3,140.6 | 2,088.4 | 78,971.4 |
| 2050 | 24,749.3 | 26,893.0 | 3,227.1 | 2,143.7 | 81,115.2 |
| 2051 | 25,685.0 | 27,918.1 | 3,317.5 | 2,233.2 | 83,347.6 |
| 2052 | 26,651.1 | 28,986.2 | 3,412.7 | 2,335.1 | 85,682.3 |
| 2053 | 27,640.2 | 30,030.9 | 3,509.7 | 2,390.7 | 88,075.1 |
| 2054 | 28,678.4 | 31,159.3 | 3,608.4 | 2,480.9 | 90,557.4 |
| 2055 | 29,729.2 | 32,307.0 | 3,710.9 | 2,577.8 | 93,134.4 |
| 2056 | 30,911.0 | 33,502.5 | 3,819.9 | 2,591.6 | 95,726.4 |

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
