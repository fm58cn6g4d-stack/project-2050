#!/usr/bin/env python3
"""restorations.py: existing programs with no plan row, restored to their FY2024 real funding (DEC-2026-12-01-18, DEC-2026-12-19-01).

Role: books Espen's December 1 answer B1 ("B: restore FY2024 real levels" — "or fold in where it makes sense for the
project's intent and designs"), with FY2024 as the base year (`DEC-2026-12-01-15`) and TANF kept and refocused
(`DEC-2026-12-02-01`). Status: booked (queued bookings, December 2026; NIH, NSF and the Corps, stage I owed item 1, December 20). Each program's row is the gap between its
FY2024 funding in real terms and CBO's February 2026 baseline, from FY2030, the plan's first full budget year (FY2029
is the full-year bill after the CR, APP-29's placeholder). Nothing is cut: a year where the baseline is above the
FY2024 real level books zero.

| Program | Treatment | Row |
| --- | --- | --- |
| WIC | Nothing to restore: CBO's baseline is above WIC's FY2024 real level in every year (WIC is funded to caseload) | none |
| Head Start | Restored (FAM-2.07 keeps Head Start outside the guarantee, by appropriation) | RST-HS |
| LIHEAP | Restored, the block grant's discretionary account (CLI-5H's bill credit is its own row) | RST-LIHEAP |
| TANF | Restored and kept (DEC-2026-12-02-01; the memo is `dossiers/secure-floor/notes/tanf-with-the-child-benefit.md`) | RST-TANF |
| Child care entitlement | Folded in already: FAM-2.04 keeps CCDF as an indexed block grant for children 5-12 and nets its under-5 money into the guarantee (`dossiers/care/6bcd-cost.md`) | none (FAM-2) |
| Social Services Block Grant | Restored | RST-SSBG |
| NIH | Restored (`DEC-2026-12-19-01`; booked on Espen's OK with no offset now, `DEC-2026-12-19-03`) | RST-NIH |
| National Science Foundation | Restored (`DEC-2026-12-19-01`, `-03`) | RST-NSF |
| Corps of Engineers, civil works | Restored (`DEC-2026-12-19-01`, `-03`); its expansion beyond the restore (`DEC-2026-12-19-02`) is priced for Espen and not booked here | RST-CORPS |

The last three are the costly program stances of `DEC-2026-12-19-01` (`program-stances.csv`, `stances.py`), each priced
on its whole program group (`groups.csv`), so the row books exactly the stance's cost.

Method (`gaps()`):
- **The level is budget authority**, what Congress provides (the explorer's and the insights note's "funding"), from
  the account ledger (`models/data/budget/accounts/`): OMB's FY2024 actual, in FY2026 dollars on the GDP price index
  (the explorer's own conversion), then back to each year's dollars on the same index. Outlays are booked equal to the
  budget authority gap (`ASM-BA-EQUALS-OUTLAYS`; grants that spend out within a year or two).
- **FY2030-36** are CBO's account baseline. **FY2037-39**, past CBO's account years: the discretionary programs'
  baselines grow with prices (CBO's convention for discretionary accounts), and TANF's and the block grant's fixed
  amounts in law stay flat; prices grow on the budget model's CPI path past FY2036. After FY2039 the discretionary
  rows grow with the CPI from their FY2040 amount (a fitted `perm`), which is their gap's own growth. TANF's and the
  block grant's gap grows faster than prices, since their baselines stay flat: since R07-R17 stage 2 batch 3b (RF-493)
  they carry the gap itself in `fiscal-after.csv` through FY2050, then grow with the CPI.
- **Precision** (RF-496): the ledger keeps these rows to $0.1 billion (`ledger-build.py`'s `EXACT_ROWS`), not the
  usual $1 billion, so each books its own FY2030-39 sum (Head Start $7.5B, not $7.0B).

**The Corps' expansion, option C** (`DEC-2026-12-20-02`, beyond the restore; `DEC-2026-12-19-02`; the options sheet
`dossiers/foundations/notes/corps-expansion-options.md`, #735). Two rows on top of RST-CORPS, in FY2024 dollars, grown
with prices as the restores are (the GDP price index through FY2036, then the CPI), phased in a third, two thirds and
in full over FY2030-32, on budget authority:
- **XP-CORPS-REG**, the Regulatory Program (account 096-3126) up 50%: half its FY2024 budget authority ($221M), about
  $110M a year, about 650 staff. Staff pay spends in the year, so outlays are booked equal to budget authority
  (`ASM-BA-EQUALS-OUTLAYS`, as the restores). It sits on top of CLI-14P's Corps share (the return to about 1,430
  staff), which `policy-accounts.csv` places on the same account first (`CLI14P_CORPS`).
- **XP-CORPS-BLD**, construction (account 096-3122): $3.0B a year above CBO's baseline and the restore. Construction
  spends out over years, so the booked path (outlays, the model's canonical figure) is the budget authority spent
  out at the model's nondefense rates (`spendout-discretionary-cbo.csv`, 25/36/30/10%, `ASM-SPENDOUT`, used as stored,
  `ASM-SPENDOUT-NORM`), and the provision library backs the budget authority out of those outlays
  (`ASM-BA-LEADS-OUTLAYS`), as for every discretionary row with a spend-out. An established account, so the
  established programs' rates, not the slower placeholder for new ones.
After FY2039 both carry on with the CPI from their FY2040 outlays (a fitted `perm`).

  python3 models/bookings/restorations.py            # print the paths
  python3 models/bookings/restorations.py --write    # write the rows into models/data/inputs and provisions.csv
"""
import csv
import importlib.util
import io
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.normpath(os.path.join(HERE, "..", ".."))
INPUTS = os.path.join(ROOT, "models", "data", "inputs")
ACCOUNTS = os.path.join(ROOT, "models", "tools", "budget", "accounts")
W = list(range(2030, 2040))
GROW = "cpi"
AFTER_LAST = 2050          # fiscal-after.csv's last column: the fixed programs' gap after the window (RF-493)

