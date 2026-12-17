#!/usr/bin/env python3
"""poverty_2035.py: child poverty in 2035 on the booked plan, step by step (ledger WS-137; OUT-01-T1).

Role: the household model's measurement of OUT-01-T1 ("child poverty (SPM) 8% or lower in 2035", `charter/outcomes.md`)
that `DEC-2026-12-11-11` asked for: the CPS ASEC households aged to 2035 on CBO's projections (`budget.baseline(2035)`,
assumptions A-2 to A-8 of `MODEL-CARD.md`), current law in 2035, then the plan's household pieces the model can apply
person by person, added one at a time so each step's effect shows. Status: a working measurement, December 17, 2026;
static, full take-up unless a case says otherwise. It books nothing and changes no adopted input.

The steps (each on top of the one before):
  1. FAM-1, the child benefit (`rules.afa_child_benefit`, 2035 amounts), in place of today's child credit;
  2. the secure floor's other cash rules: INC-1.01's childless credit, INC-1's upper tier (tax years from 2034), INC-3.02's
     indexed SSI exclusions (from their 2029 value) and INC-4's refundable care credit;
  3. INC-2: SNAP's 2025 cuts repealed (the survey's SNAP at prior law, `snap2025.py`);
  4. FAM-2.01, the child care guarantee's charge on care for children under 5 (free at or below 85% of state median
     income, up to 7% of income at 150%), on the spending the survey reports;
  5. the single plan (complete January 2035): no premiums and no copays at or below 200% of the poverty guideline, so
     the SPM's medical out-of-pocket spending ends there; above that line its contribution replaces premiums, not
     modeled here.
Delivery: the central case pays FAM-1 to every family (records-based enrollment, `DEC-2026-11-12-06`); the low-delivery
case pays it only to units that file today (the Census's nonfilers, assumption A-6, get no FAM-1), as the legacy model's
moderate case brackets delivery.
Not modeled, with the direction each moves the 2035 rate: housing's new vouchers (down); the VAT's price step from
FY2035 and its rebate under G30 (about neutral below the rebate line by design, up above it); INC-2.02's 45% earned income
deduction in SNAP (down); the minimum wage and pay from ended employee premiums (down); a work response (the secure floor
dossier: up to 1.6-1.7 points, `dossiers/secure-floor/6-cost.md`, part 3).

    python3 models/tools/household/poverty_2035.py            # print the note
    python3 models/tools/household/poverty_2035.py --write    # write poverty-2035.md beside this file
    python3 models/tools/household/poverty_2035.py --check    # fail if the committed note is stale
"""
import argparse
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import budget  # noqa: E402
import poverty  # noqa: E402
import rules  # noqa: E402
from params import econ  # noqa: E402

OUT = os.path.join(HERE, "poverty-2035.md")
YEAR = 2035
TARGET, MILESTONE = 8.0, 10.0          # OUT-01-T1: 8% or lower in 2035; 10% by 2031


def ssi_exclusions_2035(u, L):
    """INC-3.02's gain in `L['year']`: the $20 and $65 exclusions indexed to prices from their 2029 value (the rule's
    own arithmetic, `rules.ssi_exclusions_indexed`, which reads the window's middle for a key's shares)."""
    d = econ("cpiu", L["year"]) / econ("cpiu", 2029) - 1
    with_income = min(u["n_ssi"], u["n_ssi_unearned"] + u["n_ssi_earn"])
    return 12 * d * (20 * with_income + 65 / 2 * u["n_ssi_earn"])


def childcare_saving(u, L):
    """FAM-2.01: what a unit stops paying for care of children under 5 (its reported spending above the charge)."""
    q = u["n_dep_u5"] + u["n_dep_5_12"]
    if not q or u.get("childcare", 0) <= 0:
        return 0.0
    under5 = u["childcare"] * u["n_dep_u5"] / q
    return max(under5 - rules.guarantee_charge(u["t_agi"], u["n_people"], L["smi4"]), 0.0)


