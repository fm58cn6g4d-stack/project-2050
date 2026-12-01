#!/usr/bin/env python3
"""crosswalk_candidates.py: draft rows for the OMB-to-CBO account crosswalk (R24.3b).

Role: a drafting aid, run by hand. It lists accounts that have OMB history (FY2010-2025) and no CBO projection,
or a CBO projection (FY2026-2036) and no OMB history, before the crosswalk is applied, and proposes one-to-one
matches by two rules; it prints proposals that `models/data/budget/accounts/crosswalk.csv` does not yet hold.
A person reviews each proposal before it goes into the crosswalk; nothing here is read by the build.
Status: R24.3b. Standard library only.

  python3 models/tools/budget/accounts/crosswalk_candidates.py            # proposals not yet in crosswalk.csv
  python3 models/tools/budget/accounts/crosswalk_candidates.py --all      # every proposal

Rules (both require the same BEA category and a one-to-one pairing):
  same-main-account  the same main account code, a different Treasury agency code (OMB's database files most small
                     independent agencies under 095; CBO's file uses each agency's own code), titles at least 80% alike
                     and agency names at least 85% alike
  same-title         the same title once punctuation and parentheses are removed, and the same agency name
"""
import argparse, collections, csv, difflib, os, re, sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
sys.path.insert(0, os.path.dirname(HERE))
import build_ledger as BL   # noqa: E402
import ledger as L          # noqa: E402


# Proposals reviewed and turned down, with the reason (kept here so they are not proposed again)
REJECTED = {
    ("069-8107:mandatory", "069-1308:mandatory"): "CBO's 069-1308 mandatory is the 2025 law's new FAA facilities money; "
    "OMB's 069-8107 is the Airport and Airway Trust Fund's facilities account, which CBO projects as discretionary",
}


def norm(t):
    t = re.sub(r"\(.*?\)", "", t.lower())
    return " ".join(re.sub(r"[^a-z0-9 ]", " ", t).split())


def keyed(lines, y):
    """{account key: {title, agency, bea, v (outlays in year y)}} from raw ledger lines (no crosswalk)."""
    out = collections.OrderedDict()
    for l in lines:
        if l["kind"] != "outlay":
            continue
        k = L.account_key(l)
        e = out.setdefault(k, {"title": l["title"], "agency": l["agency"], "bea": l["bea_category"], "v": 0.0})
        e["v"] += float(l["FY%d" % y] or 0)
    return out


def proposals():
    cbo = keyed(BL.cbo_lines(), 2026)
    omb = keyed(BL.omb_lines(BL.OMB_OUTLAYS, "outlay"), 2025)
    omb_only = {k: e for k, e in omb.items() if k not in cbo}
    cbo_only = {k: e for k, e in cbo.items() if k not in omb}
    found = []
    for rule in ("same-main-account", "same-title"):
        taken_o = {o for o, _, _ in found}
        taken_c = {c for _, c, _ in found}
        cand = collections.defaultdict(list)
        for o, eo in omb_only.items():
            if o in taken_o:
                continue
            for c, ec in cbo_only.items():
                if c in taken_c or ec["bea"] != eo["bea"]:
                    continue
                if rule == "same-main-account":
                    fo, fc = o.split(":")[0], c.split(":")[0]
                    ok = (re.fullmatch(r"\d{3}-\d{4}", fo) and re.fullmatch(r"\d{3}-\d{4}", fc) and fo[4:] == fc[4:]
                          and fo[:3] != fc[:3]
                          and difflib.SequenceMatcher(None, norm(eo["title"]), norm(ec["title"])).ratio() >= 0.8
                          and difflib.SequenceMatcher(None, eo["agency"].lower(), ec["agency"].lower()).ratio() >= 0.85)
                else:
                    ok = norm(eo["title"]) == norm(ec["title"]) and eo["agency"].lower()[:30] == ec["agency"].lower()[:30]
                if ok:
                    cand[o].append(c)
        back = collections.Counter(c for cs in cand.values() for c in cs)
        for o, cs in cand.items():
            if len(cs) == 1 and back[cs[0]] == 1 and (o, cs[0]) not in REJECTED:
                found.append((o, cs[0], rule))
    return found, omb, cbo


def main():
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("--all", action="store_true")
    a = ap.parse_args()
    have = set()
    path = os.path.join(BL.OUT_DEFAULT, "crosswalk.csv")
    if os.path.exists(path) and not a.all:
        with open(path, newline="") as f:
            have = {r["omb_account"] for r in csv.DictReader(f)}
    found, omb, cbo = proposals()
    w = csv.writer(sys.stdout, lineterminator="\n")
    w.writerow(["omb_account", "cbo_account", "rule", "omb_title", "cbo_title", "omb_fy2025", "cbo_fy2026"])
    for o, c, rule in found:
        if o not in have:
            w.writerow([o, c, rule, omb[o]["title"], cbo[c]["title"], round(omb[o]["v"]), round(cbo[c]["v"])])


if __name__ == "__main__":
    main()
