#!/usr/bin/env python3
"""Tests for goal_cost.py: the debt account's check, the "cost to the goals" line and the rules of thumb.

Run by the common rebuild (run-all.sh step 8c). The first test is the check itself: the committed debt account
(`models/data/debt-account.csv`) must agree with the booked figures in `models/data/whole-federal-budget.csv`, so a
PR that moves booked debt fails here until it adds its row (`DEC-2026-12-03-02`). The rest try to break the check.
"""
import copy
import csv
import io
import os
import unittest
from pathlib import Path

import goal_cost as G

# run-all.sh points this at its freshly built copy, so a booking and its row regenerate in one run
BUILT = os.environ.get('P2050_BUDGET_CSV')
NOW = G.booked(Path(BUILT).read_text(encoding='utf-8') if BUILT else G.read(G.BUDGET))
ROWS = G.account(G.read(G.ACCOUNT))
DECISIONS = G.decision_ids()
RULES = list(csv.DictReader(io.StringIO(G.read(G.RULES))))


# A fixed account for the tests that add rows: an opening figure and one OK'd booking. The live account (ROWS) is
# used only where the test is about the live account, so no later row in it can break a threshold test.
BASE = G.account(
    'pr,date,kind,decisions,what,fy2040_deficit_bn,fy2040_debt_pct,fy2056_debt_pct,offset,espen_ok,note\n'
    '#520,2026-11-29,opening,,opening,2214.9,114.507,110.242,,,\n'
    '#554,2026-12-01,booking,,a booking,2291.0,115.849,113.495,none,DEC-2026-12-03-02,\n')
BASE_NOW = {'deficit_2040': 2291.0, 'deficit_pct_2040': 4.23, 'debt_2040': 115.849, 'debt_2056': 113.495}


def with_row(kind, change, **kw):
    """The fixed account plus one row that moves FY2056 debt by `change`, and booked figures to match."""
    rows = copy.deepcopy(BASE)
    last = rows[-1]
    row = dict(last, pr='#9999', date='2099-01-01', kind=kind, decisions='', what='test', offset='', espen_ok='', note='',
               fy2056_debt_pct=last['fy2056_debt_pct'] + change)
    row.update(kw)
    rows.append(row)
    return rows, dict(BASE_NOW, debt_2056=row['fy2056_debt_pct'])


