#!/usr/bin/env python3
"""climate_r1_booking.py: the money in Espen's December 22 climate answers.

Role: books the cost of `DEC-2026-12-22-03` to `-07` (the climate recommendations, moved toward R1) and of `-17` and
`-19` (two of the resident-delivery answers), on Espen's OK to book past the about 100.9% accepted (`DEC-2026-12-22-15`
for -03 to -07; -17 and -19 by the same rule). Status: booked (stage I, December 22, 2026). The sizing and what each row
leaves to other rows are in `dossiers/foundations/notes/climate-r1-booking.md`.

Five new rows, all on top of what is booked, none changing an existing row. The answers also move existing rows to R1
(CLI-5H, CLI-5L, CLI-11, the methane fee); the ledger's rails for those are the clean-up's last step
(`DEC-2026-12-22-12`), so they are not touched here.

- **CLI-5H1**, the bill credit's first winter (`-03`): the credit is enacted in R1 and first paid in winter 2029-30, a
  year before the booked first winter (2030-31, FY2031). One more winter at the credit's added amount above LIHEAP's
  base, $8B (memo 5 B: "$12 billion a year against LIHEAP's $4 billion"), nominal, in FY2030. Bill protection
  (CLI-5L) rides inside the credit and its booked line already starts in FY2030, so it adds nothing here.
- **CLI-1R1**, the power and storage credits from R1's enactment (`-05`): the energy model's central price
  (`dossiers/foundations/notes/climate-r1-power-credits-pricing.md`; a quarter of 2029's finished wind, solar and
  storage qualifying), by fiscal year. FY2038-39 are held at zero: the credits' FY2038-39 ceiling
  (`DEC-2026-11-25-03`, `-18`) is written into law over all of them, so wind's production credit for the 2029 projects
  falls inside it in those years. After FY2039 the ceiling no longer applies, so the row carries what the energy model
  still shows, year by year through FY2047 (`fiscal-after.csv`; the reviewer on #798): a little more wind built early.
- **CLI-11R1**, the worker guarantee from R1's enactment (`-06`): one more cohort of closures, February-September 2029 (FY2029; the booked FY2030 cohort covers October-December),
  on the dossier's own arithmetic (`dossiers/clean-power/tools/clean_power_path.py`: `guarantee_per_cohort`, the
  places' tax replacement falling 10 points a year, 3% and 2% growth). FY2029's part is in `fiscal-fy2029.csv`.
- **CLI-5HA**, HHS's LIHEAP office rebuilt (`-17`): about 30 staff and the records-match systems and technical
  assistance the automatic credit needs, $20M a year in FY2026 dollars from FY2029 (FY2029 in `fiscal-fy2029.csv`),
  grown with prices. Annual appropriations.
- **CLI-1HC**, the home efficiency and heat-pump credit (25C) for tax year 2029 (`-19`): one year a year early, about
  $3B, claimed on 2029 returns in FY2030 (JCT scored 25C's repeal at $21.2B through FY2034, EV-CLP-215, about $2.4B a
  year; refundable here, so a little more).

`-04` (the LIHEAP backstop) pays only if appropriations fall below the restored level, so it books nothing while
RST-LIHEAP is booked; `-07` (the methane fee in R1) keeps the booked charges from January 1, 2030, so it books nothing.

  python3 models/bookings/climate_r1_booking.py            # print the paths
  python3 models/bookings/climate_r1_booking.py --write    # write the rows into models/data/inputs and provisions.csv
"""
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import restorations as R   # noqa: E402  (the shared readers and the row writer)

ROOT, INPUTS, W = R.ROOT, R.INPUTS, R.W
sys.path.insert(0, os.path.join(ROOT, "dossiers", "clean-power", "tools"))

