# FY2029/FY2030: when the decided taxes actually pay

Role: R22 step 3. It audits when the receipts from the plan's already-decided taxes reach Treasury, against the fiscal years the models book them in. Status: **audit finding, not booked**. No input, rate or decision changes here. A booking needs the effective-date choices below, which are Espen's (first-tax-year transition choices). Nominal $B; "debt" means debt held by the public.

## Finding

**No decided tax in the plan has a legal effective date or first tax year anywhere in the repository.** Every corporate, individual, wealth, estate and excise source is booked as a fiscal-year profile starting in FY2030, nearly all at full annual strength in that first year (`fiscal-profiles.csv`, `provisions.csv` `start` 2030).
- The only timing decision is `DEC-2026-11-16-02`: the health streams "start in FY2030, with the 2029 act". That is a fiscal-year booking, not a tax year or a payment date.
- Taxes pay later than they apply. Corporations pay quarterly estimates, high earners lean on the prior-year safe harbor and settle in April, and estate, wealth and annual excise returns come months after the year they cover.
- So if these taxes apply from **tax year 2030**, much of what the models book in FY2030 arrives in FY2031. The whole-budget report then **understates FY2030's deficit**.

## The whole federal budget first

The table moves the first year's late cash out of FY2030 for the booked rows. It is a sensitivity, unbooked, on top of the booked plan (which includes #529):

| | FY2030 deficit | FY2031 deficit | FY2040 deficit | FY2056 debt, % of GDP |
| --- | ---: | ---: | ---: | ---: |
| Booked plan | 2,028.5 | 1,602.2 | 2,226.4 | 110.83 |
| **Tax year 2030, first-year lag only (central)** | **2,511.6** | 1,621.0 | 2,254.3 | **112.26** |
| Tax year 2030, lag in every year (upper bound) | 2,511.6 | 1,664.8 | 2,293.7 | 113.76 |

- **Central reading:** the ledger's ten-year amounts mostly come from fiscal-year cash scores. Later years then already carry payment lags, and only the first year is mistimed: **$474.0B of FY2030 receipts never arrive inside the window**. That is net of the GX overlap offset moving with its parents (−$24.5B).
- **Upper bound:** treat the booked paths as tax-year liabilities, so the lag recurs as receipts grow. That adds $205B more over FY2031–39.
- Either way, interest compounds the gap. The 110% goal is missed by more. No tax is retuned to hide it.

## Row by row

The first-fiscal-year cash shares are **inferred** from standard IRS payment rules, assuming tax year 2030. They are not sourced estimates. Only HCU and HEC have a decided collection method (`DEC-2026-11-15-10`). The FY2030 shortfall is (1 − share) × the booked FY2030 amount.

