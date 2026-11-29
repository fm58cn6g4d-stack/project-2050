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
| february | 276.9 | 111.9 | 19.9 | 111.24 | 1,206.5 |
| april | 200.8 | 133.8 | 19.9 | 111.06 | 1,041.8 |
| july | 92.1 | 161.1 | 19.9 | 110.81 | 795.2 |
| april_cash_delay | 53.6 | 280.9 | 19.9 | 111.05 | 1,025.3 |
| april_health_high | 213.2 | 174.5 | 30.2 | 111.26 | 1,224.9 |
| april_25ba | 203.8 | 145.7 | 27.3 | 111.14 | 1,112.8 |
| april_50ba | 206.9 | 157.7 | 34.8 | 111.21 | 1,183.8 |
| april_100ba | 213.0 | 181.5 | 49.6 | 111.36 | 1,325.9 |
| april_50ba_four_years | 206.9 | 169.9 | 64.7 | 111.63 | 1,580.9 |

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
| 2031 | 2,375.4 | 1,597.6 | 1,631.4 | 43,263.3 | 42,131.3 | 42,514.1 |
| 2040 | 3,900.5 | 2,207.9 | 2,229.2 | 71,902.5 | 62,018.7 | 62,562.3 |
| 2056 | 9,015.5 | 3,459.0 | 3,500.8 | 172,480.8 | 105,235.2 | 106,277.0 |

Annual working case:

| FY | Revenue | Total spending | Interest | Overall deficit | Public debt |
| --- | ---: | ---: | ---: | ---: | ---: |
| 2029 | 6,260.9 | 8,569.1 | 1,348.3 | 2,308.2 | 38,873.7 |
| 2030 | 7,574.8 | 9,644.6 | 1,458.7 | 2,069.8 | 40,919.7 |
| 2031 | 8,807.9 | 10,439.4 | 1,560.3 | 1,631.4 | 42,514.1 |
| 2032 | 9,339.0 | 11,217.7 | 1,659.2 | 1,878.7 | 44,347.6 |
| 2033 | 10,259.7 | 12,409.6 | 1,750.5 | 2,149.9 | 46,438.4 |
| 2034 | 11,391.8 | 13,381.8 | 1,841.7 | 1,990.0 | 48,359.6 |
| 2035 | 12,778.3 | 14,866.2 | 1,927.6 | 2,087.8 | 50,377.8 |
| 2036 | 13,560.0 | 16,101.8 | 2,028.0 | 2,541.8 | 52,853.4 |
| 2037 | 14,279.3 | 16,767.8 | 2,126.0 | 2,488.5 | 55,292.7 |
| 2038 | 14,903.8 | 17,446.1 | 2,229.3 | 2,542.3 | 57,802.4 |
| 2039 | 15,565.3 | 18,113.8 | 2,333.0 | 2,548.5 | 60,333.4 |
| 2040 | 16,479.1 | 18,708.2 | 2,432.6 | 2,229.2 | 62,562.3 |
| 2041 | 17,200.8 | 19,479.5 | 2,530.4 | 2,278.8 | 64,842.7 |
| 2042 | 17,945.1 | 20,308.1 | 2,635.3 | 2,362.9 | 67,205.4 |
| 2043 | 18,778.6 | 21,120.0 | 2,739.2 | 2,341.4 | 69,547.5 |
| 2044 | 19,561.7 | 21,967.7 | 2,839.0 | 2,406.0 | 71,953.0 |
| 2045 | 20,373.1 | 22,819.8 | 2,940.3 | 2,446.7 | 74,399.4 |
| 2046 | 21,286.6 | 23,701.1 | 3,045.6 | 2,414.5 | 76,814.3 |
| 2047 | 22,118.4 | 24,593.5 | 3,147.1 | 2,475.1 | 79,290.8 |
| 2048 | 22,901.5 | 25,524.5 | 3,250.9 | 2,622.9 | 81,914.6 |
| 2049 | 23,771.4 | 26,478.4 | 3,358.1 | 2,707.0 | 84,622.1 |
| 2050 | 24,670.0 | 27,469.5 | 3,470.6 | 2,799.5 | 87,421.7 |
| 2051 | 25,617.2 | 28,535.0 | 3,588.6 | 2,917.9 | 90,338.8 |
| 2052 | 26,688.4 | 29,648.9 | 3,710.8 | 2,960.5 | 93,298.9 |
| 2053 | 27,693.2 | 30,732.7 | 3,833.9 | 3,039.5 | 96,340.4 |
| 2054 | 28,749.8 | 31,904.7 | 3,959.7 | 3,155.0 | 99,496.7 |
| 2055 | 29,818.5 | 33,098.2 | 4,090.5 | 3,279.8 | 102,775.8 |
| 2056 | 30,848.1 | 34,348.8 | 4,232.9 | 3,500.8 | 106,277.0 |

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
