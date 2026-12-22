#!/usr/bin/env python3
"""consultation_booking.py: the consultation staff that permits wait on (DEC-2026-12-21-04).

Role: books Espen's December 21 answer to the Corps review's question 3 (`dossiers/foundations/notes/corps-review.md`,
#736): "Yes to questions 1-8 as recommended. And yes, some permitting hang ups are with noaa nmfs so that will need
funding too and may also be partially addressed in baaja". Status: booked (stage I, December 21, 2026). The sizing
and what each row leaves to other rows are in `dossiers/foundations/notes/consultation-booking.md`.

Two rows, both annual appropriations on budget authority, staff pay and grants that spend within the year, so outlays
are booked equal to budget authority (`ASM-BA-EQUALS-OUTLAYS`, as the restores and XP-CORPS-REG):

- **XP-ESA-CONSULT**, BAAJA sec. 1307 appropriated (`DEC-2026-12-21-04`, settled): $150M a year "to carry out ESA
  Section 7 and support state participation in the consultation program" (CRS R49506, SRC-6200, p. 17), authorized for
  FY2027-31 only, so the plan appropriates it from FY2030 and carries it past FY2031. The law's own nominal $150M in
  FY2030-31, then grown with prices from FY2031 (the GDP price index through FY2036, then the CPI, as restorations.py)
  so its real value holds once the authorization has lapsed. Placed between the Fish and Wildlife Service (Resource
  Management, 014-1611) and NOAA Fisheries (Operations, Research and Facilities, 013-1450) by each service's FY2024
  consultation budget (FWS_SHARE; the note's part 2).
- **XP-NMFS-PERMIT**, NOAA Fisheries' other permitting work (`DEC-2026-12-21-04`, "sized after reading what BAAJA
  already does for it"): staff for Marine Mammal Protection Act incidental take authorizations, essential fish habitat
  consultations, Fish and Wildlife Coordination Act and hydropower reviews, and the plan's added volume of federal
  actions (option C's Corps permits and construction, the grid and clean-power build). NMFS_FY24_BN in FY2024 dollars,
  grown with prices, phased in a third, two thirds and in full over FY2030-32 as option C is (its permits are the work).
  On top of what the plan already pays NOAA Fisheries for: CAP-7's NOAA share (the 2025 staff losses), CLI-14P (the
  reviewing agencies at their record hiring pace) and XP-ESA-CONSULT's NOAA share (ESA section 7).

After FY2039 both carry on with the CPI from their FY2040 amount (a fitted `perm`). The ledger keeps both rows to $1 million (`ledger-build.py` FINE_ROWS, Codex on #740), so the calibrated years are the sized ones: at $0.1B, FY2030 read $149M, not $150M.

  python3 models/bookings/consultation_booking.py            # print the paths
  python3 models/bookings/consultation_booking.py --write    # write the rows into models/data/inputs and provisions.csv
"""
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import restorations as R   # noqa: E402  (the shared readers and the row writer)

ROOT, INPUTS, W, GROW, AFTER_LAST = R.ROOT, R.INPUTS, R.W, R.GROW, R.AFTER_LAST
DEC = "DEC-2026-12-21-04"

ESA_BN = 0.150             # BAAJA sec. 1307's yearly authorization, $ billion (SRC-6200, p. 17)
ESA_LAST_LAW = 2031        # the authorization's last year; the plan carries it on, grown with prices from here
FWS_SHARE = 0.75           # XP-ESA-CONSULT's FWS share: FY2024 $118.2M (FWS) against about $40.6M (NMFS, ESA and MMPA) (the note's part 2)
NMFS_FY24_BN = 0.050       # XP-NMFS-PERMIT, FY2024 dollars: the note's central option (part 3; low 0.015, high 0.080)
PHASE = {2030: 1 / 3, 2031: 2 / 3}   # FY2030-32: a third, two thirds, then in full (as option C)

FWS_ACCT = "CBO-014-1611-0-1-302-D-NDF"
NOAA_ACCT = "CBO-013-1450-0-1-306-D-NDF"

ROWS = [
    ("XP-ESA-CONSULT", "Endangered Species Act consultation staff, BAAJA sec. 1307's $150M a year appropriated from "
     "FY2030 and carried past FY2031 (DEC-2026-12-21-04; the Fish and Wildlife Service and NOAA Fisheries)",
     "Climate"),
    ("XP-NMFS-PERMIT", "NOAA Fisheries' other permitting staff: marine mammal incidental take authorizations, essential "
     "fish habitat and other consultations, beyond BAAJA sec. 1307 and the plan's other rows (DEC-2026-12-21-04)",
     "Climate"),
]


def paths(X=None, F=None, B=None):
    """{row: dict(ba: {year: $ billion} FY2030-50, years, mid, perm)}; outlays equal budget authority."""
    X = X or R.explorer()
    F = F or R.fiscal()
    B = B or F.read_baseline(os.path.join(ROOT, "models", "data", "fiscal-baseline.csv"))
    cpi = F.growth_index(B, "cpi")
    last = X.Y[-1]

    def defl(y):
        return X.defl[X.I[y]] if y <= last else X.defl[X.I[last]] * cpi[y] / cpi[last]

    rng = range(2030, AFTER_LAST + 1)
    ba = {
        "XP-ESA-CONSULT": {y: ESA_BN * (defl(y) / defl(ESA_LAST_LAW) if y > ESA_LAST_LAW else 1.0) for y in rng},
        "XP-NMFS-PERMIT": {y: NMFS_FY24_BN * defl(y) / defl(2024) * PHASE.get(y, 1.0) for y in rng},
    }
    out = {}
    for rid, p in ba.items():
        years = [round(p[y], 4) for y in W]
        mid = round(sum(years) / 1000, 6)   # $T to $1M: the ledger keeps these rows at this precision (FINE_ROWS)
        v39 = years[-1] * (mid * 1000 / sum(years))
        perm = p[2040] / (v39 * cpi[2040] / cpi[2039])
        out[rid] = dict(ba=p, years=years, mid=mid, perm=perm)
    return out


