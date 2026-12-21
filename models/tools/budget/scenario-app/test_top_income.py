#!/usr/bin/env python3
"""test_top_income.py: the top-income model's tests (scenario app round 3, step 8).

Role: checks `top_income.py` and its table `models/data/budget/scenario-app/top-income.csv`: the Pareto brackets match
IRS Statistics of Income exactly at every bracket line (table 1.2's brackets against table 1.1's own totals), the base
above a bracket line is the published figure, the bases fall as the line rises, a change's band and slab add to it, the
table is current, and the check against the booked lines holds the surtax inside its stated tolerance and reports C43
and HS3. Status: current. Standard library.

    python3 models/tools/budget/scenario-app/test_top_income.py
"""
import math, os, sys, unittest

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import top_income as TI   # noqa: E402

DIST = TI.distribution()
INF = math.inf


class TheData(unittest.TestCase):
    def test_the_brackets_match_table_1_1_above_1m_5m_and_10m(self):
        # table 1.2's brackets by filing status, summed, are table 1.1's accumulated totals to the return and the dollar
        for lo, (n, agi) in TI.table11_check().items():
            got_n = sum(b.count(lo, INF) for brs in DIST.values() for b in brs)
            got_a = sum(b.agi(lo, INF) for brs in DIST.values() for b in brs)
            self.assertAlmostEqual(got_n, n, delta=2, msg=lo)            # table 1.2's status cells round separately
            self.assertAlmostEqual(got_a / agi, 1.0, places=6, msg=lo)

    def test_published_figures(self):
        t = TI.read_table(TI.T11)
        self.assertEqual(t[("Accumulated from largest size of adjusted gross income > $10,000,000 or more",
                            "All returns / Number of returns")], 30382)
        self.assertEqual(t[("Size of adjusted gross income > All returns", "All returns / Number of returns")], 160602107)
        self.assertEqual(len(DIST), 4)
        self.assertEqual(sum(len(b) for b in DIST.values()), 4 * 18)

    def test_each_bracket_is_matched_exactly(self):
        for s, brs in DIST.items():
            for b in brs:
                self.assertAlmostEqual(b.count(b.lo, b.hi) / b.n, 1.0, places=9, msg=(s, b.lo))
                self.assertAlmostEqual(b.agi(b.lo, b.hi) / b.amount, 1.0, places=6, msg=(s, b.lo))

    def test_gains_and_dividends_are_a_larger_share_higher_up(self):
        sh = TI.preferential_share()
        tops = [sh[k] for k in sorted(sh) if k[0] >= 500_000]
        self.assertEqual(tops, sorted(tops))
        self.assertGreater(sh[(10_000_000, INF)], 0.4)


class TheBases(unittest.TestCase):
    def test_above_a_bracket_line_the_base_is_the_published_one(self):
        # tax year 2023, all statuses at one line: AGI above $1M = AGI of returns above $1M - $1M x their number
        for lo in (1_000_000, 5_000_000, 10_000_000):
            n, agi = TI.table11_check()[lo]
            got = sum(TI._bracket_base(b, "agi", lo, 0.0) for brs in DIST.values() for b in brs)
            self.assertAlmostEqual(got / (agi - lo * n), 1.0, places=4, msg=lo)

    def test_the_base_falls_as_the_line_rises(self):
        for k in TI.LINES:
            for y in (2030, 2040, 2056):
                b = [TI.base(k, t, y, DIST) for t in TI.grid(k)]
                self.assertEqual(b, sorted(b, reverse=True), (k, y))

    def test_band_and_slab_add_to_the_change(self):
        for k in TI.LINES:
            t0 = TI.LINES[k]["line"]
            for t in (t0 / 2, 2 * t0, 5 * t0):
                band, slab = TI.split(k, t, 2040, DIST)
                self.assertGreaterEqual(band, 0)
                self.assertGreaterEqual(slab, 0)
                self.assertAlmostEqual(band + slab, abs(TI.base(k, t0, 2040, DIST) - TI.base(k, t, 2040, DIST)), places=6)

    def test_a_real_line_gains_on_gdp(self):
        # a line kept level with prices: the base grows faster than GDP as real incomes rise
        g40, g56 = TI.grow(2040)[0], TI.grow(2056)[0]
        self.assertGreater(TI.base("surtax", 200_000, 2056, DIST) / TI.base("surtax", 200_000, 2040, DIST), g56 / g40)

    def test_the_surtax_line_counts_singles_at_half(self):
        # moving only the joint line would leave the single returns' base alone; the model moves both together
        j = TI.base("surtax", 400_000, 2040, DIST)
        self.assertLess(j, TI.base("surtax", 200_000, 2040, DIST))


class TheCheck(unittest.TestCase):
    def test_the_surtax_reproduces_its_booked_score(self):
        res = {r["line"]: r for r in TI.check(DIST)}
        s = res["surtax"]
        self.assertTrue(s["inside"], s)                 # the stated tolerance: inside the model's e 0.12-0.40 range
        self.assertLess(abs(s["off"]), 0.10, s)         # and within 10% of e 0.25
        self.assertEqual(TI.failures(list(res.values())), [])

    def test_c43_and_hs3_are_reported_against_717s_calibrated_ranges(self):
        res = {r["line"]: r for r in TI.check(DIST)}
        for k in ("c43", "hs3"):
            self.assertFalse(TI.LINES[k]["scored"])
        self.assertIsNone(res["surtax"]["cal"])
        self.assertEqual(res["c43"]["vs_cal"], "inside")     # $22.6B in $10-32B: booked about right (#717)
        self.assertEqual(res["hs3"]["vs_cal"], "above")      # $45.0B over the top, $40B: not under-booked (#717)
        self.assertEqual((res["c43"]["cal"]["lo"], res["c43"]["cal"]["hi"]), (10.0, 32.0))
        self.assertEqual((res["hs3"]["cal"]["lo"], res["hs3"]["cal"]["hi"]), (-10.0, 40.0))
        text = TI.report(list(res.values()))
        self.assertIn("Reported, not held", text)
        self.assertNotIn("under-booked", text.lower())
        self.assertNotIn("below the range", text)

    def test_the_response_rule_is_the_stack_notes(self):
        # stack note part 3.1's method: at e = 0 nothing is lost; more elasticity keeps less
        self.assertAlmostEqual(TI.retained(0.0, 0.683, 0.03), 1.0, places=12)
        r = [TI.retained(e, 0.683, 0.03) for e in (0.12, 0.25, 0.40)]
        self.assertEqual(r, sorted(r, reverse=True))


class TheTable(unittest.TestCase):
    def test_top_income_csv_is_current(self):
        with open(TI.OUT, encoding="utf-8") as f:
            self.assertEqual(f.read(), TI.render(DIST), "top-income.csv is stale: run top_income.py")

    def test_the_booked_line_is_one_every_year(self):
        for k in TI.LINES:
            self.assertIn(TI.LINES[k]["line"], TI.grid(k))
        for r in TI.table(DIST):
            if float(r["threshold"]) == TI.LINES[r["line"]]["line"]:
                self.assertEqual(r["share_of_booked_line"], "1.000000")
                self.assertEqual((r["band_bn"], r["slab_bn"]), ("0.0000", "0.0000"))


if __name__ == "__main__":
    unittest.main()
