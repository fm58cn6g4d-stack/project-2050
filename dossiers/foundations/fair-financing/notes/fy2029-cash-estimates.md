# FY2029 cash: working estimates for immediate relief

Role: first-year cash decomposition and whole-budget sensitivity. Status: **unbooked working scenarios**, not an official score or a completed FY2029 appropriations package. Tax rates and adopted inputs are unchanged. Amounts are nominal $B; debt means debt held by the public.

## What is being estimated

The central illustration passes R1 in April 2029, with immediate child payments and premium-credit changes for existing enrollees. New health enrollment reaches full take-up over six months. February and July passage, a six-month child-payment delay, and 25% higher health cost are alternatives, not confidence intervals or new policy decisions. No January backdating is assumed.

The child benefit uses the existing $1.85T net planning envelope. The household model estimates the displaced TY2029 credit; annual gross benefits are inferred so a full FY2030 of gross payments minus that credit reproduces the booked net amount. Pre-passage months retain a prorated old credit. Refund/credit savings are recognized at filing in FY2030. This also corrects the first-year offset implicit in the old net profile; it is not simply half an annual net cost.

Household model: current-law TY2029 credit $132.4B, including $24.0B refundable and $108.4B nonrefundable. Its own annual AFA gross estimate is $250.9B; the macro planning envelope implies $294.3B instead. These are different calibrations, not interchangeable scores. The newborn amount is not separately simulated by the household rule; this decomposition assumes it is inside the macro benefit envelope. That assumption needs a bottom-up check before booking.

Health uses the existing coverage model, with restoration counts extrapolated to 2029, 2032 representative payer cells retained, and costs backcast with the model’s federal-subsidy growth. Existing ACA credits update immediately; new ACA/Medicaid/marketplace enrollment ramps. Calendar 2030 is full strength, replacing the old half-strength year; the last quarter flows into FY2031 and ends at the single-plan transition. This backcast is a working proxy, not a new population-level 2029 score.

## Added primary cost relative to the currently booked plan

| Scenario | FY2029 | FY2030 | FY2031 | FY2056 debt, % GDP | FY2056 debt added, $B |
| --- | ---: | ---: | ---: | ---: | ---: |
| february | 276.9 | 116.9 | 21.5 | 111.26 | 1,225.3 |
| april | 200.8 | 138.8 | 21.5 | 111.08 | 1,060.6 |
| july | 92.1 | 166.2 | 21.5 | 110.83 | 814.1 |
| april_cash_delay | 53.6 | 286.0 | 21.5 | 111.07 | 1,044.1 |
| april_health_high | 213.2 | 180.7 | 32.2 | 111.28 | 1,248.2 |
| april_25ba | 203.8 | 150.8 | 28.9 | 111.16 | 1,131.6 |
| april_50ba | 206.9 | 162.7 | 36.3 | 111.23 | 1,202.7 |
| april_100ba | 213.0 | 186.6 | 51.2 | 111.38 | 1,344.7 |
| april_50ba_four_years | 206.9 | 174.9 | 66.3 | 111.65 | 1,599.7 |

## April illustration, component changes

| Component | FY2029 | FY2030 | FY2031 |
| --- | ---: | ---: | ---: |
| Child benefit cash/profile correction | 147.2 | 33.1 | 0.0 |
| Child delivery/ID/protection/territories | 3.9 | 2.7 | 0.0 |
| Health restoration | 49.7 | 103.0 | 21.5 |

## Whole-budget April sensitivity

**The added cost increases overall deficits and debt.** No VAT re-solve is booked, no general-fund margin is described as a federal surplus, and no dedicated-fund reserve is counted as new federal revenue. The existing $5B surge advance is already in the base and is not added again.

This bridge retains the source model’s net-outlay presentation for credits. The gross child-payment and displaced-credit figures above are separately disclosed; the table does not claim a fully reconciled CBO outlay/revenue split. GDP grows using the same path in both cases. Interest is calculated by the canonical fiscal engine’s debt_roll, including half-year interest on new flows.


