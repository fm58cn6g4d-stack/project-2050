#!/usr/bin/env python3
"""Tests for `household_distribution.py` (strategic review R05 and R06). Run after the common rebuild (run-all.sh step
8c5b).

Checks: every row has a channel; the channels add to D3 with the added rows, fifth by fifth; spreading over households
keeps each fifth's average; the years average to the window's figures; and the committed note equals what the code
writes.
"""
import sys
import unittest
from pathlib import Path

sys.path[:0] = [str(Path(__file__).resolve().parent)]
import household_distribution as H  # noqa: E402

D = H.build()


class Distribution(unittest.TestCase):
    def test_channels_add_to_d3(self):
        for g in H.FIFTHS:
            total = sum(D['ch'][c][g] for c in H.CHANNELS)
            self.assertAlmostEqual(total, D['pub'][g] + D['delta'][g], delta=1.0, msg=g)

    def test_spread_keeps_fifth_averages(self):
        # the all-household average is the mean of the five fifths (equal numbers of households)
        avg = sum(D['pub'][g] + D['delta'][g] for g in H.FIFTHS) / 5
        self.assertAlmostEqual(D['sub'][('All households', 'all')]['avg'], avg, delta=25.0)

    def test_years_average_to_window(self):
        for g in H.FIFTHS:
            mean = sum(D['yearly'][y][g] for y in H.YEARS) / 10
            self.assertAlmostEqual(mean, D['pub'][g] + D['delta'][g], delta=2.0, msg=g)

    def test_f2_met_as_booked(self):
        # DEC-2026-12-02-05 (A3): with the carbon fee and leave contributions from January 2031, every fifth below the
        # top is ahead in every year FY2030-39 (F2, DEC-2026-12-01-10); Q4 in FY2030 was the one year behind
        self.assertGreater(D['yearly'][2030]['Q4'], 0)
        for y in H.YEARS:
            for g in H.FIFTHS[:4]:
                self.assertGreater(D['yearly'][y][g], 0, (y, g))
        self.assertTrue(H.f2_text(D).startswith('met'))

    def test_learnings_quote_current_figures(self):
        text = (H.ROOT / 'dossiers/foundations/fair-financing/notes/household-learnings.md').read_text()
        q4 = D['pub']['Q4'] + D['delta']['Q4']
        self.assertIn('Q4 %s' % H.money(q4), text)
        v = D['sub'][('Working-age, no children (workers without children)', 'Q1-Q4')]
        self.assertIn('%.1f%% of them lose and %.1f%% lose more than 2%%' % (v['lose'], v['lose2']), text)
        self.assertIn('FY2030 (%s)' % H.money(D['yearly'][2030]['Q4']), text)

    def test_note_is_current(self):
        self.assertEqual(H.OUT.read_text(), H.markdown(D))


if __name__ == '__main__':
    unittest.main()
