#!/usr/bin/env python3
"""Tests for stage G step 8's fiscal path tools: `fiscal_path.py` (the debt goals on the conventional score) and
`fiscal_dynamic.py` (the contained dynamic layer). Run after the common rebuild (run-all.sh step 8d).

Checks: the central reading is the budget model's booked path; the r - g readings hit their targets; each goal's
solved share meets the goal and a slightly smaller one doesn't; the debt identity holds for added deficit reduction;
the dynamic layer is symmetric (reading B leaves the baseline unchanged, and with no channels and no feedback the plan
is the conventional path); the registration is unchanged since it was committed; WAD-H1 never enters a net, a path or a
goal; the pessimistic goal shares are each goal's own worst feedback end; DY4 stays
zero (the double count with LAB-1); and the two committed results notes equal what the code writes.
"""
import hashlib
import json
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / 'models/tools'))
import fiscal_path as FP      # noqa: E402
import fiscal_dynamic as FD   # noqa: E402
import fiscal_frontier as FF  # noqa: E402

BK = FP.Booked()
# the registration as committed in 87125a0 (stage G step 8a); a change is a new registration (the note says how)
REGISTERED_SHA256 = 'e861f380213528c64d29e5c296fc61fa83c74859846c59a64eeb1ccf3a8a0093'


