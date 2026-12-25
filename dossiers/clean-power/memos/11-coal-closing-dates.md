# Memo 11: Spreading out coal plant closures

Role: decision memo for Espen, who asked on December 25, 2026 for the cost of spreading coal closures across the 2030s. Status: **options for Espen, not decided; books nothing and changes no provision.** It would amend `CLI-11.07` (refinancing retiring coal plants, memo 7 B). Arithmetic: `../regional/coal_spread_cost.py`. Grid results: three test runs by the grid simulator session on `MOD-grid` 0.5.1, which is exploratory.

**Decision line.** Recommended: **B, closing dates spread over 2033-39 as the condition for the refinancing loans the plan already offers utilities.** Job losses in the last year, FY2040, fall from about 21,000 to about 9,000 if every utility signs up, and to about 15,000 if half do. Federal cost: **about $0.1 billion for the loans, inside the $0.25 billion already booked** (up to about $0.9 billion). Cost to the goals: about 0.0 point of FY2056 debt.

## The question

The power plant standard ends coal without carbon capture by 2040. In the simulator, 85.6 GW of coal, about 60% of what is open in 2030, has no reason to close before then. It would all close at the end of 2039. The help for workers and places (`CLI-11`) is guaranteed whenever a plant closes, but one year would carry most of the late closures. Should closings be spread out, and who pays?

## What the runs show

The test closes the same plants on fixed dates from the end of 2033 to the end of 2039, so that closures are level at about 15 GW a year. Two versions: every late plant, or only those owned by utilities, co-ops and public power (65.6 GW).

| Compared with no dates | Utilities, co-ops, public | Every late plant |
| --- | ---: | ---: |
| Coal open in 2037 (93 GW with no dates) | 55 GW | 44 GW |
| Cost of running the power system, 2034-39 | +$1.1 billion | +$0.8 billion |
| Power plants' CO2, 2034-39 (about 3,580 Mt with no dates) | −36 Mt | −44 Mt |
| Clean share in 2035 and 2040 (65.8%, 87.1%) | 65.8%, 86.9% | 65.8%, 86.9% |

1. **Bills barely change.** The cost difference is under 0.1% of about $1,400 billion (2025 dollars), too small to call a cost or a saving. These plants hardly run by then: all U.S. coal makes 40 TWh in 2035, against 818 TWh in 2030.
2. **The climate gain is small,** about 1% of power emissions over those years.
3. **The lights stay on in the tests, with one weak spot that is there already.** No version falls short in planning or in the hard weeks tested, except a repeat of the December 2022 storm in the Mid-Atlantic, with that year's plant failures and little help from neighbors. That storm leaves it 25.2 GW short in 2040 with no dates, and 26.5 to 26.7 GW short with them.
4. **Most late plants stand in places short of reliable power:** 82 of the 85.6 GW. Something must replace them, mostly gas units and batteries. A date needs a safety valve.
5. **51 of the 85.6 GW would switch to gas, not shut.** A plant that switches keeps some of its workers. The simulator doesn't say how many.

## What it means for workers and places

Covered job losses, on the plan's own arithmetic. The first figure counts every job at a plant that switches to gas as lost; the figure in parentheses counts none.

| | FY2038-39 | FY2040 | Cost of the guarantee, FY2030-50 |
| --- | ---: | ---: | ---: |
| No dates | 5,700 (5,700) | 21,300 (9,800) | $16.3 billion ($13.8 billion) |
| Half of utilities sign up | 7,500 (6,300) | 15,200 (7,300) | $16.2 billion ($13.7 billion) |
| All utilities sign up | 9,300 (6,800) | 9,100 (4,800) | $16.1 billion ($13.7 billion) |
| Every late plant | 10,700 (8,100) | 5,300 (3,000) | $16.0 billion ($13.6 billion) |

- **Spreading closures moves the help; it doesn't make it cheaper or dearer.** The booked row holds about $23.5 billion over FY2030-50, so every case fits.
- **Coal miners are not helped by this.** Mines lose work when plants burn less coal, and coal output falls 95% from 2030 to 2035 with or without dates. Their help is needed early.
- **Where it matters most:** West Virginia (12.5 GW of late plants), Kentucky (8.6), Missouri (6.9), Indiana and Texas (6.7 each) and Ohio (6.0).

## What the loans cost

- **How they work.** A utility still owes money on its plant, and customers pay it off with the utility's profit on top. The Federal Financing Bank buys bonds that pay it off at close to Treasury's rate, and customers repay the bonds on their bills. New Mexico did this without federal lending: bonds of $343 million at 5.6% and 6.0% for two San Juan units [1].
- **How much would be lent:** about **$26 billion**, range $16 billion to $43 billion, if every utility signs up. This rests on $400 a kilowatt still owed at closing (range $250 to $650). The top is the fleet's average in 2020 [2]; the rest is judgment.
- **What it costs the budget:** about **$0.14 billion**, range $0 to $0.85 billion. The Office of Management and Budget (OMB) put the cost of similar loans to utilities (section 1706) between −3.9% and +0.55% of the amount lent in its last two budgets [3]; the central case uses 0.55% and the high case 2%. These loans carry Treasury's rate plus 0.375 point [4].
- **Debt while the loans are out.** Lending is borrowed money, so debt held by the public is higher until it is repaid: about $23 billion in FY2040 (0.04 point of GDP) and under $2 billion in FY2056. The budget model books only the loans' cost, so its debt figures don't show this.
- **Carbon receipts.** Power plants would pay about $3 billion to $4 billion less over 2031-39 (2025 dollars), four-fifths of it from the dividend. The budget doesn't change: its energy model already has coal gone after 2034.

## Options

