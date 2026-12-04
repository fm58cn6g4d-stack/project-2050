# Fable session 2a: sizing each dedicated fund to what it needs plus a cushion

Role: the analysis asked for in Fable session 2a's brief, question 2. Status: analysis note, December 3, 2026, on main at `1fec2a4`. **It is for Espen to decide on. It books nothing and changes no model, input, decision or board line.** Written by `session_01UQzgBtFBXucSNWCQkUDcNF`. Every figure comes from `python3 dossiers/foundations/notes/tools/fable_2a_dedicated_funds.py`, which reads the committed model outputs; none is an official score. Dollar figures are nominal billions by federal fiscal year.

**The principle (Espen, December 3):** "This surplus revenue should never be used to pay for things outside the trust fund's allowable spending categories... if social security is running a large surplus over time, that's awesome but we should adjust the social security revenue plan so it's raising just what it needs (with a cushion) and other government revenue levers could be dialed up in balance." Each fund raises what it needs plus a reserve of 100-150% of a year's cost. General revenue covers the rest. The debt goal is under 100% of GDP by FY2056.

**The whole federal budget first.** As booked, the federal government runs an overall deficit of $2,303.8B (4.25% of GDP) in FY2040 and $3,570.2B (3.73%) in FY2056, and debt held by the public is 116.0% of GDP in FY2040 and 113.5% in FY2056 (`models/data/whole-federal-budget.csv`, `booked_plan`). On the principle above, with Social Security raising only what it needs plus a 125% cushion and nothing else changed, the overall deficit would be about $2,592B (4.79%) in FY2040 and $4,286B (4.48%) in FY2056, and debt 116.9% and 123.5%.

## 1. One page for Espen

1. **Social Security is the only fund that raises more than the principle allows, and it does so from FY2040.**
   - Its reserve is below a year's cost until 2036 (62% in 2031). It passes 100% at the end of 2036, 125% at the end of 2039 and 150% at the end of 2041. It then keeps climbing: 304% in FY2056 ($19.3 trillion, a fifth of GDP), peaking near 336% around 2070.
   - From FY2040 it raises about 1.6 to 1.9 points of taxable payroll more than it needs: $315B in FY2040, $494B in FY2050, $387B in FY2056, or about 0.6% of GDP a year. Over FY2040-56 that is about $7.6 trillion.
2. **That extra money is what holds the booked debt path down.** Take it away and FY2056 debt is 123.5% of GDP, not 113.5%.
   - The new goal (under 100% by FY2056) needs general revenue or savings of about **0.54% of GDP** a year from FY2036 on the booked plan ($294B in FY2040 terms).
   - With Social Security on the principle it needs about **0.95% of GDP** ($512B in FY2040 terms). The principle itself costs the general budget about 0.4% of GDP a year, roughly $220B in FY2040 terms.
3. **The proposed cushion: a target of 125% of a year's cost, with a corridor of 100% to 150%.** Rates step down when the reserve is above 150% and up when it is headed below 100%.
   - 100% is the Trustees' own short-range test for Social Security and Medicare, so the target has to sit above it.
   - The paid-leave fund already works exactly this way (step up below one year of benefits, down above one and a half; `funds-parameters.csv`, `leave_low_years` and `leave_high_years`). One rule for every self-financed fund is easier to explain than a rule per fund.
   - Within the range the choice moves little: FY2056 debt is 124.9% at a 100% cushion and 122.2% at 150%.