class FiscalPath(unittest.TestCase):
    def test_central_is_the_booked_path(self):
        sim = FP.simulate(BK)
        self.assertAlmostEqual(sim[2040]['debt_gdp'], BK.rows[2040]['debt_gdp'], places=9)
        self.assertAlmostEqual(sim[2056]['debt_gdp'], BK.rows[2056]['debt_gdp'], places=9)
        # Closed donut plus previously omitted OASDI cash effects, plus R22's passage-effective health relief (HLT-1E,
        # DEC-2026-11-30-01): 114.5 and 110.2 before it.
        # And R22's tier-3 booking (DEC-2026-12-01-01 to -04: FAM-1E, G31P, APP-29, the leave and education funds'
        # first years): 115.1 and 110.8 before it.
        # And the December 1 household goals (DEC-2026-12-01-07, -08, -12: the narrow C2 credit, D3's exemption, leave
        # by calendar year): 115.2 and 111.1 before them.
        # And A3 (DEC-2026-12-02-05: the carbon fee and leave contributions from January 2031): 115.8 and 113.0 before it.
        # And the queued bookings (DEC-2026-12-01-18: the FY2024 restorations): 115.9 and 113.1 before them.
        # And M1 A (DEC-2026-12-05-15: G1 and G5's buyback half at JCT's scores): 116.0 and 113.5 before it.
        # And the audit's C3, C4, C5 and C7 (R07-R17 stage 2 batch 3, re-estimates): 118.0 and 118.6 before them.
        # And the child care and long-term care delays (batch 3b, DEC-2026-12-04-15, -16, -50): 117.6 and 116.6 before them;
        # with the restorations' re-estimates (RF-493, RF-496) 115.6 in FY2056.
        # And the states' payment at 90% with the holdout states' gap (batch 4, DEC-2026-12-04-09, -12): 116.6 and 115.6
        # before it.
        # And the other decided items (batch 5: DEC-2026-12-05-19 to -28 and the unbooked rows): 117.6 and 119.8 before them.
        # And P4's top-end measures (batch 6: DEC-2026-12-06-01, -05-13, -06-14): 117.7 and 120.2 before them.
        self.assertEqual(round(sim[2040]['debt_gdp'], 1), 113.0)   # 112.9 before MOD-energy 0.8.0 (line workers limit the grid; apprentices start in FY2029); 112.8 before MOD-energy 0.7.0 (factories grow with orders; solar takes up what wind can't meet); 112.9 before MOD-energy 0.6.0 (solar is charged for the batteries built with it); 113.0 before MOD-energy 0.5.0 (coal owners decide, no one acts before the law, factories grow by degrees); 112.4 before option C (MOD-energy 0.4.0: BAAJA in every case, the standard on sales; C3A, CXA, CLI-1); 112.3 before the farm bill's SNAP cost-share delay in the baseline (ADJ-S1, ADJ-S2); 112.2 before the Corps' expansion, option C (DEC-2026-12-20-02); 112.0 before the NIH, NSF and Corps restores (DEC-2026-12-19-01, -03); 111.6 before G6's option D and its pay-fors (DEC-2026-12-18-01, -02); 111.3 before the December 17 bookings (#723, mostly the HS3-G6 joint re-estimate, DEC-2026-12-17-04); 110.4 before the education booking (stage I step I-4); 110.0 before batch 10 (the B3 guard, option B: INC-1U, DEC-2026-12-08-05); P4's trims (batches 7-9, DEC-2026-12-06-02): 114.9 and 112.7 before them
        self.assertEqual(round(sim[2056]["debt_gdp"], 1), 102.6)  # 102.562 with MOD-energy 0.7.0 (factories grow with orders; solar takes up what wind can't meet); 102.379 with MOD-energy 0.6.0 (solar is charged for the batteries built with it); 102.507 with MOD-energy 0.5.0 (coal owners decide, no one acts before the law, factories grow by degrees); 102.589 with option C (MOD-energy 0.4.0: BAAJA in every case, the standard on sales; C3A, CXA, CLI-1); 100.945 with the farm bill's SNAP cost-share delay in the baseline (ADJ-S1, ADJ-S2); 100.856 with the Corps' expansion, option C (DEC-2026-12-20-02); 100.651 with the NIH, NSF and Corps restores (DEC-2026-12-19-01, -03); 100.301 with GX and C35 on their own annual paths too, 100.196 with #730's review fixes (DEC-2026-12-18-01, -02: D's pricing, then the estate step's deduction on the gains tax paid), 100.201 before them; 99.8 before G6's option D and its pay-fors (DEC-2026-12-18-01, -02); 99.1 before the HS3-G6 joint re-estimate (DEC-2026-12-17-04); 99.0 before the fuel-tax steps moved to January 1 (DEC-2026-12-17-03); 99.1 before EDU-10.03's fixed amount (DEC-2026-12-17-01); 96.6 before the education booking (stage I step I-4); 95.3 before batch 10 (the B3 guard, option B, DEC-2026-12-08-05); VAT remains 2.88%; the 110% goal is met with P4's trims (not before them).

    def test_r_minus_g_readings(self):
        for t in (-0.5, 1.5):
            sh = FP.shift_for(BK, t)
            self.assertAlmostEqual(FP.r_minus_g(BK, FP.simulate(BK, shift_points=sh)), t, places=3)
        self.assertTrue(0.3 < FP.r_minus_g(BK, FP.simulate(BK)) < 0.6)

    def test_goals_solved_minimally(self):
        for g, _ in FP.GOALS:
            s = FP.solve_share(BK, g, 0.0)
            self.assertTrue(FP.met(g, FP.simulate(BK, FP.shape(BK, s))), g)
            if s > 0:   # a goal the booked path already meets (G3 with P4's trims, R07-R17 stage 2) needs no share
                self.assertFalse(FP.met(g, FP.simulate(BK, FP.shape(BK, s - 0.01))), g)

    def test_debt_identity(self):
        X = FP.shape(BK, 1.0)
        sim = FP.simulate(BK, X)
        cut = sum(X[y] for y in FP.YEARS) + sum(sim[y]['interest_saved'] for y in FP.YEARS)
        self.assertAlmostEqual(BK.debt[2056] - sim[2056]['debt'], cut, places=6)
        self.assertTrue(all(sim[y]['interest_saved'] >= 0 for y in FP.YEARS))

    def test_shape_respects_the_populist_start(self):
        X = FP.shape(BK, 1.0)
        self.assertTrue(all(X[y] == 0 for y in range(2026, 2032)))

    def test_year_by_year_goal1_holds_flat(self):
        sim = FP.simulate(BK, FP.year_by_year(BK, 0.0))
        for y in FP.WINDOW:
            self.assertLessEqual(sim[y]['debt_gdp'], sim[y - 1]['debt_gdp'] + 1e-6)


