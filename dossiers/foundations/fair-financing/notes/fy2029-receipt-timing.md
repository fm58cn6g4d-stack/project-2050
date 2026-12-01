# FY2029/FY2030: when the decided taxes actually pay

Role: R22 steps 3 and 3b. It audits when the receipts from the plan's already-decided taxes reach Treasury, against the fiscal years the models book them in, and prices the effective-date options for [memo G31](../memos/G31-effective-dates.md). Status: **option 2+ with G11 decided and booked** (`DEC-2026-12-01-02`, `-03`; booked as `fy2029_effective_dates.py`'s option `2+G11`): the timing row G31P, HI's FY2030 H1a credit, the education steps on January 1 and paid leave's nine-month first year. The tables below are as priced before the booking. Nominal $B; "debt" means debt held by the public. Figures come from `models/bookings/fy2029_effective_dates.py` on the booked plan, which includes #529's HLT-1E.

## Finding

**No decided tax in the plan has a legal effective date or first tax year anywhere in the repository.** Every corporate, individual, wealth, estate and excise source is booked as a fiscal-year profile starting in FY2030, nearly all at full annual strength in that first year (`fiscal-profiles.csv`, `provisions.csv` `start` 2030).
- The only timing decision is `DEC-2026-11-16-02`: the health streams "start in FY2030, with the 2029 act". That is a fiscal-year booking, not a tax year or a payment date.
- Taxes pay later than they apply. Corporations pay quarterly estimates, high earners lean on the prior-year safe harbor and settle in April, and estate, wealth and annual excise returns come months after the year they cover.
- So if these taxes apply from **tax year 2030**, much of what the models book in FY2030 arrives in FY2031 or later. The whole-budget report then **understates FY2030's deficit**.
- The ledger also assigns no tax row to a bill: "R1's taxes" below is the set the brief names (G1, G7, G9 and the health streams), not a recorded bill assignment.

## The whole federal budget first

Each option moves only the first year's cash. The overall federal deficit and debt, interest included, on top of the booked plan:

| | FY2029 deficit | FY2030 deficit | FY2040 deficit | FY2056 deficit | Debt FY2029 | FY2030 | FY2040 | FY2056, % of GDP |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Booked plan (implicitly no lag) | 2,180.5 | 2,028.5 | 2,226.4 | 3,504.1 | 107.60 | 108.99 | 115.05 | 110.83 |
| **1. Tax year 2030 for every tax** | 2,180.5 | **2,495.3** | 2,253.4 | 3,557.0 | 107.60 | 110.23 | 116.32 | **112.21** |
| **2. R1's taxes from tax year 2029** | **2,019.7** | 2,205.7 | 2,227.4 | 3,506.0 | 107.15 | 109.03 | 115.10 | **110.88** |
| 2+. Option 2, other top-bracket rows too | 1,975.7 | 2,091.3 | 2,218.2 | 3,488.0 | 107.03 | 108.61 | 114.66 | 110.41 |
| **3. Wealth tax valued at December 31, 2029** | 2,180.5 | 2,418.0 | 2,248.9 | 3,548.2 | 107.60 | 110.03 | 116.11 | 111.98 |
| 3+. Option 3, with G11 too | 2,180.5 | 2,371.3 | 2,246.2 | 3,542.9 | 107.60 | 109.90 | 115.98 | 111.84 |
| **4. Wealth tax at end-2029, corporate rates prorated from enactment, individual from 2030** | 2,071.4 | 2,337.9 | 2,238.0 | 3,526.8 | 107.29 | 109.52 | 115.60 | 111.42 |

