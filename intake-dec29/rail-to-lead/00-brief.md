# Rail brief for the Project 2050 lead session

December 29, 2026. From the rail session, which now owns the full rail plan.

**This replaces every earlier rail file and message, including any brief you got earlier today.** Espen has now settled every choice put to them.

The live versions are the [plan](https://claude.ai/artifact/WtokHSuAW4ykbPisWbSfNm) and the [map](https://claude.ai/artifact/HM5vftJf6m2mZPL5G1pi21). Years are planning estimates, so trust their order more than any single date. Nothing after 2053 has money set.

## Population results, December 29

Where everyone lives has rerun with the final stations. **These replace all its earlier numbers.** It assumes policy steers a quarter of future growth toward counties with frequent trains. That share is invented, so read this as a direction to test, not a forecast. It ran before today's last few stops and lines were added. I expect little change, and a rerun has been asked for.

- **The plan** changes where about 1.5 million people live by 2050, out of 356 million. The long-term lines change another 2.2 million by 2070.
- **People within a mile of a train in 2070, with steering:** 49 million with no new rail, 54 million with the plan, 68 million with everything.
- **The high-speed fallback** changes nothing at any ten-year mark.
- The new version of the model is `population-model-0.3.0.zip`. Espen has it. Use that, not the older package.

Nothing in the repo has changed. These need your hand, following `charter/STANDARDS.md`.

## Please do

1. **Record the high-speed share.** Espen chose 65% for rail grants, with all federal grants together capped at 80%. The bill still says 50%. The change note has the log entry for `DEC-2026-11-10-08`. Its other four edits are optional.
2. **Answer the note's two questions:** how the FY2032-34 rail money is split, and which rule governs shares above 80%.
3. **Record who owns rail.** This session owns the whole rail vision. The earlier rail plan session is done.
4. **Replace the station list.** `project-2050-rail-stations.csv` replaces `models/tools/population/data/official_draft_stations.csv`.

## What changed since your last message

- **The California conflict is settled.** Bakersfield-Palmdale and the High Desert link open in 2044. California needs about $12.7 billion nominal in FY2032-36, under the $14.0 billion limit for one corridor. Dallas-Houston now aims to start in 2033, two years earlier, so high-speed work bottoms out at about $3.4 billion that year instead of $2.5 billion in 2034.
- **The federal balance** is lowest in 2043, about $17.7 billion short, and ends FY2046 about $5.3 billion short. The high-speed reserve could cover the low point, but it expires September 30, 2036.
- **Total cost to 2053:** about $490 billion from all payers ($359-678 billion). The federal part through FY2046 is about $289 billion.
- **After 2046:** 89 more national lines and more trains, about $1,020 billion. Another 110 metro lines in 36 metro areas, with better service on today's, cost about $350 billion. These ask for no bill text.

- **The seven crowded freight lines are settled.** Railroads pay for the track their freight would need anyway. That rule may need bill text, so please check it against the repo.
- **Route changes:** Houston-New Orleans keeps to existing track through Morgan City. Salt Lake City-Las Vegas runs through Milford and Caliente. Novato-South Napa waits for State Route 37. Bend's route is being studied again.

## Still open

- Fiscal model: none of these figures has been run through the repo's.

## Later

Espen wants the same process for the transit bill's vision (Division C). The 110 metro lines are its starting point.

## Please send back

- The log entry as recorded, and any change you make to the bill text.
- Anything in the plan that conflicts with the repo.

## Files

- `data/project-2050-rail-cost-share-change-note.md`: the change note, with a draft log entry
- `data/decisions.md`: Espen’s decisions, in their words
- `data/project-2050-rail-stations.csv`: stations to 2053, to replace the population tool’s list
- `data/project-2050-rail-stations-long-term.csv`: stations and extra trains after that
- `data/project-2050-rail-plan.md`: the full plan
- `data/project-2050-rail-plan.json`: every line, with stops, coordinates, years and trains a day
- `data/rail_cases.csv`: population by county, case and decade