FIRST_WINTER_BN = 8.0      # CLI-5H1: one winter of the credit's added amount above LIHEAP's base (memo 5 B), FY2030
# CLI-1R1: the energy model's central case (a quarter of 2029's builds), nominal $B by fiscal year
# (climate-r1-power-credits-pricing.py; calendar year y paid in FY y+1); FY2038-39 inside the credits' ceiling
POWER_R1 = {2030: 3.21, 2031: -0.36, 2032: 0.72, 2033: 0.74, 2034: 0.73, 2035: 0.77, 2036: 0.52, 2037: 0.39,
            2038: 0.0, 2039: 0.0}   # MOD-energy 0.8.0 (line workers limit the grid; crews train from 2029); 3.21, -0.33, 0.71, 0.73, 0.74, 0.76, 0.54, 0.54 on 0.7.0; 3.15, 0.59, 0.71, 0.08, 1.49, 1.71, 1.96, 2.29 on 0.6.0; 3.13, 0.61, 0.70, 0.0, 0.07, 0.11, 0.49, 2.98 on 0.5.0; 6.63, 0.45, 0.46, 0.47, 0.48, 0.49, 0.5, 0.51 on 0.4.0
POWER_R1_UNCAPPED = {2038: 0.41, 2039: 1.27}   # what the ceiling absorbs (shown, not booked)
# FY2040 on (calendar 2039 on), the same run: wind's production credit on the wind built early, gone by FY2048
POWER_R1_AFTER = {2040: 0.57, 2041: 0.32, 2042: 0.33, 2043: 0.33, 2044: 0.34, 2045: 0.35, 2046: 0.26, 2047: 0.14}
COHORT_2029_SHARE = 8 / 12    # closures from R1's enactment (about February 2029) to September 2029: clean_power_path.py's
                              # profile is by fiscal year, so its booked FY2030 cohort already covers October-December 2029 (Codex's P2 on #753)
ADMIN_FY26_BN = 0.020      # CLI-5HA: HHS's LIHEAP office and the records match, FY2026 dollars
CREDIT_25C_BN = 3.0        # CLI-1HC: 25C for tax year 2029, paid in FY2030

DEC = {"CLI-5H1": "DEC-2026-12-22-03", "CLI-1R1": "DEC-2026-12-22-05", "CLI-11R1": "DEC-2026-12-22-06",
       "CLI-5HA": "DEC-2026-12-22-17", "CLI-1HC": "DEC-2026-12-22-19"}
OK = {"CLI-5H1": "DEC-2026-12-22-15", "CLI-1R1": "DEC-2026-12-22-15", "CLI-11R1": "DEC-2026-12-22-15",
      "CLI-5HA": "DEC-2026-12-22-17", "CLI-1HC": "DEC-2026-12-22-19"}


def guarantee_2029():
    """CLI-11R1 by fiscal year, FY2029-39 ($B nominal): the 2029 cohort on clean_power_path.py's arithmetic."""
    import clean_power_path as C
    n = C.PROFILE[2030] * COHORT_2029_SHARE
    w = C.guarantee_per_cohort(n)          # 2030 dollars, paid half in the closure year and half the next
    out = {}
    for y in range(2029, 2040):
        workers = (0.5 * w if y in (2029, 2030) else 0.0) * 1.03 ** (y - 2030)
        places = C.G["tax_per_year"] * n / 8000 * max(0.0, 1 - 0.1 * (y - 2029)) * 1.02 ** (y - 2030)
        out[y] = round(workers + places, 4)
    return out


def admin_path(F=None, B=None, X=None):
    """CLI-5HA by fiscal year FY2029-50, $B: FY2026 dollars grown with prices (the explorer's deflator, then the CPI)."""
    X = X or R.explorer()
    F = F or R.fiscal()
    B = B or F.read_baseline(os.path.join(ROOT, "models", "data", "fiscal-baseline.csv"))
    cpi = F.growth_index(B, "cpi")
    last = X.Y[-1]

    def defl(y):
        return X.defl[X.I[y]] if y <= last else X.defl[X.I[last]] * cpi[y] / cpi[last]
    return {y: ADMIN_FY26_BN * defl(y) / defl(2026) for y in range(2029, R.AFTER_LAST + 1)}, cpi