- **Every option leaves an overall deficit above $2T in FY2029 and FY2030.** Earlier effective dates bring cash forward; they do not create a surplus anywhere, and no general-fund margin is one.
- FY2031 and later change only through interest on the central reading, so FY2040 and FY2056 differ by interest compounding on the first-year gap.
- The 110% goal for FY2056 is missed under every option: by 0.9 to 2.2 points on the central reading.
- **Upper bound** (the booked paths are tax-year liabilities, so the lag recurs every year as receipts grow): about $225B more over FY2031–39 for every option. FY2056 debt becomes 113.77% (option 1), 112.44% (2), 111.97% (2+), 113.54% (3), 113.40% (3+) and 112.98% (4).

### Corrections to step 3's figures (#532)

- **S04 moves with HS2.** The stack cap trims only the wealth tax (`settlement_booking.risk_case`), so delaying HS2 delays the cap's $27.6B FY2030 reduction too. HS2's net shortfall is **$75.9B**, not $103.5B.
- On #532's inferred shares, with S04 moved: **$446.3B** of FY2030 receipts arrive late (not $474.0B); FY2030 deficit **$2,483.5B** (not $2,511.6B); FY2056 debt **112.18%** (not 112.26%). Upper bound, S04 included: 113.71% (not 113.76%; this run also carries H1a's two sides and S04 through the recurring lag).
- **With the sources' own first-year shares** (next section), option 1 is **$457.9B** late, FY2030 deficit $2,495.3B, FY2056 debt 112.21%. The sourced shares are higher for top-bracket rates and lower for the financial transactions tax, H1b and HS3. They net to about $12B more.

## First-year shares: the sources' own profiles

A tax's first-fiscal-year share is the part of a calendar tax year's liability paid by September 30 of that year. Where a CBO, JCT or Treasury score of the same tax exists, its first fiscal year over a full year replaces #532's inference. Treasury's Green Book is Biden-era executive analysis, checked as usual; CBO and JCT are preferred where both exist (`charter/STANDARDS.md`, sources).

