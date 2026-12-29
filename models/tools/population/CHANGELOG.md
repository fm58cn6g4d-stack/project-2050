# Changelog

## 0.2.0 (2026-12-29)

Fixes the stations and danger settings at lower and higher immigration. Version 0.1.0 worked out how much growth to move once, on expected immigration, and used that for all three levels. With lower immigration, some counties lost more than their growth: by 2050, 81,000 people in 141 counties near trains, and 28,000 in 37 counties away from danger.

- Moves are now worked out from each immigration level's own growth.
- `test_population.py` checks that no county ends more than one person below the smaller of today's population and its own trend.
- `results.json` lists how many people are placed differently at each level.
- The session that owns the "Where everyone lives" page agreed to the change and got the same file from its own copy.

Results: 20 columns of `people.csv` change (`lower_` and `higher_`, `stations` and `danger`), and its fingerprint is now `20d818d6`. All trend and expected columns, `grid_inputs.csv` and national totals stay the same. People moved by 2050, in millions: lower, near trains 3.87 to 3.03, away from danger 1.01 to 0.81; higher, 3.87 to 5.06 and 1.01 to 1.27.

## 0.1.0 (2026-12-28)

First packaged version, rewritten from the working scripts behind the "Where everyone lives" page.

- Fixed a parsing slip: moves out of DC were read as blank, because "District of Columbia" overruns its column in the Census file.

Before it went into this repository (same day):

- UVA's state projections were taken out of the package, because they have no license to pass on. `etl/get_states.py` downloads them and checks they are the same.
- Added `results.json` with the project's results header, `--record`, and a run without UVA's file (`--states counties`).
- Added a look-back by state, and a limit on the card: state totals rest mostly on UVA.
- An independent check added a parameter for the 0.4 of growth already seen, the method behind the immigration cases, and four limits and known issues to the card.
- Credited Hauer's projections and listed the changes made to them.

Results: no figure moved. `people.csv` and `grid_inputs.csv` match the published files byte for byte. `results.json` is new.