# (row, label, selector on the explorer, fixed amount in law (flat nominal) or discretionary (grows with prices), category,
#  CBO account line, its title, the decisions, the ledger domain)
Q = "DEC-2026-12-01-18"
S19 = "DEC-2026-12-19-01;DEC-2026-12-19-03"
PROGRAMS = [
    ("RST-HS", "Head Start restored to its FY2024 real funding (DEC-2026-12-01-18)",
     ("group", "PRG-HEAD-START"), "discretionary", "out_disc_nondefense",
     "CBO-075-1536-0-1-506-D-NDF", "Head Start's share of Children and Families Services Programs", Q, "Family"),
    ("RST-LIHEAP", "LIHEAP's block grant restored to its FY2024 real funding (DEC-2026-12-01-18)",
     ("acct", "075-1502:discretionary"), "discretionary", "out_disc_nondefense",
     "CBO-075-1502-0-1-609-D-NDF", "Low income home energy assistance", Q, "Family"),
    ("RST-TANF", "TANF's block grant restored to its FY2024 real funding, kept and refocused (DEC-2026-12-01-18, DEC-2026-12-02-01)",
     ("acct", "075-1552:mandatory"), "fixed", "out_other_mandatory",
     "CBO-075-1552-0-1-609-M-OTH", "Temporary assistance for needy families", Q, "Family"),
    ("RST-SSBG", "The Social Services Block Grant restored to its FY2024 real funding (DEC-2026-12-01-18)",
     ("acct", "075-1534:mandatory"), "fixed", "out_other_mandatory",
     "CBO-075-1534-0-1-506-M-OTH", "Social services block grant", Q, "Family"),
    ("RST-NIH", "NIH restored to its FY2024 real funding, on budget authority (DEC-2026-12-19-01, -03)",
     ("group", "PRG-NIH"), "discretionary", "out_disc_nondefense",
     "policy-accounts.csv", "NIH's institutes and centers, pro rata", S19, "Health"),
    ("RST-NSF", "The National Science Foundation restored to its FY2024 real funding, on budget authority (DEC-2026-12-19-01, -03)",
     ("group", "PRG-NSF"), "discretionary", "out_disc_nondefense",
     "policy-accounts.csv", "NSF's nondefense accounts, pro rata", S19, "Capacity"),
    ("RST-CORPS", "The Corps of Engineers' civil works restored to their FY2024 real funding, on budget authority "
     "(DEC-2026-12-19-01, -03; the expansion, DEC-2026-12-19-02, is not booked here)",
     ("group", "PRG-CORPS-CIVIL-WORKS"), "discretionary", "out_disc_nondefense",
     "policy-accounts.csv", "the Corps' nondefense civil works accounts, pro rata", S19, "Climate"),
]
NOT_BOOKED = {"WIC": ("acct", "012-3510:discretionary")}

