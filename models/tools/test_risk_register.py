#!/usr/bin/env python3
"""Tests for risk_register.py: tries to break the register's checks and the sizing. Cheap: no model run.
Run: python3 models/tools/test_risk_register.py"""
import unittest

import risk_register as R

RULES = [{'year': str(y), 'gdp_bn': '50000.0',
          'fy2056_points_per_0p1pct_gdp_yearly_from': f'{0.11 * (2057 - y):.4f}',
          'fy2040_points_per_0p1pct_gdp_yearly_from': f'{0.1 * max(0, 2041 - y):.4f}'} for y in R.YEARS]


def row(i, **kw):
    r = {'id': f'RSK-{i:02d}', 'risk': 'x', 'kind': 'cost', 'rests_on': 'x', 'size': 'not_sized', 'size_source': 'x',
         'households': '', 'fails_with': '', 'early_sign': 'x', 'backup': 'None', 'standing': 'none', 'lands_on': '',
         'app_case': '', 'home': 'charter/PLAN.md'}
    r.update(kw)
    return r


class Register(unittest.TestCase):
    def errs(self, rows, a2=(), cites=None, cases=None):
        return R.check(rows, list(a2), cites or {}, cases=cases)

    def test_the_committed_register_is_clean(self):
        self.assertEqual(R.check(R.register(), R.a2_map(), R.dossier_citations()), [])

    def test_ids_run_in_order(self):
        self.assertEqual(self.errs([row(1), row(2)]), [])
        self.assertTrue(any('RSK-01, RSK-02' in e for e in self.errs([row(1), row(3)])))
        self.assertTrue(any('RSK-01, RSK-02' in e for e in self.errs([row(1), row(1)])))

    def test_kind_standing_and_backup_must_agree(self):
        self.assertTrue(any('kind' in e for e in self.errs([row(1, kind='luck')])))
        self.assertTrue(any('standing' in e for e in self.errs([row(1, standing='probably fine')])))
        self.assertTrue(any('lands_on' in e for e in self.errs([row(1, standing='decided', backup='A rise')])))
        self.assertTrue(any('give the backup its standing' in e for e in self.errs([row(1, backup='A rise')])))
        self.assertEqual(self.errs([row(1, standing='in the law', backup='A rise', lands_on='base rate')]), [])

    def test_a_size_is_a_method_never_a_typed_number(self):
        for bad in ('243.4', '+9 points', 'anchors:2035', 'anchors:2041;2040=5', 'anchors:2030;2045=1,2040=2',
                    'items:D2', 'app:', 'anchors:2030;2060=5'):
            self.assertTrue(any('size' in e for e in self.errs([row(1, size=bad)])), bad)
        for good in ('not_sized', 'items:S07', 'items:S15+S16', 'anchors:2030;2040=104.0,2056=5.2'):
            self.assertEqual(self.errs([row(1, size=good)]), [], good)

    def test_an_app_case_must_exist_and_match(self):
        r = row(1, size='app:vat', app_case='vat')
        self.assertEqual(self.errs([r], cases={'vat'}), [])
        self.assertTrue(any('no what-if case' in e for e in self.errs([r], cases={'rates'})))
        self.assertTrue(any('app_case says' in e for e in self.errs([row(1, size='app:vat', app_case='rates')])))

    def test_fails_with_is_mutual_and_real(self):
        self.assertEqual(self.errs([row(1, fails_with='RSK-02'), row(2, fails_with='RSK-01')]), [])
        self.assertTrue(any('name RSK-01 back' in e for e in self.errs([row(1, fails_with='RSK-02'), row(2)])))
        self.assertTrue(any('not in the register' in e for e in self.errs([row(1, fails_with='RSK-09')])))
        self.assertTrue(any('names itself' in e for e in self.errs([row(1, fails_with='RSK-01')])))

    def test_the_dossiers_and_the_register_name_the_same_risks(self):
        home = 'dossiers/care/8-change-our-minds.md'
        self.assertTrue(any('does not carry the ID' in e for e in self.errs([row(1, home=home)])))
        self.assertEqual(self.errs([row(1, home=home)], cites={home: {'RSK-01'}}), [])
        self.assertTrue(any('cites RSK-07' in e for e in self.errs([row(1)], cites={'dossiers/work/8-change-our-minds.md': {'RSK-07'}})))
        self.assertTrue(any('not a file' in e for e in self.errs([row(1, home='dossiers/nowhere.md')])))

    def test_the_a2_map_names_real_risks(self):
        a2 = [dict.fromkeys(R.A2_COLUMNS, '') | {'item': 'x', 'risk': 'RSK-05'}]
        self.assertTrue(any('RSK-05' in e for e in self.errs([row(1)], a2=a2)))


