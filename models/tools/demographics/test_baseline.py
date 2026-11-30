"""Independent comparisons with CBO's archived tables and the existing child extract.

Run from the repository root with python3 models/tools/demographics/test_baseline.py.
"""
import csv
import io
import unittest
from collections import Counter
from pathlib import Path
from xml.etree import ElementTree
from zipfile import ZipFile

import baseline
import build


HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[2]
ARCHIVE = ROOT / "library/intake/2026-11-08/cbo/57059-2026-01-Demographic-Projections.zip"
PREFIX = ARCHIVE.stem + "/"
SSA = "social_security_area"
CIVILIAN = "civilian_noninstitutionalized"
YEARS = range(2029, 2057)


def source_counts(archive, filename):
    """Aggregate original source records without using the production importer."""
    counts = Counter()
    with archive.open(PREFIX + "CSV Files/" + filename) as stream:
        for row in csv.DictReader(io.TextIOWrapper(stream, encoding="ascii")):
            year = int(row["year"])
            if year in YEARS:
                counts[year, row["age"], row["sex"]] += int(row["number_of_people"])
    return counts


def table_one(archive):
    """Read published Table 1 numeric cells keyed by row and calendar year."""
    ns = "{http://schemas.openxmlformats.org/spreadsheetml/2006/main}"
    with ZipFile(io.BytesIO(archive.read(PREFIX + "61879-Demographic-Projections.xlsx"))) as workbook:
        sheet = ElementTree.fromstring(workbook.read("xl/worksheets/sheet2.xml"))
    cells = {cell.attrib["r"]: cell.findtext(ns + "v") for cell in sheet.iter(ns + "c")}
    data = {}
    for coord, value in cells.items():
        column = coord.rstrip("0123456789")
        if coord == column + "8" and value and value.isdigit() and int(value) in YEARS:
            year = int(value)
            for row in (10, 11, 12, 13, 22, 23, 24, 32):
                data[row, year] = float(cells[f"{column}{row}"])
    return data


class BaselineTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        with ZipFile(ARCHIVE) as archive:
            cls.official = table_one(archive)
            cls.stocks = {
                SSA: source_counts(archive, "ssArea_pop_byYearAgeMaritalSex.csv"),
                CIVILIAN: source_counts(archive, "censusThrough2020+CBOProjection_byYearAgeSex.csv"),
            }

    def test_every_projected_stock_cell_matches_archived_source(self):
        # Read the product once. Compare every key, including the oldest open group,
        # and detect duplicate cells independently of dictionary key overwrites.
        with (HERE / "population.csv").open(newline="") as stream:
            rows = list(csv.DictReader(stream))
        actual = {(r["universe"], int(r["year"]), r["age"], r["sex"]): int(r["people"]) for r in rows}
        expected = {(universe, *key): count for universe, table in self.stocks.items() for key, count in table.items()}
        self.assertEqual(len(rows), len(actual))
        self.assertEqual(actual, expected)

    def test_annual_age_groups_against_table_one(self):
        # Table 1 reports millions to three decimals. Age-sex cells have unit rounding.
        for year in YEARS:
            for row, lo, hi in [(10, 0, 19), (11, 20, 64), (12, 65, None), (13, 0, None)]:
                with self.subTest(universe=SSA, year=year, row=row):
                    value = baseline.population(year, universe=SSA, min_age=lo, max_age=hi)
                    self.assertAlmostEqual(value, self.official[row, year] * 1e6, delta=550)
            # CBO Table 1's Census-based CNI subtotal covers ages 16+, Table 8 covers all ages.
            with self.subTest(universe=CIVILIAN, year=year):
                self.assertAlmostEqual(baseline.population(year, universe=CIVILIAN, min_age=16),
                                       self.official[32, year] * 1e6, delta=550)

    def test_child_poverty_source_slice_is_reproduced(self):
        path = HERE.parent / "child-poverty/empirical/cbo-child-population-2026-01.csv"
        subtotals = Counter()
        with path.open(newline="") as stream:
            for r in csv.DictReader(stream):
                if int(r["year"]) in YEARS:
                    subtotals[int(r["year"]), r["sex"]] += int(r["number_of_people"])
        self.assertEqual(len(subtotals), 4)  # 2030 and 2034, female and male
        for (year, sex), expected in subtotals.items():
            self.assertEqual(baseline.population(year, universe=SSA, max_age=17, sex=sex), expected)

    def test_flow_counts_follow_january_to_january_growth_contributions(self):
        for year in YEARS:
            for name, row, sign in (("births", 22, 1), ("deaths", 24, -1), ("net_immigration", 23, 1)):
                with self.subTest(year=year, flow=name):
                    value = baseline.flow(year, name, universe=SSA)
                    derived = sign * self.official[row, year] / 100 * self.official[13, year] * 1e6
                    self.assertAlmostEqual(value, derived, delta=0.501)
            if year + 1 in YEARS:
                growth = (baseline.population(year + 1, universe=SSA)
                          - baseline.population(year, universe=SSA))
                components = (baseline.flow(year, "births", universe=SSA)
                              - baseline.flow(year, "deaths", universe=SSA)
                              + baseline.flow(year, "net_immigration", universe=SSA))
                # Independent tolerance: each contribution rounded to 0.001 percentage points.
                tolerance = 3 * 0.000005 * self.official[13, year] * 1e6 + 60
                self.assertAlmostEqual(growth, components, delta=tolerance)

    def test_no_implicit_universe_bridge_or_stock_as_birth_flow(self):
        for universe in (CIVILIAN, "resident", "eligible", "tax_units"):
            with self.subTest(universe=universe), self.assertRaises(ValueError):
                baseline.flow(2029, "births", universe=universe)
        with self.assertRaises(ValueError):
            baseline.flow(2029, "population", universe=SSA)
        self.assertNotEqual(baseline.population(2029, universe=SSA, max_age=0),
                            baseline.flow(2029, "births", universe=SSA))

    def test_offline_build_reproduces_only_reference_tables(self):
        products = build.build()
        self.assertEqual(set(products), {"flows.csv", "population.csv"})
        for filename, content in products.items():
            self.assertEqual(content, (HERE / filename).read_bytes(), filename)
        metadata = baseline.METADATA
        self.assertEqual(metadata["population.csv"]["kind"], "stock")
        self.assertEqual(metadata["flows.csv"]["kind"], "flow")
        self.assertEqual(metadata["flows.csv"]["universe"], SSA)
        self.assertEqual(metadata["source_id"], "SRC-1154")
        self.assertEqual(metadata["vintage"], "2026-01")
        for flag in ("interpolated", "extrapolated", "working_assumption"):
            self.assertIs(metadata[flag], False)

    def test_dropping_nonzero_infant_source_cell_blocks_import(self):
        # Reproduce the realistic failure of an incomplete source extract. Drop
        # CY2029 age-zero girls before aggregation; the missing count must not
        # quietly reduce an otherwise plausible civilian population projection.
        member = PREFIX + "CSV Files/censusThrough2020+CBOProjection_byYearAgeSex.csv"
        with ZipFile(ARCHIVE) as original:
            lines = original.read(member).splitlines(keepends=True)
        damaged = [line for line in lines if not line.startswith(b"2029,0,female,")]
        self.assertEqual(len(lines) - len(damaged), 1)
        with ZipFile(io.BytesIO(), "w") as archive:
            archive.writestr(member, b"".join(damaged))
            with self.assertRaisesRegex(ValueError, "missing 1 required source cells"):
                list(build.stock_rows(archive, PREFIX, CIVILIAN))

    def test_year_and_age_boundaries(self):
        for year in (2028, 2057, 2029.5):
            with self.subTest(year=year), self.assertRaises(ValueError):
                baseline.population(year, universe=SSA)
            with self.subTest(year=year), self.assertRaises(ValueError):
                baseline.flow(year, "births", universe=SSA)
        for lo, hi in ((-1, 17), (6, 5), (95, 100), (101, None)):
            with self.subTest(lo=lo, hi=hi), self.assertRaises(ValueError):
                baseline.population(2029, universe=CIVILIAN, min_age=lo, max_age=hi)
        expected = sum(n for (year, age, sex), n in self.stocks[CIVILIAN].items()
                       if year == 2056 and age == "100+")
        self.assertEqual(baseline.population(2056, universe=CIVILIAN, min_age=100), expected)


if __name__ == "__main__":
    unittest.main()
