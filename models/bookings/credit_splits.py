#!/usr/bin/env python3
"""credit_splits.py: the outlay share of the plan's refundable credits on CBO's convention (DEC-2026-12-02-03).

Role: derives the shares `models/data/budget/accounts/policy-accounts.csv` uses to show part of a credit the budget
model books as an outlay as lower receipts instead: on CBO's convention the part of a refundable credit above a
household's tax liability is an outlay and the rest is lower receipts. Presentation only: the deficit does not change,
and nothing in the budget model's own inputs moves. Status: booked (queued bookings, December 2026).

- **FAM-1** (and FAM-1E, its 2029 start): from the household model's own tax units, as `DEC-2026-12-02-03` asks.
  The plan's row is the increment over the current child credit, so the share is the increment's: (the child
  benefit's part above each unit's income tax before credits, less today's refundable part) over (the benefit
  less today's credit), on the 2029 baseline households at full take-up. One share for every year (an estimate:
  liabilities move a little with bracket indexing). The child benefit offsets tax before the earned income credit,
  as the child credit does today.
- **CLI-1**: the household model has no business liabilities, so each part takes the nearest existing credit's
  outlay share, labeled an estimate (`CLI1_SHARES`).

  python3 models/bookings/credit_splits.py         # print the shares
"""
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.normpath(os.path.join(HERE, "..", ".."))
HOUSEHOLD = os.path.join(ROOT, "models", "tools", "household")

# CLI-1's parts (policy-accounts.csv splits the line 0.55 non-vehicle, 0.45 vehicle) and the outlay share of the
# nearest existing credit, each an estimate:
CLI1_SHARES = {
    # The investment and production credits (sections 48 and 45, by elective payment): CBO, "Business Tax Credits for
    # Wind and Solar Power" (April 2025, publication 61329): outlays are $14B, 5 percent, of their $308B cost over
    # 2026-2035 in the January 2025 baseline; the rest is lower income tax receipts.
    "non_vehicle": 0.05,
    # The clean vehicle credits transferred to dealers at the point of sale (sections 30D and 25E): Treasury's first
    # data for January 1 to February 6, 2024, about 19,500 transfers (payments to dealers, outlays) against 5,500
    # sales claimed as ordinary nonrefundable credits (CRS IF12600, April 2026): 78 percent by count.
    "vehicle": 0.78,
}


def fam1_outlay_share():
    """The FAM-1 increment's outlay share on CBO's convention, from the household model's 2029 tax units."""
    sys.path.insert(0, HOUSEHOLD)
    from budget import baseline
    from rules import afa_child_benefit
    b = baseline(2029)
    new_tot = new_out = old_tot = old_out = 0.0
    for u in b["units"]:
        w = u["weight"]
        benefit = afa_child_benefit(u, b["law"]) + u["t_ctc_total"]
        new_tot += w * benefit
        new_out += w * max(benefit - max(u["t_tax_before_credits"], 0.0), 0.0)
        old_tot += w * u["t_ctc_total"]
        old_out += w * u["t_actc"]
    return (new_out - old_out) / (new_tot - old_tot), dict(
        benefit_bn=new_tot / 1e9, benefit_outlay_bn=new_out / 1e9, current_credit_bn=old_tot / 1e9,
        current_refundable_bn=old_out / 1e9)


def main():
    s, d = fam1_outlay_share()
    print("FAM-1 increment, outlay share %.3f (receipts %.3f); 2029, $B: %s" % (
        s, 1 - s, {k: round(v, 1) for k, v in d.items()}))
    for k, v in CLI1_SHARES.items():
        print("CLI-1 %s: outlay share %.2f" % (k, v))


if __name__ == "__main__":
    main()