def paths():
    g = guarantee_2029()
    adm, cpi = admin_path()
    rows = {
        "CLI-5H1": {y: (FIRST_WINTER_BN if y == 2030 else 0.0) for y in W},
        "CLI-1R1": dict(POWER_R1),
        "CLI-11R1": {y: g[y] for y in W},
        "CLI-5HA": {y: round(adm[y], 4) for y in W},
        "CLI-1HC": {y: (CREDIT_25C_BN if y == 2030 else 0.0) for y in W},
    }
    fy2029 = {"CLI-11R1": g[2029], "CLI-5HA": round(adm[2029], 4)}
    out = {}
    for rid, p in rows.items():
        years = [round(p[y], 4) for y in W]
        mid = round(sum(years) / 1000, 6)
        perm = 0.0
        if rid == "CLI-5HA":
            v39 = years[-1] * (mid * 1000 / sum(years))
            perm = adm[2040] / (v39 * cpi[2040] / cpi[2039])
        out[rid] = dict(years=years, mid=mid, perm=perm, fy2029=fy2029.get(rid))
    return out


ROWS = [  # id, label, rail, category, kind, vehicle, appropriation
    ("CLI-5H1", "The automatic energy bill credit's first winter, 2029-30, enacted in R1 (DEC-2026-12-22-03)", "R1",
     "out_other_mandatory", "mandatory", "reconciliation", "direct_spending"),
    ("CLI-1R1", "The clean electricity credits (45Y, 48E) restored in R1 for projects beginning construction after "
     "enactment (DEC-2026-12-22-05)", "R1", "out_other_mandatory", "mandatory", "reconciliation", "direct_spending"),
    ("CLI-11R1", "The worker transition guarantee from R1's enactment: the 2029 closures (DEC-2026-12-22-06)", "R1",
     "out_other_mandatory", "mandatory", "reconciliation", "direct_spending"),
    ("CLI-5HA", "HHS's LIHEAP office rebuilt for the automatic bill credit, from FY2029 (DEC-2026-12-22-17)", "APPROPS",
     "out_disc_nondefense", "discretionary", "regular_appropriations", "annual"),
    ("CLI-1HC", "The home efficiency and heat-pump credit (25C) for tax year 2029, enacted in R1 (DEC-2026-12-22-19)",
     "R1", "out_other_mandatory", "mandatory", "reconciliation", "direct_spending"),
]
LEDGER_NOTE = {
    "CLI-5H1": "One more winter of the automatic bill credit at its added amount above LIHEAP's base ($8B, memo 5 B), "
               "winter 2029-30, FY2030 (DEC-2026-12-22-03; booked past about 100.9% on DEC-2026-12-22-15); bill "
               "protection (CLI-5L) rides inside it and is booked from FY2030 already; the CLI-5H and CLI-5L rails "
               "move to R1 in the clean-up's last step (DEC-2026-12-22-12)",
    "CLI-1R1": "45Y and 48E for wind, solar and storage beginning construction after R1's enactment and finished in "
               "2029 (DEC-2026-12-22-05; on DEC-2026-12-22-15): the energy model's central case, a quarter of 2029's "
               "builds qualifying (range a quarter to all: about $8-41B before the ceiling; climate-r1-power-credits-pricing.md); "
               "FY2038-39 inside the credits' ceiling (DEC-2026-11-25-03); FY2040-47 in fiscal-after.csv",
    "CLI-11R1": "The transition guarantee's 2029 cohort, closures from R1's enactment (DEC-2026-12-22-06; on "
                "DEC-2026-12-22-15): workers paid over two years and the places' tax replacement over ten, on "
                "clean_power_path.py's arithmetic; FY2029's part in fiscal-fy2029.csv",
    "CLI-5HA": "HHS's LIHEAP office rebuilt (DEC-2026-12-22-17): about 30 staff, the records match and technical "
               "assistance to states and tribes for the automatic credit, $20M a year in FY2026 dollars from FY2029, "
               "grown with prices (an estimate; climate-r1-booking.md)",
    "CLI-1HC": "25C for tax year 2029 (DEC-2026-12-22-19): one year early, claimed on 2029 returns in FY2030, about $3B "
               "(JCT scored 25C's repeal at $21.2B through FY2034, EV-CLP-215; refundable here)",
}
ACCOUNTS = {  # policy-accounts.csv rows: (account line, share, basis)
    "CLI-5H1": [("NEW-075-1502-M", "1", "CLI-5H1, the bill credit's first winter, through LIHEAP's state and tribal "
                 "grantees (HHS), as CLI-5H (DEC-2026-12-22-03; models/bookings/climate_r1_booking.py)")],
    "CLI-1R1": [("CBO-020-0963-0-1-271-M-OTH", "0.05", "CLI-1R1, the R1 power credits by elective payment, on "
                 "CLI-1's non-vehicle split (0.05 paid out; DEC-2026-12-22-05; models/bookings/climate_r1_booking.py)"),
                ("REC-REV_CORPORATE", "0.95", "CLI-1R1, the R1 power credits claimed against tax liability (0.95, "
                 "CLI-1's non-vehicle split): lower receipts on CBO's convention (DEC-2026-12-22-05)")],
    "CLI-11R1": [("UNALLOCATED", "", "the 2029 cohort of the transition guarantee, placed as CLI-11 is "
                  "(DEC-2026-12-22-06; models/bookings/climate_r1_booking.py)")],
    "CLI-5HA": [("CBO-075-1536-0-1-506-D-NDF", "1", "HHS's LIHEAP office (ACF program direction) rebuilt for the "
                 "automatic credit (DEC-2026-12-22-17; models/bookings/climate_r1_booking.py)")],
    # 25C is refundable here, so on CBO's convention the part above a household's liability is an outlay
    # (credit_splits.py; Codex's P2 on #753): the plan presents 25C from 2030 inside CLI-1's non-vehicle credits at
    # 0.05 outlay, so its 2029 year takes the same split, an estimate (credit_splits.CLI1_SHARES["non_vehicle"])
    "CLI-1HC": [("CBO-020-0963-0-1-271-M-OTH", "0.05", "25C for tax year 2029, the part above households' liability "
                 "paid out (0.05, CLI-1's non-vehicle split, credit_splits.py; DEC-2026-12-22-19)"),
                ("REC-REV_INDIVIDUAL", "0.95", "25C for tax year 2029, claimed against liability on individual returns "
                 "(0.95): lower individual income tax receipts on CBO's convention (DEC-2026-12-22-19; "
                 "models/bookings/climate_r1_booking.py)")],
}


