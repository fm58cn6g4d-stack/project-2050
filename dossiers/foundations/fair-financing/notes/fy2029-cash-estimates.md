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
| february | -0.0 | 0.0 | 0.0 | 96.64 | -0.0 |
| april | -73.2 | 21.9 | 0.0 | 96.47 | -155.9 |
| july | -177.4 | 49.2 | 0.0 | 96.23 | -389.2 |
| april_cash_delay | -211.5 | 160.2 | 0.0 | 96.46 | -171.4 |
| april_health_high | -60.7 | 62.6 | 10.3 | 96.66 | 27.2 |
| april_25ba | -70.1 | 33.8 | 7.4 | 96.55 | -84.9 |
| april_50ba | -67.1 | 45.8 | 14.9 | 96.62 | -13.8 |
| april_100ba | -61.0 | 69.6 | 29.7 | 96.77 | 128.2 |
| april_50ba_four_years | -67.1 | 58.0 | 44.8 | 97.04 | 383.2 |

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
| 2030 | 2,284.8 | 2,166.9 | 2,186.4 | 40,924.9 | 40,886.6 | 40,831.4 |
| 2031 | 2,375.4 | 1,552.0 | 1,549.9 | 43,263.3 | 42,401.6 | 42,344.3 |
| 2040 | 3,900.5 | 1,910.2 | 1,907.0 | 71,902.5 | 59,788.1 | 59,706.7 |
| 2056 | 9,015.5 | 2,366.5 | 2,360.3 | 172,480.8 | 92,470.2 | 92,314.3 |

Annual working case:

| FY | Revenue | Total spending | Interest | Overall deficit | Public debt |
| --- | ---: | ---: | ---: | ---: | ---: |
| 2029 | 6,461.8 | 8,565.2 | 1,344.4 | 2,103.4 | 38,668.8 |
| 2030 | 7,380.9 | 9,567.3 | 1,453.1 | 2,186.4 | 40,831.4 |
| 2031 | 8,782.2 | 10,332.1 | 1,555.4 | 1,549.9 | 42,344.3 |
| 2032 | 9,321.1 | 11,081.9 | 1,650.6 | 1,760.8 | 44,059.9 |
| 2033 | 10,228.6 | 12,210.5 | 1,736.3 | 1,981.9 | 45,982.8 |
| 2034 | 11,349.9 | 13,150.5 | 1,820.6 | 1,800.5 | 47,714.5 |
| 2035 | 12,757.7 | 14,571.4 | 1,897.5 | 1,813.7 | 49,458.6 |
| 2036 | 13,571.5 | 15,889.7 | 1,988.1 | 2,318.2 | 51,710.5 |
| 2037 | 14,526.8 | 16,559.2 | 2,071.6 | 2,032.3 | 53,693.6 |
| 2038 | 15,161.1 | 17,241.1 | 2,156.5 | 2,080.0 | 55,741.0 |
| 2039 | 15,831.6 | 17,908.0 | 2,241.5 | 2,076.4 | 57,799.9 |
| 2040 | 16,579.9 | 18,487.0 | 2,325.0 | 1,907.0 | 59,706.7 |
| 2041 | 17,295.0 | 19,209.7 | 2,408.7 | 1,914.8 | 61,623.1 |
| 2042 | 18,032.3 | 19,988.5 | 2,497.4 | 1,956.1 | 63,579.0 |
| 2043 | 18,855.8 | 20,751.2 | 2,583.6 | 1,895.3 | 65,475.0 |
| 2044 | 19,632.1 | 21,555.4 | 2,664.4 | 1,923.3 | 67,397.8 |
| 2045 | 20,436.7 | 22,355.7 | 2,744.9 | 1,919.0 | 69,316.5 |
| 2046 | 21,268.1 | 23,186.7 | 2,828.9 | 1,918.6 | 71,235.4 |
| 2047 | 22,158.6 | 24,029.8 | 2,907.7 | 1,871.1 | 73,108.0 |
| 2048 | 23,010.8 | 24,910.0 | 2,984.4 | 1,899.2 | 75,008.0 |
| 2049 | 23,875.6 | 25,806.8 | 3,061.1 | 1,931.2 | 76,939.7 |
| 2050 | 24,769.2 | 26,747.1 | 3,141.0 | 1,977.9 | 78,917.7 |
| 2051 | 25,705.2 | 27,762.9 | 3,224.3 | 2,057.7 | 80,974.7 |
| 2052 | 26,671.7 | 28,821.2 | 3,312.0 | 2,149.5 | 83,123.9 |
| 2053 | 27,661.0 | 29,855.6 | 3,401.2 | 2,194.6 | 85,320.5 |
| 2054 | 28,699.5 | 30,973.2 | 3,491.6 | 2,273.7 | 87,595.5 |
| 2055 | 29,750.7 | 32,109.6 | 3,585.5 | 2,358.8 | 89,953.6 |
| 2056 | 30,932.7 | 33,293.0 | 3,685.0 | 2,360.3 | 92,314.3 |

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
