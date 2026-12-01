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
| february | -0.0 | 0.0 | 0.0 | 111.26 | -0.0 |
| april | -76.1 | 21.9 | 0.0 | 111.08 | -164.8 |
| july | -184.8 | 49.2 | 0.0 | 110.83 | -411.3 |
| april_cash_delay | -223.3 | 169.1 | 0.0 | 111.07 | -181.2 |
| april_health_high | -63.7 | 62.6 | 10.3 | 111.28 | 18.4 |
| april_25ba | -73.1 | 33.8 | 7.4 | 111.16 | -93.7 |
| april_50ba | -70.0 | 45.8 | 14.9 | 111.23 | -22.7 |
| april_100ba | -63.9 | 69.6 | 29.7 | 111.38 | 119.4 |
| april_50ba_four_years | -70.0 | 58.0 | 44.8 | 111.65 | 374.4 |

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
| 2030 | 2,284.8 | 2,140.9 | 2,160.2 | 40,924.9 | 40,869.3 | 40,811.0 |
| 2031 | 2,375.4 | 1,607.1 | 1,604.9 | 43,263.3 | 42,439.4 | 42,378.9 |
| 2040 | 3,900.5 | 2,232.9 | 2,229.5 | 71,902.5 | 62,484.2 | 62,398.2 |
| 2056 | 9,015.5 | 3,549.2 | 3,542.6 | 172,480.8 | 106,461.3 | 106,296.5 |

Annual working case:

| FY | Revenue | Total spending | Interest | Overall deficit | Public debt |
| --- | ---: | ---: | ---: | ---: | ---: |
| 2029 | 6,461.8 | 8,571.0 | 1,344.5 | 2,109.2 | 38,674.6 |
| 2030 | 7,488.0 | 9,648.2 | 1,452.8 | 2,160.2 | 40,811.0 |
| 2031 | 8,832.0 | 10,436.9 | 1,555.7 | 1,604.9 | 42,378.9 |
| 2032 | 9,352.7 | 11,206.6 | 1,653.6 | 1,853.9 | 44,187.6 |
| 2033 | 10,262.9 | 12,403.3 | 1,744.2 | 2,140.4 | 46,269.0 |
| 2034 | 11,387.0 | 13,375.3 | 1,835.2 | 1,988.2 | 48,188.4 |
| 2035 | 12,772.2 | 14,859.6 | 1,921.0 | 2,087.4 | 50,206.1 |
| 2036 | 13,551.5 | 16,095.2 | 2,021.4 | 2,543.7 | 52,683.6 |
| 2037 | 14,271.0 | 16,761.1 | 2,119.3 | 2,490.1 | 55,124.5 |
| 2038 | 14,895.4 | 17,439.5 | 2,222.7 | 2,544.0 | 57,636.0 |
| 2039 | 15,556.8 | 18,107.3 | 2,326.4 | 2,550.5 | 60,168.9 |
| 2040 | 16,470.2 | 18,699.7 | 2,426.1 | 2,229.5 | 62,398.2 |
| 2041 | 17,191.6 | 19,473.0 | 2,523.9 | 2,281.5 | 64,681.3 |
| 2042 | 17,935.6 | 20,301.7 | 2,628.8 | 2,366.1 | 67,047.1 |
| 2043 | 18,768.7 | 21,111.5 | 2,732.8 | 2,342.8 | 69,390.6 |
| 2044 | 19,551.4 | 21,961.5 | 2,832.7 | 2,410.0 | 71,800.2 |
| 2045 | 20,362.5 | 22,811.4 | 2,934.1 | 2,448.9 | 74,248.7 |
| 2046 | 21,275.6 | 23,695.2 | 3,039.6 | 2,419.6 | 76,668.7 |
| 2047 | 22,107.0 | 24,585.2 | 3,141.2 | 2,478.2 | 79,148.3 |
| 2048 | 22,889.7 | 25,518.9 | 3,245.2 | 2,629.2 | 81,778.4 |
| 2049 | 23,759.2 | 26,470.4 | 3,352.6 | 2,711.2 | 84,490.1 |
| 2050 | 24,657.3 | 27,461.5 | 3,465.3 | 2,804.2 | 87,294.4 |
| 2051 | 25,604.0 | 28,530.1 | 3,583.6 | 2,926.1 | 90,219.8 |
| 2052 | 26,674.8 | 29,641.3 | 3,706.1 | 2,966.5 | 93,185.9 |
| 2053 | 27,679.1 | 30,728.4 | 3,829.5 | 3,049.3 | 96,237.3 |
| 2054 | 28,707.6 | 31,901.4 | 3,956.2 | 3,193.8 | 99,432.5 |
| 2055 | 29,774.8 | 33,096.6 | 4,088.8 | 3,321.8 | 102,753.5 |
| 2056 | 30,802.9 | 34,345.5 | 4,232.8 | 3,542.6 | 106,296.5 |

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
