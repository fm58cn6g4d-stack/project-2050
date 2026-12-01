# Memo G31: When the decided taxes start

Role: decision memo for Espen (R22 step 3b). It covers the plan's already-decided taxes' effective dates, which no decision has set. Status: **decided December 1, 2026: option 2, with the other top-bracket rows on the same date (2+) and G11's first deemed realization at December 31, 2029 ("G11 yes")** (`DEC-2026-12-01-02`), **and G31.2 B** (`DEC-2026-12-01-03`); **booked in the R22 tier-3 booking** as the timing row G31P (FY2029 receipts +$200.9B, FY2030 −$36.1B on the general fund; HI +$12.4B in FY2030), with the education steps on January 1 and paid leave's nine-month first year. The figures below are as drafted, on the plan before the booking. No rate, base or ten-year amount changes. Figures come from [the receipt timing note](../notes/fy2029-receipt-timing.md) (`models/bookings/fy2029_effective_dates.py`), on the booked plan with HLT-1E (#529). These are project figures on exploratory models, not official scores. Nominal $B; "debt" means debt held by the public.

**Decision line.** Recommended: **option 2**. The taxes in R1 apply from 2029: individual taxes from January 1, 2029, corporate rates prorated from enactment, the wealth tax's first valuation at December 31, 2029, and the financial transactions tax from October 1, 2029. Every other tax starts in tax year 2030. The overall deficit is then **$2,019.7B in FY2029 and $2,205.7B in FY2030**, and FY2056 debt is **110.88% of GDP**, nearly the booked 110.83%. If every tax waits for tax year 2030 instead, FY2030's deficit is **$2,495.3B** and FY2056 debt **112.21%**. Evidence: the sources' own first-year profiles (CBO, JCT, Treasury) and project arithmetic on the booked plan.

## The question

The plan's taxes are booked at full strength from FY2030, which starts October 1, 2029. But no decision says which tax year each tax first applies to. Taxes are paid months after the year they cover: corporations by quarterly estimates, high earners mostly with their April return, and the wealth and estate taxes after the year ends. So if the taxes first apply in tax year 2030, about **$458B of what the plan counts in FY2030 actually arrives later**.

R1, the reconciliation act, is targeted for February 2029. When should its taxes start?

## The options

All four keep every decided rate and base. "Deficit" is the overall federal deficit, interest included. The booked plan already runs a deficit above $2T in both years; no option produces a surplus.

| | **1. Tax year 2030 for every tax** | **2. R1's taxes from 2029 (recommended)** | **3. Only the wealth tax earlier** | **4. Wealth tax and corporate rates earlier** |
| --- | --- | --- | --- | --- |
| What starts when | Every tax from January 1, 2030 | Individual (G9, HS3, H1a): January 1, 2029. Corporate (G1, G7, HS4): a blended 2029 rate from enactment. Wealth tax: first valued December 31, 2029. Transactions tax: October 1, 2029. The rest: 2030 | Wealth tax first valued December 31, 2029; the rest 2030 | Option 3, plus corporate rates blended from enactment; individual taxes from 2030 |
| Reaches back before enactment? | No | Individual taxes, about six weeks, to January 1 | No | No |
| FY2029 deficit (booked 2,180.5) | 2,180.5 | **2,019.7** (−160.8) | 2,180.5 | 2,071.4 (−109.1) |
| FY2030 deficit (booked 2,028.5) | **2,495.3** (+466.8) | 2,205.7 (+177.2) | 2,418.0 (+389.5) | 2,337.9 (+309.4) |
| FY2040 deficit (booked 2,226.4) | 2,253.4 | 2,227.4 | 2,248.9 | 2,238.0 |
| FY2056 deficit (booked 3,504.1) | 3,557.0 | 3,506.0 | 3,548.2 | 3,526.8 |
| Debt, FY2029 / FY2030, % of GDP (booked 107.60 / 108.99) | 107.60 / 110.23 | 107.15 / 109.03 | 107.60 / 110.03 | 107.29 / 109.52 |
| Debt, FY2040 / FY2056 (booked 115.05 / 110.83) | 116.32 / **112.21** | 115.10 / **110.88** | 116.11 / 111.98 | 115.60 / 111.42 |
| If the lag recurs every year (upper bound): FY2056 debt | 113.77 | 112.44 | 113.54 | 112.98 |

How to read it: FY2031 and later change only through interest on the first-year gap. The 110% goal for FY2056 is missed under every option, by 0.9 to 2.2 points; under option 2, by about as much as the booked plan already misses it.

## Consequences

- **1, tax year 2030 everywhere.** The simplest and least contested: nothing applies before the act. It costs the most, about **$467B more on FY2030's deficit** and 1.4 points of GDP of debt in FY2056, because R1 passes in February 2029 but much of the first year's tax is paid only after September 2030, in FY2031. That is what the booking silently assumes now, without the cost.
- **2, R1's taxes from 2029 (recommended).** It keeps the plan's cash close to the booked path. It reaches back to January 1, 2029 for the individual taxes (the 2025 cuts reversed above $450K, gains taxed as ordinary income above $1M, and the pass-through investment tax). That has precedent: the 1993 act raised individual rates in August, retroactive to January 1, and the courts have upheld changes reaching back to the start of the enactment year. The legal risk is low on that precedent, though not zero; the main objection is political ("a retroactive tax increase"). It also stops people selling assets early to beat the gains rate. The corporate rates apply only from enactment, at a blended 2029 rate, which is not retroactive.
- **3, only the wealth tax earlier.** A first valuation date of December 31, 2029 comes after a February enactment, so it is not retroactive, and the first payment lands in April 2030, inside FY2030. It recovers $75.9B (the wealth tax net of its stack cap). Its legal risk is the wealth tax's own (apportionment), not this date. The same logic would apply to the billionaire mark-to-market tax (G11): $45.8B more, FY2056 debt 111.84%.
- **4, wealth tax and corporate rates earlier.** It avoids any individual retroactivity and brings about $257B more into FY2029–30 than option 1 (option 2: about $436B). It costs about **$132B more on FY2030's deficit** than option 2, and 0.54 points of GDP of debt in FY2056.
- **A detail behind options 2 and 4.** "Corporate rates for tax years beginning after enactment" would barely help: for a calendar-year company, the first tax year beginning after February 2029 is tax year 2030. Only a blended 2029 rate from enactment recovers the corporate cash.

## G31.2: the education contribution's start dates (a smaller point)

The education fund's contribution phases in over 2031–35 (G7). The model steps the rate up each October 1. If each step starts on January 1 instead, as payroll changes usually do, the fund collects **$62.7B less over FY2031–35**. Through FY2034 the general fund's bridge grant covers it (about $11B a year more on the overall deficit). In FY2035 the bridge has ended, and the fund's thin reserve falls **about $2B below zero** for part of the year, which a fund can't legally do.

- **A. Steps on October 1** (the booking as it stands). No cost change; employers change the rate mid-calendar-year, which is unusual but workable.
- **B. Steps on January 1, with the bridge grant extended through FY2035 (recommended).** Simplest for employers and payroll systems, like paid leave's January start. The bridge formula pays the larger of the general fund's normal 30% share and the fund's shortfall, so FY2035's grant rises only from $111.2B to $113.4B: **about $2.1B more from the general fund**. The fund ends FY2035 at zero instead of $11.4B, and its reserve stays about $12B thinner after that (about $8.8B at the end of FY2036, instead of $20.7B).
- **C. Steps on January 1, with a top-up that keeps the booked reserve.** The general fund adds the whole $13.5B in FY2035, so the fund keeps its $11.4B. It costs the general fund about $11.4B more than B. The fund is then exactly as booked.

Under B and C alike, the overall deficit rises by the lost contributions, about $11B a year over FY2031–35, and FY2056 debt by about 0.15 points. The grant is money moving inside the government, so it changes only which account carries the cost.

**Paid leave needs no choice:** its contributions start January 2030 (decided, FAM-3.04), so FY2030 holds nine months of them. The booking counts twelve. Correcting it adds $17.4B to FY2030's deficit. That correction goes into the same booking as your G31 answer.

## Recommendation: option 2, and G31.2 B

Option 2 matches the plan's intent that R1 starts the agenda in 2029, keeps the debt path where the plan already puts it, and its retroactivity is short and well precedented. If you'd rather not reach back at all, **option 4** is the next best, at about $132B more on FY2030's deficit. The other top-bracket taxes in the plan (the 39.6% rate, the bracket and gains package, the 28% deduction cap, the $5M bracket and the 5% Medicare and investment tax) could ride R1 on the same date: that lowers FY2030's deficit to $2,091.3B and FY2056 debt to 110.41%. Say if you want them in.

**The choice is Espen's.** Each point (G31 and G31.2) is decided on its own.

## If you decide

The next R22 PR books the chosen dates: each tax row's FY2029 and FY2030 cash in `fiscal-fy2029.csv` and `fiscal-years.csv`, HI's H1a credit, the leave fund's first year, the whole-budget report and the household snapshot. It is tier 3 and needs your label. A `DEC-` entry records the answer with your words.