4. **The simplest first step is the fallback payroll rate.** The Social Security act carries a fallback (SS-7.01): one more point on the payroll rate for every worker, phased in from 2037, booked as expected to fire. It fires on a 75-year test. On a cushion test it would not fire until the 2070s.
   - Without it the reserve still rises to about 213% of a year's cost in FY2056; it falls below 100% only in 2078.
   - Dropping it alone puts FY2056 debt at 118.6% and the general revenue needed for the debt goal at 0.75% of GDP.
   - This is a payroll tax on all workers that neither the household test nor the take-home test counts today (the board's household note).
5. **The catch: the principle moves cost from the 2040s and 2050s to the 2070s and after.** Social Security's cost keeps rising, from 16.4% of payroll in 2040 to about 21% in the 2080s. The booked plan over-collects early and uses the pile later. On the cushion rule, rates are lower than booked until about 2065 and higher after (about +0.9 points in 2075 and +1.3 in 2085). This is a real choice between generations, not an accounting one.
6. **The health fund is the hard case, and I recommend treating it differently.** A 125% reserve for it would be $5.1 trillion in FY2040 (9.4% of GDP) and $10.4 trillion in FY2056, against the $250B booked. The fund is already topped up by the general fund every year ($687B in FY2040), so a reserve that size would either be paper (the general fund lending to itself) or a very large new charge. Section 4 gives the options.
7. **The other funds are below the cushion, not above it.** Paid leave reaches a year's cost only in 2051; the education fund in 2061 (and then, far beyond the budget window, over-collects). Medicare's hospital fund is at about a third of a year's cost until it folds into the health fund in 2035. The highway accounts and the carbon dividend hold no reserve.

**Questions for Espen**

1. Should Social Security move from the 75-year test to the cushion rule (target 125%, corridor 100-150%), knowing it means lower rates from 2040 and higher ones after about 2065?
2. If yes, which revenue comes down first: the fallback point on all workers (my recommendation), or one of the taxes on high incomes?
3. For the health fund, which reading: (a) a full 125% reserve, (b) a 125% reserve only on what its own sources pay, or (c) keep the small standing reserve because the general fund is its cushion (my recommendation)?
4. Should the debt goal's general-revenue need be planned at 0.95% of GDP (principle applied) from now on, rather than 0.54%?
5. December 2 said unused transition money from the carbon fee "returns to the general fund". Under the December 3 principle, should it instead raise the dividend or lower the fee?

## 2. The funds as booked

Reserve at the end of each year, and that reserve as a share of the next year's cost (the Trustees' "trust fund ratio").

| Year | Social Security reserve, $B | of a year's cost | Medicare HI, $B | of cost | Health fund, $B | of cost | Paid leave, $B | of cost | Education, $B | of cost |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| FY2031 | 1,411 | 62% | 242 | 36% | 223 | 37% | 15 | 28% | 0 | 0% |
| FY2035 | 2,550 | 94% | folded in | | 250 | 7% | 13 | 7% | 0 | 0% |
| FY2040 | 4,687 | 141% | folded in | | 250 | 6% | 72 | 36% | 32 | 7% |
| FY2045 | 7,989 | 195% | folded in | | 237 | 4% | 158 | 65% | 94 | 17% |
| FY2050 | 12,573 | 253% | folded in | | 382 | 6% | 279 | 97% | 235 | 36% |
| FY2056 | 19,278 | 304% | folded in | | 525 | 6% | 483 | 138% | 558 | 69% |

- The health fund's "cost" here is its spending above CBO's baseline, as the model books it. Its full cost, with the Medicare and Medicaid money the plan absorbs, is larger still.
- All reserves together in FY2056, against a 125% cushion for each:

| Fund | Booked reserve, $B | A 125% cushion, $B | Booked above (+) or below (−) |
| --- | ---: | ---: | ---: |
| Social Security | 19,278 | 7,934 | +11,344 |
| Health fund | 525 | 10,398 | −9,873 |
| Education | 558 | 1,017 | −459 |
| Paid leave | 483 | 438 | +45 |

  Read literally for every fund, the principle would hold about as much in reserve as the booked plan does. It would be collected through the health contribution instead of Social Security's taxes. That is one reason to decide the health fund's reading on purpose (section 4).

## 3. Social Security

**What "what it needs" means here.** The plan still closes Social Security's current-law shortfall in full (about 1.08% of GDP in FY2040, `notes/debt-gap-results.md` part 2) and rebuilds the reserve to the cushion. Only the money beyond that is in question. Session 1's finding 2 put it at "roughly $310B" in FY2040; this run gives $315B.

**The rule tested.** From the first year the booked reserve reaches the cushion, income is set each year so the reserve stays at the cushion. Before that year nothing changes.

At a 125% cushion (reached at the end of 2039):

