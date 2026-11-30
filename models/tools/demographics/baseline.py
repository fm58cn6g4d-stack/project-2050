"""Query the January 2026 CBO demographic reference tables. See metadata.json for scope."""
import csv
import json
from functools import lru_cache
from pathlib import Path

HERE = Path(__file__).resolve().parent
METADATA = json.loads((HERE / "metadata.json").read_text())
YEARS = range(METADATA["first_year"], METADATA["last_year"] + 1)
SSA = "social_security_area"
CIVILIAN = "civilian_noninstitutionalized"
SEXES = ("female", "male")
AGES = tuple(str(age) for age in range(100)) + ("100+",)


@lru_cache(maxsize=2)
def _counts(filename, dimensions):
    values = {}
    with (HERE / filename).open(newline="") as source:
        for row in csv.DictReader(source):
            key = tuple(row[field] for field in dimensions)
            if key in values:
                raise ValueError(f"Duplicate {filename} cell {key}")
            values[key] = int(row["people"])
    return values


def _require_year(year):
    if type(year) is not int or year not in YEARS:
        raise ValueError(f"No reference data for {year}. Available years {YEARS.start}–{YEARS.stop - 1}.")


def population(year, *, universe, min_age=0, max_age=None, sex=None):
    """Sum person stocks over an inclusive age interval. None includes the 100+ group."""
    _require_year(year)
    if universe not in (SSA, CIVILIAN):
        raise ValueError(f"Unavailable stock universe {universe!r}")
    if type(min_age) is not int or not 0 <= min_age <= 100:
        raise ValueError("min_age must be an integer from 0 to 100")
    if max_age is not None and (type(max_age) is not int or not min_age <= max_age < 100):
        raise ValueError("Use a closed interval below age 100 or max_age=None to include 100+")
    if sex is not None and sex not in SEXES:
        raise ValueError(f"Unavailable sex {sex!r}")
    ages = AGES[min_age:] if max_age is None else AGES[min_age:max_age + 1]
    sexes = SEXES if sex is None else (sex,)
    counts = _counts("population.csv", ("year", "universe", "age", "sex"))
    # Indexed access makes a missing cell fail even within a broad aggregation.
    return sum(counts[str(year), universe, age, group] for age in ages for group in sexes)


def flow(year, name, *, universe):
    """Return a CY event flow reconstructed from CBO's rounded growth contributions."""
    _require_year(year)
    if universe != SSA or name not in METADATA["flows.csv"]["measures"]:
        raise ValueError(f"Unavailable flow {name!r} for {universe!r}")
    counts = _counts("flows.csv", ("year", "universe", "measure"))
    return counts[str(year), universe, name]
