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
| february | -0.0 | 0.0 | 0.0 | 98.69 | -0.0 |
| april | -73.2 | 21.9 | 0.0 | 98.52 | -155.9 |
| july | -177.4 | 49.2 | 0.0 | 98.28 | -389.2 |
| april_cash_delay | -211.5 | 160.2 | 0.0 | 98.51 | -171.4 |
| april_health_high | -60.7 | 62.6 | 10.3 | 98.71 | 27.2 |
| april_25ba | -70.1 | 33.8 | 7.4 | 98.60 | -84.9 |
| april_50ba | -67.1 | 45.8 | 14.9 | 98.67 | -13.8 |
| april_100ba | -61.0 | 69.6 | 29.7 | 98.82 | 128.2 |
| april_50ba_four_years | -67.1 | 58.0 | 44.8 | 99.09 | 383.2 |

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
| 2031 | 2,375.4 | 1,552.1 | 1,550.0 | 43,263.3 | 42,401.7 | 42,344.4 |
| 2040 | 3,900.5 | 1,962.4 | 1,959.2 | 71,902.5 | 60,104.8 | 60,023.4 |
| 2056 | 9,015.5 | 2,529.5 | 2,523.3 | 172,480.8 | 94,432.0 | 94,276.1 |

Annual working case:

| FY | Revenue | Total spending | Interest | Overall deficit | Public debt |
| --- | ---: | ---: | ---: | ---: | ---: |
| 2029 | 6,461.8 | 8,565.2 | 1,344.4 | 2,103.4 | 38,668.8 |
| 2030 | 7,380.9 | 9,567.3 | 1,453.1 | 2,186.4 | 40,831.4 |
| 2031 | 8,782.2 | 10,332.1 | 1,555.4 | 1,550.0 | 42,344.4 |
| 2032 | 9,321.1 | 11,082.1 | 1,650.6 | 1,760.9 | 44,060.1 |
| 2033 | 10,228.6 | 12,240.2 | 1,736.9 | 2,011.6 | 46,012.7 |
| 2034 | 11,349.9 | 13,192.6 | 1,822.6 | 1,842.7 | 47,786.5 |
| 2035 | 12,757.7 | 14,597.2 | 1,900.8 | 1,839.5 | 49,556.3 |
| 2036 | 13,571.5 | 15,924.1 | 1,992.6 | 2,352.6 | 51,842.7 |
| 2037 | 14,526.8 | 16,599.0 | 2,077.6 | 2,072.1 | 53,865.6 |
| 2038 | 15,161.1 | 17,285.5 | 2,164.3 | 2,124.4 | 55,957.4 |
| 2039 | 15,831.6 | 17,956.2 | 2,251.0 | 2,124.5 | 58,064.4 |
| 2040 | 16,579.9 | 18,539.2 | 2,336.6 | 1,959.2 | 60,023.4 |
| 2041 | 17,295.0 | 19,266.2 | 2,422.5 | 1,971.2 | 61,996.2 |
| 2042 | 18,032.3 | 20,049.5 | 2,513.7 | 2,017.2 | 64,013.2 |
| 2043 | 18,855.8 | 20,817.1 | 2,602.5 | 1,961.3 | 65,975.2 |
| 2044 | 19,632.1 | 21,626.5 | 2,686.1 | 1,994.4 | 67,969.1 |
| 2045 | 20,436.7 | 22,432.4 | 2,769.6 | 1,995.7 | 69,964.5 |
| 2046 | 21,268.1 | 23,269.2 | 2,857.0 | 2,001.2 | 71,966.0 |
| 2047 | 22,158.6 | 24,118.5 | 2,939.3 | 1,959.8 | 73,927.3 |
| 2048 | 23,010.8 | 25,005.3 | 3,019.7 | 1,994.5 | 75,922.6 |
| 2049 | 23,875.6 | 25,909.1 | 3,100.4 | 2,033.5 | 77,956.6 |
| 2050 | 24,769.2 | 26,856.6 | 3,184.6 | 2,087.5 | 80,044.2 |
| 2051 | 25,705.2 | 27,880.1 | 3,272.6 | 2,174.9 | 82,218.4 |
| 2052 | 26,671.7 | 28,946.5 | 3,365.4 | 2,274.9 | 84,492.9 |
| 2053 | 27,661.0 | 29,989.5 | 3,459.9 | 2,328.5 | 86,823.5 |
| 2054 | 28,699.5 | 31,116.3 | 3,555.9 | 2,416.8 | 89,241.6 |
| 2055 | 29,750.7 | 32,262.3 | 3,655.8 | 2,511.5 | 91,752.4 |
| 2056 | 30,932.7 | 33,456.0 | 3,761.9 | 2,523.3 | 94,276.1 |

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
