#!/usr/bin/env python3
"""Tests for rules_in_force.py. Run: python3 models/registry/test_rules_in_force.py"""
import unittest

import rules_in_force as R

KNOWN = ['DEC-2026-11-25-13', 'DEC-2026-12-03-01', 'DEC-2026-12-03-03']
RULE = {'topic': 'Goals and tests', 'rule': 'Debt under 100% by FY2056', 'decisions': 'DEC-2026-12-03-01'}
OLD = {'decision': 'DEC-2026-11-25-13', 'status': 'superseded', 'replaced_by': 'DEC-2026-12-03-01', 'note': 'replaced'}


class Checks(unittest.TestCase):
    def test_the_committed_files_are_clean_and_the_page_is_short(self):
        rules, status = R.table(R.read(R.RULES)), R.table(R.read(R.STATUS))
        self.assertEqual(R.check(rules, status, R.logged(R.read(R.LOG))), [])
        self.assertLessEqual(len(R.page(rules, status).split()), R.WORD_LIMIT)

    def test_a_rule_cannot_rest_on_a_replaced_or_withdrawn_decision(self):
        self.assertEqual(R.check([RULE], [OLD], KNOWN), [])
        stale = dict(RULE, decisions='DEC-2026-11-25-13')
        self.assertTrue(any('which is superseded' in e for e in R.check([stale], [OLD], KNOWN)))
        gone = {'decision': 'DEC-2026-12-03-03', 'status': 'withdrawn', 'replaced_by': '', 'note': 'withdrawn'}
        self.assertTrue(any('which is withdrawn' in e for e in R.check([dict(RULE, decisions='DEC-2026-12-03-03')], [gone], KNOWN)))
        changed = dict(OLD, status='changed')
        self.assertEqual(R.check([stale], [changed], KNOWN), [])           # changed: in force as amended

    def test_rules_and_statuses_must_point_at_real_decisions(self):
        self.assertTrue(any('not in the decision log' in e for e in R.check([dict(RULE, decisions='DEC-2026-12-09-01')], [], KNOWN)))
        self.assertTrue(any('at least one decision' in e for e in R.check([dict(RULE, decisions='')], [], KNOWN)))
        self.assertTrue(any('topic' in e for e in R.check([dict(RULE, topic='Misc')], [], KNOWN)))
        self.assertTrue(any('not in the decision log' in e for e in R.check([RULE], [dict(OLD, decision='DEC-2026-01-01-01')], KNOWN)))

    def test_a_replacement_is_named_real_and_later(self):
        self.assertTrue(any('names the decision' in e for e in R.check([RULE], [dict(OLD, replaced_by='')], KNOWN)))
        self.assertTrue(any('not in the decision log' in e for e in R.check([RULE], [dict(OLD, replaced_by='DEC-2026-12-09-01')], KNOWN)))
        back = {'decision': 'DEC-2026-12-03-01', 'status': 'superseded', 'replaced_by': 'DEC-2026-11-25-13', 'note': 'x'}
        self.assertTrue(any('not later' in e for e in R.check([], [back], KNOWN)))
        self.assertTrue(any('appears twice' in e for e in R.check([RULE], [OLD, OLD], KNOWN)))
        self.assertTrue(any('what changed' in e for e in R.check([RULE], [dict(OLD, note='')], KNOWN)))
        self.assertTrue(any('status' in e for e in R.check([RULE], [dict(OLD, status='old')], KNOWN)))

    def test_the_page_lists_rules_by_topic_and_what_is_no_longer_in_force(self):
        text = R.page([RULE], [OLD])
        self.assertIn('## Goals and tests', text)
        self.assertIn('- Debt under 100% by FY2056. `DEC-2026-12-03-01`', text)
        self.assertIn('| `DEC-2026-11-25-13` | superseded | `DEC-2026-12-03-01` | replaced |', text)
        self.assertNotIn('## How sessions work', text)                      # a topic with no rules is left out


if __name__ == '__main__':
    unittest.main()
