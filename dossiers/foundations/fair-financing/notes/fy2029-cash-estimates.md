# FY2029 cash: working estimates for immediate relief

Role: first-year cash decomposition and whole-budget sensitivity. Status: **working scenarios**, not an official score or a completed FY2029 appropriations package. **One piece is now booked:** the health restoration on February 2029 passage (enhanced premium credits and the Medicaid repeal), as the general-fund row HLT-1E (`DEC-2026-11-30-01`; `health_booking.early_restoration`, `fiscal-fy2029.csv`, `fiscal-years.csv`). Every scenario below is measured against the plan with that path booked, so it is never added twice. The child benefit, its delivery lines and appropriations remain unbooked. Tax rates are unchanged. Amounts are nominal $B; debt means debt held by the public.

## What is being estimated

The April comparison illustration passes R1 in April 2029, with immediate child payments and premium-credit changes for existing enrollees. New health enrollment reaches full take-up over six months. February and July passage, a six-month child-payment delay, and 25% higher health cost are alternatives, not confidence intervals or new policy decisions. No January backdating is assumed. The ledger targets R1 for February 2029; April is a comparison month consistent with the older capacity cash estimate, not a decision to delay R1.

The child benefit uses the existing $1.85T net planning envelope. The household model estimates the displaced TY2029 credit; annual gross benefits are inferred so a full FY2030 of gross payments minus that credit reproduces the booked net amount. Pre-passage months retain a prorated old credit. Refund/credit savings are recognized at filing in FY2030. This also corrects the first-year offset implicit in the old net profile; it is not simply half an annual net cost.

Household model: current-law TY2029 credit $132.4B, including $24.0B refundable and $108.4B nonrefundable. Its own annual AFA gross estimate is $250.9B; the macro planning envelope implies $294.3B instead. These are different calibrations, not interchangeable scores. The newborn amount is not separately simulated by the household rule; this decomposition assumes it is inside the macro benefit envelope. That assumption needs a bottom-up check before booking.

Health uses the existing coverage model, with restoration counts extrapolated to 2029, 2032 representative payer cells retained, and costs backcast with the model’s federal-subsidy growth. Existing ACA credits update immediately; new ACA/Medicaid/marketplace enrollment ramps. Calendar 2030 is full strength, replacing the old first-year amount; the last quarter flows into FY2031 and ends at the single-plan transition. This backcast is a representative-cohort estimate, not a new population-level 2029 score. Its February path is the booked one: FY2029 $75.5B, FY2030 $98.4B, FY2031 $19.9B. Other passage months and the high-cost case show only their difference from it.

## Added primary cost relative to the currently booked plan

The booked plan now includes the February health path, so the February row is the unbooked child benefit and its delivery lines alone.

| Scenario | FY2029 | FY2030 | FY2031 | FY2056 debt, % GDP | FY2056 debt added, $B |
| --- | ---: | ---: | ---: | ---: | ---: |
| february | 201.4 | 13.5 | 0.0 | 111.50 | 641.9 |
| april | 125.3 | 35.4 | 0.0 | 111.33 | 477.1 |
| july | 16.6 | 62.8 | 0.0 | 111.07 | 230.6 |
| april_cash_delay | -21.9 | 182.6 | 0.0 | 111.31 | 460.7 |
| april_health_high | 137.7 | 76.1 | 10.3 | 111.52 | 660.2 |
| april_25ba | 128.3 | 47.4 | 7.4 | 111.40 | 548.1 |
| april_50ba | 131.4 | 59.3 | 14.9 | 111.48 | 619.2 |
| april_100ba | 137.5 | 83.1 | 29.7 | 111.63 | 761.3 |
| april_50ba_four_years | 131.4 | 71.5 | 44.8 | 111.89 | 1,016.2 |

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
| 2029 | 2,098.5 | 2,180.5 | 2,308.2 | 38,663.9 | 38,745.9 | 38,873.7 |
| 2030 | 2,284.8 | 2,028.5 | 2,069.6 | 40,924.9 | 40,750.7 | 40,919.5 |
| 2031 | 2,375.4 | 1,602.2 | 1,608.8 | 43,263.3 | 42,315.9 | 42,491.2 |
| 2040 | 3,900.5 | 2,226.4 | 2,236.2 | 71,902.5 | 62,319.5 | 62,568.5 |
| 2056 | 9,015.5 | 3,504.1 | 3,523.2 | 172,480.8 | 106,054.9 | 106,532.0 |