def run():
    B = budget.baseline(YEAR)
    L, units, spm = B["law"], B["units"], B["spm"]
    by_spm = {}
    for u in units:
        by_spm.setdefault(u["spm"], []).append(u)
    steps = {}

    def add(field, gain_unit=None, gain_spm=None, src="resources_model"):
        for s in spm:
            g = sum(gain_unit(u) for u in by_spm.get(s["spm"], [])) if gain_unit else 0.0
            if gain_spm:
                g += gain_spm(s)
            s[field] = s[src] + g
        return field

    def record(key, label, field):
        steps[key] = dict(label=label, rates=poverty.rates(spm, field), gap_bn=poverty.gap(spm, field) / 1e9)

    record("current_law", "Current law in 2035", "resources_model")
    fam1 = lambda u: rules.afa_child_benefit(u, L)   # noqa: E731
    add("r1", fam1)
    record("fam1", "+ FAM-1, the child benefit", "r1")
    add("r1_low", lambda u: fam1(u) if u["filestat"] != 6 else 0.0)
    record("fam1_low", "+ FAM-1, paid only to units that file today (low delivery)", "r1_low")
    other = lambda u: (rules.inc1_childless_eitc(u, L) + rules.inc1_upper_tier(u, L) + ssi_exclusions_2035(u, L)  # noqa: E731
                       + rules.cdctc_refundable(u, L))
    add("r2", other, src="r1")
    record("cash", "+ INC-1, INC-1's upper tier, INC-3.02 and INC-4", "r2")
    add("r3", gain_spm=lambda s: s["snap_prior_law"] - s["snap"], src="r2")
    record("snap", "+ INC-2, SNAP's 2025 cuts repealed", "r3")
    def deduction_change(s):
        """The SPM unit's capped work and child care deduction falls by less than the spending saved where the
        earnings cap binds (Codex on #716). The extract holds the capped deduction (`work_childcare`) and the raw
        spending (`childcare`) but not work expenses, so work expenses are taken at the least the two allow
        (the deduction above child care spending): the fall is then the most the data allow, never above the
        deduction itself, as `models/tools/child-poverty/model.py` recomputes it."""
        saving = sum(childcare_saving(u, L) for u in by_spm.get(s["spm"], []))
        if saving <= 0:
            return 0.0
        before = s["work_childcare"]
        uncapped = max(before - s["childcare"], 0.0) + s["childcare"]
        return before - min(before, uncapped - saving)
    add("r4", gain_spm=deduction_change, src="r3")
    record("childcare", "+ FAM-2.01, the child care guarantee's charge for children under 5", "r4")

    def line200(s):
        return 2 * (L["fpl"][0] + L["fpl"][1] * (max(int(s["numper"]), 1) - 1))
    add("r5", gain_spm=lambda s: s["medical"] if s["totval_y"] <= line200(s) else 0.0, src="r4")
    record("single_plan", "+ the single plan: no premiums or copays at or below 200% of the poverty guideline", "r5")
    # the low-delivery case carried through every step
    for s in spm:
        s["r5_low"] = s["r5"] - (s["r1"] - s["r1_low"])
    record("all_low", "Every step, FAM-1 paid only to units that file today", "r5_low")
    return dict(year=YEAR, steps=steps, smi4=L["smi4"])