| Row | Tax | Booked FY2030 | First-FY share (inferred) | FY2030 shortfall | Why |
| --- | --- | ---: | ---: | ---: | --- |
| HS2 | Wealth tax, 2% / 3% | 103.5 | 0 | **103.5** | Annual return on a year-end valuation: a first valuation at end-2030 pays in FY2031 |
| G9 | 2025 cuts reversed above $450K, incl. the estate exemption | 120.2 | 0.50 | 60.1 | Safe harbor and April settlement; estate tax paid nine months after death |
| G11 | Billionaire mark-to-market | 53.9 | 0 | 53.9 | Deemed year-end realization, paid on the April 2031 return |
| G1 | Corporate rate to 28% | 142.3 | 0.70 | 42.7 | Calendar-year firms pay three of four estimates by September |
| G6 | Gains taxed at death | 30.3 | 0.05 | 28.8 | Final and estate returns after death |
| C18 | Top brackets, gains, LIFO | 51.4 | 0.50 | 25.7 | Mixed withholding and April settlement |
| C39 | Itemized deductions capped at 28% | 33.2 | 0.30 | 23.2 | Settled mostly on the April return |
| H1b | 5% above $400K (NIIT and Medicare), general-fund side | 41.4 | 0.50 | 20.7 | Wage half withheld; investment part settled later |
| H1a | The same tax, HI side (credited to Medicare's HI fund, FY2030–35; `funds-parameters.csv` `hi_h1a_bn`) | 41.4 | 0.50 | 20.7 | As H1b; it enters the whole budget through the recovery budget's HI line, not the ledger |
| G5 | Buyback excise and corporate minimum | 34.5 | 0.42 | 20.0 | Buyback excise filed annually after year end |
| HS3 | Gains and dividends as ordinary income above $1M | 31.0 | 0.38 | 19.3 | Mostly non-wage income |
| HS4 | Corporate 28→30% and expensing | 48.3 | 0.70 | 14.5 | Corporate estimates |
| C35 | Estate tax at 2009 parameters | 11.5 | 0 | 11.5 | Form 706 due nine months after death |
| G3 | Top rate 39.6% | 24.9 | 0.55 | 11.2 | Withholding plus the safe harbor |
| G7 | Foreign income at full rate | 35.4 | 0.70 | 10.6 | Corporate estimates |
| G10 | Financial transactions tax 0.01% | 33.7 | 0.72 | 9.4 | Periodic deposits; about full if it starts October 1, 2029 |
| C43 | 45% bracket above $5M | 14.9 | 0.40 | 9.0 | Mostly non-wage income |
| HS1 | Financial transactions tax to 0.1% | 41.4 | 0.85 | 6.2 | Periodic deposits |
| C41 | Excise on officer pay | 5.2 | 0 | 5.2 | Annual Form 4720 |
| C40 | Pay-ratio surtax | 6.9 | 0.65 | 2.4 | Corporate estimates |
| GX | Overlap offset, 15% of G11, G6, G9 and H1b | −41.0 | follows parents | −24.5 | Moves with its parents |
| **Total** | | | | **474.0** | |

Rows already timed reasonably, left as booked:
- **HX, HEC, C19 and C19b** start with the 2031 waves on a calendar-to-fiscal blend. HCU is slightly early, because its non-wage part settles in April.
- **C38** already ramps over two years.
- **G8**'s ramp is plausible, and its further decided lag (`DEC-2026-11-18-14`) is already booked as **G8P** (−$16.1B over FY2030–39; `ledger-revenue.csv`, `fiscal-years.csv`). Nothing to add.
- **C20** is booked only in the alternative case.

## The choice that decides the answer: effective dates

The shortfall exists only if the taxes first apply in tax year 2030. R1 is targeted for February 2029, and several sources ride it. Earlier effective dates would move cash back into FY2030, and some into FY2029, which the models now book at zero for taxes. These are commitments, so they are Espen's.

1. **Tax year 2030 for every decided tax.** What the FY2030 booking implicitly assumes. The cash correction above applies: about +$483B on FY2030's deficit, and FY2056 debt 112.3% on the central reading.
2. **R1's taxes from tax year 2029.** G1, G7 and G9, plus the health streams that "start with the 2029 act". Corporate rates can apply to tax years beginning after enactment, or be prorated for 2029. Individual rate changes reaching back to January 1, 2029 have precedent (1993) but draw a retroactivity objection. This adds FY2029 receipts and restores most of FY2030's corporate and individual cash.
3. **The wealth tax's first valuation date at December 31, 2029.** That is after a February 2029 enactment, so it is not retroactive, and the first payment lands in April 2030, inside FY2030. This alone restores $103.5B. Its legal risk is the tax's own (apportionment), not its timing.
4. **A mix:** option 3, plus corporate rates for tax years beginning after enactment, with the individual changes from tax year 2030. This avoids individual retroactivity and recovers the two largest corporate and wealth amounts.

**Pricing each option is the next step.** It needs tax-year-2029 liabilities for the R1 rows and each tax's payment schedule, then a decision memo for Espen in the memo set's form. No option is assumed here. Until Espen decides, the booked FY2030 receipts stand and are labeled as resting on an undecided effective date.

## What this audit does not do

- It changes no rate, base or ten-year amount, and moves no receipt between funds.
- It does not invent offsets.
- It covers the tax rows and H1a's HI side. Other fund receipts that start in FY2030 or later (paid-leave contributions, education-fund receipts) follow their own fund models and are not re-timed here; step 3b should check them.
- It does not treat a payment lag as lost revenue beyond the window effect described above.
- The shares are inferences for a bounded sensitivity, not scores. A booking should take each source's own first-year profile where it has one: CBO's and JCT's scores show their first-year shares.

## Reproduce

From the repository root, after `bash models/tools/run-all.sh` (it reads `build/fiscal-model.json` and the committed `models/data/recovery-budget.json`; the shares are the inferred table above):

```python
import json, importlib.util
spec = importlib.util.spec_from_file_location('c', 'models/bookings/fy2029_cash.py')
c = importlib.util.module_from_spec(spec); spec.loader.exec_module(c)
m = json.load(open('build/fiscal-model.json')); data = json.load(open('models/data/recovery-budget.json'))
fiscal = c.module('f', 'models/tools/budget/engine/fiscal-model.py')
S = dict(G1=.70, H1b=.50, G3=.55, G11=0, G5=.42, G6=.05, G7=.70, G9=.50, G10=.72, HS1=.85, HS2=0, HS3=.38,
         HS4=.70, C18=.50, C35=0, C39=.30, C40=.65, C41=0, C43=.40)
rows = {r['id']: r for r in m['rows'] + list(m['opt_rows'].values())}
A = lambda i: -float(rows[i]['uni']['2030'])          # booked FY2030 receipts
short = {i: (1 - s) * A(i) for i, s in S.items()}
short['GX'] = -0.15 * sum(short[p] for p in ('G11', 'G6', 'G9', 'H1b'))
short['H1a'] = 0.5 * 41.42                            # HI side, funds-parameters.csv hi_h1a_bn FY2030
delta = {2030: sum(short.values())}                    # central: first-year lag only
out = {r['year']: r for r in c.bridge(data, delta, fiscal)}
print(round(delta[2030], 1), round(out[2030]['deficit_bn'], 1), round(out[2056]['debt_pct_gdp'], 2))
```
