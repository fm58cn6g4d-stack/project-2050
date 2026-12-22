#!/usr/bin/env python3
"""test_levers.py: the lever registry's tests (scenario app round 3, step 1).

Role: checks `models/data/budget/scenario-app/levers.csv` and its builder `levers.py`: the committed registry is current and passes
every rule (moves are booked rows, plan values are their booked sources', ranges hold them, every bill line's start and
ramp once, 27 levers, no edits = the booked plan), and each rule fails when broken; step 8's threshold parameters scale
their rows by the income above the line. Status: current. Standard library.

    python3 models/tools/budget/scenario-app/test_levers.py
"""
import copy, os, sys, unittest

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import levers as LV   # noqa: E402

BOOKED = LV.booked_rows()
REG = LV.read()


def row(lever, param, reg=REG):
    return next(r for r in reg if r["lever_id"] == lever and r["param_id"] == param)


class Registry(unittest.TestCase):
    def test_committed_registry_is_current(self):
        with open(LV.OUT, encoding="utf-8") as f:
            self.assertEqual(f.read(), LV.render(BOOKED), "levers.csv is stale: run levers.py")

    def test_every_rule_holds(self):
        self.assertEqual(LV.check(REG, BOOKED), [])

    def test_the_child_benefit_amounts_carry_the_household_run(self):
        """Step 7: the two amounts are priced by one household-model run each (household-runs.csv): the share per $1 a
        month is the run's, the FY2040 figure that share of FAM-1's booked FY2040 amount; delta() moves FAM-1 by it."""
        mv = "FAM-1:out:1;FAM-1:rec:1;FAM-1E:out:1"
        for pid in ("amount_6_17", "amount_under_6"):
            r, run = row("CHILD-BENEFIT", pid), LV.household_run("CHILD-BENEFIT", pid)
            share = float(run["change_share"]) / float(run["per"])
            self.assertAlmostEqual(float(r["per_unit_share"]), share, places=7)
            self.assertAlmostEqual(float(r["per_unit_fy2040"]), share * LV._deficit40(BOOKED, mv), places=4)
            self.assertEqual((r["badge"], r["response"]), ("live-estimate", "per_unit"))
            self.assertIn("household-model run", r["per_unit_basis"])
            d = LV.delta(r, float(r["plan_value"]) + 10, BOOKED)
            self.assertAlmostEqual(d[2040], 10 * float(r["per_unit_fy2040"]), places=4)   # the CSV keeps six figures
        self.assertEqual(LV.source_value("plan-parameters.csv fam1.amount_under_6"), 360.0)
        self.assertEqual(LV.source_value("plan-parameters.csv inc1u.rate x 100"), 5.09)
        others = [r for r in REG if r["per_unit_share"] and r["lever_id"] != "CHILD-BENEFIT"]
        self.assertEqual(others, [])   # every other per-unit figure still comes from a booked row

    def test_twenty_seven_levers(self):
        ids = []
        for r in REG:
            if r["lever_id"] not in ids:
                ids.append(r["lever_id"])
        self.assertEqual(len(ids), 27)   # the first 25 (DEC-2026-12-11-15) and step 8's two (DEC-2026-12-11-17)
        for named in ("VAT", "SURTAX", "CORP-RATE", "SS-PAYROLL", "MEDICARE-PAYROLL", "G11-TIERS", "EDU-FUND-RATE",
                      "CHILD-BENEFIT", "PELL", "SNAP-DEDUCTION", "PAID-LEAVE", "INC1-UPPER", "C43-BRACKET", "HS3-GAINS"):
            self.assertIn(named, ids)

    def test_plan_values_are_the_booked_ones(self):
        # the values the design and the decisions name, read from the files that book them
        for (lv, p), v in {("VAT", "rate"): 2.88, ("VAT", "rebate"): 150, ("VAT", "start"): 2035,
                           ("SURTAX", "points"): 3.25, ("SURTAX", "start"): 2037, ("CORP-RATE", "rate"): 28,
                           ("SS-PAYROLL", "rate"): 12.4, ("MEDICARE-PAYROLL", "rate"): 2.9,
                           ("G11-TIERS", "band"): 0.04, ("G11-TIERS", "tier"): 0.065, ("G11-TIERS", "start"): 2031,
                           ("EDU-FUND-RATE", "rate"): 1.65, ("CHILD-BENEFIT", "amount_6_17"): 300,
                           ("CHILD-BENEFIT", "amount_under_6"): 360, ("PELL", "maximum"): 9500,
                           ("SNAP-DEDUCTION", "deduction"): 45, ("PAID-LEAVE", "FAM-3.start"): 2030,
                           ("INC1-UPPER", "rate"): 5.09, ("INC1-UPPER", "INC-1U.start"): 2035,
                           ("T-HEALTH", "HLT-7.start"): 2031, ("SURTAX", "line_irs"): 200000,
                           ("C43-BRACKET", "line"): 5000000, ("HS3-GAINS", "line"): 1000000}.items():
            self.assertAlmostEqual(float(row(lv, p)["plan_value"]), v, msg="%s.%s" % (lv, p))

    def test_every_booked_bill_line_once(self):
        bills = LV.booked_bills(BOOKED)
        self.assertGreater(len(bills), 70)
        for b in bills:
            hits = [r for r in REG if r["param_id"] in (b + ".start", b + ".ramp")]
            self.assertEqual(len(hits), 2, b)
            self.assertEqual(len({r["lever_id"] for r in hits}), 1, b)

    def test_every_first_year_is_where_the_booked_path_starts(self):
        # Codex's review of #685: a start year must be the booked line's own first year, so a shift keeps its shape
        for r in REG:
            if r["param_id"].endswith(".start"):
                first = min(y for rid, side, _ in LV.parse_moves(r["moves"]) for y in LV.YEARS
                            if abs(BOOKED[(rid, side)][y]) > 1e-6)
                self.assertEqual(int(r["plan_value"]), first, r["param_id"])
        d = LV.delta(row("INC1-UPPER", "INC-1U.start"), 2035, BOOKED)   # its own first year: no change
        self.assertTrue(all(x == 0.0 for x in d.values()))

    def test_vat_moves_its_linked_lines_together(self):
        mv = {m[0] for m in LV.parse_moves(row("VAT", "rate")["moves"])}
        self.assertEqual(mv, {"SETTLEMENT-S15", "SETTLEMENT-S16", "SETTLEMENT-S20", "SETTLEMENT-S21"})