# The Corps' expansion, option C (DEC-2026-12-20-02): (row, label, account, FY2024 dollars ($ billion) or the account's
# FY2024 budget authority times a factor, outlays: "ba" (equal to budget authority) or "spendout", ledger note)
S20 = "DEC-2026-12-20-02"
PHASE = {2030: 1 / 3, 2031: 2 / 3}   # FY2030-32: a third, two thirds, then in full
EXPANSION = [
    ("XP-CORPS-REG", "The Corps of Engineers' Regulatory Program up 50% beyond its restore, about 650 more permit "
     "staff (DEC-2026-12-20-02, option C; on top of CLI-14P's Corps share)",
     "096-3126", ("factor", 0.5), "ba",
     "the Regulatory Program (096-3126) up 50%%: half its FY2024 budget authority, $%.3fB in FY2024 dollars"),
    ("XP-CORPS-BLD", "More Corps of Engineers civil works construction, $3.0B a year in FY2024 dollars above CBO's "
     "baseline and the restore (DEC-2026-12-20-02, option C)",
     "096-3122", ("fy2024_bn", 3.0), "spendout",
     "construction (096-3122) $%.3fB a year in FY2024 dollars above CBO's baseline and RST-CORPS, spent out at the "
     "model's nondefense rates"),
]


def _load(name, path):
    spec = importlib.util.spec_from_file_location(name, path)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


def fiscal():
    return _load("rst_fiscal", os.path.join(ROOT, "models", "tools", "budget", "engine", "fiscal-model.py"))


def explorer():
    sys.path.insert(0, ACCOUNTS)
    import insights
    return insights.Data()


def gaps(X=None, F=None, B=None):
    """{row: {year: $ billion}} FY2030-40, and each program's FY2024 real level ($ billion, FY2026 dollars)."""
    X = X or explorer()
    F = F or fiscal()
    B = B or F.read_baseline(os.path.join(ROOT, "models", "data", "fiscal-baseline.csv"))
    cpi = F.growth_index(B, "cpi")
    last = X.Y[-1]                                     # FY2036, CBO's last account year

    def defl(y):
        return X.defl[X.I[y]] if y <= last else X.defl[X.I[last]] * cpi[y] / cpi[last]

    out, real24 = {}, {}
    for rid, _, sel, how, *_ in PROGRAMS:
        ba = X.series([sel], "ba")
        r24 = X.real(ba, 2024)
        real24[rid] = r24 / 1000
        path = {}
        for y in range(2030, AFTER_LAST + 1):
            if y <= last:
                base = ba[X.I[y]]
            elif how == "fixed":
                base = ba[X.I[last]]
            else:
                base = ba[X.I[last]] * defl(y) / defl(last)
            path[y] = max(r24 * defl(y) - base, 0.0) / 1000
        out[rid] = path
    return out, real24


def wic_check(X):
    ba = X.series([NOT_BOOKED["WIC"]], "ba")
    r24 = X.real(ba, 2024)
    return min(ba[X.I[y]] - r24 * X.defl[X.I[y]] for y in range(2030, X.Y[-1] + 1)) / 1000


def booking():
    X, F = explorer(), fiscal()
    B = F.read_baseline(os.path.join(ROOT, "models", "data", "fiscal-baseline.csv"))
    g, real24 = gaps(X, F, B)
    cpi = F.growth_index(B, GROW)
    rows = {}
    for rid, *_ in PROGRAMS:
        years = [round(g[rid][y], 4) for y in W]
        mid = round(sum(years) / 1000, 4)
        v39 = years[-1] * (mid * 1000 / sum(years))
        perm = g[rid][2040] / (v39 * cpi[2040] / cpi[2039])
        rows[rid] = dict(years=years, mid=mid, perm=perm, fy2040=g[rid][2040], real24=real24[rid],
                         after={y: g[rid][y] for y in range(2040, AFTER_LAST + 1)})
    return dict(rows=rows, wic_margin_bn=wic_check(X))