class Sizes(unittest.TestCase):
    def test_a_constant_share_from_a_year_is_the_rule_of_thumb(self):
        path = {y: 50.0 for y in R.YEARS if y >= 2035}                 # 0.1% of GDP a year from FY2035
        p40, p56 = R.roll(path, RULES)
        self.assertAlmostEqual(p56, 0.11 * (2057 - 2035))
        self.assertAlmostEqual(p40, 0.1 * (2041 - 2035))

    def test_a_cost_that_ends_stops_adding(self):
        on = R.roll({y: 50.0 for y in R.YEARS if y >= 2035}, RULES)[1]
        ends = R.roll({y: 50.0 for y in range(2035, 2046)}, RULES)[1]
        self.assertAlmostEqual(ends, on - 0.11 * (2057 - 2046))

    def test_anchors_hold_the_share_outside_and_draw_a_line_between(self):
        p = R.anchors_path(2035, {2040: 100.0, 2050: 200.0}, RULES)
        self.assertNotIn(2034, p)
        self.assertAlmostEqual(p[2035], 100.0)
        self.assertAlmostEqual(p[2045], 150.0)
        self.assertAlmostEqual(p[2056], 200.0)

    def test_losing_a_booked_line_costs_what_it_saved(self):
        text = 'id,y2039,y2040\nS07,-10.0,-41.9\nS15,-260.0,-260.1\nS16,70.0,73.7\n'
        self.assertAlmostEqual(R.items_path(['S07'], text)[2040], 41.9)
        self.assertAlmostEqual(R.items_path(['S15', 'S16'], text)[2040], 186.4)
        with self.assertRaises(SystemExit):
            R.items_path(['S99'], text)

    def test_groups_join_through_shared_members(self):
        rows = [row(1, fails_with='RSK-02'), row(2, fails_with='RSK-01;RSK-03'), row(3, fails_with='RSK-02'), row(4)]
        self.assertEqual(R.groups(rows), [['RSK-01', 'RSK-02', 'RSK-03']])


