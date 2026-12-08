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
| february | -0.0 | 0.0 | 0.0 | 112.65 | -0.0 |
| april | -73.2 | 21.9 | 0.0 | 112.49 | -155.9 |
| july | -177.4 | 49.2 | 0.0 | 112.25 | -389.2 |
| april_cash_delay | -211.5 | 160.2 | 0.0 | 112.47 | -171.4 |
| april_health_high | -60.7 | 62.6 | 10.3 | 112.68 | 27.2 |
| april_25ba | -70.1 | 33.8 | 7.4 | 112.56 | -84.9 |
| april_50ba | -67.1 | 45.8 | 14.9 | 112.64 | -13.8 |
| april_100ba | -61.0 | 69.6 | 29.7 | 112.79 | 128.2 |
| april_50ba_four_years | -67.1 | 58.0 | 44.8 | 113.05 | 383.2 |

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
| 2030 | 2,284.8 | 2,204.0 | 2,223.4 | 40,924.9 | 40,923.6 | 40,868.5 |
| 2031 | 2,375.4 | 1,607.7 | 1,605.5 | 43,263.3 | 42,494.3 | 42,437.0 |
| 2040 | 3,900.5 | 2,331.0 | 2,327.8 | 71,902.5 | 62,256.1 | 62,174.8 |
| 2056 | 9,015.5 | 3,621.8 | 3,615.5 | 172,480.8 | 107,798.0 | 107,642.1 |

Annual working case:

| FY | Revenue | Total spending | Interest | Overall deficit | Public debt |
| --- | ---: | ---: | ---: | ---: | ---: |
| 2029 | 6,461.8 | 8,565.2 | 1,344.4 | 2,103.4 | 38,668.8 |
| 2030 | 7,380.9 | 9,604.3 | 1,453.8 | 2,223.4 | 40,868.5 |
| 2031 | 8,782.2 | 10,387.7 | 1,557.9 | 1,605.5 | 42,437.0 |
| 2032 | 9,321.1 | 11,152.5 | 1,655.4 | 1,831.4 | 44,223.2 |
| 2033 | 10,228.6 | 12,333.6 | 1,744.9 | 2,105.0 | 46,269.1 |
| 2034 | 11,349.9 | 13,312.7 | 1,834.7 | 1,962.8 | 48,163.1 |
| 2035 | 12,757.7 | 14,795.7 | 1,919.1 | 2,038.0 | 50,131.4 |
| 2036 | 13,571.5 | 16,182.1 | 2,019.8 | 2,610.6 | 52,675.8 |
| 2037 | 14,526.8 | 16,890.4 | 2,116.4 | 2,363.6 | 54,990.1 |
| 2038 | 15,161.1 | 17,601.7 | 2,215.3 | 2,440.6 | 57,398.1 |
| 2039 | 15,831.6 | 18,298.3 | 2,315.2 | 2,466.6 | 59,847.2 |
| 2040 | 16,579.9 | 18,907.7 | 2,415.2 | 2,327.8 | 62,174.8 |
| 2041 | 17,295.0 | 19,663.0 | 2,516.7 | 2,368.1 | 64,544.5 |
| 2042 | 18,032.3 | 20,477.2 | 2,624.9 | 2,444.9 | 66,989.1 |
| 2043 | 18,855.8 | 21,276.9 | 2,732.0 | 2,421.1 | 69,410.9 |
| 2044 | 19,632.1 | 22,120.1 | 2,835.1 | 2,488.0 | 71,898.4 |
| 2045 | 20,436.7 | 22,962.3 | 2,939.6 | 2,525.7 | 74,423.7 |
| 2046 | 21,268.1 | 23,837.8 | 3,049.8 | 2,569.7 | 76,993.8 |
| 2047 | 22,158.6 | 24,727.8 | 3,156.3 | 2,569.2 | 79,564.3 |
| 2048 | 23,010.8 | 25,657.6 | 3,262.5 | 2,646.8 | 82,212.0 |
| 2049 | 23,875.6 | 26,606.8 | 3,370.7 | 2,731.2 | 84,943.7 |
| 2050 | 24,769.2 | 27,602.1 | 3,484.4 | 2,833.0 | 87,776.8 |
| 2051 | 25,705.2 | 28,676.4 | 3,604.1 | 2,971.2 | 90,747.3 |
| 2052 | 26,671.7 | 29,796.1 | 3,730.9 | 3,124.5 | 93,871.4 |
| 2053 | 27,661.0 | 30,894.8 | 3,861.3 | 3,233.8 | 97,107.2 |
| 2054 | 28,699.5 | 32,080.1 | 3,995.6 | 3,380.6 | 100,489.2 |
| 2055 | 29,750.7 | 33,288.4 | 4,136.3 | 3,537.6 | 104,026.1 |
| 2056 | 30,932.7 | 34,548.3 | 4,286.4 | 3,615.5 | 107,642.1 |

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