Annual working case:

| FY | Revenue | Total spending | Interest | Overall deficit | Public debt |
| --- | ---: | ---: | ---: | ---: | ---: |
| 2029 | 6,260.9 | 8,569.1 | 1,348.3 | 2,308.2 | 38,873.7 |
| 2030 | 7,574.8 | 9,644.4 | 1,458.7 | 2,069.6 | 40,919.5 |
| 2031 | 8,830.1 | 10,438.9 | 1,559.9 | 1,608.8 | 42,491.2 |
| 2032 | 9,350.6 | 11,210.4 | 1,658.0 | 1,859.7 | 44,305.7 |
| 2033 | 10,260.7 | 12,408.0 | 1,748.8 | 2,147.2 | 46,393.9 |
| 2034 | 11,384.8 | 13,380.2 | 1,840.1 | 1,995.4 | 48,320.5 |
| 2035 | 12,769.8 | 14,864.8 | 1,926.2 | 2,095.0 | 50,345.8 |
| 2036 | 13,551.5 | 16,100.7 | 2,026.9 | 2,549.2 | 52,828.8 |
| 2037 | 14,271.0 | 16,767.0 | 2,125.1 | 2,496.0 | 55,275.5 |
| 2038 | 14,895.4 | 17,445.6 | 2,228.8 | 2,550.2 | 57,793.1 |
| 2039 | 15,556.8 | 18,113.7 | 2,332.8 | 2,556.9 | 60,332.5 |
| 2040 | 16,470.2 | 18,706.4 | 2,432.7 | 2,236.2 | 62,568.5 |
| 2041 | 17,191.6 | 19,480.0 | 2,530.9 | 2,288.4 | 64,858.5 |
| 2042 | 17,935.6 | 20,309.0 | 2,636.1 | 2,373.4 | 67,231.6 |
| 2043 | 18,768.7 | 21,119.1 | 2,740.4 | 2,350.4 | 69,582.7 |
| 2044 | 19,551.4 | 21,969.4 | 2,840.7 | 2,418.0 | 72,000.2 |
| 2045 | 20,362.5 | 22,819.7 | 2,942.4 | 2,457.2 | 74,457.1 |
| 2046 | 21,275.6 | 23,703.8 | 3,048.2 | 2,428.2 | 76,885.7 |
| 2047 | 22,107.0 | 24,594.2 | 3,150.2 | 2,487.3 | 79,374.3 |
| 2048 | 22,889.7 | 25,528.2 | 3,254.6 | 2,638.6 | 82,013.7 |
| 2049 | 23,759.2 | 26,480.2 | 3,362.4 | 2,721.0 | 84,735.2 |
| 2050 | 24,657.3 | 27,471.7 | 3,475.5 | 2,814.4 | 87,549.7 |
| 2051 | 25,604.0 | 28,540.7 | 3,594.2 | 2,936.7 | 90,485.8 |
| 2052 | 26,674.8 | 29,652.4 | 3,717.2 | 2,977.6 | 93,463.0 |
| 2053 | 27,679.1 | 30,740.0 | 3,841.1 | 3,060.9 | 96,525.9 |
| 2054 | 28,735.1 | 31,912.9 | 3,967.7 | 3,177.8 | 99,705.0 |
| 2055 | 29,803.3 | 33,107.4 | 4,099.5 | 3,304.1 | 103,008.3 |
| 2056 | 30,832.3 | 34,355.6 | 4,242.8 | 3,523.2 | 106,532.0 |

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