def expansion(X=None, F=None, B=None):
    """Option C's rows: {row: dict(ba, out: {year: $ billion} FY2030-50, years, mid, perm, fy24)}."""
    X = X or explorer()
    F = F or fiscal()
    B = B or F.read_baseline(os.path.join(ROOT, "models", "data", "fiscal-baseline.csv"))
    cpi = F.growth_index(B, "cpi")
    last = X.Y[-1]

    def defl(y):
        return X.defl[X.I[y]] if y <= last else X.defl[X.I[last]] * cpi[y] / cpi[last]

    shares = spendout_shares()
    out = {}
    for rid, _, acct, (how, v), outl, _ in EXPANSION:
        fy24 = X.series([("acct", acct + ":discretionary")], "ba")[X.I[2024]] / 1000 * v if how == "factor" else v
        ba = {y: fy24 * defl(y) / defl(2024) * PHASE.get(y, 1.0) for y in range(2030, AFTER_LAST + 1)}
        if outl == "spendout":
            o = {y: sum(s * ba.get(y - k, 0.0) for k, s in enumerate(shares)) for y in ba}
        else:
            o = dict(ba)
        years = [round(o[y], 4) for y in W]
        mid = round(sum(years) / 1000, 4)
        v39 = years[-1] * (mid * 1000 / sum(years))
        perm = o[2040] / (v39 * cpi[2040] / cpi[2039])
        out[rid] = dict(ba=ba, out=o, years=years, mid=mid, perm=perm, fy24=fy24)
    return out


def spendout_shares():
    """The provision library's nondefense spend-out shares, as stored (ASM-SPENDOUT, ASM-SPENDOUT-NORM)."""
    sys.path.insert(0, os.path.join(ROOT, "models", "tools", "budget"))
    import provisions
    return list(provisions._spendout("nondefense"))



def _patch(fn, rows, key="id", match=None):
    """Replace matching rows' fields and append the rest; untouched lines stay as they were."""
    raw = open(fn, encoding="utf-8").read().split("\n")
    trail = raw[-1] == ""
    if trail:
        raw = raw[:-1]
    cols = next(csv.reader([raw[0]]))
    todo = {r[key]: r for r in rows}

    def line(d):
        o = io.StringIO()
        csv.writer(o, lineterminator="").writerow([d.get(c, "") for c in cols])
        return o.getvalue()

    for n, text in enumerate(raw[1:], start=1):
        if not text.strip():
            continue
        d = dict(zip(cols, next(csv.reader([text]))))
        if d.get(key) in todo and (match is None or d.get(match[0]) == match[1]):
            d.update({k: v for k, v in todo.pop(d[key]).items() if k in cols})
            raw[n] = line(d)
    for d in todo.values():
        raw.append(line(d))
    open(fn, "w", encoding="utf-8").write("\n".join(raw) + ("\n" if trail else ""))


ASM_D = ("ASM-WINDOW ASM-SIGN ASM-INCREMENT ASM-CALIB-MID ASM-PROF-YEARS ASM-CPI-PATH ASM-BA-EQUALS-OUTLAYS")
NOTE = ("restorations.py (DEC-2026-12-01-18): the gap between FY2024's budget authority in real terms and CBO's "
        "February 2026 account baseline, $B by federal fiscal year")