class DebtAccount(unittest.TestCase):
    def test_the_committed_account_matches_the_booked_figures(self):
        self.assertEqual(G.check_account(ROWS, NOW, DECISIONS), [])

    def test_booked_debt_that_moves_without_a_row_fails(self):
        errs = G.check_account(BASE, dict(BASE_NOW, debt_2056=BASE_NOW['debt_2056'] + 0.2), DECISIONS)
        self.assertTrue(any('adds its row' in e for e in errs), errs)

    def test_a_booking_needs_an_offset_or_espens_ok(self):
        rows, now = with_row('booking', 0.30)
        self.assertTrue(any('no offset named' in e for e in G.check_account(rows, now, DECISIONS)))
        rows, now = with_row('booking', 0.30, espen_ok='DEC-2026-12-03-02')
        self.assertEqual(G.check_account(rows, now, DECISIONS), [])
        rows, now = with_row('booking', 0.30, offset='#9999')      # with its offset as a second row of the same PR
        rows.append(dict(rows[-1], pr='#9999', kind='offset', offset='pays for #9999',
                         fy2056_debt_pct=rows[-1]['fy2056_debt_pct'] - 0.30))
        self.assertEqual(G.check_account(rows, dict(BASE_NOW, debt_2056=rows[-1]['fy2056_debt_pct']), DECISIONS), [])

    def test_an_offset_cell_must_name_an_offset_row(self):
        for cell in ('TBD', 'None', 'the surtax step', '#9999', '#554'):     # itself with no offset row; a booking row
            rows, now = with_row('booking', 0.30, offset=cell)
            errs = G.check_account(rows, now, DECISIONS)
            if cell != 'None':
                self.assertTrue(any('names no offset row' in e for e in errs), (cell, errs))
            self.assertTrue(any('no offset named' in e for e in errs), (cell, errs))

    def test_an_offset_pays_once(self):
        rows = copy.deepcopy(BASE)
        def add(pr, kind, change, **kw):
            rows.append(dict(rows[-1], pr=pr, date='2099-01-01', kind=kind, decisions='', offset='', espen_ok='',
                             fy2056_debt_pct=round(rows[-1]['fy2056_debt_pct'] + change, 3), **kw))
            return G.check_account(rows, dict(BASE_NOW, debt_2056=rows[-1]['fy2056_debt_pct']), DECISIONS, BASE)
        self.assertEqual(add('#9001', 'offset', -0.30, **{}), [])
        self.assertEqual(add('#9002', 'booking', 0.30, **{}) != [], True)       # no offset named, no OK
        rows[-1]['offset'] = '#9001'
        self.assertEqual(G.check_account(rows, dict(BASE_NOW, debt_2056=rows[-1]['fy2056_debt_pct']), DECISIONS), [])
        rows.append(dict(rows[-1], pr='#9003', fy2056_debt_pct=round(rows[-1]['fy2056_debt_pct'] + 10, 3)))
        errs = G.check_account(rows, dict(BASE_NOW, debt_2056=rows[-1]['fy2056_debt_pct']), DECISIONS)
        self.assertTrue(any('pays for a cost once' in e and 'no OK from Espen' in e for e in errs), errs)
        rows[-1]['espen_ok'] = 'DEC-2026-12-03-02'      # Espen's OK covers what the offset does not
        self.assertEqual(G.check_account(rows, dict(BASE_NOW, debt_2056=rows[-1]['fy2056_debt_pct']), DECISIONS), [])

    def test_an_approval_row_restarts_the_small_count_without_editing_history(self):
        rows = copy.deepcopy(BASE)
        def small(pr):
            rows.append(dict(rows[-1], pr=pr, date='2099-01-01', kind='booking', decisions='', offset='', espen_ok='',
                             fy2056_debt_pct=round(rows[-1]['fy2056_debt_pct'] + 0.04, 3)))
        def check():
            return G.check_account(rows, dict(BASE_NOW, debt_2056=rows[-1]['fy2056_debt_pct']), DECISIONS)
        for i in range(6):
            small(f'#{9100 + i}')                 # 0.24: passes
        self.assertEqual(check(), [])
        rows.append(dict(rows[-1], pr='#9200', kind='approval', espen_ok='DEC-2026-12-03-02'))
        small('#9201')                            # 0.04 after the approval, not 0.28
        self.assertEqual(check(), [])
        rows[-2]['espen_ok'] = ''
        self.assertTrue(any('approval row moves no figure' in e for e in check()))
        del rows[2:]
        for i in range(7):
            small(f'#{9300 + i}')                 # 0.28: fails, until the same PR adds the approval
        self.assertTrue(any('small bookings' in e for e in check()))
        rows.append(dict(rows[-1], kind='approval', espen_ok='DEC-2026-12-03-02'))    # the seventh booking's own PR
        self.assertEqual(check(), [])
        rows.append(dict(rows[-1]))                                                   # the same PR and kind twice
        self.assertTrue(any('one row of each kind' in e for e in check()))

    def test_rows_already_on_main_may_not_change(self):
        rows, now = with_row('re-estimate', 0.30)
        self.assertEqual(G.check_account(rows, now, DECISIONS, BASE), [])           # adding a row is fine
        for change in ({'fy2056_debt_pct': 111.2}, {'kind': 're-estimate', 'espen_ok': ''}, {'offset': '#1'}):
            old = copy.deepcopy(BASE)
            old[1].update(change)
            errs = G.check_account(rows, now, DECISIONS, old)
            self.assertTrue(any('already on main' in e for e in errs), (change, errs))
        self.assertTrue(any('already on main' in e for e in G.check_account(BASE[:1], BASE_NOW, DECISIONS, BASE)))

    def test_exactly_the_small_change_line_is_not_small(self):
        rows, now = with_row('booking', 0.05)      # 113.545 - 113.495 is 0.0499999... in binary floats
        self.assertTrue(any('no offset named' in e for e in G.check_account(rows, now, DECISIONS)))

    def test_movement_with_no_row_is_caught_at_half_a_hundredth(self):
        self.assertTrue(G.check_account(BASE, dict(BASE_NOW, debt_2056=BASE_NOW['debt_2056'] + 0.009), DECISIONS))
        self.assertEqual(G.check_account(BASE, dict(BASE_NOW, debt_2056=BASE_NOW['debt_2056'] + 0.004), DECISIONS), [])
        self.assertEqual(G.check_account(BASE, BASE_NOW, DECISIONS), [])

    def test_an_ok_must_be_a_real_decision(self):
        rows, now = with_row('booking', 0.30, espen_ok='DEC-2099-01-01-01')
        self.assertTrue(any('not a decision' in e for e in G.check_account(rows, now, DECISIONS)))
        rows, now = with_row('booking', 0.30, espen_ok='Espen said yes')
        self.assertTrue(any('not a decision' in e for e in G.check_account(rows, now, DECISIONS)))

    def test_a_re_estimate_needs_neither_and_stays_on_the_balance(self):
        rows, now = with_row('re-estimate', 0.30)
        self.assertEqual(G.check_account(rows, now, DECISIONS), [])
        self.assertAlmostEqual(G.balance(rows), G.balance(BASE) + 0.30)

    def test_small_bookings_pass_until_they_sum_past_the_line(self):
        rows, now = with_row('booking', 0.04)
        self.assertEqual(G.check_account(rows, now, DECISIONS), [])
        for i in range(2, 8):       # seven of 0.04 = 0.28, past 0.25
            last = rows[-1]
            rows.append(dict(last, pr=f'#999{i}', fy2056_debt_pct=last['fy2056_debt_pct'] + 0.04))
        errs = G.check_account(rows, dict(BASE_NOW, debt_2056=rows[-1]['fy2056_debt_pct']), DECISIONS)
        self.assertTrue(any('small bookings' in e for e in errs), errs)

    def test_small_bookings_summing_to_exactly_the_line_pass(self):
        rows = copy.deepcopy(BASE)
        for i in range(25):         # 25 of 0.01 = 0.25, which is not past 0.25
            last = rows[-1]
            rows.append(dict(last, pr=f'#{9000 + i}', date='2099-01-01', kind='booking', decisions='', offset='',
                             espen_ok='', fy2056_debt_pct=round(last['fy2056_debt_pct'] + 0.01, 3)))
        self.assertEqual(G.check_account(rows, dict(BASE_NOW, debt_2056=rows[-1]['fy2056_debt_pct']), DECISIONS), [])

    def test_an_offset_must_lower_debt_and_lowers_the_balance(self):
        rows, now = with_row('offset', 0.10)
        self.assertTrue(any('must lower' in e for e in G.check_account(rows, now, DECISIONS)))
        rows, now = with_row('offset', -1.00, offset='pays for #554')
        self.assertEqual(G.check_account(rows, now, DECISIONS), [])
        self.assertAlmostEqual(G.balance(rows), G.balance(BASE) - 1.00)
        rows, now = with_row('offset', -1.00, offset='pays for #1')
        self.assertTrue(any('has no row of its own' in e for e in G.check_account(rows, now, DECISIONS)))

    def test_the_opening_rows_are_the_december_drift(self):
        # DEC-2026-12-03-02's "3.3 points" is 113.5 less 110.2; to three decimals it is 3.253. Read through #562's
        # row only, so later bookings and offsets, which move the live balance, leave this test alone.
        self.assertEqual(ROWS[0]['kind'], 'opening')
        upto = next(i for i, r in enumerate(ROWS) if r['pr'] == '#562')
        self.assertAlmostEqual(G.balance(ROWS[:upto + 1]), 3.253, places=3)