| Row | Tax | Booked FY2030 | Share (#532 inferred) | **Share used** | Source of the share | FY2030 late (option 1) |
| --- | --- | ---: | ---: | ---: | --- | ---: |
| HS2 | Wealth tax, 2% / 3% | 103.5 | 0 | 0 | Inferred: year-end valuation, April return | 103.5 |
| S04 | Stack cap on HS2 (moves with it) | −27.6 | | follows HS2 | `settlement-paths.csv` | −27.6 |
| G1 | Corporate rate to 28% | 142.3 | 0.70 | **0.59** | CBO, Options 2025–34, corporate rate +1 point (JCT): 7.5 / 12.7. Treasury FY2025, 28%: 74.6 / 125.1 = 0.60 | 58.4 |
| G11 | Billionaire mark-to-market | 53.9 | 0 | **0** | Treasury FY2025, billionaire minimum income tax: nothing in its first fiscal year | 53.9 |
| G9 | 2025 cuts reversed above $450K, incl. the estate exemption | 120.2 | 0.50 | **0.68** | Income part at CBO's top-bracket 0.85; estate part (about a fifth) at 0 | 38.5 |
| H1b | 5% above $400K (NIIT and Medicare) | 41.4 | 0.50 | **0.27** | Treasury FY2025, NIIT and Medicare rates to 5%: 8.4 / 31.3 (no CBO or JCT score) | 30.3 |
| G6 | Gains taxed at death | 30.3 | 0.05 | 0.05 | Inferred (Treasury scores it only jointly with HS3's analogue) | 28.8 |
| HS1 | Financial transactions tax to 0.1% | 41.4 | 0.85 | **0.41** | As G10 | 24.4 |
| HS3 | Gains and dividends as ordinary income above $1M | 31.0 | 0.38 | **0.29** | CBO, gains and dividends +2 points (JCT): 2.4 / 8.3. JCT's 2021 gains-to-25% profile was 0.84 | 22.0 |
| G10 | Financial transactions tax 0.01% | 33.7 | 0.72 | **0.41** | CBO, financial transactions tax 0.01% (JCT): 10.3 / 25.0 | 19.9 |
| HS4 | Corporate 28→30% and expensing | 48.3 | 0.70 | **0.59** | As G1 | 19.8 |
| C18 | Top brackets, gains, LIFO | 51.4 | 0.50 | **0.63** | CBO blend: brackets 0.85, gains 0.29, LIFO 0.50, roughly by ten-year size | 19.0 |
| G5 | Buyback excise and corporate minimum | 34.5 | 0.42 | **0.52** | Treasury FY2025, buyback 4% and CAMT 21%: (3.9 + 10.1) / (15.0 + 11.8) | 16.6 |
| G7 | Foreign income at full rate | 35.4 | 0.70 | **0.59** | CBO, foreign income at the full rate (JCT): 21.4 / 36.5 | 14.5 |
| H1a | Pass-through NIIT, HI side (`hi_h1a_bn`) | 41.4 | 0.50 | **0.65** | JCT JCX-46-21, NIIT on business income: 12.7 / 19.5; CBO (S corporations): 24.5 / 37.1 = 0.66 | 14.5 |
| C39 | Itemized deductions capped at 28% | 33.2 | 0.30 | **0.62** | Treasury FY2017, the 28% limit: 31.1 / 50.4 | 12.6 |
| C35 | Estate tax at 2009 parameters | 11.5 | 0 | **0** | Treasury FY2017, 2009 parameters: first fiscal year 0 | 11.5 |
| C43 | 45% bracket above $5M | 14.9 | 0.40 | 0.40 | Inferred | 9.0 |
| C41 | Excise on officer pay | 5.2 | 0 | 0 | Inferred | 5.2 |
| G3 | Top rate 39.6% | 24.9 | 0.55 | **0.85** | CBO, top four brackets +2 points (JCT): 45.1 / 53.0. Treasury's and JCT's 39.6% profiles are distorted by the 2026 expiry | 3.7 |
| C40 | Pay-ratio surtax | 6.9 | 0.65 | 0.65 | Inferred | 2.4 |
| GX | Overlap offset, 15% of G11, G6, G9 and H1b | −41.0 | | follows parents | | −22.7 |
| **Total** | | | | | | **457.9** |

- CBO's Options figures are JCT estimates for a January 2025 start; FY1 is January–September. Treasury's FY2025 table includes an FY2024 column for proposals effective in tax year 2024; its share is FY2024 over FY2026, because FY2025 carries the first year's April settlement.
- The financial transactions tax's low first-year share is CBO's ramp, not a payment lag; CBO also scores a one-time loss from lower asset values in the year before. That loss is not applied here.
- HS3's two sources disagree (0.29 against 0.84), mainly on how many gains are realized early to beat the rate. The newer CBO figure is used.
- The research pass read each figure in the fetched source (Treasury, General Explanations FY2025, revenue table pp. 239–242; FY2017, revenue table; CBO, Options for Reducing the Deficit 2025–2034, options 60937, 60940, 60956, 60957, 60960, 60966; JCT, JCX-42-21 and JCX-46-21). Licensed text is not committed; the sources are public and cited by address. They are not yet catalogued in `library/`.

## The four options, priced

Mechanics for every option (`fy2029_effective_dates.py`):
- **Tax-year-2029 liability** = the booked FY2030 amount scaled back by nominal GDP growth (2029 over 2030).
- **Corporate rates prorated from enactment** (G1, G7, HS4): a blended rate for 2029 from March 1, so 10/12 of the year's liability; the 2029 estimates pay the source's first-year share in FY2029 and the rest settles in FY2030.
- **Individual taxes from January 1, 2029** (G9, HS3, H1a): withholding tables change only after enactment and prior-year safe harbors hold, so half the normal first-year share reaches FY2029 (an assumption); the rest settles with the April 2030 return, in FY2030.
- **The wealth tax's first valuation at December 31, 2029** (HS2): the April 2030 return pays a full year in FY2030; the stack cap comes back with it.
- **The financial transactions tax** (HS1 raises G10's tax, so both start together) from October 1, 2029: FY2030 gets twelve months of CBO's first-year ramp instead of nine. Scaling CBO's first-year ratio by 12/9 treats its ramp as a nine-month count. Part of that ramp is the market adjusting to the tax, which a longer first year would not speed up, so this overstates FY2030 somewhat (at most about $10B on HS1 and G10 together in options 2 and 2+, the gap between the scaled and unscaled shares).

| Option | FY2029 receipts gained | FY2030 receipts late | What moves |
| --- | ---: | ---: | --- |
| 1. Tax year 2030 everywhere | 0 | 457.9 | Nothing; the table above |
| 2. R1's taxes from tax year 2029 | 157.8 | 180.0 | G1 +67.4 in FY2029, G7 +16.7, HS4 +22.9, G9 +39.4, H1a +13.0 (to HI), HS3 +4.3, less GX's 5.9; HS2 restored in FY2030; FY2030 also gets TY2029's April settlement |
| 2+. Option 2, with G3, C18, C39, C43 and H1b from tax year 2029 too | 200.9 | 69.4 | The same brackets in the same act, sharing G9's date |
| 3. Wealth tax valued at December 31, 2029 | 0 | 382.1 | HS2 net of S04, $75.9B |
| 3+. Option 3, with G11's first deemed realization at December 31, 2029 | 0 | 336.3 | G11's $53.9B less its GX share |
| 4. Option 3, corporate prorated, individual from 2030 | 107.0 | 307.7 | G1, G7 and HS4 as in option 2, plus HS2 |

- **"Tax years beginning after enactment" does not help the corporate rows much.** For a calendar-year corporation, the first tax year beginning after a February 2029 enactment is tax year 2030, the same as option 1. Only fiscal-year filers whose years begin between March and December 2029 pay earlier. That gain is positive but unpriced: the repository has no figure for their share of corporate liability. Proration from enactment (a blended 2029 rate, as section 15 already applies to fiscal-year filers) is what recovers the corporate cash, without reaching back before enactment. Option 4 uses it.
- **Retroactivity.** Only option 2 (and 2+) reaches back before enactment, to January 1 of the enactment year, about six weeks. The 1993 act raised individual rates in August retroactive to January 1 of that year. The courts have upheld retroactive tax changes reaching back to the start of the enactment year (*United States v. Carlton*, 1994, on a 1987 estate tax amendment). The legal risk is low on that precedent, though not zero; the main objection is political.
- **Behavior is not re-scored.** A retroactive capital gains rate (HS3) avoids a rush to sell before enactment; a prospective one invites it. Neither effect is modeled beyond each source's own first-year share.

## H1a's HI side: how the fund and its rule see the lag

H1a's FY2030–35 receipts go to Medicare's HI fund (`DEC-2026-11-16-02`; `funds-parameters.csv` `hi_h1a_bn`), so its lag lowers HI's receipts, not the general fund's.
- **Option 1:** HI receives $14.5B less in FY2030 (at the sourced 0.65 share; #532 had $20.7B). HI's reserve at the end of FY2030 is about $187B instead of $201.7B, and about $17B lower at the January 2035 fold-in, with interest. HI's stand-alone depletion year stays 2037.
- **The plan's health fund** inherits HI's balance at the fold-in. Under G29 R2 (`DEC-2026-11-26-03`), the fund keeps a $250B standing reserve and draws the excess against its FY2035 transfer ($62.7B booked). A $17B smaller balance shrinks that draw to about $46B, so the general fund's FY2035 transfer is about $17B larger. **The contribution's rate does not move** (G27 A sets it as a fixed share of the fund's cost, and the standing reserve holds), and the unified deficit already counts the lag once. Nothing is double counted.
- **Options 2 and 2+** credit HI with $13.0B in FY2029 and $12.4B more in FY2030 than booked: the act would apply H1a to tax year 2029, and `DEC-2026-11-16-02`'s credit to HI covers FY2030–35 only. Whether FY2029's H1a receipts also go to HI is a drafting point to settle when booking; the whole-budget figures are the same either way. Options 3 and 4 leave H1a in tax year 2030, as option 1.

## Other fund receipts: paid leave and the education fund

Both funds book a full fiscal year of contributions from their first year (`recovery-budget/model.py`, `leave_fund`, `edu_fund`).
- **Paid leave (FAM-3.04): a re-timing is needed; no choice is involved.** Contributions start January 2030 (`dossiers/secure-floor/4-specification.md`, FAM-3.04), so FY2030 holds nine months of them, not twelve. The booked FY2030 receipts ($79.5B) are $19.9B too high; net of the 12.5% income-tax offset the model already applies, the overall deficit is **$17.4B higher in FY2030** (FY2056 debt +0.05 points). Later years are right: a fiscal-year payroll base is the correct base once contributions run all year. The leave fund's reserve starts $19.9B lower. Its 0.10-point step rule may then step a year earlier in the early 2030s; the next fund rebuild shows whether it does.
- **The education fund (EDU-9B): it depends on a start date nobody has fixed.** G7 says the contribution is "phased in over 2031–35", and the model steps it each fiscal year. If each step instead starts on January 1, as payroll changes usually do (W-2s run on calendar years; paid leave starts in January), each fiscal year of the phase-in gets three months at the old rate: **$62.7B less over FY2031–35** ($11.6B to $13.5B a year). Through FY2034 the general fund's bridge grant fills the gap (overall deficit about $11B a year higher; FY2056 debt +0.15 points). **In FY2035 the bridge has ended and the fund's thin reserve ($11.4B) does not cover the $13.5B shortfall: the fund is about $2B below zero for part of the year**, which it cannot legally be. Three fixes. Start each step on October 1 (the booking as it stands). Or extend the bridge grant to FY2035: the grant formula pays the larger of the 30% share and the fund's shortfall, so FY2035's grant rises only from $111.2B to $113.4B (about $2.1B more), and the fund ends FY2035 at zero instead of $11.4B. Or top the fund up by the whole $13.5B, which keeps the booked reserve. Each January option raises the overall deficit by the same lost contributions; the grant only moves the cost between the fund and the general fund. (Corrected after Codex's finding on #535; the first draft priced the bridge at $13.5B.) This is a small effective-date choice too, so memo G31 lists it as point G31.2.
- **Already timed reasonably, left as booked:** HX, HEC, C19 and C19b start with the 2031 waves on a calendar-to-fiscal blend (HCU is slightly early, because its non-wage part settles in April); C38 ramps over two years; **G8**'s decided lag (`DEC-2026-11-18-14`) is already booked as **G8P** (`ledger-revenue.csv:83`, −$16.1B over FY2030–39), so nothing is added; C20 is booked only in the alternative case.

## What this note does not do

- It changes no rate, base or ten-year amount, and moves no receipt between funds.
- It does not invent offsets, and does not treat a payment lag as lost revenue beyond the window effect described above.
- The shares are first-year profiles for a bounded sensitivity, not new scores. A booking uses the chosen option's shares as listed here.

## Reproduce

From the repository root, after `bash models/tools/run-all.sh` (it reads `build/fiscal-model.json` and the committed `models/data/recovery-budget.json`):

```
python3 models/bookings/fy2029_effective_dates.py            # central, upper bound, and #532's inferred shares
python3 models/bookings/fy2029_effective_dates.py --json out.json
```

The leave and education figures are the funds' own booked rows: leave, 0.25 × FY2030 receipts ($79.55B), net of 12.5%; education, 0.25 × one phase step (0.2 × 1.65 points × $135B per point in 2030, grown 4% a year) in each of FY2031–35, through `fy2029_cash.bridge`.