| FY | Current-law deficit | Booked deficit | Working deficit | Current-law debt | Booked debt | Working debt |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| 2029 | 2,098.5 | 2,103.5 | 2,308.2 | 38,663.9 | 38,669.0 | 38,873.7 |
| 2030 | 2,284.8 | 1,925.5 | 2,074.9 | 40,924.9 | 40,570.7 | 40,924.8 |
| 2031 | 2,375.4 | 1,597.6 | 1,633.2 | 43,263.3 | 42,131.3 | 42,521.0 |
| 2040 | 3,900.5 | 2,207.9 | 2,229.5 | 71,902.5 | 62,018.7 | 62,572.2 |
| 2056 | 9,015.5 | 3,459.0 | 3,501.5 | 172,480.8 | 105,235.2 | 106,295.8 |

Annual working case:

| FY | Revenue | Total spending | Interest | Overall deficit | Public debt |
| --- | ---: | ---: | ---: | ---: | ---: |
| 2029 | 6,260.9 | 8,569.1 | 1,348.3 | 2,308.2 | 38,873.7 |
| 2030 | 7,574.8 | 9,649.8 | 1,458.8 | 2,074.9 | 40,924.8 |
| 2031 | 8,807.9 | 10,441.1 | 1,560.5 | 1,633.2 | 42,521.0 |
| 2032 | 9,339.0 | 11,218.0 | 1,659.5 | 1,879.0 | 44,354.8 |
| 2033 | 10,259.7 | 12,409.9 | 1,750.7 | 2,150.2 | 46,445.9 |
| 2034 | 11,391.8 | 13,382.1 | 1,842.0 | 1,990.3 | 48,367.4 |
| 2035 | 12,778.3 | 14,866.5 | 1,927.9 | 2,088.1 | 50,385.8 |
| 2036 | 13,560.0 | 16,102.1 | 2,028.3 | 2,542.1 | 52,861.7 |
| 2037 | 14,279.3 | 16,768.2 | 2,126.3 | 2,488.9 | 55,301.4 |
| 2038 | 14,903.8 | 17,446.4 | 2,229.7 | 2,542.7 | 57,811.5 |
| 2039 | 15,565.3 | 18,114.2 | 2,333.4 | 2,548.8 | 60,342.8 |
| 2040 | 16,479.1 | 18,708.6 | 2,433.0 | 2,229.5 | 62,572.2 |
| 2041 | 17,200.8 | 19,479.9 | 2,530.8 | 2,279.2 | 64,852.9 |
| 2042 | 17,945.1 | 20,308.5 | 2,635.7 | 2,363.4 | 67,216.0 |
| 2043 | 18,778.6 | 21,120.5 | 2,739.6 | 2,341.9 | 69,558.6 |
| 2044 | 19,561.7 | 21,968.2 | 2,839.5 | 2,406.5 | 71,964.5 |
| 2045 | 20,373.1 | 22,820.3 | 2,940.7 | 2,447.2 | 74,411.4 |
| 2046 | 21,286.6 | 23,701.6 | 3,046.1 | 2,415.0 | 76,826.8 |
| 2047 | 22,118.4 | 24,594.0 | 3,147.6 | 2,475.6 | 79,303.8 |
| 2048 | 22,901.5 | 25,525.0 | 3,251.4 | 2,623.5 | 81,928.2 |
| 2049 | 23,771.4 | 26,479.0 | 3,358.6 | 2,707.6 | 84,636.2 |
| 2050 | 24,670.0 | 27,470.1 | 3,471.2 | 2,800.1 | 87,436.4 |
| 2051 | 25,617.2 | 28,535.6 | 3,589.2 | 2,918.5 | 90,354.2 |
| 2052 | 26,688.4 | 29,649.5 | 3,711.5 | 2,961.1 | 93,314.9 |
| 2053 | 27,693.2 | 30,733.4 | 3,834.6 | 3,040.1 | 96,357.1 |
| 2054 | 28,749.8 | 31,905.4 | 3,960.4 | 3,155.7 | 99,514.1 |
| 2055 | 29,818.5 | 33,099.0 | 4,091.3 | 3,280.5 | 102,793.8 |
| 2056 | 30,848.1 | 34,349.6 | 4,233.6 | 3,501.5 | 106,295.8 |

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
