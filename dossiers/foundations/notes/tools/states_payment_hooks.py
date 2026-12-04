#!/usr/bin/env python3
"""States' payment: which legal hook for the opt-in redesign (follow-up to states-payment-recheck.md).

Analysis only: reads committed model files through states_payment_recheck.py, changes nothing, books nothing.
Prints the table that `dossiers/foundations/notes/states-payment-hook-designs.md` quotes. Run from the repository root:

    python3 dossiers/foundations/notes/tools/states_payment_hooks.py

Each case is an extra primary-deficit path (lost or forgone state payments) rolled into debt on top of the booked
plan, as in states_payment_recheck.py. "Upheld" and "struck" are the two legal outcomes; which is likelier is judgment,
stated in the note, not computed here.
"""
import importlib.util
from pathlib import Path

HERE = Path(__file__).resolve().parent
_s = importlib.util.spec_from_file_location("recheck", HERE / "states_payment_recheck.py")
R = importlib.util.module_from_spec(_s)
_s.loader.exec_module(R)

YB = R.YB
ALL, HEALTH, LTC = R.ALL, R.HEALTH, R.LTC


def k(path, share):
    return {y: share * path[y] for y in YB}


def add(*paths):
    return {y: sum(p.get(y, 0.0) for p in paths) for y in YB}


CASES = [
    ("Booked (for reference)", {}),
    ("(a) Residents' plan access, 100%: upheld, all states pay", {}),
    ("(a) struck: both payments lost", ALL),
    ("(b) LTC takeover hook at 90%; health on the drafted instrument: both upheld", k(LTC, 0.10)),
    ("(b) LTC hook upheld at 90%; health instrument struck", add(k(LTC, 0.10), HEALTH)),
    ("(c) A new grant: states decline (payment lost)", ALL),
    ("(d) Whole takeover at 90%: all states join", k(ALL, 0.10)),
    ("(d) at 90%, a fifth of the payment in holdout states that keep Medicaid (no added federal cost)", k(ALL, 0.10 * 0.8)),
    ("(d) at 90%, a fifth in holdouts whose residents move anyway, unpaid", add(k(ALL, 0.10 * 0.8), k(ALL, 0.20))),
]


def main():
    print("| Case | Forgone or lost, FY2040 ($B) | Debt FY2040 | Debt FY2056 |")
    print("|---|---|---|---|")
    for label, p in CASES:
        c = R.case(p)
        print("| %s | %.0f | %.1f%% | %.1f%% |" % (label, p.get(2040, 0.0), c[2040]["debt_pct"], c[2056]["debt_pct"]))
    print()
    print("Stakes, FY2040 ($B): both payments %.0f; health %.0f; LTC %.0f; 10%% retained share %.0f (LTC part %.0f)" % (
        ALL[2040], HEALTH[2040], LTC[2040], 0.1 * ALL[2040], 0.1 * LTC[2040]))
    print("Plan spending line FY2040 %.0f; LTC gross %.0f" % (R.PLAN_SPENDING[2040], R.LTC_GROSS[2040]))


if __name__ == "__main__":
    main()
