# FY2029 cash: working estimates for immediate relief

Role: first-year cash decomposition and whole-budget sensitivity. Status: **unbooked working scenarios**, not an official score or a completed FY2029 appropriations package. Tax rates and adopted inputs are unchanged. Amounts are nominal $B; debt means debt held by the public.

## What is being estimated

The April comparison illustration passes R1 in April 2029, with immediate child payments and premium-credit changes for existing enrollees. New health enrollment reaches full take-up over six months. February and July passage, a six-month child-payment delay, and 25% higher health cost are alternatives, not confidence intervals or new policy decisions. No January backdating is assumed. The ledger targets R1 for February 2029; April is a comparison month consistent with the older capacity cash estimate, not a decision to delay R1.

The child benefit uses the existing $1.85T net planning envelope. The household model estimates the displaced TY2029 credit; annual gross benefits are inferred so a full FY2030 of gross payments minus that credit reproduces the booked net amount. Pre-passage months retain a prorated old credit. Refund/credit savings are recognized at filing in FY2030. This also corrects the first-year offset implicit in the old net profile; it is not simply half an annual net cost.

Household model: current-law TY2029 credit $132.4B, including $24.0B refundable and $108.4B nonrefundable. Its own annual AFA gross estimate is $250.9B; the macro planning envelope implies $294.3B instead. These are different calibrations, not interchangeable scores. The newborn amount is not separately simulated by the household rule; this decomposition assumes it is inside the macro benefit envelope. That assumption needs a bottom-up check before booking.

Health uses the existing coverage model, with restoration counts extrapolated to 2029, 2032 representative payer cells retained, and costs backcast with the model’s federal-subsidy growth. Existing ACA credits update immediately; new ACA/Medicaid/marketplace enrollment ramps. Calendar 2030 is full strength, replacing the old half-strength year; the last quarter flows into FY2031 and ends at the single-plan transition. This backcast is a working proxy, not a new population-level 2029 score.

## Added primary cost relative to the currently booked plan

| Scenario | FY2029 | FY2030 | FY2031 | FY2056 debt, % GDP | FY2056 debt added, $B |
| --- | ---: | ---: | ---: | ---: | ---: |
| february | 276.9 | 111.9 | 19.9 | 111.50 | 1,206.5 |
| april | 200.8 | 133.8 | 19.9 | 111.33 | 1,041.8 |
| july | 92.1 | 161.1 | 19.9 | 111.07 | 795.2 |
| april_cash_delay | 53.6 | 280.9 | 19.9 | 111.31 | 1,025.3 |
| april_health_high | 213.2 | 174.5 | 30.2 | 111.52 | 1,224.9 |
| april_25ba | 203.8 | 145.7 | 27.3 | 111.41 | 1,112.8 |
| april_50ba | 206.9 | 157.7 | 34.8 | 111.48 | 1,183.8 |
| april_100ba | 213.0 | 181.5 | 49.6 | 111.63 | 1,325.9 |
| april_50ba_four_years | 206.9 | 169.9 | 64.7 | 111.89 | 1,580.9 |

## April illustration, component changes

| Component | FY2029 | FY2030 | FY2031 |
| --- | ---: | ---: | ---: |
| Child benefit cash/profile correction | 147.2 | 33.1 | 0.0 |
| Child delivery/ID/protection/territories | 3.9 | 2.3 | 0.0 |
| Health restoration | 49.7 | 98.4 | 19.9 |

## Whole-budget April sensitivity

**The added cost increases overall deficits and debt.** No VAT re-solve is booked, no general-fund margin is described as a federal surplus, and no dedicated-fund reserve is counted as new federal revenue. The existing $5B surge advance is already in the base and is not added again.

This bridge retains the source model’s net-outlay presentation for credits. The gross child-payment and displaced-credit figures above are separately disclosed; the table does not claim a fully reconciled CBO outlay/revenue split. GDP grows using the same path in both cases. Interest is calculated by the canonical fiscal engine’s debt_roll, including half-year interest on new flows.


| FY | Current-law deficit | Booked deficit | Working deficit | Current-law debt | Booked debt | Working debt |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| 2029 | 2,098.5 | 2,103.5 | 2,308.2 | 38,663.9 | 38,669.0 | 38,873.7 |
| 2030 | 2,284.8 | 1,925.5 | 2,069.8 | 40,924.9 | 40,570.7 | 40,919.7 |
| 2031 | 2,375.4 | 1,575.0 | 1,608.8 | 43,263.3 | 42,108.7 | 42,491.5 |
| 2040 | 3,900.5 | 2,214.9 | 2,236.2 | 71,902.5 | 62,025.2 | 62,568.9 |
| 2056 | 9,015.5 | 3,481.5 | 3,523.3 | 172,480.8 | 105,491.0 | 106,532.8 |

Annual working case:

