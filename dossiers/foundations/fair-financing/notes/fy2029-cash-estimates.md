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
| february | -0.0 | 0.0 | 0.0 | 111.12 | -0.0 |
| april | -76.1 | 21.9 | 0.0 | 110.95 | -164.8 |
| july | -184.8 | 49.2 | 0.0 | 110.69 | -411.3 |
| april_cash_delay | -223.3 | 169.1 | 0.0 | 110.93 | -181.2 |
| april_health_high | -63.7 | 62.6 | 10.3 | 111.14 | 18.4 |
| april_25ba | -73.1 | 33.8 | 7.4 | 111.02 | -93.7 |
| april_50ba | -70.0 | 45.8 | 14.9 | 111.09 | -22.7 |
| april_100ba | -63.9 | 69.6 | 29.7 | 111.24 | 119.4 |
| april_50ba_four_years | -70.0 | 58.0 | 44.8 | 111.51 | 374.4 |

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
| 2030 | 2,284.8 | 2,094.2 | 2,113.5 | 40,924.9 | 40,822.6 | 40,764.4 |
| 2031 | 2,375.4 | 1,605.3 | 1,603.0 | 43,263.3 | 42,390.9 | 42,330.4 |
| 2040 | 3,900.5 | 2,230.2 | 2,226.8 | 71,902.5 | 62,415.3 | 62,329.3 |
| 2056 | 9,015.5 | 3,543.9 | 3,537.3 | 172,480.8 | 106,329.3 | 106,164.5 |

Annual working case:

| FY | Revenue | Total spending | Interest | Overall deficit | Public debt |
| --- | ---: | ---: | ---: | ---: | ---: |
| 2029 | 6,461.8 | 8,571.0 | 1,344.5 | 2,109.2 | 38,674.6 |
| 2030 | 7,533.8 | 9,647.3 | 1,451.9 | 2,113.5 | 40,764.4 |
| 2031 | 8,832.0 | 10,435.1 | 1,553.8 | 1,603.0 | 42,330.4 |
| 2032 | 9,352.7 | 11,204.7 | 1,651.8 | 1,852.1 | 44,137.2 |
| 2033 | 10,262.9 | 12,401.4 | 1,742.2 | 2,138.5 | 46,216.6 |
| 2034 | 11,387.0 | 13,373.2 | 1,833.2 | 1,986.2 | 48,134.0 |
| 2035 | 12,772.2 | 14,857.5 | 1,918.9 | 2,085.3 | 50,149.6 |
| 2036 | 13,551.5 | 16,093.0 | 2,019.2 | 2,541.5 | 52,624.9 |
| 2037 | 14,271.0 | 16,758.8 | 2,116.9 | 2,487.7 | 55,063.4 |
| 2038 | 14,895.4 | 17,437.0 | 2,220.2 | 2,541.5 | 57,572.4 |
| 2039 | 15,556.8 | 18,104.7 | 2,323.8 | 2,547.9 | 60,102.7 |
| 2040 | 16,470.2 | 18,697.0 | 2,423.4 | 2,226.8 | 62,329.3 |
| 2041 | 17,191.6 | 19,470.2 | 2,521.1 | 2,278.6 | 64,609.6 |
| 2042 | 17,935.6 | 20,298.7 | 2,625.9 | 2,363.1 | 66,972.5 |
| 2043 | 18,768.7 | 21,108.4 | 2,729.7 | 2,339.7 | 69,312.9 |
| 2044 | 19,551.4 | 21,958.3 | 2,829.5 | 2,406.8 | 71,719.2 |
| 2045 | 20,362.5 | 22,808.1 | 2,930.8 | 2,445.5 | 74,164.5 |
| 2046 | 21,275.6 | 23,691.7 | 3,036.1 | 2,416.1 | 76,580.9 |
| 2047 | 22,107.0 | 24,581.6 | 3,137.5 | 2,474.6 | 79,056.9 |
| 2048 | 22,889.7 | 25,515.1 | 3,241.4 | 2,625.4 | 81,683.2 |
| 2049 | 23,759.2 | 26,466.4 | 3,348.6 | 2,707.3 | 84,390.9 |
| 2050 | 24,657.3 | 27,457.4 | 3,461.2 | 2,800.1 | 87,191.1 |
| 2051 | 25,604.0 | 28,525.8 | 3,579.3 | 2,921.8 | 90,112.2 |
| 2052 | 26,674.8 | 29,636.8 | 3,701.6 | 2,962.0 | 93,073.8 |
| 2053 | 27,679.1 | 30,723.7 | 3,824.8 | 3,044.6 | 96,120.5 |
| 2054 | 28,707.6 | 31,896.5 | 3,951.4 | 3,189.0 | 99,310.9 |
| 2055 | 29,774.8 | 33,091.5 | 4,083.7 | 3,316.7 | 102,626.8 |
| 2056 | 30,802.9 | 34,340.2 | 4,227.5 | 3,537.3 | 106,164.5 |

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
