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
| february | -0.0 | 0.0 | 0.0 | 100.95 | -0.0 |
| april | -73.2 | 21.9 | 0.0 | 100.78 | -155.9 |
| july | -177.4 | 49.2 | 0.0 | 100.54 | -389.2 |
| april_cash_delay | -211.5 | 160.2 | 0.0 | 100.77 | -171.4 |
| april_health_high | -60.7 | 62.6 | 10.3 | 100.97 | 27.2 |
| april_25ba | -70.1 | 33.8 | 7.4 | 100.86 | -84.9 |
| april_50ba | -67.1 | 45.8 | 14.9 | 100.93 | -13.8 |
| april_100ba | -61.0 | 69.6 | 29.7 | 101.08 | 128.2 |
| april_50ba_four_years | -67.1 | 58.0 | 44.8 | 101.35 | 383.2 |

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
| 2029 | 2,104.4 | 2,184.4 | 2,109.8 | 38,675.6 | 38,755.6 | 38,681.0 |
| 2030 | 2,285.2 | 2,230.8 | 2,250.3 | 40,937.0 | 40,962.7 | 40,907.5 |
| 2031 | 2,375.9 | 1,623.3 | 1,621.2 | 43,276.0 | 42,549.0 | 42,491.7 |
| 2040 | 3,901.2 | 2,030.0 | 2,026.8 | 71,920.4 | 60,859.9 | 60,778.5 |
| 2056 | 9,016.8 | 2,643.3 | 2,637.1 | 172,515.2 | 96,594.6 | 96,438.7 |

Annual working case:

| FY | Revenue | Total spending | Interest | Overall deficit | Public debt |
| --- | ---: | ---: | ---: | ---: | ---: |
| 2029 | 6,461.8 | 8,571.6 | 1,344.8 | 2,109.8 | 38,681.0 |
| 2030 | 7,345.1 | 9,595.4 | 1,454.8 | 2,250.3 | 40,907.5 |
| 2031 | 8,741.0 | 10,362.2 | 1,559.6 | 1,621.2 | 42,491.7 |
| 2032 | 9,282.3 | 11,114.4 | 1,657.5 | 1,832.1 | 44,278.6 |
| 2033 | 10,190.3 | 12,269.4 | 1,746.5 | 2,079.1 | 46,298.6 |
| 2034 | 11,312.1 | 13,214.1 | 1,834.7 | 1,902.1 | 48,131.9 |
| 2035 | 12,720.0 | 14,640.1 | 1,915.6 | 1,920.1 | 49,982.3 |
| 2036 | 13,533.2 | 15,963.4 | 2,010.5 | 2,430.2 | 52,346.3 |
| 2037 | 14,507.5 | 16,639.4 | 2,098.8 | 2,131.9 | 54,428.9 |
| 2038 | 15,141.8 | 17,327.1 | 2,187.9 | 2,185.3 | 56,581.7 |
| 2039 | 15,812.6 | 18,000.3 | 2,277.2 | 2,187.8 | 58,751.9 |
| 2040 | 16,560.7 | 18,587.5 | 2,365.4 | 2,026.8 | 60,778.5 |
| 2041 | 17,275.8 | 19,316.8 | 2,454.2 | 2,041.0 | 62,821.1 |
| 2042 | 18,013.3 | 20,102.5 | 2,548.3 | 2,089.2 | 64,910.0 |
| 2043 | 18,836.7 | 20,872.6 | 2,640.2 | 2,035.9 | 66,946.6 |
| 2044 | 19,612.9 | 21,684.2 | 2,726.9 | 2,071.2 | 69,017.4 |
| 2045 | 20,417.3 | 22,490.2 | 2,813.7 | 2,072.9 | 71,090.0 |
| 2046 | 21,248.6 | 23,328.8 | 2,904.3 | 2,080.2 | 73,170.5 |
| 2047 | 22,138.9 | 24,179.7 | 2,989.9 | 2,040.8 | 75,212.7 |
| 2048 | 22,990.8 | 25,068.8 | 3,073.7 | 2,078.0 | 77,291.6 |
| 2049 | 23,855.4 | 25,975.0 | 3,157.9 | 2,119.6 | 79,411.7 |
| 2050 | 24,748.6 | 26,925.2 | 3,245.7 | 2,176.6 | 81,588.3 |
| 2051 | 25,684.2 | 27,952.0 | 3,337.5 | 2,267.8 | 83,855.5 |
| 2052 | 26,650.2 | 29,021.9 | 3,434.2 | 2,371.7 | 86,226.7 |
| 2053 | 27,639.1 | 30,068.4 | 3,532.7 | 2,429.3 | 88,658.1 |
| 2054 | 28,677.1 | 31,198.8 | 3,633.0 | 2,521.7 | 91,181.1 |
| 2055 | 29,727.7 | 32,348.5 | 3,737.3 | 2,620.8 | 93,801.2 |
| 2056 | 30,909.2 | 33,546.3 | 3,848.1 | 2,637.1 | 96,438.7 |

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
