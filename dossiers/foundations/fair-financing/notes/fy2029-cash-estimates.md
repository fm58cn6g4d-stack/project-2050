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
| april | -73.2 | 21.9 | 0.0 | 100.03 | -155.9 |
| july | -177.4 | 49.2 | 0.0 | 99.79 | -389.2 |
| april_cash_delay | -211.5 | 160.2 | 0.0 | 100.02 | -171.4 |
| april_health_high | -60.7 | 62.6 | 10.3 | 100.22 | 27.2 |
| april_25ba | -70.1 | 33.8 | 7.4 | 100.11 | -84.9 |
| april_50ba | -67.1 | 45.8 | 14.9 | 100.18 | -13.8 |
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
| 2030 | 2,284.8 | 2,205.7 | 2,225.2 | 40,924.9 | 40,925.4 | 40,870.2 |
| 2031 | 2,375.4 | 1,614.0 | 1,611.9 | 43,263.3 | 42,502.4 | 42,445.1 |
| 2040 | 3,900.5 | 2,009.6 | 2,006.4 | 71,902.5 | 60,686.7 | 60,605.3 |
| 2056 | 9,015.5 | 2,592.5 | 2,586.3 | 172,480.8 | 95,877.1 | 95,721.2 |

Annual working case:

| FY | Revenue | Total spending | Interest | Overall deficit | Public debt |
| --- | ---: | ---: | ---: | ---: | ---: |
| 2029 | 6,461.8 | 8,565.2 | 1,344.4 | 2,103.4 | 38,668.8 |
| 2030 | 7,345.0 | 9,570.1 | 1,453.8 | 2,225.2 | 40,870.2 |
| 2031 | 8,740.2 | 10,352.0 | 1,558.0 | 1,611.9 | 42,445.1 |
| 2032 | 9,280.9 | 11,103.3 | 1,655.6 | 1,822.4 | 44,222.3 |
| 2033 | 10,188.8 | 12,256.9 | 1,744.1 | 2,068.1 | 46,231.4 |
| 2034 | 11,310.5 | 13,200.7 | 1,831.9 | 1,890.2 | 48,052.7 |
| 2035 | 12,718.5 | 14,625.9 | 1,912.3 | 1,907.5 | 49,890.5 |
| 2036 | 13,532.3 | 15,949.2 | 2,006.7 | 2,416.8 | 52,241.1 |
| 2037 | 14,507.2 | 16,624.3 | 2,094.3 | 2,117.1 | 54,309.0 |
| 2038 | 15,142.0 | 17,311.4 | 2,182.8 | 2,169.4 | 56,445.9 |
| 2039 | 15,813.0 | 17,983.8 | 2,271.4 | 2,170.7 | 58,599.1 |
| 2040 | 16,561.3 | 18,567.7 | 2,358.9 | 2,006.4 | 60,605.3 |
| 2041 | 17,276.7 | 19,295.9 | 2,446.8 | 2,019.2 | 62,626.1 |
| 2042 | 18,014.4 | 20,080.4 | 2,540.0 | 2,066.0 | 64,691.9 |
| 2043 | 18,838.2 | 20,849.1 | 2,630.9 | 2,010.9 | 66,703.5 |
| 2044 | 19,614.7 | 21,659.6 | 2,716.6 | 2,044.9 | 68,747.9 |
| 2045 | 20,419.4 | 22,465.1 | 2,802.2 | 2,045.6 | 70,793.2 |
| 2046 | 21,251.1 | 23,303.0 | 2,891.7 | 2,052.0 | 72,845.5 |
| 2047 | 22,141.7 | 24,153.2 | 2,976.1 | 2,011.5 | 74,858.4 |
| 2048 | 22,994.0 | 25,040.8 | 3,058.7 | 2,046.8 | 76,906.1 |
| 2049 | 23,858.9 | 25,945.4 | 3,141.5 | 2,086.5 | 78,993.0 |
| 2050 | 24,752.6 | 26,893.8 | 3,227.9 | 2,141.3 | 81,134.4 |
| 2051 | 25,688.6 | 27,918.9 | 3,318.2 | 2,230.3 | 83,363.9 |
| 2052 | 26,655.1 | 28,986.8 | 3,413.3 | 2,331.8 | 85,695.3 |
| 2053 | 27,644.4 | 30,031.3 | 3,510.1 | 2,386.9 | 88,084.2 |
| 2054 | 28,682.9 | 31,159.6 | 3,608.6 | 2,476.7 | 90,562.3 |
| 2055 | 29,734.1 | 32,307.1 | 3,711.0 | 2,573.0 | 93,134.5 |
| 2056 | 30,916.1 | 33,502.4 | 3,819.8 | 2,586.3 | 95,721.2 |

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
