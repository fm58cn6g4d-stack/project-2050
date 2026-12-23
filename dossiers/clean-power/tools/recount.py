"""Clean power: the decided set on the general fund, recounted on the rows the budget model books now.

Role: section 6, part 1b (`dossiers/clean-power/6-cost.md`). It sums each row's primary-deficit effect, by fiscal year,
from the budget model's audit lines (`legacy/sources/recovery-budget-audit.csv`, case `mixed`): part 1's lines, which
the November booking folded memo 1 B's two rows into (CX and CLI-5), plus the dossier's rows booked since. It reads
only; nothing in `models/` changes. Nominal $ billion, a cost positive; FY y runs from October of y-1.

Run from the repository root:  python3 dossiers/clean-power/tools/recount.py
"""
import collections, csv, os

ROOT = os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", ".."))
AUDIT = os.path.join(ROOT, "legacy", "sources", "recovery-budget-audit.csv")
S17 = "Settlement S17: PH-3: the clean-energy credits (CLI-1) held at their FY2037 level in FY2038-39"
LINES = [
    ("Fee and dividend accounting, with memo 1 B's offset", ["CX", "CXP", "CLI-2O"]),
    ("Credits and industry", ["CLI-1", "CLI-9"]),
    ("The credits held at their FY2037 level in FY2038-39", [S17]),
    ("Standards", ["CLI-3"]),
    ("Grid, first tranche", ["CLI-10G"]),
    ("Bills and add-ons, with memo 1 B's lost share", ["CLI-5", "CLI-5L", "CLI-5W"]),
    ("Adaptation", ["CLI-7", "CLI-7K", "CLI-7C", "CLI-7N"]),
    ("Farms and forests", ["CLI-13A", "CLI-13F"]),
    ("Second tranche and builder of last resort", ["CLI-10"]),
    ("The bill credit from FY2040", ["CLI-5H"]),
    ("The transition guarantee", ["CLI-11"]),
    ("The transition share kept from FY2040", ["C1T"]),
    ("The standard's payments: the offset", ["CXA"]),
    ("The standard's payments as general-fund receipts", ["C3A"]),
    ("The retrofit credit", ["CLI-4R"]),
    ("Permitting staff", ["CLI-14P"]),
    ("The December 22 answers (#753)", ["CLI-5H1", "CLI-1R1", "CLI-11R1", "CLI-5HA", "CLI-1HC"]),
]
W = range(2030, 2040)


def audit():
    rows = collections.defaultdict(lambda: collections.defaultdict(float))
    with open(AUDIT, newline="") as f:
        for r in csv.DictReader(f):
            if r["case"] == "mixed":
                rows[r["line"]][int(r["year"])] += float(r["primary_deficit_change_bn"])
    return rows


def main():
    a = audit()
    missing = [i for _, ids in LINES for i in ids if i not in a]
    if missing:
        raise SystemExit(f"rows not in the audit: {missing}")
    tw = t40 = 0.0
    print(f"{'Line':55s} {'FY2030-39':>10s} {'FY2040':>8s}")
    for name, ids in LINES:
        w = sum(a[i][y] for i in ids for y in W)
        f = sum(a[i][2040] for i in ids)
        tw, t40 = tw + w, t40 + f
        print(f"{name:55s} {w:10.1f} {f:8.1f}")
    print(f"{'The decided set on the general fund, booked':55s} {tw:10.1f} {t40:8.1f}")
    ids = [i for _, g in LINES for i in g]
    print("By year, FY2030-40:", ", ".join(f"{sum(a[i][y] for i in ids):.1f}" for y in range(2030, 2041)))
    fy29 = {i: round(a[i][2029], 2) for i in ids if a[i][2029]}
    fy29.update({l.split(": ")[1].split(" (")[0]: round(v[2029], 2) for l, v in a.items()
                 if l.startswith("FY2029 line: ") and l.split(": ")[1].split(" (")[0] in ids})
    print("FY2029 lines (outside the window):", fy29)


if __name__ == "__main__":
    main()
