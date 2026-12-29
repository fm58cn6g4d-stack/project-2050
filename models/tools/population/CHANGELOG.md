# Changelog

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