class RulesFail(unittest.TestCase):
    """Each rule catches the defect it is for."""

    def broken(self, edit):
        reg = copy.deepcopy(REG)
        edit(reg)
        return LV.check(reg, BOOKED)

    def test_a_move_outside_the_booked_plan(self):
        probs = self.broken(lambda reg: row("PELL", "maximum", reg).update(moves="EDU-99:out:1"))
        self.assertTrue(any("not a row of the booked plan" in p for p in probs), probs)

    def test_a_plan_value_off_its_source(self):
        probs = self.broken(lambda reg: row("VAT", "rate", reg).update(plan_value="2.5"))
        self.assertTrue(any("booked source" in p for p in probs), probs)

    def test_a_range_that_misses_the_plan_value(self):
        probs = self.broken(lambda reg: row("SURTAX", "points", reg).update(max="2"))
        self.assertTrue(any("outside its range" in p for p in probs), probs)

    def test_a_bill_line_left_out(self):
        probs = self.broken(lambda reg: reg.remove(row("T-HEALTH", "HLT-7.ramp", reg)))
        self.assertTrue(any("bill line HLT-7" in p for p in probs), probs)

    def test_a_parameter_listed_twice(self):
        probs = self.broken(lambda reg: reg.append(dict(row("PELL", "maximum", reg))))
        self.assertTrue(any("listed twice" in p for p in probs), probs)

    def test_a_lever_missing(self):
        probs = self.broken(lambda reg: [reg.remove(r) for r in [r for r in reg if r["lever_id"] == "PELL"]])
        self.assertTrue(any("26 levers" in p for p in probs), probs)

    def test_an_unknown_incidence_key(self):
        probs = self.broken(lambda reg: row("VAT", "rebate", reg).update(incidence_key="NOPE"))
        self.assertTrue(any("incidence key NOPE" in p for p in probs), probs)


    def test_a_threshold_off_the_models_table(self):
        probs = self.broken(lambda reg: row("C43-BRACKET", "line", reg).update(plan_value="5100000"))
        self.assertTrue(any("C43-BRACKET.line" in p for p in probs), probs)

    def test_a_threshold_with_no_model_line(self):
        def bad(reg):
            r = dict(row("C43-BRACKET", "line", reg)); r["param_id"] = "line2"; reg.append(r)
        probs = self.broken(bad)
        self.assertTrue(any("C43-BRACKET.line2: a threshold parameter with no line" in p for p in probs), probs)