**A. Leave it as decided.** Loans for any plant with a fixed closing date, whatever the date, and an end to coal by 2040.
- *Cost:* none new.
- *What it gives up:* most late closures could land in one year, about 21,000 job losses in FY2040.

**B. Spread dates as the condition for the loans (recommended).** Treasury opens a set amount of closings for each year-end from 2033 to 2039, about 10 GW a year for the whole country. Owners pick an open year, first come, first served. If the area's grid operator finds it short of reliable power, the date can move by up to two years, but not past 2039, and the loan stands.
- *Cost:* about $0.14 billion, range $0 to $0.85 billion, against $0.25 billion booked. At the top of the range, **cost to the goals** (quick estimate, not a model run): $1B cost once in FY2036. About +0.0 points of FY2056 debt (102.6% → about 102.6%); gap to under 100%: about 2.6 points. FY2040 debt about +0.0 points. Household tests: not estimated here.
- *What it gives up:* it is voluntary, and nothing shows how many utilities would sign up. It leaves out private power companies' 20 GW, because their customers can't be charged for the bonds.
- *Burden:* small. The state commission's order and the closing notice are already needed; the owner adds a year.

**C. B, plus a declining limit for every owner.** The power plant standard would also cap each owner's coal at falling levels from 2033 to 2039.
- *Cost:* as B, and the same **cost to the goals.**
- *What it buys:* near certainty. FY2040 job losses fall to about 5,300.
- *What it gives up:* a new federal rule on each owner, open to lawsuits, that forces closures in places short of power. An owner with one plant has nothing to spread.

**D. B, plus closing payments to private owners.** Treasury runs auctions, and the lowest bids to close on a set date win, as Germany did for hard coal. Alberta also paid its owners, about US$1.1 billion for six plants [5].
- *Cost:* $2 billion to $8 billion for 20 GW, at $100 to $400 a kilowatt (judgment). At the top of the range, **cost to the goals** (quick estimate, not a model run): $8B cost once in FY2036. About +0.0 points of FY2056 debt (102.6% → about 102.6%); gap to under 100%: about 2.6 points. FY2040 debt about +0.0 points. Household tests: not estimated here.
- *What it gives up:* it pays owners to do what the 2040 rule makes them do anyway, for plants that hardly run.

**Why B.** It gets most of the gain with a tool the plan already has, at no new cost, and lets owners and states choose their dates. If fewer than half of the utility plants have picked a date by 2032, C is the next step to consider.

## Two smaller points

1. **Plants that switch to gas.** `CLI-11.07` pays only for a plant that "retires". As written, 40 of the 65.6 GW might not qualify, and the loans would fall to about $10 billion. *Recommended: yes, let them qualify,* but only for the coal equipment they shut for good. Workers who lose their jobs are covered either way.
2. **The guarantee's money after FY2040.** The booked row grows with the economy after FY2040, although coal closures end by then: $8.8 billion over FY2041-50 and $7.0 billion more by FY2056. Coal needs only about $2 billion to $4 billion of it. *Recommended: keep it for now,* labeled as money for refineries and gas plants that close later, until those closures are counted. Taking out everything coal doesn't need would lower FY2056 debt by about 0.02 point.

## What could change this

- **How much is still owed** on each plant. No public count by plant is in the record; federal utility filings and state cases would give one.
- **Shared ownership.** The list uses the operator's type. Plants with several owners need checking first.
- **The order of closing.** The test goes mostly by running hours and age. It closes Prairie State first although it runs the most; a real schedule would put it late.
- **The simulator's years.** After 2035 it models only 2037 and 2040, and it doesn't plan ahead for fixed dates, so it builds replacements late.
- **The energy model disagrees** about timing: it has no coal after 2034 (`../regional/model-comparison.md`). If it is right, few plants would need dates, and B would cost less.

## Sources

Read December 25, 2026. They are not in the evidence register yet; they would be added if an option is adopted.

1. Public Service Company of New Mexico, bond prospectus, November 2023: <https://www.sec.gov/Archives/edgar/data/81023/000110465923115849/tm2325634-8_424b1.htm>
2. Dennin and Muller, *Journal of Benefit-Cost Analysis*, 2024: $650 a kilowatt, from RMI's utility data: <https://www.cambridge.org/core/journals/journal-of-benefit-cost-analysis/article/funding-a-just-transition-away-from-coal-in-the-us-considering-avoided-damage-from-air-pollution/5F8819C174300AA155A1726597F45759>
3. OMB, Federal Credit Supplement, FY2027 (−3.92% for 2026, 0.00% for 2027): <https://www.govinfo.gov/content/pkg/BUDGET-2027-FCS/pdf/BUDGET-2027-FCS.pdf>; FY2026 (−0.87% for 2025, 0.55% for 2026): <https://www.govinfo.gov/content/pkg/BUDGET-2026-FCS/pdf/BUDGET-2026-FCS.pdf>
4. Department of Energy, Title 17 program guidance, May 2026. A charge for risk may be added: <https://www.energy.gov/documents/doe-edf-title-17-energy-financing-program-guidance-2026-05-13>
5. World Bank, on Germany's auctions and Alberta's agreements: <https://documents1.worldbank.org/curated/en/099063025162022732/txt/P177911-5cd5b11b-68b6-4e92-a029-0385bb82a2ec.txt>

Runs: `../regional/late-coal-units.csv` lists the 175 units and the test's dates. `../regional/coal-dates/` has the yearly results (`results.txt`) and the scripts, made at commit `16933fd`. The scripts need the simulator's raw data to run. A fourth case there, `idle`, closes any plant that has hardly run for five years; it shuts only about 4 GW early by 2037, so it isn't an option here.