def write_inputs(x):
    led, prof, yrs, spec, acc = [], [], [], [], []
    for rid, label, rail, cat, kind, vehicle, approp in ROWS:
        r = x[rid]
        cpi_row = rid == "CLI-5HA"
        led.append(dict(id=rid, legacy_id="—", bill=label, domain="Climate",
                        source="models/bookings/climate_r1_booking.py", rail=rail, channel="General fund",
                        cost_lo=f"{r['mid']:.6f}", cost_mid=f"{r['mid']:.6f}", cost_hi=f"{r['mid']:.6f}",
                        own_revenue_mid="0", basis="estimate", note=LEDGER_NOTE[rid],
                        floor_days="0", felt_months="12", durability="70",
                        target="2029-02" if rail == "R1" else "2029-12"))   # R1's window (test_calendar.py)
        prof.append(dict(table="bill", id=rid, cat=cat, start="", ramp="1", grow="cpi" if cpi_row else "gdp", end="",
                         perm=f"{r['perm']:.6f}", fade="", unified_zero="",
                         basis="%s (fiscal-years.csv; climate_r1_booking.py); %s" % (
                             "perm fitted so FY2040 is the row's, then prices" if cpi_row else
                             "after FY2039, fiscal-after.csv" if rid == "CLI-1R1" else "nothing after FY2039",
                             DEC[rid])))
        yrs.append({"id": rid, **{f"y{y}": f"{v:g}" for y, v in zip(W, r["years"])},
                    "note": "climate_r1_booking.py (%s): %s; $B by federal fiscal year" % (DEC[rid], label)})
        spec.append(dict(id=rid, table="bill", parent="", label=label, in_model="yes", category=cat, kind=kind,
                         vehicle=vehicle, vehicle_source="ledger rail %s" % rail, appropriation=approp,
                         budget_authority="outlays" if kind == "mandatory" else "none", spendout_group="",
                         method="years", start="2030", ramp="1", indexation="cpi" if cpi_row else "gdp",
                         indexation_basis="model", expiry="none", expiry_basis="model",
                         continues_after_2039=f"{r['perm']:.6f}", fade="0.0", unified="same",
                         asm_ids=R.ASM_D if cpi_row else R.ASM_D.replace("ASM-CPI-PATH", "ASM-GDP-PATH"),
                         notes="Profile: %s (fiscal-years.csv; models/bookings/climate_r1_booking.py; %s)" % (
                             label, DEC[rid])))
        for i, (line, share, basis) in enumerate(ACCOUNTS[rid]):
            acc.append(dict(policy_id=rid, kind="outlay", component="", years="", account_line=line, share=share,
                            basis=basis, _key="%s|%s" % (rid, line)))
    R._patch(os.path.join(INPUTS, "ledger-bills.csv"), led)
    R._patch(os.path.join(INPUTS, "fiscal-profiles.csv"), prof, match=("table", "bill"))
    R._patch(os.path.join(INPUTS, "fiscal-years.csv"), yrs)
    R._patch(os.path.join(INPUTS, "fiscal-after.csv"), [
        {"id": "CLI-1R1", **{f"y{y}": f"{POWER_R1_AFTER.get(y, 0.0):g}" for y in range(2040, R.AFTER_LAST + 1)},
         "note": "climate_r1_booking.py (DEC-2026-12-22-05): the R1 power credits after the window, year by year from the "
                 "energy model (climate-r1-power-credits-pricing.py; calendar year y paid in FY y+1); nothing from FY2048; $B"}])
    R._patch(os.path.join(ROOT, "models", "data", "budget", "provisions.csv"), spec)
    fy29 = [dict(id=rid, fy2029_bn=f"{x[rid]['fy2029']:.2f}", treatment="added", status="priced",
                 source="%s; models/bookings/climate_r1_booking.py" % DEC[rid],
                 note="Stage I climate booking: %s; FY2030 on in fiscal-years.csv" % (
                     "the guarantee's 2029 closures, from R1's enactment" if rid == "CLI-11R1"
                     else "HHS's LIHEAP office rebuilt in the FY2029 appropriations"))
            for rid in ("CLI-11R1", "CLI-5HA")]
    R._patch(os.path.join(INPUTS, "fiscal-fy2029.csv"), fy29)
    pa = os.path.join(ROOT, "models", "data", "budget", "accounts", "policy-accounts.csv")
    have = open(pa, encoding="utf-8").read()
    with open(pa, "a", encoding="utf-8") as f:
        import csv
        w = csv.writer(f, lineterminator="\n")
        if not have.endswith("\n"):
            f.write("\n")
        for a in acc:
            if "\n%s,outlay,,,%s," % (a["policy_id"], a["account_line"]) not in have:
                w.writerow([a["policy_id"], a["kind"], a["component"], a["years"], a["account_line"], a["share"],
                            a["basis"]])


def main():
    x = paths()
    total = 0.0
    for rid, r in x.items():
        s = sum(r["years"])
        total += s + (r["fy2029"] or 0.0)
        print("%-9s FY2029 %s, FY2030 %.3f, FY2031 %.3f, FY2035 %.3f, FY2030-39 %.3f; perm %.6f" % (
            rid, "%.3f" % r["fy2029"] if r["fy2029"] is not None else "  —  ", r["years"][0], r["years"][1],
            r["years"][5], s, r["perm"]))
    print("CLI-1R1 after the window: FY2040 %.2f, FY2041-47 %.2f" % (
        POWER_R1_AFTER[2040], sum(v for y, v in POWER_R1_AFTER.items() if y > 2040)))
    print("All five: FY2029-39 %.2f ($B); the ceiling absorbs CLI-1R1's FY2038-39 %.2f" % (
        total, sum(POWER_R1_UNCAPPED.values())))
    if "--write" in sys.argv:
        write_inputs(x)
        print("written")


if __name__ == "__main__":
    main()