class Page(unittest.TestCase):
    NOW = {'deficit_2040': 2303.8, 'deficit_pct_2040': 4.25, 'debt_2040': 116.046, 'debt_2056': 113.495}
    NOTE = ('### What each A2 item adds, Q1-Q4 workers\n\n| Item | Average | Basis |\n| --- | --- | --- |\n'
            '| Health | +$3,308 | x |\n| VAT | −$937 | y |\n\n### Next\n')

    def page(self, rows, a2):
        sz = R.sizes(rows, RULES, 'id,y2040\nS07,-41.9\n', {})
        return R.page(rows, a2, sz, self.NOW, {'a2': 81.6}, self.NOTE)

    def a2(self, *items):
        return [dict.fromkeys(R.A2_COLUMNS, '') | {'item': i} for i in items]

    def test_it_leads_with_the_whole_budget_and_ranks_by_size(self):
        rows = [row(1), row(2, size='items:S07'), row(3, size='anchors:2030;2040=500.0')]
        text = self.page(rows, self.a2('Health', 'VAT'))
        self.assertIn('overall federal deficit is $2,303.8B (4.25% of GDP) in FY2040', text)
        self.assertIn('13.5 points above the goal of under 100%', text)
        under = R.page(rows, self.a2('Health', 'VAT'), R.sizes(rows, RULES, 'id,y2040\nS07,-41.9\n', {}),
                       dict(self.NOW, debt_2056=96.6), {'a2': 81.6}, self.NOTE)   # a path that passes the goal
        self.assertIn('3.4 points under the goal of under 100%', under)
        table = text.split('## By size against the debt goal')[1].split('## By where')[0]
        self.assertLess(table.index('RSK-03'), table.index('RSK-02'))
        self.assertLess(table.index('RSK-02'), table.index('RSK-01'))           # the unsized row comes last
        self.assertIn('3 risks.** 2 are sized; 1 wait', text)
        self.assertNotIn('surplus', text)

    def test_a2_amounts_come_from_the_generated_note_and_must_match_it(self):
        text = self.page([row(1)], self.a2('Health', 'VAT'))
        self.assertIn('| Health | +$3,308 |', text)
        with self.assertRaises(SystemExit):
            self.page([row(1)], self.a2('Health'))                              # the note has an item the map lacks
        with self.assertRaises(SystemExit):
            self.page([row(1)], self.a2('Health', 'VAT', 'Luck'))               # the map has an item the note lacks

    def test_a_risk_with_no_backup_is_listed_as_such_whatever_its_cost_falls_on(self):
        rows = [row(1, size='anchors:2030;2040=100.0', lands_on='general fund'),
                row(2, size='anchors:2030;2040=50.0', backup='The base rate', standing='in the law',
                    lands_on='general fund')]
        text = self.page(rows, self.a2('Health', 'VAT'))
        lands = text.split('## By where the backup lands')[1].split('## Risks that fail together')[0]
        none_row = next(l for l in lands.splitlines() if l.startswith('| nowhere: no backup'))
        self.assertIn('RSK-01', none_row)
        self.assertIn('cost falls on general fund', none_row)
        fund_row = next(l for l in lands.splitlines() if l.startswith('| general fund'))
        self.assertIn('RSK-02', fund_row)
        self.assertNotIn('RSK-01', fund_row)
        self.assertIn('**Cost falls on:** general fund.', text)


class OneScreen(unittest.TestCase):
    def test_the_page_leads_with_the_whole_budget_and_states_the_gap(self):
        import goal_cost as G
        import state_of_plan as S
        rows = [row(1, size='items:S07'), row(2, size='anchors:2030;2040=500.0', standing='in the law', backup='A rise',
                                                  lands_on='base rate'), row(3)]
        sz = R.sizes(rows, RULES, 'id,y2040\nS07,-41.9\n', {})
        acct = G.account('pr,date,kind,decisions,what,fy2040_deficit_bn,fy2040_debt_pct,fy2056_debt_pct,offset,espen_ok,note\n'
                         '#1,2026-11-29,opening,,x,2214.9,114.507,110.242,,,\n#2,2026-11-30,re-estimate,,x,2303.8,116.046,113.495,,,\n')
        text = S.page(Page.NOW, {'debt_2056': 180.2, 'deficit_pct_2040': 7.2}, {'ss75': 0.2455, 'a2': 81.6, 'b3': 18.1, 'f2': -40},
                      acct, rows, sz, RULES)
        self.assertLess(text.index('## The whole federal budget'), text.index('## The debt goal'))
        self.assertIn('Not met. The gap is 13.5 points', text)
        self.assertIn('not a surplus', text)
        self.assertIn('3.25 points of FY2056 debt', text)
        self.assertIn('**F2:** not met', text)
        self.assertIn('−$40 a year', text)
        self.assertIn('1 of 3 risks have a backup that works without a new decision. 1 are not sized yet', text)
        share, bn = S.closing_share(13.5, RULES)                      # 0.11 x 22 = 2.42 points per 0.1% from FY2035
        self.assertAlmostEqual(share, 0.1 * 13.5 / 2.42)
        self.assertAlmostEqual(bn, share / 100 * 50000)
        met = S.page({**Page.NOW, 'debt_2056': 98.0}, {'debt_2056': 180.2, 'deficit_pct_2040': 7.2},
                     {'ss75': 0.2, 'a2': 81.6, 'b3': 9.0, 'f2': 5}, acct, rows, sz, RULES)
        self.assertIn('Met, with 2.0 points to spare', met)


if __name__ == '__main__':
    unittest.main()
