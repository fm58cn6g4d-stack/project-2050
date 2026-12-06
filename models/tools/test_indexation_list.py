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

    def test_a_planned_indexing_beats_a_description_of_current_law(self):
        got = classes('The $20 general and $65 earned income exclusions, which are not indexed, indexed to prices from January 2030.')
        self.assertEqual([c for _, c, _ in got], ['indexed', 'indexed'])

    def test_each_amount_reads_its_own_words_first(self):
        got = classes('The fee is $50 not indexed, $70 indexed from 2031.')
        self.assertEqual([c for _, c, _ in got], ['not indexed', 'indexed'])

    def test_more_phrases(self):
        self.assertEqual(classes('A $500 credit, inflation-adjusted.')[0][1], 'indexed')
        # fiscal-year dollars describe cost estimates ("about $6.7 billion ... in FY2040 dollars"), not indexing
        self.assertEqual(classes('About $6.7 billion in FY2040 dollars.')[0][1], 'not stated')
        self.assertEqual(classes('A $500 credit, in nominal terms.')[0][1], 'not indexed')

    def test_dollars_of_a_year_count_as_tied_to_prices(self):
        self.assertEqual(classes('The grant is $7,395 in 2025 dollars.')[0][1], 'indexed')

    def test_totals_are_kept_apart(self):
        got = classes('The fund gets $2.5 billion a year and pays $400 a household; the program costs $105.8B.')
        self.assertEqual([s for _, _, s in got], ['appropriation or total', 'per person or threshold', 'appropriation or total'])

    def test_a_range_keeps_its_shared_magnitude(self):
        got = classes('About $1.5-3 billion a year, and $0.14-0.26 billion for the rest.')
        self.assertEqual([(a, s) for a, _, s in got], [('$1.5-3 billion', 'appropriation or total'),
                                                       ('$0.14-0.26 billion', 'appropriation or total')])

    def test_thresholds_stay_thresholds_at_any_size(self):
        got = classes('The 2025 law\'s $1,000,000 home equity limit; no federal funds for a project of $100,000,000 or more; '
                      'a tax on wealth above $50 million; not more than $25,000,000,000 appropriated.')
        self.assertEqual([s for _, _, s in got], ['per person or threshold'] * 3 + ['appropriation or total'])

    def test_amounts_written_in_full_are_classed_by_size(self):
        got = classes('Obligations are limited to $80,971,000,000 in 2030; the fee is $1,250.')
        self.assertEqual([s for _, _, s in got], ['appropriation or total', 'per person or threshold'])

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
