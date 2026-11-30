# Diagnostic: Who Loses on the 54.6% Take-Home Test?

Generated read-only from `project-2050` CPS microdata (72,979 tax units) and `fiscal_revision.TakeHome`.

## 1. Waterfall: From 85–90% Target to 54.6%

| Scenario | All workers ahead | Below 200% FPL |
| --- | ---: | ---: |
| 1. Original target baseline (R=2.25%, no VAT, no top) | 88.7% | 100.0% |
| 2. Base settlement without G24 B (R=3.80%, no VAT, no top) | 69.0% | 99.5% |
| 3. G24 B without G30 limit (R=3.80%, VAT=2.88%, no limit, top=313B) | 56.0% | 95.4% |
| 4. Booked G24 B + G30 (R=3.80%, VAT=2.88%, $60K/$120K limit, top=313B) | 54.6% | 95.4% |
| 5. Booked G24 B + G30, income-scaled VAT (fixing 1.70 vs 1.41 bias) | 57.0% | 97.0% |
| 6. Booked G24 B + G30, NO top-end surtax/DED/OUT in TakeHome | 56.4% | 95.4% |

## 2. Breakdown of Booked 54.6% by Income / FPL Band (FY2040)

| Income / FPL Band | Share of workers | % Ahead | Avg net change (2040 $/yr, − = saves) |
| --- | ---: | ---: | ---: |
| 1. <138% FPL (exempt) | 11.4% | 97.2% | $-4,614 |
| 2. 138–200% FPL | 8.3% | 93.0% | $-4,736 |
| 3. 200–250% FPL | 6.8% | 79.1% | $-3,379 |
| 4. 250–400% FPL | 19.9% | 65.5% | $-3,021 |
| 5. 400% FPL to $100K/$200K | 24.9% | 51.9% | $-2,403 |
| 6. Above $100K/$200K (surtax) | 28.7% | 15.5% | $+18,734 |

## 3. Breakdown by Quintile

| Quintile | Share of workers | % Ahead | Avg net change (2040 $/yr, − = saves) |
| --- | ---: | ---: | ---: |
| Q1 | 8.9% | 96.3% | $-4,931 |
| Q2 | 17.8% | 80.5% | $-4,093 |
| Q3 | 22.7% | 66.3% | $-3,295 |
| Q4 | 25.6% | 48.7% | $-1,252 |
| Q5 | 25.0% | 16.7% | $+21,112 |

## 4. Breakdown by Current Insurance Type

| Insurance type | Share of workers | % Ahead | Avg net change (2040 $/yr, − = saves) |
| --- | ---: | ---: | ---: |
| job | 66.5% | 46.8% | $+5,321 |
| uninsured | 13.9% | 66.8% | $-137 |
| medicaid | 10.2% | 60.2% | $-503 |
| own | 5.1% | 88.2% | $-5,477 |
| medicare | 4.3% | 82.2% | $-3,678 |
