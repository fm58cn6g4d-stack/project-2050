"""Unbooked FAM-1.01 illustration for births in CY2029 and CY2030.

The reported increment replaces one ordinary under-six month. Payments fall
one month after registration. All births in the specified resident cohort
qualify at the maximum in this illustration. See NEWBORN.md for the bridge.
"""
import json
from pathlib import Path
import sys

from census.flows import METADATA as BIRTH_SOURCE, resident_births

# Use the household rule's price series and the fiscal bridge's FY convention.
TOOLS = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(TOOLS / "household"))
from params import econ

sys.path.insert(0, str(TOOLS.parent / "bookings"))
from fy2029_cash import fiscal_year


def payments(year):
    """The household rule's indexed base and its FAM-1.01 replacement, dollars."""
    prior_index = econ("cpiu", year - 1) / econ("cpiu", 2024)
    base = 300 + 10 * round(300 * (prior_index - 1) / 10)
    ordinary = 6 * base // 5
    newborn = 8 * base
    return dict(base=base, ordinary_under_six=ordinary, newborn=newborn,
                increment=newborn - ordinary)


def _paid_fy(year, month, registration_lag_months):
    """Birth month plus the assumed registration lag plus one payment month."""
    elapsed = month - 1 + registration_lag_months + 1
    return fiscal_year(year + elapsed // 12, 1 + elapsed % 12)


def scenario(passage_month, registration_lag_months):
    """Allocate source-year flows uniformly and carry the two cohorts to payment."""
    if type(passage_month) is not int or not 1 <= passage_month <= 12:
        raise ValueError("passage_month must be a month in 2029")
    if type(registration_lag_months) is not int or registration_lag_months < 0:
        raise ValueError("registration lag must be a nonnegative whole number of months")
    cohorts = {}
    for year in (2029, 2030):
        amounts = payments(year)
        first = passage_month if year == 2029 else 1
        annual_births = 0
        cash = {}
        for month in range(1, 13):
            # Census component years end June 30. The original counts are
            # annual. Monthly values used for cash timing are assumptions.
            births = resident_births(year + (month > 6)) / 12
            annual_births += births
            if month >= first:
                fy = _paid_fy(year, month, registration_lag_months)
                cash[fy] = cash.get(fy, 0) + births * amounts["increment"]
        cohorts[year] = dict(monthly_rule_dollars=amounts,
                             full_calendar_year_births=annual_births,
                             full_calendar_year_increment_dollars=annual_births * amounts["increment"],
                             from_effective_date_increment_dollars=sum(cash.values()),
                             cash_by_fy_dollars=cash)
    cash_by_fy = {}
    for cohort in cohorts.values():
        for fy, amount in cohort["cash_by_fy_dollars"].items():
            cash_by_fy[fy] = cash_by_fy.get(fy, 0) + amount
    return dict(status="unbooked maximum for modeled resident cohorts before phase-outs",
                birth_source=BIRTH_SOURCE["table"], birth_vintage=BIRTH_SOURCE["vintage"],
                universe=BIRTH_SOURCE["universe"], price_basis="nominal dollars of birth year",
                monthly_allocation="1/12 of July-June flow per month; working assumption",
                effective_date="first day of passage month; no earlier births included",
                passage_month_2029=passage_month, registration_lag_months=registration_lag_months,
                cash_by_fy_dollars=cash_by_fy, cohorts_by_birth_year=cohorts)


if __name__ == "__main__":
    cases = [scenario(month, lag) for month in (2, 4) for lag in (0, 1)]
    print(json.dumps(cases, indent=2))
