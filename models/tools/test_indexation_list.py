#!/usr/bin/env python3
"""Tests for indexation_list.py. Run: python3 models/tools/test_indexation_list.py"""
import unittest

import indexation_list as X


def classes(text):
    return [(r['amount'], r['class'], r['scale']) for r in X.rows_for({'id': 'T-1.01', 'parameters': text}, 'toy')]


class Reading(unittest.TestCase):
    def test_the_nearest_words_decide(self):
        got = classes('The benefit is $300 a month, indexed to prices from 2024; the floor is $2,000 a year, not indexed.')
        self.assertEqual([(a, c) for a, c, _ in got], [('$300', 'indexed'), ('$2,000', 'not indexed')])

    def test_one_sentence_with_both(self):
        got = classes('The extra amount falls above $150,000, indexed from 2022, down to $166.67 a month (not indexed).')
        self.assertEqual([c for _, c, _ in got], ['indexed', 'not indexed'])

    def test_silence_is_not_stated_and_other_sentences_do_not_count(self):
        got = classes('A fee of $50 applies. Other amounts are indexed to prices.')
        self.assertEqual([(a, c) for a, c, _ in got], [('$50', 'not stated')])

    def test_dollars_of_a_year_count_as_tied_to_prices(self):
        self.assertEqual(classes('The grant is $7,395 in 2025 dollars.')[0][1], 'indexed')

    def test_totals_are_kept_apart(self):
        got = classes('The fund gets $2.5 billion a year and pays $400 a household; the program costs $105.8B.')
        self.assertEqual([s for _, _, s in got], ['appropriation or total', 'per person or threshold', 'appropriation or total'])

    def test_no_text_no_rows(self):
        self.assertEqual(X.rows_for({'id': 'T-1.02'}, 'toy'), [])


class Outputs(unittest.TestCase):
    def test_the_committed_provisions_are_read_and_the_page_counts_add_up(self):
        rows = X.collect()
        self.assertGreater(len(rows), 100)
        self.assertTrue(all(r['class'] in X.CLASSES for r in rows))
        text = X.page(rows)
        small = [r for r in rows if r['scale'] == 'per person or threshold']
        self.assertIn(f'| {len(small)} |', text)
        self.assertIn('not a legal review', text)
        self.assertEqual(X.csv_text(rows).count('\n'), len(rows) + 1)


if __name__ == '__main__':
    unittest.main()
