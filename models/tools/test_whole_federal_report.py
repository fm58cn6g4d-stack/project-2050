#!/usr/bin/env python3
"""Scope/sign regression and broken-accounting rejection for the reporting layer."""
import copy
import json
import unittest
from whole_federal_report import ROOT, borrowing_bridge, build_rows, markdown


class ReportingTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.data = json.loads((ROOT/'models/data/recovery-budget.json').read_text())

    def change_revenue(self, data, year, change):
        """A consistent hypothetical one-year primary change, not a new model score."""
        for r in data['cases']['mixed']['rows']:
            if r['year']==year:
                r['revenue_bn'] += change
                r['revenue_change_bn'] += change
                r['deficit_bn'] -= change
                r['program_primary_bn'] -= change
            if r['year']>=year:
                r['debt_bn'] -= change

    def test_every_year_margin_and_primary_balance_reduce_borrowing_once(self):
        bridge = borrowing_bridge(self.data)
        self.assertEqual(len(bridge),28)
        for r in bridge:
            self.assertAlmostEqual(r['plan_deficit_bn'],r['current_law_deficit_bn']+
                r['gf_primary_change_bn']+r['other_primary_residual_bn']+r['interest_change_bn'])
            self.assertAlmostEqual(r['plan_deficit_bn'],r['plan_interest_bn']-r['plan_primary_balance_bn'])
            self.assertAlmostEqual(r['plan_public_debt_change_bn'],r['plan_deficit_bn']+r['baseline_stock_flow_adjustment_bn'])
        r=next(r for r in bridge if r['year']==2040)
        self.assertLess(r['gf_primary_change_bn'],0)
        self.assertGreater(r['plan_primary_balance_bn'],0)
        self.assertGreater(r['plan_deficit_bn'],0)

    def test_second_subtraction_is_rejected_even_if_spending_identities_match(self):
        d=copy.deepcopy(self.data)
        r=next(r for r in d['cases']['mixed']['rows'] if r['year']==2040)
        # Wrongly spend the already-counted margin again, while keeping the
        # simple revenue/outlay/deficit identities internally consistent.
        self.change_revenue(d,2040,-r['agenda_gf_primary_bn'])
        r['program_primary_bn'] -= r['agenda_gf_primary_bn']  # conceal its absence from the primary ledger
        build_rows(d)
        with self.assertRaisesRegex(ValueError,'primary-change source'):
            borrowing_bridge(d)

    def test_debt_change_cannot_subtract_the_primary_surplus_again(self):
        d=copy.deepcopy(self.data)
        r=next(r for r in d['cases']['mixed']['rows'] if r['year']==2040)
        r['debt_bn'] -= r['revenue_bn']-r['primary_outlays_bn']
        with self.assertRaisesRegex(ValueError,'stock-flow bridge'):
            borrowing_bridge(d)

    def test_all_years_and_current_law_plan_difference_reconcile(self):
        rows = build_rows(self.data)
        self.assertEqual(len(rows), 28*3)
        by = {(r['year'],r['scenario']):r for r in rows}
        for y in range(2029,2057):
            b,p,d = [by[y,s] for s in ('current_law','booked_plan','plan_minus_current_law')]
            for k in p:
                if k not in ('year','scenario','gdp_bn'): self.assertAlmostEqual(d[k],p[k]-b[k])
            self.assertAlmostEqual(p['deficit_bn'],p['interest_bn']-p['primary_balance_bn'])

    def test_primary_surplus_and_incremental_margin_do_not_hide_overall_deficit(self):
        d = copy.deepcopy(self.data)
        r = next(r for r in d['cases']['mixed']['rows'] if r['year']==2040)
        change = r['primary_outlays_bn'] + 100 - r['revenue_bn']
        self.change_revenue(d,2040,change)
        rows = build_rows(d)
        p = next(r for r in rows if r['year']==2040 and r['scenario']=='booked_plan')
        self.assertAlmostEqual(p['primary_balance_bn'],100)
        self.assertGreater(p['deficit_bn'],0)
        text = markdown(d,rows,'test-hash')
        first = text.index('overall deficit')
        self.assertLess(first,text.index('incremental general-fund margin'))
        self.assertIn('not an overall federal surplus',text)
        self.assertIn('incremental general-fund margin (primary, before interest)',text)
        self.assertIn('debt held by the public, not gross federal debt',text)

    def test_broken_spending_identity_is_rejected(self):
        d = copy.deepcopy(self.data)
        next(r for r in d['cases']['mixed']['rows'] if r['year']==2040)['outlays_bn'] += 1
        with self.assertRaisesRegex(ValueError,'spending'): build_rows(d)

    def test_missing_duplicate_and_nonfinite_data_are_rejected(self):
        for mutation in ('missing','duplicate','nonfinite'):
            with self.subTest(mutation=mutation):
                d = copy.deepcopy(self.data); rows=d['cases']['mixed']['rows']
                if mutation=='missing': rows[:]=[r for r in rows if r['year']!=2040]
                elif mutation=='duplicate': rows.append(copy.deepcopy(rows[-1]))
                else: next(r for r in rows if r['year']==2040)['revenue_bn']=float('nan')
                with self.assertRaises((KeyError,ValueError)): build_rows(d)

    def test_primary_and_overall_surplus_labels_are_not_hardcoded(self):
        d = copy.deepcopy(self.data)
        r = next(r for r in d['cases']['mixed']['rows'] if r['year']==2040)
        self.change_revenue(d,2040,10000)
        text = markdown(d,build_rows(d),'test-hash')
        self.assertIn('runs an overall surplus',text)

    def test_worse_deficit_is_reported_as_worse(self):
        d = copy.deepcopy(self.data)
        r = next(r for r in d['cases']['mixed']['rows'] if r['year']==2040)
        self.change_revenue(d,2040,-10000)
        text = markdown(d,build_rows(d),'test-hash')
        self.assertIn('increases the annual deficit',text)


if __name__ == '__main__': unittest.main()