| FY | Revenue | Total spending | Interest | Overall deficit | Public debt |
| --- | ---: | ---: | ---: | ---: | ---: |
| 2029 | 6,260.9 | 8,569.1 | 1,348.3 | 2,308.2 | 38,873.7 |
| 2030 | 7,574.8 | 9,644.6 | 1,458.7 | 2,069.8 | 40,919.7 |
| 2031 | 8,830.1 | 10,438.9 | 1,559.9 | 1,608.8 | 42,491.5 |
| 2032 | 9,350.6 | 11,210.4 | 1,658.0 | 1,859.7 | 44,306.0 |
| 2033 | 10,260.7 | 12,408.0 | 1,748.8 | 2,147.2 | 46,394.2 |
| 2034 | 11,384.8 | 13,380.2 | 1,840.1 | 1,995.4 | 48,320.8 |
| 2035 | 12,769.8 | 14,864.9 | 1,926.2 | 2,095.0 | 50,346.1 |
| 2036 | 13,551.5 | 16,100.7 | 2,026.9 | 2,549.2 | 52,829.1 |
| 2037 | 14,271.0 | 16,767.0 | 2,125.2 | 2,496.0 | 55,275.9 |
| 2038 | 14,895.4 | 17,445.6 | 2,228.8 | 2,550.2 | 57,793.5 |
| 2039 | 15,556.8 | 18,113.7 | 2,332.8 | 2,556.9 | 60,332.9 |
| 2040 | 16,470.2 | 18,706.4 | 2,432.7 | 2,236.2 | 62,568.9 |
| 2041 | 17,191.6 | 19,480.0 | 2,530.9 | 2,288.4 | 64,858.9 |
| 2042 | 17,935.6 | 20,309.0 | 2,636.1 | 2,373.4 | 67,232.0 |
| 2043 | 18,768.7 | 21,119.2 | 2,740.4 | 2,350.5 | 69,583.2 |
| 2044 | 19,551.4 | 21,969.4 | 2,840.7 | 2,418.0 | 72,000.7 |
| 2045 | 20,362.5 | 22,819.7 | 2,942.4 | 2,457.2 | 74,457.6 |
| 2046 | 21,275.6 | 23,703.8 | 3,048.3 | 2,428.3 | 76,886.2 |
| 2047 | 22,107.0 | 24,594.3 | 3,150.2 | 2,487.3 | 79,374.9 |
| 2048 | 22,889.7 | 25,528.3 | 3,254.6 | 2,638.6 | 82,014.3 |
| 2049 | 23,759.2 | 26,480.2 | 3,362.4 | 2,721.0 | 84,735.8 |
| 2050 | 24,657.3 | 27,471.7 | 3,475.6 | 2,814.4 | 87,550.4 |
| 2051 | 25,604.0 | 28,540.8 | 3,594.2 | 2,936.8 | 90,486.4 |
| 2052 | 26,674.8 | 29,652.4 | 3,717.2 | 2,977.6 | 93,463.6 |
| 2053 | 27,679.1 | 30,740.0 | 3,841.1 | 3,060.9 | 96,526.6 |
| 2054 | 28,735.1 | 31,912.9 | 3,967.7 | 3,177.8 | 99,705.7 |
| 2055 | 29,803.3 | 33,107.4 | 4,099.6 | 3,304.1 | 103,009.1 |
| 2056 | 30,832.3 | 34,355.6 | 4,242.9 | 3,523.3 | 106,532.8 |

## Existing-program appropriations: choices, not adopted amounts

The $25/$50/$100B alternatives are incremental FY2029 budget authority **above** the inherited full-year baseline, net of CR funding and overlaps with existing flagship/capacity money. No program allocation is selected. The $50B four-year alternative renews that nominal amount in FY2029–32; the others are one-time. Existing nondefense spend-out shares are normalized to conserve authority; April gets only the remaining half-year of the first-year share, with the rest deferred. This is a generic proxy: benefit administration and housing-assistance payments may spend faster than construction, so each program needs its own path before adoption.

Next, allocate options among existing delivery/benefit administration, housing assistance and health-access programs, reconcile their current funding, and compare household delivery by the 2029 and 2030 elections. No broad-base tax increase or later benefit cut is assumed to pay for these scenarios.

## Limits before adoption

- The child gross/offset decomposition is a calibrated working assumption. Legal tax-year transition rules, newborn costs and the macro/micro discrepancy need reconciliation before a final booking.
- Health enrollment/costs are a representative-cohort backcast, not claims-level cash. State payment lags, insurer advance-credit reconciliation and financing-restoration high cases are not fully modeled.
- Capacity’s $5B remains as booked. MOV-29 cash, other enactment-effective items and a program-level full-year appropriation are not completed here; these totals remain partial.
- Debt in 2056 moves above the previous target in these examples. Do not conceal this with an automatic tax-rate solve or call this a new adopted debt goal.
- Unaffected trust-fund balance paths are not re-scored by this general-fund scenario. Do not present an apparent fund-reserve gain from borrowing as additional national resources.

Reproduce: `python3 models/bookings/fy2029_cash.py`. Sources: committed household data/rules; fiscal-components.csv FAM-1/benefit; secure_floor_path.py components; health-coverage model/inputs; spendout-discretionary-cbo.csv; fiscal-baseline.csv and fiscal-model.py debt_roll; recovery-budget.json mixed. Generated JSON includes source hashes.