| Year | Cost, % of payroll | Booked income | Income needed | Difference, points | Difference, $B | % of GDP | Booked reserve, $B | Reserve with the cushion, $B |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 2040 | 16.43 | 18.03 | 16.41 | −1.62 | −315 | −0.58 | 4,687 | 4,169 |
| 2045 | 16.88 | 18.74 | 16.80 | −1.94 | −450 | −0.69 | 7,989 | 5,112 |
| 2050 | 17.32 | 19.00 | 17.21 | −1.80 | −494 | −0.64 | 12,573 | 6,212 |
| 2056 | 18.07 | 19.16 | 18.01 | −1.15 | −387 | −0.40 | 19,278 | 7,934 |
| 2065 | 19.32 | 19.33 | 19.23 | −0.10 | | | | |
| 2075 | 20.60 | 19.49 | 20.41 | +0.92 | | | | |
| 2085 | 21.22 | 19.60 | 20.94 | +1.34 | | | | |
| 2100 | 20.81 | 19.66 | 20.52 | +0.86 | | | | |

- A 100% cushion starts the step-down in 2037 and gives nearly the same differences (−1.92 points in 2045). A 150% cushion starts it in 2042 (−1.95 in 2045).
- **Which revenue it is.** The gap of 1.8 to 1.9 points in 2045-50 is about the size of two booked items together: the fallback rate (one point by 2046) and SS-5, the tax on active pass-through income (about 0.9 points). By 2056 the gap is 1.15 points, so one of them would be needed back by about then, and both by the late 2060s. The tax on former premiums credited to Social Security (HX-SS, 0.5 to 0.7 points) is the other large piece; it follows from current law and session 1 flagged that it rests on the pass-through assumption.
- **Who is affected.** The fallback is paid by every worker and employer. SS-1, SS-2 and SS-5 fall on high earnings and investment income. Stepping the fallback down first helps workers' take-home pay from 2037; what replaces it in general revenue decides who is ahead overall.
- **The decided text this touches (flagged, not changed).** SS-7.01's trigger is "two consecutive Trustees reports from 2035 on show a 75-year deficit" (`dossiers/secure-floor/4-specification.md`), and the plan's own sustainability test is also a 75-year one. Both are prefunding tests. The cushion rule is a pay-as-you-go test. They cannot both govern.

## 3b. If the 75-year test stays (added after Espen's December 3 answers)

Espen, December 3, after reading this note: "if we stick with the traditional 75-year rule for social security, does that still leave room for us to downshift any social security revenue at any point and upshift general fund revenue to buy down deficit/debt? i am skeptical of my own ss cushion idea now that i realize it conflicts with the 75-year rule."

**Short answer: yes, a little.** As booked, Social Security passes the 75-year test with room to spare: its 75-year balance is +0.25% of taxable payroll. That room can be given back in different shapes:

| Test kept | Shape of the cut | Payroll points off in 2046 | Revenue given up FY2040, $B | FY2056, $B | Debt FY2056, % of GDP | General revenue for debt under 100% by FY2056, % of GDP |
| --- | --- | ---: | ---: | ---: | ---: | ---: |
| (booked, nothing cut) | | 0 | 0 | 0 | 113.5 | 0.54 |
| Balance at zero or better | **The fallback on its own rule:** a tenth of a point a year from 2037, stopping at 0.7 of a point in 2043 | 0.30 | 0 | 101 | 114.7 | 0.59 |
| Balance at zero | A smaller fallback spread over the same ten years (0.67 of a point) | 0.33 | 26 | 112 | 115.2 | 0.61 |
| Balance at zero | The same cut every year from 2037 | 0.30 | 59 | 101 | 115.5 | 0.62 |
| Balance at zero | A cut in 2037-2056 only, booked rates after | 0.77 | 151 | 260 | 118.7 | 0.75 |

