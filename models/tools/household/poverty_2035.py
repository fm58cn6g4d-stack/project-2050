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
The levers on file (`DEC-2026-12-17-05`, December 18, 2026; a check, nothing booked), each on top of step 5, which stays
the central reading: (1) row 12's mechanism, a lower federal share (the family's charge unchanged) against copays that
raise the same money (three stated shapes, solved on every family with a child under 5); (2) records-based delivery
(full, half of today's nonfilers, filers only); (3) housing stage 2's vouchers (HOU-4D.01; MOD-housing's leases over
2035) under a stated allocation rule: renter units with children, no subsidy today, at or below HUD's extremely-low-income
line, by equal chance or most severe first, with the SPM's housing cap and the lease-up count as ranges. The note
`dossiers/foundations/notes/child-poverty-2035-levers.md` adds the cost to the goals and the burden.

    python3 models/tools/household/poverty_2035.py            # print the note
    python3 models/tools/household/poverty_2035.py --write    # write poverty-2035.md beside this file
    python3 models/tools/household/poverty_2035.py --check    # fail if the committed note is stale
"""
import argparse
import os
import sys
import zlib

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
    R = dict(year=YEAR, steps=steps, smi4=L["smi4"])
    R["levers"] = levers(B, by_spm, deduction_change, line200)
    return R


# ---- The levers on file (DEC-2026-12-17-05): a check, nothing booked -------------------------------------------------
# Each lever is measured on top of the last step above (`r5`, every step the model applies), which stays as it is.
# Row 12 (P4 trims memo, line 135; DEC-2026-12-06-02): FAM-2 10% leaner from FY2034. In FY2035 it saves $13.7B of
# $136.7B (care_booking.lines_for, central: FAM-2's lines $123.0B after the trim); $24.3B of $242.8B in FY2040.
ROW12_SAVING_FY2035_BN = 13.7
FED_CARE_SHARE = 0.80              # child care's federal share from 2033-34 (care_booking.py, FAM-2.01 row)
# The copay route has to raise ROW12_SAVING / FED_CARE_SHARE, about $17.1B, from families in FY2035, on child care's
# gross cost of about $81-102B (the trimmed child care line $49.6B / 0.9 = $55.1B at 80% of the net of 15% copays, with or
# without today's CCDF netted in, `dossiers/care/3c-design-child-care.md` lines 75-81; the middle, $91.5B, is used).
# The copays are solved in dollars (reviewer and Codex on #729): each family with a child under 5 uses paid care with a
# probability scaled so that gross care, at the cost a child below, is $91.5B, under two participation cases: the same
# rate at every income, and the rate by income that the survey reports today (the share of families with a child under
# 5 reporting paid care, by tenths of income against state median income).
COPAY_GROSS_FY2035 = 91.5e9
CARE_COST_PER_CHILD = 26000        # memo 10 B's $22,000 a full-time place (3c-design-child-care.md line 81) grown with
                                   # pay to 2035 (judgment, about 3.4% a year); it caps a family's charge at the cost
COPAY_FREE_LINES = (0.40, 0.20, 0.0)   # three shapes that raise the same money: copays from 40%, 20% or 0% of state
                                       # median income, rising in a straight line to a cap at 150%, solved for the cap
# Housing stage 2 (HOU-4D.01): households leased, average over calendar 2035, from MOD-housing's own schedule
# (`housing_model.schedules`, `leased_by_month`); stage 1's million is homeless people and doubled-up families, whom
# the survey does not see as renter units of their own, so it is left out (named below).
HUD_ELI_SIZE = {1: 0.7, 2: 0.8, 3: 0.9, 4: 1.0, 5: 1.08, 6: 1.16, 7: 1.24, 8: 1.32}   # HUD's income-limit size factors
HAMFI_OVER_SMI4 = 104200 / 138351  # HUD's FY2025 national median family income ($104,200) over the model's own
                                   # four-person median in 2025 (budget.baseline(2025)'s smi4, $138,351), so area median
                                   # income ages with the model's median: about $44,400 for four in 2035 at 30%
                                   # (reviewer on #729: 0.84 was a ratio to HHS's median, not the model's)
SPM_HOUSING_SHARES = (0.42, 0.48, 0.50)   # the SPM's cap on a housing subsidy, as a share of the threshold: the
# survey's own assisted renters with children in 2035 put (capped subsidy + 30% of 2035 income) / threshold at 0.42 at
# the median and 0.48 at the 75th percentile (the cap binds for most); 0.50 is the legacy model's input
# (models/tools/child-poverty/agenda-assumptions.json, housing_threshold_share)


def _stage2_leased_2035():
    """Stage 2's leased households, the average over calendar 2035, by MOD-housing case, and at 75% lease-up."""
    sys.path.insert(0, os.path.join(HERE, "..", "housing"))
    import housing_model as H   # noqa: E402
    k0 = (YEAR - H.FY0) * 12 + 3   # month 0 is October 2029; January 2035 is month 63
    out = {}
    for case in ("central", "low", "high"):
        P = H.load(case)
        lea = H.leased_by_month(H.schedules(P)["stage2"], P["leased_share"], P["lag_months"])
        out[case] = sum(lea[k0:k0 + 12]) / 12
    P = H.load("central")
    lea = H.leased_by_month(H.schedules(P)["stage2"], 0.75, P["lag_months"])
    out["leased_75"] = sum(lea[k0:k0 + 12]) / 12
    out["cost_fy2035_bn"] = H.rental(P)[0]["hou-4d-01-stage-2"][YEAR]   # rent and fees, FY2035, central
    return out


def _mix_rates(spm, field, alt=None, p=None):
    """Child and all-people rates, poor children (M) and the gap ($B) when unit s receives `alt` with probability
    p(s) and stays at `field` otherwise: the exact expectation, with no random draw."""
    ck = ak = tc = ta = gap = 0.0
    for s in spm:
        q = p(s) if p else 0.0
        poor = (1 - q) * (s[field] < s["threshold"]) + (q * (s[alt] < s["threshold"]) if q else 0.0)
        ck += s["w_children"] * poor
        ak += s["w_people"] * poor
        tc += s["w_children"]
        ta += s["w_people"]
        gap += s["weight"] * ((1 - q) * max(s["threshold"] - s[field], 0)
                              + (q * max(s["threshold"] - s[alt], 0) if q else 0.0))
    return dict(children=100 * ck / tc, all=100 * ak / ta, poor_children_m=ck / 1e6, gap_bn=gap / 1e9)


def levers(B, by_spm, deduction_change, line200):
    L, units, spm = B["law"], B["units"], B["spm"]
    base = _mix_rates(spm, "r5")
    out = dict(base=base)

    # 1. Row 12. The lower federal share: the family's charge is the decided one, so `r5` stands. The copay route:
    # for each participation case, solve each shape's cap so that the charge raises $17.1B more than the decided one;
    # then redo the child care step with it.
    fam = [u for u in units if u["n_dep_u5"] > 0]
    need = ROW12_SAVING_FY2035_BN * 1e9 / FED_CARE_SHARE

    def ratio(u):
        return u["t_agi"] / rules.state_median(u["n_people"], L["smi4"])

    def charge(income, size, free, cap):
        x = income / rules.state_median(size, L["smi4"])
        return cap * income * min(max((x - free) / (1.5 - free), 0.0), 1.0)

    # use rates: by tenths of income against state median income, as the survey reports paid care today
    ranked = sorted(fam, key=ratio)
    total_w = sum(u["weight"] for u in fam)
    today, cut, acc, members = {}, 1, 0.0, []
    for u in ranked:
        members.append(u)
        acc += u["weight"]
        if acc >= total_w * cut / 10 or u is ranked[-1]:
            r = sum(m["weight"] for m in members if m.get("childcare", 0) > 0) / sum(m["weight"] for m in members)
            for m in members:
                today[id(m)] = r
            members, cut = [], cut + 1

    def scaled(rate_of):
        """Use probabilities scaled (each at most 1) so that gross care is COPAY_GROSS_FY2035."""
        lo, hi = 0.0, 50.0
        for _ in range(60):
            k = (lo + hi) / 2
            g = sum(u["weight"] * min(1.0, k * rate_of(u)) * u["n_dep_u5"] * CARE_COST_PER_CHILD for u in fam)
            lo, hi = (k, hi) if g < COPAY_GROSS_FY2035 else (lo, k)
        return {id(u): min(1.0, hi * rate_of(u)) for u in fam}

    payers = lambda free, cap: (sum(u["weight"] for u in fam if charge(u["t_agi"], u["n_people"], free, cap) > 0)  # noqa: E731
                                / sum(u["weight"] for u in fam))
    out["copay"] = dict(need_bn=need / 1e9, gross_bn=COPAY_GROSS_FY2035 / 1e9, payers_decided=payers(0.85, 0.07), cases={})
    for case, rate_of in (("same", lambda u: 1.0), ("today", lambda u: today[id(u)])):
        use = scaled(rate_of)

        def collected(free, cap, use=use):
            return sum(u["weight"] * use[id(u)] * min(u["n_dep_u5"] * CARE_COST_PER_CHILD,
                                                      charge(u["t_agi"], u["n_people"], free, cap)) for u in fam)

        def solve(free, target):
            if collected(free, 1.0) < target:
                return None
            lo, hi = 0.0, 1.0
            for _ in range(50):
                mid = (lo + hi) / 2
                lo, hi = (mid, hi) if collected(free, mid) < target else (lo, mid)
            return hi
        decided = collected(0.85, 0.07)
        target = decided + need
        C = dict(decided_bn=decided / 1e9, decided_share=decided / COPAY_GROSS_FY2035, cap_at_85=solve(0.85, target), shapes=[])
        for free in COPAY_FREE_LINES:
            cap = solve(free, target)

            def saving(u, free=free, cap=cap):
                q = u["n_dep_u5"] + u["n_dep_5_12"]
                if not q or u.get("childcare", 0) <= 0:
                    return 0.0
                return max(u["childcare"] * u["n_dep_u5"] / q - charge(u["t_agi"], u["n_people"], free, cap), 0.0)
            for s in spm:
                # the child care step again, with this shape's charge in place of the decided one
                s["c4"] = s["r3"] + _deduction_with(s, by_spm, saving)
                s["c5"] = s["c4"] + (s["medical"] if s["totval_y"] <= line200(s) else 0.0)
            C["shapes"].append(dict(free=free, cap=cap, line4=free * rules.state_median(4, L["smi4"]),
                                    payers_share=payers(free, cap), **_mix_rates(spm, "c5")))
        out["copay"]["cases"][case] = C

    # 2. Records-based delivery (FAM-1.08 to 1.10). The central case already pays every family; measured against
    # the filers-only case, with half of today's nonfilers reached between them (a unit is in that half by a fixed
    # rule, the parity of the CRC-32 of its SPM unit number, so the case is reproducible).
    for s in spm:
        s["d_half"] = s["r5_low"] + ((s["r5"] - s["r5_low"]) if zlib.crc32(str(s["spm"]).encode()) % 2 == 0 else 0.0)
    nonfiler_bn = sum(u["weight"] * rules.afa_child_benefit(u, L) for u in units if u["filestat"] == 6) / 1e9
    nonfiler_kids = sum(u["weight"] * (u["n_dep_u6"] + u["n_dep_6_16"] + u["n_dep_17"]) for u in units if u["filestat"] == 6) / 1e6
    out["delivery"] = dict(full=base, half=_mix_rates(spm, "d_half"), filers=_mix_rates(spm, "r5_low"),
                           nonfiler_bn=nonfiler_bn, nonfiler_kids_m=nonfiler_kids)

    # 3. Housing stage 2 in the household model. Eligible (HOU-4D.01's targeting, as far as the survey shows it): a
    # renter SPM unit with children, no housing subsidy today, income at or below HUD's extremely-low-income line
    # (the greater of 30% of area median income and the poverty guideline, by HUD's size factors). The survey has no
    # rent, so "severe problems" (rent over half of income, or bad conditions) cannot be tested: every eligible unit
    # stands in. The voucher's SPM value: the threshold's housing share less the family's 30% of income.
    leased = _stage2_leased_2035()
    eligible = []
    for s in spm:
        n = max(int(s["numper"]), 1)
        f = HUD_ELI_SIZE.get(n, 1.32 + 0.08 * (n - 8))
        eli = max(0.30 * HAMFI_OVER_SMI4 * L["smi4"] * f, L["fpl"][0] + L["fpl"][1] * (n - 1))
        if s["tenure"] == 3 and s["housing"] <= 0 and s["numkids"] > 0 and s["totval_y"] <= eli:
            eligible.append(s)
    pool = sum(s["weight"] for s in eligible)
    eligible_ids = {id(s) for s in eligible}
    runs = {}
    for share in SPM_HOUSING_SHARES:
        for s in spm:
            s["v"] = s["r5"] + (max(share * s["threshold"] - 0.3 * max(s["totval_y"], 0.0), 0.0) if id(s) in eligible_ids else 0.0)
        for count_key in ("central", "low", "high", "leased_75"):
            n_award = leased[count_key]
            # (a) the order the program's guidance gives no data for: equal chance for every eligible unit
            p = min(n_award / pool, 1.0)
            runs[(share, count_key, "equal")] = _mix_rates(spm, "r5", "v", lambda s, p=p: p if id(s) in eligible_ids else 0.0)
            # (b) memo 2 B's order as national guidance, most severe first: proxied by the lowest income against the
            # threshold first, until the count is used
            ranked = sorted(eligible, key=lambda s: max(s["totval_y"], 0.0) / s["threshold"])
            take, left = {}, n_award
            for s in ranked:
                if left <= 0:
                    break
                take[id(s)] = min(1.0, left / s["weight"])
                left -= s["weight"]
            runs[(share, count_key, "poorest")] = _mix_rates(spm, "r5", "v", lambda s, t=take: t.get(id(s), 0.0))
    out["vouchers"] = dict(leased=leased, pool=pool, pool_poor_share=sum(s["weight"] for s in eligible if s["r5"] < s["threshold"]) / pool,
                           runs=runs)

    # All three: the lower federal share (no change), full delivery (the central case) and the vouchers' central run
    out["combined"] = runs[(SPM_HOUSING_SHARES[1], "central", "equal")]
    return out


def _deduction_with(s, by_spm, saving_fn):
    """The child care step's deduction change (as `run`'s `deduction_change`) for another charge."""
    saving = sum(saving_fn(u) for u in by_spm.get(s["spm"], []))
    if saving <= 0:
        return 0.0
    before = s["work_childcare"]
    uncapped = max(before - s["childcare"], 0.0) + s["childcare"]
    return before - min(before, uncapped - saving)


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
          "survey does not say which families would receive them; the dossier's 9% counted them. Stage 2's share is "
          "measured below as a lever, under a stated allocation rule.",
          "- **The VAT's price step from FY2035 and its rebate under G30:** about neutral below the rebate's line, by design; "
          "up for families above it. SPM thresholds would also move with prices.",
          "- **SNAP's earned income deduction at 45% (INC-2.02):** down, for working families on SNAP.",
          "- **Pay:** the minimum wage and employee premiums that become pay (down); the single plan's contribution above "
          "200% of the guideline (up for some families near the line, which the medical step leaves out).",
          "- **Work response:** the secure floor dossier puts a work response at up to 1.6-1.7 points up "
          "(`dossiers/secure-floor/6-cost.md`, part 3); this run is static.",
          "- **Long-term care** starts in January 2036, after this year.", ""] + levers_markdown(R["levers"]) + [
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


def levers_markdown(V):
    """The levers' section (DEC-2026-12-17-05)."""
    b = V["base"]["children"]
    pct = lambda x: "%.1f%%" % x            # noqa: E731
    chg = lambda x: "%+.2f" % (x - b)       # noqa: E731
    cp, dv, vo = V["copay"], V["delivery"], V["vouchers"]
    runs = vo["runs"]
    cen = runs[(SPM_HOUSING_SHARES[1], "central", "equal")]["children"]
    lo = min(r["children"] for r in runs.values())
    hi = max(r["children"] for r in runs.values())
    same, today = cp["cases"]["same"], cp["cases"]["today"]
    A = ["## The levers on file, priced (`DEC-2026-12-17-05`; a check, nothing booked)", "",
         "Each lever is measured on top of the last step above (%s), which stays the central reading. The note "
         "`dossiers/foundations/notes/child-poverty-2035-levers.md` adds each lever's cost to the goals and its burden." % pct(b), "",
         "| Lever | Children in SPM poverty, 2035 | Change | Poor children (M) | Poverty gap ($B) |",
         "| --- | ---: | ---: | ---: | ---: |",
         "| Every step above (central) | %s | | %.2f | %.0f |" % (pct(b), V["base"]["poor_children_m"], V["base"]["gap_bn"]),
         "| 1a. Row 12 by a lower federal share: the family's charge is the decided one | %s | +0.00 | %.2f | %.0f |"
         % (pct(b), V["base"]["poor_children_m"], V["base"]["gap_bn"])]
    for x, y in zip(same["shapes"], today["shapes"]):
        start = ("from %d%% of state median income ($%s for four)" % (round(100 * x["free"]), format(round(x["line4"], -2), ",.0f"))
                 if x["free"] else "from the first dollar")
        A.append("| 1b. Row 12 by copays instead: copays %s, rising to %.1f%% of income at 150%% of state median income "
                 "(%.1f%% with care used as today) | %s | %s to %s | %.2f | %.0f |"
                 % (start, 100 * x["cap"], 100 * y["cap"], pct(x["children"]), chg(min(x["children"], y["children"])),
                    chg(max(x["children"], y["children"])), x["poor_children_m"], x["gap_bn"]))
    A += ["| 2. Records-based delivery reaches every family (the central case) | %s | +0.00 | %.2f | %.0f |"
          % (pct(b), dv["full"]["poor_children_m"], dv["full"]["gap_bn"]),
          "| 2'. It reaches half of today's nonfilers | %s | %s | %.2f | %.0f |"
          % (pct(dv["half"]["children"]), chg(dv["half"]["children"]), dv["half"]["poor_children_m"], dv["half"]["gap_bn"]),
          "| 2''. It reaches only families that file today | %s | %s | %.2f | %.0f |"
          % (pct(dv["filers"]["children"]), chg(dv["filers"]["children"]), dv["filers"]["poor_children_m"], dv["filers"]["gap_bn"]),
          "| 3. Housing stage 2's vouchers, equal chance across the eligible (central) | %s | %s | %.2f | %.0f |"
          % (pct(cen), chg(cen), runs[(SPM_HOUSING_SHARES[1], "central", "equal")]["poor_children_m"], runs[(SPM_HOUSING_SHARES[1], "central", "equal")]["gap_bn"]),
          "| 3'. The same count, most severe first (lowest income against the line) | %s | %s | %.2f | %.0f |"
          % (pct(runs[(SPM_HOUSING_SHARES[1], "central", "poorest")]["children"]), chg(runs[(SPM_HOUSING_SHARES[1], "central", "poorest")]["children"]),
             runs[(SPM_HOUSING_SHARES[1], "central", "poorest")]["poor_children_m"], runs[(SPM_HOUSING_SHARES[1], "central", "poorest")]["gap_bn"]),
          "| **All three** (1a, 2 and 3) | **%s** | **%s** | %.2f | %.0f |"
          % (pct(V["combined"]["children"]), chg(V["combined"]["children"]), V["combined"]["poor_children_m"], V["combined"]["gap_bn"]),
          "",
          "- **Row 12.** A lower federal share leaves families' charge as decided, so the rate does not move. The copay route "
          "has to raise about $%.1fB more from families in FY2035 ($%.1fB of federal saving at child care's %d%% federal "
          "share). It is solved in dollars, with families using paid care at a rate scaled so that gross child care is the "
          "plan's $%.1fB ($%s a child), in two cases: the same rate at every income (the decided charge then collects $%.1fB, "
          "%.0f%% of gross; the care dossier's sizing says 15%%), and the rate by income the survey reports today ($%.1fB, %.0f%%). "
          "With copays still starting at 85%% of state median income, %s; so copays would have to start lower, and three "
          "shapes raise the money: %s. Families paying a copay would rise from about %.0f%% of those with a child under 5 to "
          "%.0f-%.0f%%. On today's care spending, which is all a static run sees, the poverty rate moves little (%s to %s "
          "points): poor families report little paid care. New users' copays, the care families would forgo, and states that "
          "cut back are not counted."
          % (cp["need_bn"], ROW12_SAVING_FY2035_BN, round(100 * FED_CARE_SHARE), cp["gross_bn"], format(CARE_COST_PER_CHILD, ","),
             same["decided_bn"], 100 * same["decided_share"], today["decided_bn"], 100 * today["decided_share"],
             ("no rate raises it with the same use at every income (families above the line already pay near the full cost), "
              "and it would take %.0f%% of income with use as today" % (100 * today["cap_at_85"])) if same["cap_at_85"] is None
             else "it would take %.0f%% or %.0f%% of income" % (100 * same["cap_at_85"], 100 * today["cap_at_85"]),
             "; ".join(("from %d%% of state median income, rising to %.0f%% or %.0f%% of income" % (round(100 * x["free"]), 100 * x["cap"], 100 * y["cap"]))
                       if x["free"] else "from the first dollar, rising to %.0f%% or %.0f%%" % (100 * x["cap"], 100 * y["cap"])
                       for x, y in zip(same["shapes"], today["shapes"])),
             100 * cp["payers_decided"], 100 * min(x["payers_share"] for x in same["shapes"]),
             100 * max(x["payers_share"] for x in same["shapes"]),
             chg(min(x["children"] for C in (same, today) for x in C["shapes"])),
             chg(max(x["children"] for C in (same, today) for x in C["shapes"]))),
          "- **Records-based delivery.** The central case already pays every family, so full delivery does not lower %s; "
          "it is what keeps the rate from %s. Today's nonfilers have about %.1f million children and would receive about "
          "$%.0fB of the child benefit in 2035 at the model's amounts." % (pct(b), pct(dv["filers"]["children"]),
                                                                           dv["nonfiler_kids_m"], dv["nonfiler_bn"]),
          "- **Housing stage 2.** About %s households leased on average over 2035 (MOD-housing's central schedule; %s-%s across "
          "its cases, %s at 75%% lease-up), among about %.1f million eligible renter units with children (%.0f%% of them poor "
          "at the last step). Stage 1's million is left out: homeless people are not in the survey, and doubled-up families "
          "do not appear as renter units of their own, so moving them out cannot be measured here. Across the allocation "
          "rules, lease-up counts and the SPM's housing cap (%.2f-%.2f of the threshold), the rate is %s to %s (central %s). "
          "Most severe first lowers the gap more and the rate less: the poorest families gain the most but fewer cross the line."
          % (format(round(vo["leased"]["central"], -3), ",.0f"), format(round(vo["leased"]["low"], -3), ",.0f"),
             format(round(vo["leased"]["high"], -3), ",.0f"), format(round(vo["leased"]["leased_75"], -3), ",.0f"),
             vo["pool"] / 1e6, 100 * vo["pool_poor_share"], SPM_HOUSING_SHARES[0], SPM_HOUSING_SHARES[-1], pct(lo), pct(hi), pct(cen)),
          ""]
    return A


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