class Checkpoints(unittest.TestCase):
    """DEC-2026-12-05-14: P4's booked FY2040 and FY2050 debt are checkpoints on the debt account."""
    def test_the_committed_figures_meet_the_checkpoints(self):
        self.assertEqual(G.check_checkpoints(ROWS, NOW, ROWS), [])
        self.assertEqual([y for y, _ in G.CHECKPOINTS], [2040, 2050])
        for y, cp, v, d in G.checkpoints(NOW):
            self.assertLess(d, G.SMALL, f'booked FY{y} debt {v:.3f}% runs above its checkpoint {cp:.3f}%')

    def above(self, kind, **kw):
        rows, _ = with_row(kind, 0.30, **kw)
        now = dict(BASE_NOW, debt_2040=G.CHECKPOINTS[0][1] + 0.10, debt_2050=G.CHECKPOINTS[1][1])
        return G.check_checkpoints(rows, now, BASE)

    def test_a_booking_above_a_checkpoint_needs_espens_ok_even_with_an_offset(self):
        self.assertTrue(any('FY2040' in e and 'checkpoint' in e for e in self.above('booking')))
        self.assertTrue(self.above('booking', offset='#9998'))
        self.assertEqual(self.above('booking', espen_ok='DEC-2026-12-03-02'), [])

    def test_without_mains_account_every_row_of_the_last_pr_is_checked(self):
        # A booking that sits before its own PR's offset row (as #658's do) is still checked when main is not to hand.
        rows, _ = with_row('booking', 0.30)
        rows.append(dict(rows[-1], kind='offset', fy2056_debt_pct=rows[-1]['fy2056_debt_pct'] - 0.50))
        now = dict(BASE_NOW, debt_2040=G.CHECKPOINTS[0][1] + 0.10, debt_2050=G.CHECKPOINTS[1][1])
        self.assertTrue(any(e.startswith('#9999:') for e in G.check_checkpoints(rows, now)))
        rows[-2]['espen_ok'] = 'DEC-2026-12-03-02'
        self.assertEqual(G.check_checkpoints(rows, now), [])

    def test_re_estimates_and_offsets_are_reported_not_stopped(self):
        self.assertEqual(self.above('re-estimate'), [])
        self.assertEqual(self.above('offset'), [])

    def test_under_the_small_line_or_below_the_checkpoint_passes(self):
        rows, _ = with_row('booking', 0.30)
        for d in (0.04, -2.0):
            now = dict(BASE_NOW, debt_2040=G.CHECKPOINTS[0][1] + d, debt_2050=G.CHECKPOINTS[1][1] + d)
            self.assertEqual(G.check_checkpoints(rows, now, BASE), [])

    def test_the_line_reports_them(self):
        s = G.line(NOW, NOW, G.tests(), G.tests(), ROWS, ROWS, 'main `abc1234`')
        self.assertIn('Checkpoints (DEC-2026-12-05-14): FY2040 112.96%', s)   # 112.92% before they reset to the path on MOD-energy 0.8.0; 112.78% before they reset to the path on MOD-energy 0.7.0; 112.92% before they reset to the path on MOD-energy 0.6.0 (#816) and #803's; 113.00% before they reset to the path on MOD-energy 0.5.0 (#798); 112.34% before they reset to the path with option C (#784, DEC-2026-12-24-05); 112.27% before they reset to the path with the December 22 climate answers (#753, DEC-2026-12-22-15); 112.19% before they reset to the path with the Corps' expansion, option C (DEC-2026-12-20-02); 112.04% before they reset to the path with NIH's, NSF's and the Corps' restores (DEC-2026-12-19-01, -03); 112.00% before #730's review fixes (DEC-2026-12-18-01, -02: D's pricing, then the estate step's deduction on the gains tax paid); 111.27% before DEC-2026-12-18-01 and -02 reset them to the path with G6's option D and its pay-fors; 110.38% before DEC-2026-12-16-02 reset them to the path with education booked (#710); 110.04% before DEC-2026-12-08-06 reset them to B's path
        s = G.line(BASE_NOW, BASE_NOW, G.tests(), G.tests(), BASE, BASE, 'main')    # no FY2050 figure: FY2040 only
        self.assertIn('FY2040 112.96% (booked 115.85%, +2.89 points)', s)   # 112.92%, +2.93 points before the reset to the path on MOD-energy 0.8.0; 112.78%, +3.07 points before the reset to the path on MOD-energy 0.7.0; 112.92%, +2.93 points before the reset to the path on MOD-energy 0.6.0 (#816) and #803's; 113.00%, +2.85 points before the reset to the path on MOD-energy 0.5.0 (#798); 112.34%, +3.51 points before the reset to the path with option C (#784); 112.27%, +3.58 points before the reset to the path with the December 22 climate answers (#753); 112.19%, +3.66 points before the reset to the path with the Corps' expansion, option C (DEC-2026-12-20-02); 112.04%, +3.81 points before the reset to the path with NIH's, NSF's and the Corps' restores (DEC-2026-12-19-01, -03); 112.00%, +3.85 points before #730's review fixes (DEC-2026-12-18-01, -02: D's pricing, then the estate step's deduction on the gains tax paid); 111.27%, +4.58 points before DEC-2026-12-18-01 and -02's reset; 110.38%, +5.47 points before DEC-2026-12-16-02's reset; 110.04%, +5.81 points before the reset (DEC-2026-12-08-06)
        self.assertNotIn('FY2050', s)