- In each row the fund is never depleted through 2100 and ends with a reserve just above a year's cost.
- **The last row is the most room the test gives inside the budget window:** most of the fallback point could wait until the late 2050s. It is the 75-year test's version of the cushion idea, at about half the size ($151B in FY2040 against $315B).
- **A swap by itself does not buy down debt.** A dollar less Social Security revenue and a dollar more general revenue leave the deficit where it was; they change who pays. Debt falls only by general revenue raised beyond the swap. The last column is that total: the swap plus the buy-down.
- **A flag on the booking.** SS-7.01 as decided raises the rate a tenth of a point a year "until the reports show balance, to at most 1 point". On the model's own numbers the balance turns positive at 0.7 of a point (in 2043; it is still slightly negative at 0.6), so the full point now booked is more than the rule itself would fire. Booked as the rule reads, nothing changes before 2044, FY2056 debt is 114.7% and the general-revenue need is **0.59% of GDP**. (If the steps stopped as soon as the balance was better than the trigger, −0.25, they would stop at 0.4 of a point: 116.2% and 0.65%.)
- **The planning figure Espen asked for** (answer 4: "re-calculate after applying other feedback"): with the health fund as the exception (answer 3, c), carbon-fee transition money staying in the general fund (answer 5) and the 75-year test kept, it is **0.59% of GDP** a year from FY2036 with the fallback booked as its rule reads, or 0.54% if the full point stays booked. It is 0.95% only if the cushion rule replaces the 75-year test.
- **One caution on the 75-year test itself.** The booked plan passes on balance but its reserve ratio is falling at the end of the period (248% to 233% over the last six years), so it does not meet the stricter "sustainable solvency" reading, with or without any of these cuts.

## 4. The health fund

- The fund's own sources pay about 83% of its booked spending in FY2040; the general fund's transfer pays the rest by law ($687B in FY2040, $1,682B in FY2056; G27 A, `DEC-2026-11-25-31`). It keeps a $250B standing reserve, about three weeks of spending.
- Three readings of the principle:

| Reading | Reserve in FY2040 | What it takes | Effect on debt held by the public |
| --- | ---: | --- | --- |
| (a) 125% of all spending | $5,101B | A new charge of roughly 0.9% of GDP a year for ten years on the fund's own sources, or a general-fund deposit | Real money lowers debt one for one. A general-fund deposit changes nothing: the government lends to itself |
| (b) 125% of what its own sources pay | $4,242B | The same, about a sixth smaller | The same |
| (c) Keep the $250B standing reserve; the general fund is the cushion | $250B | Nothing new | None |