def write_inputs(b):
    led, prof, yrs, spec, after = [], [], [], [], []
    for rid, label, sel, how, cat, _, _, dec, domain in PROGRAMS:
        r = b["rows"][rid]
        disc = cat == "out_disc_nondefense"
        decs = dec.replace(";", ", ")
        led.append(dict(id=rid, legacy_id="—", bill=label, domain=domain,
                        source="models/bookings/restorations.py", rail="APPROPS" if disc else "R2",
                        channel="General fund", cost_lo=f"{r['mid']:.4f}", cost_mid=f"{r['mid']:.4f}",
                        cost_hi=f"{r['mid']:.4f}", own_revenue_mid="0", basis="estimate",
                        note=(("Queued bookings (DEC-2026-12-01-18, FY2024 base DEC-2026-12-01-15)" if dec == Q else
                               "Program stance (%s; Espen's OK with no offset now)" % decs) +
                              ": FY2024's budget "
                              "authority, $%.2fB in FY2026 dollars, restored in real terms from FY2030; the gap to CBO's "
                              "February 2026 account baseline; zero where the baseline is higher" % r["real24"]),
                        floor_days="0", felt_months="12", durability="70", target="2029-12" if disc else "2029-summer"))
        prof.append(dict(table="bill", id=rid, cat=cat, start="", ramp="1", grow=GROW, end="", perm=f"{r['perm']:.6f}",
                         fade="", unified_zero="",
                         basis="FY2024's real funding less CBO's baseline (fiscal-years.csv; restorations.py); perm "
                               "fitted so FY2040 is the gap's, then prices (%s)" % decs))
        yrs.append({"id": rid, **{f"y{y}": f"{v:g}" for y, v in zip(W, r["years"])},
                    "note": NOTE if dec == Q else NOTE.replace(Q, decs)})
        if how == "fixed":     # RF-493: a flat baseline, so the gap grows faster than prices; carried to FY2050
            after.append({"id": rid, **{f"y{y}": f"{v:.4f}" for y, v in r["after"].items()},
                          "note": "restorations.py (DEC-2026-12-01-18; RF-493): the gap to the flat baseline after the "
                                  "window, FY2024's real funding on the CPI less the fixed amount in law; then the CPI; $B"})
        if disc:
            # as APP-29: outlays on the row's own years (BA taken as equal; no spend-out profile applied)
            k = dict(kind="discretionary", vehicle="regular_appropriations", vehicle_source="ledger rail APPROPS",
                     appropriation="annual", budget_authority="none")
        else:
            k = dict(kind="mandatory", vehicle="reconciliation", vehicle_source="ledger rail R2",
                     appropriation="direct_spending", budget_authority="outlays")
        spec.append(dict(id=rid, table="bill", parent="", label=label, in_model="yes", category=cat,
                         spendout_group="", method="years", start="2030", ramp="1", indexation=GROW,
                         indexation_basis="model", expiry="none", expiry_basis="model",
                         continues_after_2039=f"{r['perm']:.6f}", fade="0.0", unified="same", asm_ids=ASM_D,
                         notes="Profile: FY2024's real funding less CBO's account baseline (fiscal-years.csv; "
                               "models/bookings/restorations.py; %s)" % decs, **k))
    _patch(os.path.join(INPUTS, "ledger-bills.csv"), led)
    _patch(os.path.join(INPUTS, "fiscal-profiles.csv"), prof, match=("table", "bill"))
    _patch(os.path.join(INPUTS, "fiscal-years.csv"), yrs)
    _patch(os.path.join(INPUTS, "fiscal-after.csv"), after)
    _patch(os.path.join(ROOT, "models", "data", "budget", "provisions.csv"), spec)


ASM_S = ("ASM-WINDOW ASM-SIGN ASM-INCREMENT ASM-CALIB-MID ASM-PROF-YEARS ASM-CPI-PATH ASM-SPENDOUT ASM-SPENDOUT-NORM "
         "ASM-BA-LEADS-OUTLAYS")