class TheLine(unittest.TestCase):
    def test_every_goal_is_read_from_the_committed_files(self):
        t = G.tests()
        for k in ('ss75', 'a2', 'b3', 'f2'):
            self.assertIsNotNone(t[k], f'{k} is not readable: the generated note or results file changed its shape')
        self.assertTrue(0 <= t['a2'] <= 100 and 0 <= t['b3'] <= 100)

    def test_f2_reports_the_worst_loss_when_several_fail(self):
        self.assertEqual(G.f2_worst('not met: Q1 in FY2030 (−$1,000); Q4 in FY2035 (−$10)'), -1000)
        self.assertEqual(G.f2_worst('met: the thinnest is Q4 in FY2030 (+$133)'), 133)
        self.assertIsNone(G.f2_worst('met'))

    def test_no_change_says_none_and_gives_the_gap(self):
        s = G.line(NOW, NOW, G.tests(), G.tests(), ROWS, ROWS, 'main `abc1234`')
        self.assertIn('none.', s)
        self.assertIn(f'{NOW["debt_2056"] - 100:.1f} points', s)
        self.assertIn('75-year test', s)
        self.assertNotIn('Offset', s)

    def test_a_cost_without_a_row_is_called_out(self):
        s = G.line(dict(NOW, debt_2056=NOW['debt_2056'] - 0.41, deficit_2040=NOW['deficit_2040'] - 11.6), NOW,
                   G.tests(), G.tests(), ROWS, ROWS, 'main `abc1234`')
        self.assertIn('+0.41 points', s)
        self.assertIn('+$11.6B', s)
        self.assertIn('No row in the debt account yet', s)

    def test_a_new_booking_row_states_its_offset_or_ok(self):
        rows, now = with_row('booking', 0.30)
        s = G.line(BASE_NOW, now, G.tests(), G.tests(), rows, BASE, 'main `abc1234`')
        self.assertIn("needs Espen's OK", s)
        self.assertIn(f'{G.balance(BASE):.2f} → {G.balance(rows):.2f} points to offset', s)
        rows, now = with_row('booking', 0.30, espen_ok='DEC-2026-12-03-02')
        self.assertIn("Espen's OK is DEC-2026-12-03-02", G.line(BASE_NOW, now, G.tests(), G.tests(), rows, BASE, 'main'))

    def test_a_late_offset_is_flagged_at_the_peak(self):
        for head in (dict(NOW, debt_2040=NOW['debt_2040'] + 0.2, deficit_2040=NOW['deficit_2040'] + 5),
                     dict(NOW, debt_2040=NOW['debt_2040'] + 0.2)):       # the stock alone, no FY2040 flow
            s = G.line(NOW, head, G.tests(), G.tests(), ROWS, ROWS, 'main')
            self.assertIn('not a full offset', s)
            self.assertIn('FY2040 debt +0.20 points', s)
            self.assertNotIn('none.', s)


