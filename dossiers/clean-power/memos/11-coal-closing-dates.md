# Memo 11: Spreading out coal plant closures

Role: decision memo for Espen, who asked on December 25, 2026 for the cost of spreading coal closures across the 2030s. **Revised December 26, 2026** on the corrected energy model (`MOD-energy` 0.5.0, #798), with the choice about plants that switch to gas; the grid simulator's figures updated December 28. Status: **decided: B and version 2** (`DEC-2026-12-28-03`, Espen, December 28); the memo books nothing; `CLI-11.07` is amended accordingly, and `CLI-11` is rebooked in a later PR. It amends `CLI-11.07` (refinancing retiring coal plants, memo 7 B). Arithmetic: `../regional/coal_loan_options.py`.

**Decision line.** Two choices:

1. **When plants close.** Recommended: **B, a last closing date for each plant that takes a loan, spread over 2033-39.** Owners can always close sooner, and there is no yearly limit. Job losses in the last year, FY2040, fall from about 19,300 to about 8,700 if every utility takes a loan, and to about 14,000 if half do.
2. **Plants that switch to gas.** Recommended: **version 2, they can get the loan, but only for the coal equipment they shut for good, with no condition on the gas.** Federal cost: about $0.26 billion in all, against $0.25 billion booked (range $0 to $1.6 billion). Requiring an end date for gas would leave more coal to close in the last year and barely change emissions.

## The question

The power plant standard ends coal without carbon capture by 2040. In the energy model, 77 GW of coal is still open in 2039 and closes in that last year. These plants hardly run by then. Owners keep them because standing ready for peak hours still pays. The help for workers and places (`CLI-11`) is guaranteed whenever a plant closes, but one year would carry a large share of the job losses.

## What the loan pays for

**The loan pays off old debt on the coal plant. It doesn't pay to convert the plant to gas.** A utility still owes money on its coal plant, and customers pay that off with the utility's profit on top. The Federal Financing Bank buys bonds that pay it off at close to Treasury's rate, and customers repay the bonds on their bills. New Mexico did this without federal lending: bonds of $343 million at 5.6% and 6.0% for two San Juan units [1]. At least a tenth of the money goes to workers and the community. The owner pays for new burners and a gas line, and recovers that from what the plant earns.

So the case for including plants that switch isn't that gas needs help. It is that customers owe the old coal debt either way, and that owners let go of coal sooner when it is refinanced.

## Plants that switch to gas: three versions

In the model, an owner switches when the plant's gas earnings cover the conversion. EPA's cost figures and its gas line cost for each plant are the inputs.

| | No loans | 1. Switching plants don't qualify | **2. They qualify for the coal equipment they shut** | 3. They qualify if they stop burning gas by 2045 | 3, by 2040 |
| --- | ---: | ---: | ---: | ---: | ---: |
| Plants that switch | 22 GW | 23 GW | **32 GW** | 29 GW | 24 GW |
| Coal closing in the last year | 101 GW | 86 GW | **77 GW** | 80 GW | 85 GW |
| Loans | none | $43 billion | **$47 billion** | $46 billion | $43 billion |
| Federal cost | none | $0.24 billion | **$0.26 billion** | $0.25 billion | $0.24 billion |
| Customers of those utilities pay less, a year | none | about $1.5 billion | **about $1.6 billion** | about $1.6 billion | about $1.5 billion |
| Workers and communities get (the tenth) | none | $4.3 billion | **$4.7 billion** | $4.6 billion | $4.3 billion |
| Power plants' CO2, 2031-45 | 6,642 Mt | 6,638 Mt | **6,634 Mt** | 6,635 Mt | 6,638 Mt |

- **Most plants that switch would do it without the loan.** The loan adds about 10 GW. Without it, most of those plants would stay on coal until 2040.
- **An end date on gas changes little.** The plants that take the loan do close on the date: about 20 GW in 2045. But they hardly run by then, so emissions move by less than 0.1%. With a 2045 date, about 8 GW of the switching plants no longer take the loan; with 2040, nearly all of them.
- **The price and the clean standard already do that job.** Switched plants run about 20% of the year in 2030, 13% in 2035, 1% in 2040 and not at all by 2045. Without both rules they would run 16% in 2035, 16% in 2040 and 11% in 2045.

| Power plants' CO2, Mt | 2030 | 2035 | 2040 | 2045 |
| --- | ---: | ---: | ---: | ---: |
| With both rules | 1,392 | 650 | 149 | 108 |
| Without the carbon price | 1,398 | 869 | 299 | 201 |
| Without the clean standard | 1,392 | 653 | 176 | 128 |
| Without either | 1,398 | 1,093 | 734 | 639 |

**Why version 2.** It costs about $0.02 billion more than version 1, closes about 9 GW more coal before the last year, and sends about $0.4 billion more to workers and communities. It also leaves about 9 GW more switched plants open after 2040 (33 GW against 24), mostly standing in reserve. **The case against it:** about 22 GW of the 32 would switch anyway, so much of the added loan goes to owners who needed no push. Version 1 is the choice if that matters more. **If the price and the standard were both repealed,** converted plants would run far more. An end date on this loan wouldn't fix that: nearly every switching owner would skip the loan (about 1 GW would still take it with a 2045 date), and emissions would be no lower. An end date or a run limit for all gas plants is the separate tool for that.

**Range.** Federal cost of version 2: $0 to $1.6 billion. Loans: $27 billion to $82 billion. This rests on what is still owed ($250 to $650 a kilowatt, central $400; the top is the fleet's average in 2020 [2], the rest is judgment) and on how much of a switching plant's debt is for coal equipment (40% to 100%, central 70%, a judgment). The customers' saving compares Treasury's rate plus 0.375 point [4] with a 9% utility return before tax, over 20 years (8% to 10% gives $1.3 billion to $2.0 billion; judgment).

## When plants close: options

Job losses, on the plan's own arithmetic. The first figure counts every job at a plant that switches as lost; the figure in parentheses counts none. All are on version 2.

| | 2030-34 | 2035-37 | 2038-39 | FY2040 | Cost of the guarantee, FY2030-50 |
| --- | ---: | ---: | ---: | ---: | ---: |
| As booked (closures too early) | 70,000 | 6,000 | 4,000 | 2,000 | $15.5 billion |
| No dates | 50,700 (44,900) | 9,900 (8,400) | 6,700 (6,700) | 19,300 (19,300) | $17.1 billion ($15.7 billion) |
| Half of utilities take a date | 51,600 (45,800) | 12,500 (11,100) | 8,400 (8,400) | 14,000 (14,000) | $17.0 billion ($15.6 billion) |
| All utilities take a date | 52,500 (46,600) | 15,200 (13,700) | 10,200 (10,200) | 8,700 (8,700) | $16.9 billion ($15.5 billion) |

The early losses are mostly coal mines, which lose work when plants burn less coal. Closing dates don't change that.

**A. Leave it as decided.** Loans for any plant with a fixed closing date, whatever the date.
- *Cost:* none new.
- *What it gives up:* about 19,300 job losses land in FY2040.

**B. A last date for each plant that takes a loan (recommended).** Treasury gives each plant a last closing date, spread over the year-ends from 2033 to 2039, oldest plants first. An owner who closes sooner keeps the loan. **Nothing limits how much can close in a year.** If the area's grid operator finds it short of reliable power, the date can move by up to two years, but not past 2039.
- *Cost:* none beyond the loans above.
- *What it gives up:* it is voluntary, and nothing shows how many utilities would sign up. It leaves out private power companies, about 22 GW of the last-year closures, because their customers can't be charged for the bonds.
- *Burden:* small. The state commission's order and the closing notice are already needed.

**C. B, plus a declining limit on coal for every owner,** in the power plant standard, from 2033 to 2039.
- *Cost:* as B.
- *What it buys:* near certainty, including the private plants.
- *What it gives up:* a new federal rule on each owner, open to lawsuits, that forces closures in places short of power.

**D. B, plus closing payments to private owners.** Treasury runs auctions, and the lowest bids to close on a set date win, as Germany did for hard coal. Alberta also paid its owners [5].
- *Cost:* $2 billion to $8 billion for about 20 GW, at $100 to $400 a kilowatt (judgment).
- *What it gives up:* it pays owners to do what the 2040 rule makes them do anyway.

**Cost to the goals** (quick estimate, not a model run): even D's high end, $8B once in FY2036, moves FY2056 debt by about 0.0 points (about 102.5% on #798's booking).

**Why B.** It gets most of the gain with a tool the plan already has, and leaves the dates to owners. If fewer than half of the utility plants have a date by 2032, C is the next step to consider.

## What the loans do to the debt

Lending is borrowed money, so debt held by the public is higher until it is repaid: about $41 billion in FY2040 (0.08 point of GDP) and about $7 billion in FY2056 (0.01 point). The budget model books only the loans' cost, so its debt figures don't show this. The Office of Management and Budget (OMB) put the cost of similar loans (section 1706) between −3.9% and +0.55% of the amount lent [3]; the central case uses 0.55% and the high case 2%.

## Will the lights stay on?

The grid simulator tested option B as decided (`MOD-grid` 0.6.0; `models/tools/grid/data/results/coal_dates.json` at commit `874d3ce`). In its main runs, owners close plants at odds fitted to 2017-2025. As a variation, they also give notice early, once a scheduled carbon price promises steady losses. No U.S. record supports that, and Britain's after its 2015 carbon price speaks against it.

| | Main runs: no dates | Main runs: dates | Early notice: no dates | Early notice: dates |
|---|---:|---:|---:|---:|
| Coal closing at the end of 2031 | 11 GW | 8 GW | 55 GW | 53 GW |
| Coal closing at the end of 2039 | 64 GW | **26 GW** | 29 GW | 8 GW |
| Coal still open in 2035 | 88 GW | 81 GW | 54 GW | 49 GW |
| Plants with a dated loan | none | 82 GW | none | 32 GW |

- **Dates cut the last-year rush by more than half** in the main runs, and by about three quarters if owners give notice early.
- **Planned supply was enough everywhere, and in the hard weeks tested,** in 2035, 2037 and 2040. The exception is a repeat of the December 2022 storm in the Mid-Atlantic with little help from neighbors. It fell short in every run. In the main runs dates made that a little worse in 2035 (19.7 GW short against 18.4) and a little better in 2037 (22.8 against 24.7) and 2040 (30.6 against 31.0). These runs include B's safety valve.
- **Emissions, system cost and power prices barely moved** with dates: in 2035, 513 against 515 million tons of CO2, $246 billion against $247 billion, and $55 against $56 a megawatt-hour.
- **How many utilities take a loan** follows a rule in the simulator, not evidence: the interest saved against the earnings given up after the date.

## The booked worker help needs new timing

`CLI-11` is booked with 14,000 job losses a year in FY2030-34 and 2,000 a year after. On the corrected model fewer come early and more come late. On this memo's arithmetic the guarantee would cost $10 billion to $12.5 billion over FY2030-39 (booked arithmetic: $13.6 billion) and $1.4 billion to $1.9 billion in FY2040 (booked arithmetic: $0.7 billion). Over FY2030-50 it is about the same. *Recommended: rebook it once Espen has chosen here.*

The booked row also keeps growing with the economy after FY2040, though coal closures end by then. *Recommended: keep that for now,* labeled as money for refineries and gas plants that close later, until those closures are counted.

## What could change this

- **The December 2022 storm in the Mid-Atlantic.** It falls 18 to 31 GW short in the simulator with or without dates. In the main runs dates move that by 2 GW at most, up or down.
- **Whether owners act early on a carbon price they can see coming.** If they do, far less coal is left for the last year, and the rush to plan for is around 2031. No record tests this: no U.S. coal fleet has faced a scheduled national carbon price. The simulator tested both views against Britain after its 2015 carbon price, and the past-closings view fits far better. Past closings are still a stretch: losses under the plan are far bigger than any in 2017–2025.
- **How much loans change switching to gas.** Here 23 GW switches if switching plants can't borrow and 32 GW if they can. The simulator session reports about 21 and 25 GW by 2040, so the loans may matter less than this memo shows.
- **What standing ready is worth.** If firm capacity earns at most $60 a kilowatt a year, only 31 GW of coal is left to close in the last year.
- **How much is still owed** on each plant. No public count by plant is in the record; federal utility filings and state cases would give one.
- **How much a loan speeds up closing** is a judgment: worth $25 a kilowatt a year to the owner, range $10 to $40.
- **Who signs up.** The model assumes every eligible owner takes the loan.
- **Shared ownership.** The list uses the operator's type. Plants with several owners need checking first.

## Sources

Read December 25, 2026. They are not in the evidence register yet; they would be added if an option is adopted.

1. Public Service Company of New Mexico, bond prospectus, November 2023: <https://www.sec.gov/Archives/edgar/data/81023/000110465923115849/tm2325634-8_424b1.htm>
2. Dennin and Muller, *Journal of Benefit-Cost Analysis*, 2024: $650 a kilowatt, from RMI's utility data: <https://www.cambridge.org/core/journals/journal-of-benefit-cost-analysis/article/funding-a-just-transition-away-from-coal-in-the-us-considering-avoided-damage-from-air-pollution/5F8819C174300AA155A1726597F45759>
3. OMB, Federal Credit Supplement, FY2027 (−3.92% for 2026, 0.00% for 2027): <https://www.govinfo.gov/content/pkg/BUDGET-2027-FCS/pdf/BUDGET-2027-FCS.pdf>; FY2026 (−0.87% for 2025, 0.55% for 2026): <https://www.govinfo.gov/content/pkg/BUDGET-2026-FCS/pdf/BUDGET-2026-FCS.pdf>
4. Department of Energy, Title 17 program guidance, May 2026. A charge for risk may be added: <https://www.energy.gov/documents/doe-edf-title-17-energy-financing-program-guidance-2026-05-13>
5. World Bank, on Germany's auctions and Alberta's agreements: <https://documents1.worldbank.org/curated/en/099063025162022732/txt/P177911-5cd5b11b-68b6-4e92-a029-0385bb82a2ec.txt>

Runs: `../regional/coal_loan_options.py`, on a copy of the energy model's engine. The first version's runs stay on record: `../regional/coal_spread_cost.py`, `../regional/late-coal-units.csv` and `../regional/coal-dates/` (`MOD-grid` 0.5.1, made at commit `16933fd`).
