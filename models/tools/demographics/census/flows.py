"""Annual resident birth flows for the R22 reference horizon, by June-ending year."""
import csv
import hashlib
import json
from functools import lru_cache
from pathlib import Path

HERE = Path(__file__).resolve().parent
METADATA = json.loads((HERE / "metadata.json").read_text())


@lru_cache(maxsize=1)
def _birth_series():
    path = HERE / METADATA["file"]
    if hashlib.sha256(path.read_bytes()).hexdigest() != METADATA["sha256"]:
        raise ValueError("NP2023_D2 file differs from the pinned Census vintage")
    counts = {}
    with path.open(newline="") as stream:
        for row in csv.DictReader(stream):
            if row["RACE_HISP"] == "0" and row["SEX"] == "0":
                year = int(row["YEAR"])
                if year in counts:
                    raise ValueError(f"Duplicate national total for Census year {year}")
                counts[year] = int(row["BIRTHS"])
    return counts


def resident_births(year):
    """Resident births July–June ending in year. No calendar-year conversion."""
    if type(year) is not int or not METADATA["first_year"] <= year <= METADATA["last_year"]:
        raise ValueError(f"No resident births in the reference layer for year {year!r}")
    return _birth_series()[year]