class GoalsTable(unittest.TestCase):
    NOW = {'deficit_2040': 2291.0, 'deficit_pct_2040': 4.23, 'debt_2040': 115.849, 'debt_2056': 113.495}
    T = {'ss75': 0.2455, 'a2': 81.6, 'b3': 18.1, 'f2': 133}

    def test_one_row_a_goal_with_pass_or_fail_where_there_is_a_test(self):
        rows = {r['goal']: r for r in G.goals_rows(self.NOW, self.T)}
        self.assertEqual(list(rows), ['debt_fy2056', 'debt_fy2040', 'ss75', 'a2', 'b3', 'f2'])
        self.assertEqual((rows['debt_fy2056']['value'], rows['debt_fy2056']['passes']), ('113.495', 'no'))
        self.assertEqual([rows[g]['passes'] for g in ('ss75', 'f2', 'a2', 'b3')], ['yes', 'yes', '', 'no'])
        b3 = {r['goal']: r for r in G.goals_rows(self.NOW, {**self.T, 'b3': 10.0})}['b3']
        self.assertEqual(b3['passes'], 'yes')                          # B3's goal is 10% or fewer (DEC-2026-12-04-08)
        under = {r['goal']: r for r in G.goals_rows({**self.NOW, 'debt_2056': 99.999}, {**self.T, 'ss75': -0.001, 'f2': -40})}
        self.assertEqual([under[g]['passes'] for g in ('debt_fy2056', 'ss75', 'f2')], ['yes', 'no', 'no'])
        exact = {r['goal']: r for r in G.goals_rows({**self.NOW, 'debt_2056': 100.0}, self.T)}
        self.assertEqual(exact['debt_fy2056']['passes'], 'no')          # the goal is under 100%, not 100%

    def test_a_goal_that_cannot_be_read_stops_the_rebuild(self):
        with self.assertRaises(SystemExit):
            G.goals_rows(self.NOW, {**self.T, 'a2': None})

    def test_the_committed_table_matches_the_committed_sources(self):
        if BUILT:
            self.skipTest('the rebuild writes and drift-checks the table itself')
        self.assertEqual(G.read(G.GOALS), G.goals_text(G.goals_rows(G.booked(G.read(G.BUDGET)), G.tests())))


