# Demographic reference data

**Version 0.1.0 · diagnostic inputs · annual 2029–2056.** For projected age groups use CBO's January 2026 baseline, selecting the population and date that fit the question. For U.S. resident births use the Census 2023 main series. The difference in geography, vintage and reference period matters even at age zero. The shared layer does not combine these series.

| Query | Available detail | Period and transformation |
| --- | --- | --- |
| CBO population, Social Security area | Age 0–99 and 100+, female/male. National coverage includes specified groups abroad and in territories. | January 1 stock, persons. Sum the four marital-status cells at each age and sex. |
| CBO population, civilian noninstitutionalized | Same age/sex detail, 50 states and DC, Census-through-2020 variant. | Annual-average stock, persons. Select the source cells directly. |
| CBO births, deaths, net immigration | Social Security area, all ages and sexes combined. | Calendar-year flows reconstructed from January 1 population and the published growth contributions. Rounded inputs limit accuracy to roughly two thousand events. |
| Census resident births | 50 states and DC, both sexes, all races and origins. The pinned source retains its original breakdowns. | July–June flow labelled by ending year. Read the total directly. |

The CBO importer needs only Python and the archived SRC-1154 ZIP. The Census original layout is public. The local copy came from a pinned mirror; its hash and an independent comparison are recorded alongside it. The birth calculation uses the resident series because it matches the geographic starting point more closely. Neither series identifies qualifying children. [CBO provenance and transformations](metadata.json) · [Census provenance and transformations](census/metadata.json)

## Using the data

From the repository root, these calls retrieve different quantities in people or events. Use inclusive age bounds. Omitting the upper bound includes the open-ended 100+ bin. The API rejects unavailable years or universes and does no interpolation or extrapolation.

```python
from models.tools.demographics.baseline import CIVILIAN, SSA, flow, population
from models.tools.demographics.census.flows import resident_births

population(2029, universe=CIVILIAN, min_age=0, max_age=5)
population(2040, universe=SSA, min_age=65)
flow(2029, "births", universe=SSA)  # about 3.542 million, Jan–Dec
resident_births(2029)               # 3,651,052, July 2028–June 2029
```

## Reproduce and hand off

```sh
python3 models/tools/demographics/build.py --check
python3 -m unittest discover -s models/tools/demographics -v
python3 models/tools/demographics/newborn.py
bash .github/scripts/run-checks.sh
```

The tests re-read original source cells, reconcile grouped totals to CBO's workbook and carry the two passage-year birth cohorts through fiscal payment dates. The common model suite runs the tests. To rebuild just the two CBO reference CSVs, use `build.py --write`. Keep changed source vintages explicit and review any new reference values before a consumer adopts them.

**Next decision.** Retain the $1.85T child-benefit planning envelope while the secure-floor and household owners reconcile births, caregivers, income phase-outs and already funded reach. Adopting a replacement would change both the first-year cash estimate and the longer budget path. Bring that choice to Espen once a bottom-up comparison covers the same policy and time window. D3/D4 and fiscal targets continue to apply. [FY2029 exposure and cash](NEWBORN.md) · [Model coverage, ownership and integration order](COVERAGE.md)
