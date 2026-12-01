#!/usr/bin/env python3
"""Tests for `take_home_views.py` (R05/R06; the Gemini outside review's take-home findings 1 and 2). Run after the
common rebuild (run-all.sh step 8c4a).

Checks: the "1.70 against 1.41" reading is a base-year mismatch (GDP from 2029 equals GDP per household times household
growth); the old counts reproduce the 54.6% reported before the correction and the corrected test is what
`fiscal_revision.TakeHome` now gives; the employer rows spread over tax units add back to the health package's
totals; Q1-Q4 lies between its fifths; and the committed note equals what the code writes.
"""
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path[:0] = [str(Path(__file__).resolve().parent), str(ROOT / 'models/tools')]
import take_home_views as V  # noqa: E402

D = V.build()


class Views(unittest.TestCase):
    def test_scaling_is_a_base_year_mismatch(self):
        s = D['scaling']
        self.assertAlmostEqual(s['gdp_2026_2040'], 1.70, delta=0.01)
        self.assertAlmostEqual(s['gdp_per_hh'], 1.41, delta=0.01)
        self.assertAlmostEqual(s['gdp_per_hh'] * s['hh_growth'], s['gdp_2029_2040'], places=2)

    def test_counts(self):
        v = D['variants']
        self.assertEqual(v['before']['workers'], 54.6)        # as reported in the settlement before the correction
        self.assertEqual(v['no_g24b']['workers'], 69.0)
        th = V.FR.TakeHome(V.FR.Mature())
        self.assertEqual(th.run(D['R'], D['vat'], D['top']), v['corrected'])
        self.assertGreater(v['corrected']['workers'], v['before']['workers'])
        self.assertGreater(v['outside_rescale']['workers'], v['corrected']['workers'])

    def test_employer_rows_add_back(self):
        import health_financing as HF
        th = V.FR.TakeHome(V.FR.Mature())
        emp, tot, _ = V.employer_side(th)
        X = HF.keys()[4]
        scale = th.hctx['hh'] / X['n29'] * th.hctx['price_2040'] / 1e9
        w = {u['tid']: u['weight'] for u in th.units}
        for part, bn in tot.items():
            got = sum(w[t] * d.get(part, 0.0) for t, d in emp.items()) * scale
            self.assertAlmostEqual(got, bn, delta=0.05, msg=part)
        self.assertLess(tot['emp'], 0)
        self.assertGreater(tot['cov'], -tot['emp'])            # premiums that become pay exceed the contribution

    def test_q1_q4_between_fifths(self):
        rows = D['rows']
        for view, _ in V.VIEWS:
            q14 = V.tally(rows, lambda x: x['q'] != 'Q5', view)[1]
            fifths = [V.tally(rows, lambda x, q=q: x['q'] == q, view)[1] for q in ('Q1', 'Q2', 'Q3', 'Q4')]
            self.assertTrue(min(fifths) <= q14 <= max(fifths), view)
            self.assertGreater(q14, V.tally(rows, lambda x: True, view)[1], view)

    def test_quoted_figures(self):
        # the hand-written settlement line and the outside review's README quote part 2's figures
        rows = D['rows']
        q14 = lambda view: '%.1f%%' % V.tally(rows, lambda x: x['q'] != 'Q5', view)[1]   # noqa: E731
        settle = (ROOT / 'dossiers/foundations/fair-financing/2-settlement.md').read_text()
        readme = (ROOT / 'dossiers/foundations/fair-financing/notes/outside-review-gemini-2026-11-30/README.md').read_text()
        corrected = '%.1f%%' % D['variants']['corrected']['workers']
        for text in (settle, readme):
            self.assertIn(corrected, text)
            self.assertIn('Q1-Q4 alone: %s' % q14('booked') if text is settle else 'Q1–Q4 is %s' % q14('booked'), text)
            self.assertIn(q14('employer'), text)
        self.assertIn(q14('employer_half'), readme)

    def test_note_is_current(self):
        self.assertEqual(V.OUT.read_text(), V.markdown(D))


if __name__ == '__main__':
    unittest.main()