ASM = R.ASM_D
NOTE = {
    "XP-ESA-CONSULT": "consultation_booking.py (%s): BAAJA sec. 1307's $150M a year, nominal through FY2031, then grown "
                      "with prices; outlays equal to budget authority; $B by federal fiscal year" % DEC,
    "XP-NMFS-PERMIT": "consultation_booking.py (%s): NOAA Fisheries' other permitting staff, $%.3fB a year in FY2024 "
                      "dollars grown with prices, phased over FY2030-32; outlays equal to budget authority; $B by "
                      "federal fiscal year" % (DEC, NMFS_FY24_BN),
}
LEDGER_NOTE = {
    "XP-ESA-CONSULT": "The consultation staff that permits wait on (%s; a booking under 0.05 point, on Espen's decision): "
                      "BAAJA sec. 1307 (SRC-6200) authorizes $150M a year for FY2027-31 for ESA section 7 consultation "
                      "and state participation and appropriates nothing; the plan appropriates it from FY2030 and "
                      "carries it on, grown with prices after FY2031; about %d%% to the Fish and Wildlife Service and "
                      "%d%% to NOAA Fisheries" % (DEC, round(100 * FWS_SHARE), round(100 * (1 - FWS_SHARE))),
    "XP-NMFS-PERMIT": "The consultation staff that permits wait on (%s; a booking under 0.05 point, on Espen's decision): "
                      "NOAA Fisheries' permitting work outside ESA section 7 (marine mammal incidental take "
                      "authorizations, essential fish habitat, Fish and Wildlife Coordination Act and hydropower "
                      "reviews) and the plan's added federal actions, $%.3fB a year in FY2024 dollars, grown with prices, "
                      "phased in over FY2030-32; on top of CAP-7's NOAA share, CLI-14P and XP-ESA-CONSULT "
                      "(dossiers/foundations/notes/consultation-booking.md)" % (DEC, NMFS_FY24_BN),
}


def write_inputs(x):
    led, prof, yrs, spec = [], [], [], []
    for rid, label, domain in ROWS:
        r = x[rid]
        led.append(dict(id=rid, legacy_id="—", bill=label, domain=domain,
                        source="models/bookings/consultation_booking.py", rail="APPROPS", channel="General fund",
                        cost_lo=f"{r['mid']:.6f}", cost_mid=f"{r['mid']:.6f}", cost_hi=f"{r['mid']:.6f}",
                        own_revenue_mid="0", basis="estimate", note=LEDGER_NOTE[rid],
                        floor_days="0", felt_months="12", durability="70", target="2029-12"))
        prof.append(dict(table="bill", id=rid, cat="out_disc_nondefense", start="", ramp="1", grow=GROW, end="",
                         perm=f"{r['perm']:.6f}", fade="", unified_zero="",
                         basis="The consultation staff (fiscal-years.csv; consultation_booking.py); perm fitted so "
                               "FY2040 is the row's, then prices (%s)" % DEC))
        yrs.append({"id": rid, **{f"y{y}": f"{v:g}" for y, v in zip(W, r["years"])}, "note": NOTE[rid]})
        spec.append(dict(id=rid, table="bill", parent="", label=label, in_model="yes", category="out_disc_nondefense",
                         kind="discretionary", vehicle="regular_appropriations", vehicle_source="ledger rail APPROPS",
                         appropriation="annual", budget_authority="none", spendout_group="", method="years",
                         start="2030", ramp="1", indexation=GROW, indexation_basis="model", expiry="none",
                         expiry_basis="model", continues_after_2039=f"{r['perm']:.6f}", fade="0.0", unified="same",
                         asm_ids=ASM,
                         notes="Profile: the consultation staff that permits wait on (fiscal-years.csv; "
                               "models/bookings/consultation_booking.py; %s)" % DEC))
    R._patch(os.path.join(INPUTS, "ledger-bills.csv"), led)
    R._patch(os.path.join(INPUTS, "fiscal-profiles.csv"), prof, match=("table", "bill"))
    R._patch(os.path.join(INPUTS, "fiscal-years.csv"), yrs)
    R._patch(os.path.join(ROOT, "models", "data", "budget", "provisions.csv"), spec)


def main():
    x = paths()
    for rid, r in x.items():
        print("%-15s budget authority = outlays: FY2030 %.4f, FY2032 %.4f, FY2035 %.4f, FY2030-39 %.3f, FY2040 %.4f, "
              "FY2050 %.4f; perm %.6f" % (rid, r["ba"][2030], r["ba"][2032], r["ba"][2035], sum(r["years"]),
                                         r["ba"][2040], r["ba"][2050], r["perm"]))
    print("Both: FY2030 %.3f, FY2035 %.3f, FY2030-39 %.3f, FY2040 %.3f ($B)" % (
        sum(r["ba"][2030] for r in x.values()), sum(r["ba"][2035] for r in x.values()),
        sum(sum(r["years"]) for r in x.values()), sum(r["ba"][2040] for r in x.values())))
    if "--write" in sys.argv:
        write_inputs(x)
        print("written")


if __name__ == "__main__":
    main()