- **Recommendation: (c), stated openly as an exception.** A reserve protects a fund that has to live on its own income. The health fund does not: the law makes the general fund pay whatever the fund's sources leave, every year. Medicare's Part B works this way today and holds a small contingency reserve. Reading (a) would be the largest single item in this note, and it would mostly prefund, which is what the principle argues against for Social Security.
- The principle still bites on the health fund in one way: its contribution may never raise more than the fund spends. The booked rule already does that (the rate follows the fund's cost within a band).
- Medicare's hospital fund (HI) is at 36% of a year's cost in FY2031. It folds into the health fund in January 2035, so I would not rebuild it for three years.

## 5. The other dedicated funds

- **Paid leave.** The rule is already the proposed corridor. But the rate is at its 1.10% ceiling from 2035 and the mature cost is about 1.04% with administration, so the reserve builds slowly: 36% of a year's cost in FY2040, 100% in 2051, 150% in 2058. Reaching 100% within about five years would take a rate near 1.3% for those years, above the ceiling Espen set on October 26. Flag only: the slow build is safe as long as take-up is not above the "high" case.
- **Education fund.** No reserve until 2039; 7% of a year's outlays in FY2040 and 69% in FY2056. The general fund pays 30% of outlays, so the same exception as health could apply. If it is to stand on its own, a 125% cushion is $580B in FY2040; building it over ten years would take about a quarter point more on its 1.65-point rate. Far beyond the window the booked fund over-collects (6.7 years of outlays by 2104), so it too needs the step-down rule eventually.
- **Highway Trust Fund.** Receipts are below each account's program through 2046 and the general fund tops them up ($30B in FY2040 across the three accounts). No reserve, and no receipts above need.
- **Carbon fee.** It is a pass-through: 80% goes out as the dividend the same year, 20% to transition help. A reserve would mean holding back a year's dividend, which I would not do. One conflict to settle: `DEC-2026-12-02-06` says transition-help money not needed returns to the general fund; from FY2040 the whole transition share stays in the general fund (`dossiers/clean-power/6-cost.md`, −$33.1B). Under the December 3 principle that is fee revenue paying for things outside the fund's purpose (question 5).
- **Not modeled here:** unemployment insurance (state trust funds), and Medicare Parts B and D before 2035.

## 6. The whole budget and the debt goal

| Case | Debt FY2040, % of GDP | FY2045 | FY2050 | FY2056 | Added primary deficit FY2056, $B | General revenue for debt under 100% by FY2056, % of GDP from FY2036 | That share in FY2040, $B |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Booked plan | 116.0 | 115.5 | 114.2 | 113.5 | 0 | 0.54 | 294 |
| Social Security: need plus a 100% cushion | 118.2 | 120.6 | 122.5 | 124.9 | +335 | 1.00 | 542 |
| Social Security: need plus a 125% cushion | 116.9 | 119.3 | 121.2 | 123.5 | +338 | 0.95 | 512 |
| Social Security: need plus a 150% cushion | 116.0 | 118.0 | 119.9 | 122.2 | +342 | 0.89 | 483 |
| Only the fallback rate never fires | 116.4 | 116.9 | 117.3 | 118.6 | +294 | 0.75 | 406 |

Overall deficit, booked and with the 125% cushion:

| Year | Booked, $B (% of GDP) | With the cushion rule | of which less Social Security revenue | of which more interest |
| --- | ---: | ---: | ---: | ---: |
| FY2040 | 2,304 (4.25%) | 2,592 (4.79%) | +276 | +12 |
| FY2045 | 2,551 (3.92%) | 3,036 (4.67%) | +394 | +91 |
| FY2050 | 2,915 (3.75%) | 3,556 (4.58%) | +432 | +209 |
| FY2056 | 3,570 (3.73%) | 4,286 (4.48%) | +338 | +378 |

- **How to read the last columns.** "General revenue" means any general-fund step: more revenue or less spending, phased in over FY2032-36 and then held as a share of GDP (the shape `notes/debt-gap-results.md` uses). 0.95% of GDP is the whole need under the principle; 0.54% of it is needed anyway for the new goal.
- **For scale only, not a proposal.** In FY2040 the booked VAT at 2.88% raises about $186B after its rebate, about $65B a point; the 2-point surtax raises $190B. So 0.95% of GDP ($512B) is about the size of the booked VAT and surtax together, again. The B3 lever memo (`claude/fable-followups-1`) is the place for the choice of levers; it was not yet pushed when this was written.
- **None of this is a surplus.** In every case the government borrows more than $2 trillion a year.
- **Link to session 1.** Its finding 2 suggested showing debt "with Social Security set aside" (about 162% in FY2056, with no Social Security reform at all). The table above is the reading that fits the principle: Social Security fixed and cushioned, its extra money not counted. It sits between the two.

## 7. Method, checks and limits

- **Checks (verified, ran).** The script rebuilds Social Security's booked reserve from its income and cost rates with the fund engine's own formula and matches it to $0.000B. Its debt roll reproduces `debt-gap-results.md`: 0.58% of GDP from FY2036 gives 99.1% in FY2056 (that note: 99.2).
- **Dollar basis.** Reserves here are in the budget's dollars (the model's `macro_translation` applied), so Social Security's FY2056 reserve is $19,278B; `recovery-budget.json` holds it in the Trustees' dollars as $20,237B, the "about $20 trillion" session 1 quoted.
- **Income-tax offset.** A lower payroll tax raises taxable pay, so 12.5% of the Social Security revenue given up comes back as income tax (the model's own fraction). Without it, FY2056 debt at a 125% cushion is 125.0%.
- **The rule is idealized.** It holds the reserve exactly at the cushion; a real rule steps rates by tenths of a point inside the corridor, so the path would be lumpier but close.
- **Social Security runs on the 2026 Trustees' assumptions** (the model's own caveat). The plan's immigration and wage effects would raise payroll and make the over-collection a little larger. Nothing here is an SSA score.
- **Conventional scoring,** like the booked path: no macroeconomic feedback. Session 1 reported the project's central dynamic reading at 123.7% in FY2056 before any of this.
- **Not done:** who pays under each replacement lever (it depends on the lever); the health fund's full gross cost; the cushion rule as stepped rates; any change to the models. The debt-two-ways view from `claude/fable-followups-1` should replace my roll once it lands.
