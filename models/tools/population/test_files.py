"""Checks on the inputs that need only plain Python, so the project's own checks can run them. The model itself is tested by test_population.py (numpy, pandas).

    python3 models/tools/population/test_files.py
"""
import csv, hashlib, json, pathlib, unittest

HERE = pathlib.Path(__file__).resolve().parent


def rows(name):
    with open(HERE / name, encoding="utf-8", newline="") as f: return list(csv.DictReader(f))


class Files(unittest.TestCase):
    def test_counties(self):
        C = rows("data/counties.csv"); ids = [r["fips"] for r in C]
        self.assertEqual((len(C), len(set(ids))), (3142, 3142)); self.assertAlmostEqual(sum(float(r["people_2024"]) for r in C) / 1e6, 340.1, delta=0.1)
        self.assertEqual(sum(int(r["arrivals_per_10m"]) for r in C), 10_000_000); self.assertEqual([r["fips"] for r in rows("data/people_per_home.csv")], ids)

    def test_every_state_has_moves(self):
        st = {r["fips"][:2] for r in rows("data/counties.csv")}; self.assertEqual(len(st), 51)
        self.assertLessEqual(st, {r["from_state"] for r in rows("data/moves.csv")}); f = HERE / "data/states.csv"
        if f.exists():   # only on a computer that ran etl/get_states.py
            self.assertEqual(st, {r["state_fips"] for r in rows("data/states.csv")}); self.assertEqual(hashlib.sha256(f.read_bytes()).hexdigest(), json.loads((HERE / "data/states-source.json").read_text(encoding="utf-8"))["states_csv_sha256"])

    def test_the_state_file_stays_out_of_the_repository(self):
        self.assertIn("data/states.csv", (HERE / ".gitignore").read_text(encoding="utf-8").splitlines())

    def test_results_are_national_only(self):
        r = json.loads((HERE / "results.json").read_text(encoding="utf-8")); self.assertEqual(set(r), {"header", "people_million", "counties", "placed_differently_from_trend_million", "placed_differently_by_immigration_million", "output_sha256"})

    def test_every_assumption_has_a_basis_and_range(self):
        for r in rows("parameters.csv"):
            self.assertTrue(r["source"].strip(), r["id"])
            if r["kind"] == "assumption": self.assertTrue(float(r["low"]) <= float(r["value"]) <= float(r["high"]), r["id"])

    def test_every_input_is_in_the_register(self):
        reg = (HERE / "DATA-REGISTER.md").read_text(encoding="utf-8")
        for f in (HERE / "data").iterdir(): self.assertIn(f.name, reg)


if __name__ == "__main__": unittest.main()
