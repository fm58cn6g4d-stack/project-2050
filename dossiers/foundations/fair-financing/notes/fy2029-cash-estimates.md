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
| february | -0.0 | 0.0 | 0.0 | 102.38 | -0.0 |
| april | -73.2 | 21.9 | 0.0 | 102.22 | -155.9 |
| july | -177.4 | 49.2 | 0.0 | 101.97 | -389.2 |
| april_cash_delay | -211.5 | 160.2 | 0.0 | 102.20 | -171.4 |
| april_health_high | -60.7 | 62.6 | 10.3 | 102.41 | 27.2 |
| april_25ba | -70.1 | 33.8 | 7.4 | 102.29 | -84.9 |
| april_50ba | -67.1 | 45.8 | 14.9 | 102.36 | -13.8 |
| april_100ba | -61.0 | 69.6 | 29.7 | 102.51 | 128.2 |
| april_50ba_four_years | -67.1 | 58.0 | 44.8 | 102.78 | 383.2 |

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
| 2029 | 2,104.4 | 2,184.3 | 2,109.7 | 38,675.6 | 38,755.5 | 38,680.9 |
| 2030 | 2,285.2 | 2,228.8 | 2,248.2 | 40,937.0 | 40,960.5 | 40,905.4 |
| 2031 | 2,375.9 | 1,629.4 | 1,627.3 | 43,276.0 | 42,553.0 | 42,495.7 |
| 2040 | 3,901.2 | 2,067.8 | 2,064.6 | 71,920.4 | 61,088.8 | 61,007.5 |
| 2056 | 9,016.8 | 2,752.2 | 2,746.0 | 172,515.2 | 97,966.3 | 97,810.4 |

Annual working case:

| FY | Revenue | Total spending | Interest | Overall deficit | Public debt |
| --- | ---: | ---: | ---: | ---: | ---: |
| 2029 | 6,461.8 | 8,571.5 | 1,344.8 | 2,109.7 | 38,680.9 |
| 2030 | 7,345.1 | 9,593.4 | 1,454.7 | 2,248.2 | 40,905.4 |
| 2031 | 8,741.0 | 10,368.3 | 1,559.7 | 1,627.3 | 42,495.7 |
| 2032 | 9,283.1 | 11,126.3 | 1,657.9 | 1,843.3 | 44,293.7 |
| 2033 | 10,189.7 | 12,279.6 | 1,747.3 | 2,090.0 | 46,324.6 |
| 2034 | 11,309.9 | 13,227.4 | 1,836.0 | 1,917.4 | 48,173.2 |
| 2035 | 12,715.1 | 14,653.9 | 1,917.6 | 1,938.7 | 50,042.3 |
| 2036 | 13,524.1 | 15,977.3 | 2,013.3 | 2,453.2 | 52,429.3 |
| 2037 | 14,492.6 | 16,654.3 | 2,102.7 | 2,161.7 | 54,541.7 |
| 2038 | 15,119.7 | 17,341.3 | 2,193.1 | 2,221.6 | 56,730.7 |
| 2039 | 15,786.2 | 18,016.0 | 2,283.9 | 2,229.9 | 58,943.1 |
| 2040 | 16,529.1 | 18,593.7 | 2,373.8 | 2,064.6 | 61,007.5 |
| 2041 | 17,243.0 | 19,323.9 | 2,464.2 | 2,080.9 | 63,089.9 |
| 2042 | 17,979.2 | 20,111.7 | 2,560.0 | 2,132.5 | 65,222.2 |
| 2043 | 18,801.4 | 20,883.2 | 2,653.8 | 2,081.8 | 67,304.7 |
| 2044 | 19,576.3 | 21,700.0 | 2,742.5 | 2,123.7 | 69,427.9 |
| 2045 | 20,379.4 | 22,509.1 | 2,831.5 | 2,129.7 | 71,557.3 |
| 2046 | 21,209.2 | 23,350.0 | 2,924.5 | 2,140.8 | 73,698.4 |
| 2047 | 22,098.1 | 24,202.3 | 3,012.7 | 2,104.2 | 75,804.0 |
| 2048 | 22,948.6 | 25,093.6 | 3,099.2 | 2,145.1 | 77,950.0 |
| 2049 | 23,811.6 | 26,002.6 | 3,186.1 | 2,191.0 | 80,141.5 |
| 2050 | 24,703.3 | 26,955.8 | 3,277.0 | 2,252.5 | 82,394.1 |
| 2051 | 25,637.3 | 27,985.8 | 3,372.0 | 2,348.6 | 84,742.0 |
| 2052 | 26,601.6 | 29,059.1 | 3,472.1 | 2,457.5 | 87,199.0 |
| 2053 | 27,588.8 | 30,109.2 | 3,574.3 | 2,520.4 | 89,721.5 |
| 2054 | 28,625.0 | 31,243.4 | 3,678.4 | 2,618.4 | 92,341.3 |
| 2055 | 29,673.8 | 32,397.2 | 3,786.8 | 2,723.4 | 95,064.0 |
| 2056 | 30,853.4 | 33,599.3 | 3,902.0 | 2,746.0 | 97,810.4 |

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