def write_expansion(x):
    led, prof, yrs, spec = [], [], [], []
    for rid, label, acct, _, outl, what in EXPANSION:
        r = x[rid]
        so = outl == "spendout"
        led.append(dict(id=rid, legacy_id="—", bill=label, domain="Climate",
                        source="models/bookings/restorations.py", rail="APPROPS", channel="General fund",
                        cost_lo=f"{r['mid']:.4f}", cost_mid=f"{r['mid']:.4f}", cost_hi=f"{r['mid']:.4f}",
                        own_revenue_mid="0", basis="estimate",
                        note=("The Corps' expansion, option C (%s; Espen's OK with no offset now): " % S20) +
                             (what % r["fy24"]) + ", grown with prices, phased in over FY2030-32; on budget authority" +
                             ("; the booked years are its outlays" if so else ""),
                        floor_days="0", felt_months="12", durability="70", target="2029-12"))
        prof.append(dict(table="bill", id=rid, cat="out_disc_nondefense", start="", ramp="1", grow=GROW, end="",
                         perm=f"{r['perm']:.6f}", fade="", unified_zero="",
                         basis="The Corps' expansion, option C (fiscal-years.csv; restorations.py); perm fitted so FY2040 "
                               "is the %s, then prices (%s)" % ("spent-out outlays'" if so else "row's", S20)))
        yrs.append({"id": rid, **{f"y{y}": f"{v:g}" for y, v in zip(W, r["years"])},
                    "note": "restorations.py (%s): the Corps' expansion, option C, %s; $B by federal fiscal year"
                            % (S20, "outlays of the budget authority spent out at the nondefense rates" if so
                               else "outlays equal to budget authority")})
        spec.append(dict(id=rid, table="bill", parent="", label=label, in_model="yes", category="out_disc_nondefense",
                         kind="discretionary", vehicle="regular_appropriations", vehicle_source="ledger rail APPROPS",
                         appropriation="annual", budget_authority="spendout" if so else "none",
                         spendout_group="nondefense" if so else "", method="years", start="2030", ramp="1",
                         indexation=GROW, indexation_basis="model", expiry="none", expiry_basis="model",
                         continues_after_2039=f"{r['perm']:.6f}", fade="0.0", unified="same",
                         asm_ids=ASM_S if so else ASM_D,
                         notes="Profile: the Corps' expansion, option C, in FY2024 dollars grown with prices, phased "
                               "over FY2030-32 (fiscal-years.csv; models/bookings/restorations.py; %s)%s"
                               % (S20, "; outlays follow the nondefense spend-out" if so else "")))
    _patch(os.path.join(INPUTS, "ledger-bills.csv"), led)
    _patch(os.path.join(INPUTS, "fiscal-profiles.csv"), prof, match=("table", "bill"))
    _patch(os.path.join(INPUTS, "fiscal-years.csv"), yrs)
    _patch(os.path.join(ROOT, "models", "data", "budget", "provisions.csv"), spec)


def main():
    b = booking()
    for rid, r in b["rows"].items():
        print("%-11s FY2024 real $%.2fB; FY2030-39 $%.1fB; FY2030 %.2f, FY2035 %.2f, FY2039 %.2f, FY2040 %.2f; perm %.6f"
              % (rid, r["real24"], r["mid"] * 1000, r["years"][0], r["years"][5], r["years"][9], r["fy2040"], r["perm"]))
    tot = [sum(b["rows"][k]["years"][i] for k in b["rows"]) for i in range(10)]
    print("All %d: FY2030 $%.2fB, FY2030-39 $%.1fB, FY2040 $%.2fB" % (
        len(b["rows"]), tot[0], sum(tot), sum(r["fy2040"] for r in b["rows"].values())))
    print("WIC: the baseline is above the FY2024 real level by at least $%.2fB a year (FY2030-36)" % b["wic_margin_bn"])
    x = expansion()
    for rid, r in x.items():
        print("%-12s FY2024 $%.3fB; budget authority FY2030 %.2f, FY2035 %.2f, FY2030-39 %.1f; outlays FY2030 %.2f, "
              "FY2035 %.2f, FY2030-39 %.1f, FY2040 %.2f; perm %.6f"
              % (rid, r["fy24"], r["ba"][2030], r["ba"][2035], sum(r["ba"][y] for y in W), r["out"][2030],
                 r["out"][2035], sum(r["years"]), r["out"][2040], r["perm"]))
    print("Option C: budget authority FY2030 %.2f, FY2035 %.2f, FY2030-39 %.1f; outlays FY2030 %.2f, FY2035 %.2f, "
          "FY2030-39 %.1f ($B)" % tuple([sum(r["ba"][y] for r in x.values()) for y in (2030, 2035)] +
                                        [sum(r["ba"][y] for r in x.values() for y in W)] +
                                        [sum(r["out"][y] for r in x.values()) for y in (2030, 2035)] +
                                        [sum(sum(r["years"]) for r in x.values())]))
    if "--write" in sys.argv:
        write_inputs(b)
        write_expansion(x)
        print("written")


if __name__ == "__main__":
    main()
