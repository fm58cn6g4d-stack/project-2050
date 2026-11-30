"""Reconstruct the two CBO reference tables from the pinned SRC-1154 archive. Offline."""
import argparse
import csv
import hashlib
import io
import sys
from collections import defaultdict
from decimal import Decimal
from itertools import product
from zipfile import ZipFile

from baseline import AGES, CIVILIAN, HERE, METADATA, SEXES, SSA, YEARS

ROOT = HERE.parents[2]
sys.path.insert(0, str(ROOT))
from models.tools.budget.build_data import xlsx_rows


def stock_rows(archive, prefix, universe):
    member = METADATA["population.csv"][universe]["member"]
    statuses = ("divorced", "married", "single", "widowed") if universe == SSA else (None,)
    expected = set(product(YEARS, AGES, SEXES, statuses))
    counts = defaultdict(int)
    with archive.open(prefix + member) as raw:
        for row in csv.DictReader(io.TextIOWrapper(raw, encoding="utf-8")):
            year = int(row["year"])
            if year not in YEARS:
                continue
            key = (year, row["age"], row["sex"], row.get("marital"))
            if key not in expected:
                raise ValueError(f"{member}: duplicate or unexpected cell {key}")
            expected.remove(key)
            value = int(row["number_of_people"])
            if value < 0:
                raise ValueError(f"{member}: negative stock in {key}")
            counts[key[:3]] += value
    if expected:
        raise ValueError(f"{member}: missing {len(expected)} required source cells")
    for year, age, sex in product(YEARS, AGES, SEXES):
        yield year, universe, age, sex, counts[year, age, sex]


def section_rows(rows, heading, expected_labels):
    start = next(i + 1 for i, row in enumerate(rows) if row[0] == heading)
    section = rows[start:start + len(expected_labels)]
    if [row[0].strip() for row in section] != expected_labels:
        raise ValueError(f"Unexpected labels after {heading!r}")
    return section


def flow_rows(archive, prefix):
    spec = METADATA["flows.csv"]
    rows = xlsx_rows(io.BytesIO(archive.read(prefix + spec["member"])), spec["worksheet"])
    header = next(row for row in rows if row[1:4] == ["2026", "2027", "2028"])
    size = section_rows(rows, "Size of the Social Security area population (millions)a",
                        ["Age 19 or younger", "Ages 20 to 64", "Age 65 or older", "Total"])[-1]
    rates = section_rows(rows, "Contribution to population growth (percentage points)",
                         ["Births", "Net immigration", "Deaths"])
    for year in YEARS:
        col = header.index(str(year))
        # XLSX stores the published three-decimal inputs as binary floating point.
        millions = Decimal(size[col]).quantize(Decimal("0.001"))
        for measure, row, sign in zip(("births", "net_immigration", "deaths"), rates, (1, 1, -1)):
            contribution = Decimal(row[col]).quantize(Decimal("0.001"))
            count = round(millions * 10000 * contribution * sign)
            yield year, SSA, measure, count


def render(header, rows):
    table = io.StringIO()
    writer = csv.writer(table, lineterminator="\n")
    writer.writerow(header)
    writer.writerows(rows)
    return table.getvalue().encode("utf-8")


def build():
    path = ROOT / METADATA["archive"]
    if hashlib.sha256(path.read_bytes()).hexdigest() != METADATA["sha256"]:
        raise ValueError("SRC-1154 archive SHA-256 differs from pinned vintage")
    with ZipFile(path) as archive:
        prefix = path.stem + "/"
        population = (row for universe in (SSA, CIVILIAN) for row in stock_rows(archive, prefix, universe))
        return {
            "population.csv": render(("year", "universe", "age", "sex", "people"), population),
            "flows.csv": render(("year", "universe", "measure", "people"), flow_rows(archive, prefix)),
        }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    mode = parser.add_mutually_exclusive_group()
    mode.add_argument("--write", action="store_true", help="regenerate the local reference products")
    mode.add_argument("--check", action="store_true", help="compare the committed files (default)")
    args = parser.parse_args()
    for filename, content in build().items():
        path = HERE / filename
        if args.write:
            path.write_bytes(content)
        elif not path.is_file() or path.read_bytes() != content:
            raise SystemExit(f"Source reconstruction mismatch: {filename}")
    print("CBO demographic tables reconstructed" if args.write else "CBO source reconstruction matches")


if __name__ == "__main__":
    main()