class Dynamic(unittest.TestCase):
    def test_registration_unchanged(self):
        h = hashlib.sha256((ROOT / 'models/bookings/fiscal_dynamic_params.json').read_bytes()).hexdigest()
        self.assertEqual(h, REGISTERED_SHA256, 'fiscal_dynamic_params.json changed after registration: record it '
                         'in dynamic-preregistration.md ("Changes after registration") and update this hash')

    def _recursion(self, out, ref, fb='central'):
        """Rebuild the rate path from the engine's own debt ratios, independently of run()'s loop."""
        sym = FD.PARAMS['symmetric']
        beta, adj = sym['rate_bp_per_point'][fb] / 10000, sym['rate_bp_per_point']['adjust_years']
        dr, prev, rates = 0.0, out[FD.REF_YEAR]['debt_gdp'], {}
        for y in range(FD.START, 2057):
            dr += (beta * (prev - ref(y - 1)) - dr) / adj
            rates[y] = 100 * dr
            prev = out[y]['debt_gdp']
        return rates

    def test_reading_b_feedback_is_the_plans_difference(self):
        """Reading B charges the plan beta x (plan - baseline): its rate change is negative and matches the recursion."""
        base = {y: BK.rows[y]['baseline_debt_bn'] for y in FP.YEARS}
        ratio = {y: 100 * base[y] / BK.gdp[y] for y in FP.YEARS}
        out = FD.run(BK, BK.debt, BK.gdp, None, reference='B', ref_path=ratio)
        rates = self._recursion(out, lambda y: ratio[y])
        for y in range(FD.START, 2057):
            self.assertAlmostEqual(out[y]['rate_pts'], rates[y], places=9)
        self.assertLess(out[2056]['rate_pts'], -0.5)        # 47 points below the baseline: rates well down
        base_b = FD.run(BK, base, BK.gdp, None, reference='B', ref_path=ratio)
        self.assertEqual(max(abs(base_b[y]['rate_pts']) for y in FP.YEARS), 0.0)

    def test_symmetry_reading_a(self):
        """The same engine and coefficients run on both paths: each path's rate change follows beta x (its own debt -
        the FY2029 ratio), and the baseline's rises more because its debt is higher."""
        base = {y: BK.rows[y]['baseline_debt_bn'] for y in FP.YEARS}
        outs = {k: FD.run(BK, d, BK.gdp, None, reference='A') for k, d in (('base', base), ('plan', BK.debt))}
        for k, d in (('base', base), ('plan', BK.debt)):
            ref = 100 * d[FD.REF_YEAR] / BK.gdp[FD.REF_YEAR]
            rates = self._recursion(outs[k], lambda y: ref)
            for y in range(FD.START, 2057):
                self.assertAlmostEqual(outs[k][y]['rate_pts'], rates[y], places=9)
        self.assertGreater(outs['base'][2056]['rate_pts'], outs['plan'][2056]['rate_pts'] + 0.5)
        self.assertGreater(outs['base'][2056]['debt_gdp'], 100 * base[2056] / BK.gdp[2056])

    def test_pessimistic_is_the_worst(self):
        """On each feedback reading, the pessimistic case's FY2056 debt is the highest of the low-channel pairings."""
        base_ratio = {y: 100 * BK.rows[y]['baseline_debt_bn'] / BK.gdp[y] for y in FP.YEARS}
        net = FD.net_of(FD.channels(BK.gdp, 'low'))
        for reading in ('A', 'B'):
            path, _ = FD.case_run(BK, BK.debt, net, reading, 'pessimistic', base_ratio)
            for e in ('low', 'central', 'high'):
                alt = FD.run(BK, BK.debt, BK.gdp, net, fb_end=e, reference=reading, ref_path=base_ratio)
                self.assertGreaterEqual(path[2056]['debt_gdp'], alt[2056]['debt_gdp'] - 1e-9)

    def test_amendments_leave_the_registration(self):
        self.assertEqual(FD.REGISTERED['channels']['N-TOP']['low'], -0.25)
        self.assertEqual(FD.PARAMS['channels']['N-TOP']['low'], -0.51)
        self.assertIn('N-CTC', FD.PARAMS['channels'])
        self.assertNotIn('N-CTC', FD.REGISTERED['channels'])

    def test_no_channels_no_feedback_is_conventional(self):
        out = FD.run(BK, BK.debt, BK.gdp, None, reference='C')
        for y in FP.YEARS:
            self.assertAlmostEqual(out[y]['debt_gdp'], BK.rows[y]['debt_gdp'], places=9)

    def test_wad_never_enters(self):
        """Inflating WAD-H1 tenfold changes no net, no dynamic path and no goal share (the reviewer's leak test)."""
        ref = FD.build()
        w = FD.PARAMS['works_as_designed']['WAD-H1']['points_below_cap']
        saved = dict(w)
        try:
            for k in w:
                w[k] = 10 * w[k] + 1.0
            alt = FD.build()
        finally:
            w.update(saved)
        self.assertNotEqual(alt['wad']['central'][2056], ref['wad']['central'][2056])
        for name, _ in FD.CASES:
            self.assertEqual(alt['cases'][name]['net'], ref['cases'][name]['net'])
            for rd in FD.READINGS:
                self.assertEqual(alt['cases'][name][rd]['plan'][2056]['debt_gdp'], ref['cases'][name][rd]['plan'][2056]['debt_gdp'])
        for g in ref['goals']:
            self.assertEqual(alt['goals'][g], ref['goals'][g])

    def test_pessimistic_goal_is_each_goals_worst(self):
        base_ratio = {y: 100 * BK.rows[y]['baseline_debt_bn'] / BK.gdp[y] for y in FP.YEARS}
        net = FD.net_of(FD.channels(BK.gdp, 'low'))
        for g, _ in FP.GOALS:
            for rd in ('A', 'B'):
                pess = FD.solve_dynamic(BK, g, net, rd, 'pessimistic', base_ratio)
                for e in ('low', 'high'):
                    one = FD._solve(lambda s: FP.met(g, FD.dynamic_with_x(BK, s, net, rd, e, base_ratio)))
                    self.assertGreaterEqual(pess, one)

    def test_negatives_counted(self):
        ch = FD.channels(BK.gdp, 'central')
        neg = [k for k, p in ch.items() if p[2040] < 0]
        for k in ('N-CONTRIB', 'N-TOP', 'N-WEALTH', 'N-HEALTHCOV'):
            self.assertIn(k, neg)

    def test_wad_measured_below_d2(self):
        w = FD.PARAMS['works_as_designed']['WAD-H1']
        self.assertEqual(w['points_below_cap']['low'], 0.0)
        self.assertEqual(w['start'], 2037)
        self.assertTrue(all(v == 0 for v in FD.wad_h1(BK.gdp, 'low').values()))

    def test_dy4_zero(self):
        import csv
        rows = {r['id']: r for r in csv.DictReader((ROOT / 'models/data/inputs/ledger-dynamic.csv').open())}
        self.assertEqual([float(rows['DY4'][k]) for k in ('lo', 'mid', 'hi', 'optimistic_mid')], [0, 0, 0, 0])