def markdown(R):
    st = R["steps"]
    c = lambda k: st[k]["rates"]["children"]["rate"]   # noqa: E731
    cen, low, cl = c("single_plan"), c("all_low"), c("current_law")
    A = ["# Child poverty in 2035 on the booked plan (OUT-01-T1, ledger WS-137)", "",
         "Generated by `models/tools/household/poverty_2035.py --write`; never edit by hand. Role: the measurement "
         "`DEC-2026-12-11-11` asked for, child SPM poverty in 2035 against OUT-01-T1 (8% or lower in 2035; 10% by 2031, "
         "`charter/outcomes.md`). Status: a working measurement on `MOD-household`; static, full take-up unless a row says "
         "otherwise. **Project 2050 analysis of the evidence: not an official score.** It books nothing.", "",
         "## Plainly", "",
         "- **Children in SPM poverty in 2035: %.1f%% with every step the model can apply (%.1f%% if the child benefit "
         "reaches only families that file today), against %.1f%% under current law.** The target is 8%% or lower." % (cen, low, cl),
         "- **%s** The steps below say how much each piece does; two of them (child care and the single plan) are upper "
         "bounds, so the modeled rate leans low; the pieces not modeled are listed after them, with the way each would "
         "move the rate." % (
             "On these steps the target is met." if cen <= TARGET + 1e-9 and low <= TARGET + 1e-9 else
             "On these steps the target is met only with full delivery of the child benefit." if cen <= TARGET + 1e-9 else
             "On these steps the target is missed by %.1f point%s." % (cen - TARGET, "" if abs(cen - TARGET - 1) < 0.05 else "s")),
         "- The secure floor dossier's working figure, about 9% (range 8-12%) on the 2029 baseline, came from the legacy "
         "model with the child benefit and housing's awards; this run is the household model on 2035's households, with "
         "SNAP's restoration, the child care charge and the single plan's out-of-pocket relief, and without housing.", "",
         "## Step by step (SPM poverty, %% of people in 2035)" % (), "",
         "| Step | Children | All people | Poor children (M) | Poverty gap ($B a year) |",
         "| --- | ---: | ---: | ---: | ---: |"]
    for k in ("current_law", "fam1", "cash", "snap", "childcare", "single_plan"):
        r = st[k]["rates"]
        A.append("| %s | %.1f%% | %.1f%% | %.2f | %.0f |" % (st[k]["label"], r["children"]["rate"], r["all"]["rate"],
                                                         r["children"]["poor_m"], st[k]["gap_bn"]))
    A += ["", "**Delivery.** If the child benefit reached only the units that file a return today (the Census's nonfilers "
          "get none, assumption A-6), the child benefit alone gives %.1f%% (against %.1f%% at full delivery), and every "
          "step %.1f%%. The plan enrolls families from records the government holds (`DEC-2026-11-12-06`), so the central "
          "case pays every family; the low case brackets a delivery shortfall." % (c("fam1_low"), c("fam1"), low), "",
          "## Not modeled, and which way each moves the 2035 rate", "",
          "- **Housing's new vouchers** (HOU-4's stages; about 1.6 million more households leased by FY2036): down. The "
          "survey does not say which families would receive them; the dossier's 9% counted them.",
          "- **The VAT's price step from FY2035 and its rebate under G30:** about neutral below the rebate's line, by design; "
          "up for families above it. SPM thresholds would also move with prices.",
          "- **SNAP's earned income deduction at 45% (INC-2.02):** down, for working families on SNAP.",
          "- **Pay:** the minimum wage and employee premiums that become pay (down); the single plan's contribution above "
          "200% of the guideline (up for some families near the line, which the medical step leaves out).",
          "- **Work response:** the secure floor dossier puts a work response at up to 1.6-1.7 points up "
          "(`dossiers/secure-floor/6-cost.md`, part 3); this run is static.",
          "- **Long-term care** starts in January 2036, after this year.", "",
          "## How it was measured", "",
          "- `MOD-household`'s 2029 method carried to 2035 (`budget.baseline(2035)`): the CPS ASEC 2026 households, amounts "
          "grown by type with CBO's February 2026 projections, SPM thresholds with consumer spending per household, "
          "the model's own federal taxes under 2035 current law (P.L. 119-21 in force), SNAP under the 2025 law (A-8). "
          "State median income for the child care charge is the CPS's four-person SPM median, $%s (A-10)." % format(round(R["smi4"]), ","),
          "- **Two steps are upper bounds.** The child care step lowers the SPM's capped work and child care deduction "
          "by the spending the charge saves, recomputed under the earnings cap with work expenses at the least the extract "
          "allows. The single plan's step removes all SPM medical spending, premiums included, for units at or below "
          "200%% of the guideline, though some would still pay for care the plan does not cover (long-term care before "
          "2036, some dental and vision)." % (),
          "- Each rule is the model's own (`rules.py`) at 2035 amounts; INC-3.02's exclusions are indexed from 2029. "
          "Static, full take-up, survey-reported benefits (the CPS records under half of SNAP; `MODEL-CARD.md`, A-8), so "
          "SNAP's step is understated.",
          "- Sampling error: the 2029 child rate's 90% interval is about ±0.6 point (`results.md`, section 9); 2035's is "
          "of the same order. Aging six more years on one survey adds error the interval does not count.", ""]
    return "\n".join(A)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--write", action="store_true")
    ap.add_argument("--check", action="store_true")
    a = ap.parse_args()
    md = markdown(run())
    if a.check:
        with open(OUT, encoding="utf-8") as f:
            if f.read() != md:
                sys.exit("poverty-2035.md is stale: run python3 models/tools/household/poverty_2035.py --write")
        print("poverty-2035.md is current")
    elif a.write:
        with open(OUT, "w", encoding="utf-8") as f:
            f.write(md)
        print("wrote", os.path.relpath(OUT))
    else:
        print(md)


if __name__ == "__main__":
    main()