class NoEditsIsTheBookedPlan(unittest.TestCase):
    def test_every_parameter_at_its_plan_value_changes_nothing(self):
        for r in REG:
            d = LV.delta(r, r["plan_value"], BOOKED)
            self.assertTrue(all(abs(x) < 1e-12 for x in d.values()), "%s.%s" % (r["lever_id"], r["param_id"]))

    def test_a_per_unit_change_matches_its_figure(self):
        for lv, p, v in (("VAT", "rate", 2.5), ("SURTAX", "points", 2), ("PELL", "maximum", 10000),
                         ("SNAP-DEDUCTION", "deduction", 30), ("INC1-UPPER", "rate", 3), ("SS-PAYROLL", "rate", 13.4)):
            r = row(lv, p)
            d = LV.delta(r, v, BOOKED)
            self.assertAlmostEqual(d[2040], float(r["per_unit_fy2040"]) * (v - float(r["plan_value"])), delta=0.01,
                                   msg="%s.%s" % (lv, p))

    def test_surtax_points_move_nothing_before_the_surtax(self):
        # Codex's review of #685: a change of points must not move S04's own cap cost, or any year before FY2037
        d = LV.delta(row("SURTAX", "points"), 4, BOOKED)
        self.assertTrue(all(d[y] == 0.0 for y in LV.YEARS if y < 2037))
        hs2 = BOOKED[("HS2", "rec")]
        net = lambda y: 7.5 * hs2[y] / hs2[2040]   # noqa: E731  one added point netted, on HS2's path
        gross = lambda y: BOOKED[("SETTLEMENT-S14", "rec")][y] + BOOKED[("SETTLEMENT-S23", "rec")][y]   # noqa: E731
        for y in (2037, 2040, 2050):
            # 4 points from the booked 3.25 (DEC-2026-12-18-02): three quarters of a point, each netted as before
            self.assertAlmostEqual(d[y], 0.75 * (-gross(y) / 3.25 + net(y)), places=9)

    def test_a_later_start_shifts_the_path(self):
        r = row("CHILD-BENEFIT", "FAM-1.start")
        d = LV.delta(r, 2032, BOOKED)
        net = {y: BOOKED[("FAM-1", "out")][y] - BOOKED[("FAM-1", "rec")][y] for y in LV.YEARS}   # its deficit effect
        self.assertAlmostEqual(d[2030], -net[2030], places=9)                 # FY2030-31 no longer paid
        self.assertAlmostEqual(d[2031], -net[2031], places=9)
        self.assertAlmostEqual(d[2032], net[2030] - net[2032], places=9)      # FY2032 pays what FY2030 did

    def test_a_longer_ramp_lowers_the_first_years_only(self):
        r = row("T-HEALTH", "HLT-7.ramp")
        d = LV.delta(r, 3, BOOKED)
        first = next(y for y in LV.YEARS if abs(BOOKED[("HLT-7", "out")][y]) > 1e-9)
        self.assertLess(d[first], 0)
        self.assertEqual(d[first + 3], 0.0)


class Thresholds(unittest.TestCase):
    """Step 8: a threshold scales its rows by the income above the new line over the income above the booked line."""

    def test_the_surtax_line_scales_s14_and_s23_only(self):
        import top_income as TI
        r = row("SURTAX", "line_irs")
        d = LV.delta(r, 2_000_000, BOOKED)
        for y in (2037, 2040, 2056):
            share = TI.base("surtax", 2_000_000, y) / TI.base("surtax", 200_000, y)   # the model itself, not the table
            gross = BOOKED[("SETTLEMENT-S14", "rec")][y] + BOOKED[("SETTLEMENT-S23", "rec")][y]
            self.assertAlmostEqual(d[y], gross * (1 - share), delta=0.002 * gross)   # receipts fall: + to the deficit
        self.assertTrue(all(d[y] == 0.0 for y in LV.YEARS if y < 2037))           # nothing before the surtax starts
        self.assertNotIn(LV.NETTING, r["moves"])                                    # the stack cap's netting stays booked

    def test_a_higher_line_raises_less_and_a_lower_line_more(self):
        for lv in ("C43-BRACKET", "HS3-GAINS"):
            r = row(lv, "line")
            pv = float(r["plan_value"])
            up, down = LV.delta(r, 2 * pv, BOOKED)[2040], LV.delta(r, pv / 2, BOOKED)[2040]
            self.assertGreater(up, 0, lv)     # less revenue: the deficit rises
            self.assertLess(down, 0, lv)

    def test_c43_and_hs3_say_the_model_and_the_booking_disagree(self):
        # the reviewer on #695: the cards carry the check's own figures, so they can't go stale
        import top_income as TI
        res = {r["line"]: r for r in TI.check(bk=TI.booked(BOOKED))}
        for lv, line in (("C43-BRACKET", "c43"), ("HS3-GAINS", "hs3")):
            b = row(lv, "line")["per_unit_basis"]
            r = res[line]
            c = r["cal"]
            self.assertIn("the booked $%.1fB in FY2040 is " % r["booked"], b, lv)
            self.assertIn({"inside": "inside that range", "above": "above the top of that range"}[r["vs_cal"]], b, lv)
            self.assertIn("#717's check", b, lv)
            self.assertIn("%.0f" % c["hi"], b, lv)
            self.assertNotIn("under-booked", b.lower(), lv)
            self.assertNotIn("%+.0f%%" % (100 * r["off"]), b, lv)   # no more "-62%" / "-82%" against the textbook figure
        self.assertIn("A lower line likely raises more than shown", row("HS3-GAINS", "line")["per_unit_basis"])
        self.assertIn("can understate gains' realization response", row("HS3-GAINS", "line")["per_unit_basis"])
        self.assertNotIn("#717's check", row("SURTAX", "line_irs")["per_unit_basis"])   # the surtax reproduces

    def test_the_page_and_the_reference_interpolate_alike(self):
        sh = LV.threshold_share(row("HS3-GAINS", "line"), 1_000_000)
        self.assertTrue(all(abs(v - 1) < 1e-12 for v in sh.values()))


if __name__ == "__main__":
    unittest.main()
