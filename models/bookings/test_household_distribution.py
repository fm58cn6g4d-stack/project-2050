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
        self.assertIn('%.1f%% lose more than 3%%, B3\'s line' % v['lose3'], text)
        self.assertIn('FY2030 (%s)' % H.money(D['yearly'][2030]['Q4']), text)

    def test_b3_is_read_on_the_3_percent_line(self):
        # DEC-2026-12-04-08: B3's line moved from 2% to 3% of income; the goal stays 10% or fewer
        self.assertEqual(H.B3_LINE, 0.03)
        v = D['sub'][(H.B3_GROUP, 'Q1-Q4')]
        self.assertLessEqual(v['lose3'], v['lose2'])
        self.assertLessEqual(v['lose2'], v['lose'])
        md = H.markdown(D)
        line = next(l for l in md.splitlines() if l.startswith('| B3 guardrail'))
        self.assertIn('losing more than 3% of income', line)
        self.assertIn('**%.1f%%**' % v['lose3'], line)
        self.assertIn('goal met' if v['lose3'] <= 10 else 'goal not met', line)

    def test_goals_by_year(self):
        # B3's own path by year is the B3 guard memo's (part 3, after option B), to a tenth of a point
        # Less from FY2036, a tenth or so, with the fuel-tax steps on January 1 (DEC-2026-12-17-03): 9.3 and 10.3 in FY2036-37 before
        # G6's option D and its pay-fors (DEC-2026-12-18-01, -02): the heirs' share in D3 and the surtax's quarter point lift
        # FY2031-32 about 0.15 point; 0.3 and 0.5 before
        # Option C (Espen, December 24, 2026; MOD-energy 0.4.0): the clean standard's payments passed into power prices (CES)
        # fall from $167B to $15B over FY2030-39 and the households' share of the credits (E1h) rises, so B3 is lower from
        # FY2033, by up to half a point (E1h on CLI-1's booked year shape, Codex's P2 on #784): 4.5, 10.4, 8.6, 9.2, 10.25, 10.4 and 10.5 in FY2033-39 before
        # MOD-energy 0.5.0: the standard's payments $42B, so B3 a little higher in FY2033-35 (4.0, 10.0 and 8.05 before)
        # MOD-energy 0.6.0: the payments $62B, so B3 a little higher again in FY2033-37 (4.2, 10.1, 8.2, 8.85 and 9.85 before)
        # MOD-energy 0.7.0: the payments $29B, so B3 a little lower in FY2033-37 (4.35, 10.3, 8.4, 9.05 and 10.0 before)
        memo = {2030: 0.2, 2031: 0.4, 2032: 0.65, 2033: 4.2, 2034: 10.1, 2035: 8.15, 2036: 8.85, 2037: 9.85, 2038: 10.0, 2039: 10.0}
        by = D['by_year']['years']
        for y, v in memo.items():
            self.assertAlmostEqual(by[y]['b3'], v, delta=0.11, msg=y)
        for y in H.YEARS:
            for k in ('renters_over3', 'rural_lose', 'metro_lose', 'rural_ahead', 'metro_ahead'):
                self.assertTrue(0 <= by[y][k] <= 100, (y, k))
            self.assertLessEqual(by[y]['rural_ahead'] + by[y]['rural_lose'], 100 + 1e-9)

    def test_note_is_current(self):
        self.assertEqual(H.OUT.read_text(), H.markdown(D))


if __name__ == '__main__':
    unittest.main()