class RulesOfThumb(unittest.TestCase):
    def test_an_earlier_dollar_costs_more(self):
        once = [float(r['fy2056_points_per_100bn_once']) for r in RULES]
        yearly = [float(r['fy2056_points_per_0p1pct_gdp_yearly_from']) for r in RULES]
        self.assertEqual(once, sorted(once, reverse=True))
        self.assertEqual(yearly, sorted(yearly, reverse=True))
        self.assertEqual([int(r['year']) for r in RULES], list(range(2029, 2057)))

    def test_the_estimate_adds_up(self):
        by = {int(r['year']): r for r in RULES}
        p56, p40, said = G.estimate(['once:2030:100', 'yearly:2036:-0.1'], RULES)
        want = float(by[2030]['fy2056_points_per_100bn_once']) - float(by[2036]['fy2056_points_per_0p1pct_gdp_yearly_from'])
        self.assertAlmostEqual(p56, want)
        self.assertIn('saving', said)
        with self.assertRaises(SystemExit):
            G.estimate(['sometimes:2030:1'], RULES)

    def test_a_dollar_in_fy2056_adds_about_itself(self):
        r = RULES[-1]
        self.assertAlmostEqual(float(r['fy2056_points_per_100bn_once']), 100 * 100 / float(r['gdp_bn']) * 1.02, delta=0.005)


if __name__ == '__main__':
    unittest.main()