class Frontier(unittest.TestCase):
    def test_other_money_identity(self):
        """At the booked rate with G8 C, other money is the goal's deficit reduction; each point of R given up adds per_point."""
        pp = FP.per_point(FP.K.Context())
        x = FP.shape(BK, 1.0)
        held = FF.other_money(BK, pp, x, FF.g8_path('C', 3.80))
        lower = FF.other_money(BK, pp, x, FF.g8_path('C', 2.80))
        for y in FP.YEARS:
            self.assertAlmostEqual(held[y], x[y], places=9)
            if y >= 2035:
                self.assertAlmostEqual(lower[y] - held[y], pp[y], places=9)

    def test_g8_paths(self):
        a, b = FF.g8_path('A', 3.80), FF.g8_path('B', 3.80)
        self.assertAlmostEqual(a[2046], 3.65); self.assertAlmostEqual(a[2051], 3.40)
        self.assertAlmostEqual(b[2039], 3.25); self.assertAlmostEqual(b[2040], 3.80)


class TakeHomeRates(unittest.TestCase):
    """Regression (Codex on #599): budget_scan.take_home(rates) sets the scenarios before take_home_vat.build(), so
    two rate sets asked for in one process must each get their own results, never the first set's (a cache in build
    that ignored the scenarios did that, and fiscal_path.take_home_curve could then raise a KeyError)."""

    def test_two_rate_sets_in_one_process(self):
        import budget_scan as S
        a = S.take_home([2.25, 3.25])
        b = S.take_home([4.45])
        self.assertEqual(set(a), {'R = 2.25%', 'R = 3.25%'})
        self.assertEqual(set(b), {'R = 4.45%'})
        self.assertNotEqual(a['R = 3.25%']['workers'], b['R = 4.45%']['workers'])
        self.assertEqual(S.take_home([3.25])['R = 3.25%'], a['R = 3.25%'])


class Notes(unittest.TestCase):
    def test_notes_current(self):
        self.assertEqual(FP.OUT.read_text(), FP.markdown(FP.build()), 'run fiscal_path.py --write')
        self.assertEqual(FD.OUT.read_text(), FD.markdown(FD.build()), 'run fiscal_dynamic.py --write')
        self.assertEqual(FF.OUT.read_text(), FF.markdown(FF.build()), 'run fiscal_frontier.py --write')


if __name__ == '__main__':
    unittest.main(verbosity=1)
