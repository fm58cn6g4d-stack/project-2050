"""Check replacement arithmetic, source intervals, and the birth-to-payment bridge."""
import unittest
from unittest.mock import patch

import newborn


class NewbornTests(unittest.TestCase):
    def test_actual_2029_rule(self):
        self.assertEqual(newborn.payments(2029),
                         dict(base=330, ordinary_under_six=396, newborn=2640, increment=2244))

    def test_payment_month_after_registration(self):
        self.assertEqual(newborn._paid_fy(2029, 8, 0), 2029)  # September payment
        self.assertEqual(newborn._paid_fy(2029, 8, 1), 2030)  # October payment
        self.assertEqual(newborn._paid_fy(2029, 9, 0), 2030)
        self.assertEqual(newborn._paid_fy(2029, 12, 0), 2030)
        self.assertEqual(newborn._paid_fy(2029, 9, 12), 2031)

    @patch.object(newborn, "resident_births", side_effect={2029: 1200, 2030: 2400, 2031: 3600}.__getitem__)
    def test_source_period_alignment_and_cohort_conservation(self, _):
        cohorts = newborn.scenario(2, 0)["cohorts_by_birth_year"]
        increment = newborn.payments(2029)["increment"]
        cy29 = cohorts[2029]
        self.assertEqual(cy29["full_calendar_year_births"], 1800)  # 6*100 + 6*200
        self.assertEqual(cy29["full_calendar_year_increment_dollars"], 1800 * increment)
        self.assertEqual(cy29["from_effective_date_increment_dollars"], 1700 * increment)
        self.assertEqual(cy29["cash_by_fy_dollars"],
                         {2029: (5 * 100 + 2 * 200) * increment, 2030: 4 * 200 * increment})
        cy30 = cohorts[2030]
        increment30 = newborn.payments(2030)["increment"]
        self.assertEqual(cy30["cash_by_fy_dollars"],
                         {2030: (6 * 200 + 2 * 300) * increment30, 2031: 4 * 300 * increment30})

    def test_reported_february_maxima(self):
        case = newborn.scenario(2, 0)
        cohort = case["cohorts_by_birth_year"][2029]
        self.assertEqual(round(cohort["full_calendar_year_births"]), 3652067)
        self.assertEqual(round(cohort["full_calendar_year_increment_dollars"] / 1e9, 3), 8.195)
        self.assertEqual(round(case["cash_by_fy_dollars"][2029] / 1e9, 3), 4.780)
        self.assertEqual(round(case["cash_by_fy_dollars"][2030] / 1e9, 3), 8.364)

    def test_prepassage_births_ineligible_even_if_paid_after_passage(self):
        # In the September case the first eligible birth is paid in October.
        cohort = newborn.scenario(9, 0)["cohorts_by_birth_year"][2029]
        self.assertEqual(set(cohort["cash_by_fy_dollars"]), {2030})

    def test_impossible_timing(self):
        for passage, lag in ((0, 0), (13, 0), (2, -1), (4, 0.5)):
            with self.subTest(passage=passage, lag=lag), self.assertRaises(ValueError):
                newborn.scenario(passage, lag)


if __name__ == "__main__":
    unittest.main()
