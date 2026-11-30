"""Verify resident births against the source breakdown on its own time basis."""
import csv
import unittest
from pathlib import Path
from unittest.mock import patch

from census import flows


class ResidentBirthTests(unittest.TestCase):
    def test_whole_horizon_against_source_sex_subtotals(self):
        with (flows.HERE / flows.METADATA["file"]).open(newline="") as stream:
            components = {(int(r["YEAR"]), r["SEX"]): int(r["BIRTHS"])
                          for r in csv.DictReader(stream) if r["RACE_HISP"] == "0"}
        for year in range(2029, 2057):
            self.assertEqual(flows.resident_births(year), components[year, "1"] + components[year, "2"])
        self.assertEqual(flows.METADATA["kind"], "flow")
        self.assertEqual(flows.METADATA["universe"], "us_resident")
        self.assertIn("June 30", flows.METADATA["time_basis"])
        for year in (2028, 2057, 2029.5):
            with self.assertRaises(ValueError):
                flows.resident_births(year)

    def test_different_source_file_rejected(self):
        flows._birth_series.cache_clear()
        with patch.object(Path, "read_bytes", return_value=b"wrong projection vintage"):
            with self.assertRaisesRegex(ValueError, "pinned Census vintage"):
                flows.resident_births(2029)
