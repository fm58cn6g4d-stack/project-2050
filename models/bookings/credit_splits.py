#!/usr/bin/env python3
"""credit_splits.py: the outlay share of the plan's refundable credits on CBO's convention (DEC-2026-12-02-03).

Role: derives the shares `models/data/budget/accounts/policy-accounts.csv` uses to show part of a credit the budget
model books as an outlay as lower receipts instead: on CBO's convention the part of a refundable credit above a
household's tax liability is an outlay and the rest is lower receipts. Presentation only: the deficit does not change,
and nothing in the budget model's own inputs moves. Status: booked (queued bookings, December 2026).

- **FAM-1**: from the household model's own tax units, as `DEC-2026-12-02-03` asks.
  The plan's row is the increment over the current child credit, so the share is the increment's: (the child
  benefit's part above each unit's income tax before credits, less today's refundable part) over (the benefit
  less today's credit), on the 2029 baseline households at full take-up. One share for every year (an estimate:
  liabilities move a little with bracket indexing). The child benefit offsets tax before the earned income credit,
  as the child credit does today.
- **FAM-1E** (FAM-1's 2029 start) is not the new benefit's increment: its FY2030 cash is January 2029's old child
  credit, kept for the month before passage, plus the delivery lines' carryover (`fy2029_cash.py`, child_flows and
  child_delivery). So it splits on those parts (`fam1e_shares`): the old credit's nonrefundable share is lower
  receipts, its refundable share an outlay of the child credit account, and the delivery carryover an outlay on
  FAM-1's delivery account (Codex's P2 on #562).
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


def fam1e_shares():
    """FAM-1E's FY2030 parts, as shares of its booked FY2030 cash: (lower receipts, child-credit outlay, delivery)."""
    sys.path.insert(0, HERE)
    import fy2029_cash as c
    import json
    hh = json.loads((c.ROOT / 'models/data/fy2029-cash-estimates.json').read_text())['household']
    fiscal = c.module('fy29_fiscal', 'models/tools/budget/engine/fiscal-model.py')
    b = fiscal.read_baseline(c.ROOT / 'models/data/fiscal-baseline.csv')
    _, amount, profile = next(x for x in fiscal.PR.COMPONENTS['FAM-1'] if x[0] == 'benefit')
    benefit = fiscal.row_path(b, amount, profile)[2030]
    child = c.child_flows(hh, benefit, c.BOOKED_CHILD_PASSAGE)['delta_net_budget'][2030]
    delivery = c.child_delivery(c.BOOKED_CHILD_PASSAGE)[2030]
    kept = (1 - (13 - c.BOOKED_CHILD_PASSAGE) / 12) * hh['current_credit_bn']     # January's old credit
    total = child + delivery
    nonref = kept * hh['current_nonrefundable_bn'] / hh['current_credit_bn']
    return nonref / total, (child - nonref) / total, delivery / total


def main():
    s, d = fam1_outlay_share()
    print("FAM-1 increment, outlay share %.3f (receipts %.3f); 2029, $B: %s" % (
        s, 1 - s, {k: round(v, 1) for k, v in d.items()}))
    print("FAM-1E FY2030 shares (receipts, child-credit outlay, delivery): %.4f %.4f %.4f" % fam1e_shares())
    for k, v in CLI1_SHARES.items():
        print("CLI-1 %s: outlay share %.2f" % (k, v))


if __name__ == "__main__":
    main()
