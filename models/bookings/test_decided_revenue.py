"""Every decided revenue source is booked (DEC-2026-11-28-01). Cheap: reads the decision log and the booked inputs only.

Role: the booking principle's guard. Status: current. Espen, November 28: "all revenues being raised under the plan's
decisions, at any given time, are being booked correctly". Two files name every stage G decision that raises, cuts
or rules on revenue:
  * `models/data/inputs/decided-revenue.csv`, a model input: where each one is booked (settlement items, switches or
    the health contribution's rate), or that it is a contingent backstop or superseded;
  * `models/bookings/decided-revenue-not-a-source.csv`, which no model reads: the decisions that mention revenue but
    book nothing (a rule, a goal, a label, an outlay), each with the reason. It sits outside the inputs folder so
    that recording such a decision changes no model input and no results file's fingerprint (Fable review 2b, small
    fix 3; before December 4 these rows were `not_a_source` rows in the inputs file).
The test fails when:
  * a decision from stage G on (dated 2026-11-20 or later) whose headline names a tax, fee, levy, contribution, VAT,
    surtax, revenue, deduction, credit or exclusion is in neither file (classify it, and book it if it raises
    money; the last three widened in stage G step 13, after the reviewer's note on #516);
  * a decision is in both files, or a row of the second file has no reason;
  * a register row says booked but its settlement item is missing from settlement-paths.csv or books nothing, or its
    switch or the health contribution's rate is missing from settlement.json, or its Social Security provision
    (`funds:<id>`, a payroll tax booked to the trust funds, G29 A) is missing from funds-ss-provisions.csv;
  * a settlement item on the revenue side, or one booked from fiscal_revision.py, is named by no booked row.
Earlier decisions are booked through the ledger's rows (ledger-revenue.csv), which the ledger checks already cover.
Run: python3 models/bookings/test_decided_revenue.py
"""
import csv
import json
import re
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
INPUTS = ROOT / 'models/data/inputs'
FROM = '2026-11-20'
KEYWORDS = re.compile(r'\b(VAT|surtax|tax|taxes|fee|fees|revenue|contribution|levy|deductions?|credits?|exclusions?)\b', re.I)
NOT_A_SOURCE = ROOT / 'models/bookings/decided-revenue-not-a-source.csv'
STATUSES = {'booked', 'contingent', 'superseded'}
# The decision text ends at its attribution ("Espen, December 5, ..." or "Espen, in chat, ..."); what follows quotes
# Espen's words or names the page. The text before it can name Espen too ("P4 as Espen chose it"), so the cut is at the
# attribution, not at the first "Espen" (R07-R17 stage 2 batch 6: that cut missed DEC-2026-12-06-01 and -05-13).
ATTRIBUTION = re.compile(r'\bEspen,? (?:in chat\b|(?:January|February|March|April|May|June|July|August|September|October|'
                         r'November|December) \d)')


def decisions():
    out = {}
    for line in (ROOT / 'charter/decisions.md').read_text().splitlines():
        if line.startswith('| DEC-'):
            c = line.split('|')
            out[c[1].strip()] = (c[2].strip(), ATTRIBUTION.split(c[3])[0])
    return out


class DecidedRevenue(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.dec = decisions()
        with (INPUTS / 'decided-revenue.csv').open(newline='') as fh:
            cls.reg = {r['dec']: r for r in csv.DictReader(fh)}
        with NOT_A_SOURCE.open(newline='') as fh:
            cls.none_rows = list(csv.DictReader(fh))
        cls.none = {r['dec']: r for r in cls.none_rows}
        cls.doc = json.loads((INPUTS / 'settlement.json').read_text())
        with (INPUTS / 'settlement-paths.csv').open(newline='') as fh:
            cls.paths = {r['id']: max(abs(float(v)) for k, v in r.items() if k.startswith('y')) for r in csv.DictReader(fh)}
        with (INPUTS / 'funds-ss-provisions.csv').open(newline='') as fh:
            cls.funds = {r['id']: r for r in csv.DictReader(fh)}

    def test_register_rows_are_decisions(self):
        for d, r in self.reg.items():
            self.assertIn(d, self.dec, d)
            self.assertIn(r['status'], STATUSES, d)
            self.assertEqual(bool(r['booked_as']), r['status'] == 'booked', d)

    def test_not_a_source_rows_are_decisions_with_a_reason_and_in_one_file_only(self):
        self.assertEqual(len(self.none), len(self.none_rows), 'a decision appears twice in decided-revenue-not-a-source.csv')
        for d, r in self.none.items():
            self.assertIn(d, self.dec, d)
            self.assertTrue((r['why_it_books_nothing'] or '').strip(), d)
            self.assertNotIn(d, self.reg, f'{d} is in both files: a decision is booked or it is not a source')

    def test_the_inputs_file_holds_no_not_a_source_rows(self):
        # they would put a decision record back into the model inputs (and every results file's fingerprint)
        self.assertEqual([d for d, r in self.reg.items() if r['status'] == 'not_a_source'], [])

    def test_every_revenue_decision_is_classified(self):
        missing = [d for d, (date, head) in self.dec.items()
                   if date >= FROM and KEYWORDS.search(head) and d not in self.reg and d not in self.none]
        self.assertEqual(missing, [], 'decided revenue decisions in neither file: book them in models/data/inputs/'
                         'decided-revenue.csv, or give the reason in models/bookings/decided-revenue-not-a-source.csv')

    def test_booked_rows_are_booked(self):
        for d, r in self.reg.items():
            for b in filter(None, r['booked_as'].split(';')):
                if b.startswith('funds:'):
                    self.assertIn(b[6:], self.funds, (d, b))
                    self.assertIn(d, self.funds[b[6:]]['label'] + self.funds[b[6:]]['basis'], (d, b))   # the row cites its decision
                elif b.startswith('switch:'):
                    self.assertIn(b[7:], self.doc['switches'], (d, b))
                elif b == 'health_contribution_base_rate':
                    self.assertIn('path', self.doc[b], d)
                else:
                    self.assertIn(b, self.paths, (d, b))
                    self.assertGreater(self.paths[b], 0.05, (d, b))   # it books money in some year

    def test_the_cut_is_at_the_attribution(self):
        # the headline may name Espen before the attribution; the cut keeps it
        head = ATTRIBUTION.split('**The debt package is P4 as Espen chose it: the AGI surtax.** Espen, December 5, page')[0]
        self.assertIn('surtax', head)
        self.assertNotIn('page', ATTRIBUTION.split('A rule. Espen, in chat, December 6: "page"')[0])

    def test_wider_net(self):
        # stage G step 13: headlines that name only a deduction, credit or exclusion are caught too
        for h in ('the small business stock exclusion stays', 'the adult credit ends', 'a cap on the deduction'):
            self.assertTrue(KEYWORDS.search(h), h)

    def test_revenue_items_are_registered(self):
        named = {b for r in self.reg.values() for b in r['booked_as'].split(';')}
        for it in self.doc['items']:
            if (it['side'] == 'revenue' and it['dec'].startswith('DEC-')) or it.get('from') == 'fiscal_revision':
                self.assertIn(it['id'], named, it['id'])


if __name__ == '__main__':
    unittest.main()
