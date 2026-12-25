# If coal plants close later: what happens to the transition guarantee

Role: a test of when the help in `CLI-11` is needed, using the grid simulator's coal closures in place of the energy model's. Status: a what-if. It books nothing and changes no policy. Script: `coal_timing_check.py`. Versions: `MOD-energy` 0.4.0, `MOD-grid` 0.5.0, and the budget as booked in #784.

## In brief

- **The cost and the debt barely move.** These closures cost about $15.5 billion over FY2030-50 on the budget's closure years, and $16 billion to $17 billion on the simulator's. More of it falls after FY2039. Debt in 2056 changes by less than 0.01 point.
- **The budget already holds more than either.** Its row carries about $23.5 billion over FY2030-50, because it keeps growing with the economy after FY2040 although the closures end. Replacing the row with the costs here would lower 2056 debt by about 0.02 point in every case.
- **The timing moves a lot.** As booked, 85% of covered workers lose their jobs in 2030-34. On the simulator's dates it is 26% to 59%, and 33% to 65% lose them in 2038-40.
- **The main risk is a rush at the end, not the money.** In the simulator 93 GW of coal, two thirds of what is open in 2030, closes in the last three years before the 2040 limit. Offices and training programs sized for a steady flow would face it all at once.

## Results

Everything but the closure year follows the budget's assumptions: 82,000 workers over 2030-40, and the same pay, take-up and place payments. $ billion, each year's dollars.

| Case | Workers, 2030-34 | 2035-37 | 2038-40 | Cost, FY2030-39 | FY2040 | FY2041 | Peak year |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | --- |
| The budget's closure years | 70,000 | 6,000 | 6,000 | 13.6 | 0.7 | 0.5 | 2.2 in 2034 |
| Plant workers move; last closures spread over 2038-40 | 48,000 | 7,000 | 27,000 | 11.3 | 1.6 | 1.1 | 1.6 in 2040 |
| Plant workers move; last closures all in 2040 | 48,000 | 7,000 | 27,000 | 10.0 | 2.0 | 1.8 | 2.0 in 2040 |
| Plant and mine workers move; spread over 2038-40 | 22,000 | 8,000 | 53,000 | 8.4 | 2.8 | 1.9 | 2.8 in 2040 |
| Plant and mine workers move; all in 2040 | 22,000 | 8,000 | 53,000 | 5.5 | 3.6 | 3.4 | 3.6 in 2040 |

**Which case is likelier.** The plant-worker cases. Mines lose work when plants burn less coal, not when they close. In the simulator most coal plants left in 2035 run little, so mine jobs would still go early.

**After 2040.** The booked row grows with the economy from about $0.7 billion in FY2040: $8.8 billion over FY2041-50, and $7.0 billion more by FY2056. The costs here run out by 2050: $1 billion over FY2041-50 on the budget's closure years, and $3 billion to $8 billion on the simulator's. So late closures need no new money.

| Change in debt, points of GDP | FY2040 | FY2056 |
| --- | ---: | ---: |
| Closure years alone, the booked tail kept | −0.004 to −0.014 | −0.001 to −0.003 |
| These costs in place of the booked row | −0.005 to −0.015 | −0.023 to −0.024 |

The second line isn't a saving to count on. The booked tail may stand for closures after 2040, such as refineries and gas plants, that aren't modeled here.

## What it suggests

These are options, not proposals. The second is costed in memo 11 (`../memos/11-coal-closing-dates.md`), with a unit-by-unit list from the simulator.

1. **Keep the guarantee open past 2040.** Workers laid off in 2040 need two years of support, and places need ten. The text (`CLI-11.01` to `.06`) sets no end date, so it already allows this. The rules that carry it out should say so.
2. **Pull closures forward and spread them.** `CLI-11.07` refinances plants that commit to a fixed date. Asking for dates spread across the 2030s would avoid the rush.
3. **Plan by place.** The simulator closes coal unit by unit, so it can list which counties face late closures.

## Limits

- The count of workers is the dossier's working assumption, not a count by plant (`4-specification.md`, "Evidence still needed").
- The simulator doesn't model 2036, 2038 or 2039. The cases spread those closures evenly or put the last ones in 2040.
- Its closures during 2030 aren't in the figures used here, so none are counted for that year.
- Plant workers are 0.18 a megawatt plus a quarter for contractors, the dossier's figure.
