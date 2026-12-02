#!/usr/bin/env python3
"""Run the household model: the 2029 baseline, its benchmarks, the typical families and the provision scenarios.

Role: the household model's one command (`MODEL-CARD.md`, "How to run"). Status: working.

  python3 models/tools/household/run.py [--ledger FILE] [--out DIR] [--record] [--update-snapshot]

Writes `results.json` and `results.md` (generated; regenerate, never edit), both opening with the toolkit's results
header (`models/schema/README.md`), stamped by `models/runlog.py`. With no `--ledger` it starts from the budget model's
`build/ledger.json` when that exists and otherwise from the committed snapshot (`snapshot/ledger.json`), so it runs from a
fresh clone. `run-all.sh` runs it with the built ledger and copies both files into `models/tools/household/`;
`--update-snapshot` copies the built ledger's amounts into the snapshot (do it when the ledger changes, in the same PR as
the new results). `--record` stamps the commit and appends a `RUN-` row to `models/runs.csv`.
"""
import argparse
import json
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", ".."))
import runlog  # noqa: E402  (models/runlog.py)

from budget import baseline
from distribution import assign, average_rates, table
from families import CEILING, CEILING_CASES, FAMILIES, ceiling_check, marginal_rates
from poverty import rates
import provisions as P

TPC_2029 = {  # Tax Policy Center T26-0045 (June 18, 2026), 2029, % of expanded cash income: income tax, payroll
    1: (-3.66, 6.08), 2: (-0.07, 7.70), 3: (4.52, 7.69), 4: (7.71, 7.90), 5: (16.16, 5.52), "T1": (23.33, 2.13),
    "all": (10.85, 6.51)}
CENSUS_2025 = {"all": 13.1, "children": 13.4, "18_64": 12.3, "65_plus": 15.4}  # P60-290, table 4
SOI_2023 = {"eitc_bn": 66.27, "ctc_odc_nonref_bn": 84.42, "actc_bn": 34.53}     # IRS SOI tables 2.5 and 3.3


MODEL_ID = "MOD-household"
VERSION = "0.10.0"   # CHANGELOG.md; the rule is in models/schema/README.md, "Versions"
STATUS = "working"
CODE = [os.path.join(HERE, f) for f in (
    "budget.py", "conventions.py", "d3.py", "data.py", "distribution.py", "families.py", "params.py", "poverty.py",
    "provisions.py", "rules.py", "run.py", "snap2025.py", "tax.py")] + [
    os.path.join(HERE, "..", "inputs.py"), os.path.join(HERE, "..", "scenarios.py")]
DATA = os.path.join(HERE, "..", "..", "data")
INPUTS = [os.path.join(HERE, "parameters.csv"), os.path.join(HERE, "keys.csv"), os.path.join(HERE, "intervals.json"),
          os.path.join(HERE, "take-home-flags.csv.gz")] + [
    os.path.join(DATA, "household", f) for f in ("households.csv.gz", "spm.csv.gz", "units.csv.gz")] + [
    os.path.join(DATA, "cbo", "economic_economic_projections_fiscal_2026-02.csv")] + [
    os.path.join(DATA, "inputs", f) for f in ("incidence-rows.csv", "incidence-keys.csv", "incidence-phase-in.csv", "scenarios.json")]


def header(R, ledger_path, commit=None):
    """The toolkit's results header. The ledger is an input like the others; a ledger equal to the committed snapshot is
    listed under the snapshot's path, so a run from `build/ledger.json` and a run from the snapshot give one header."""
    ledger = P.SNAPSHOT
    if runlog.sha256_file(ledger_path) != runlog.sha256_file(P.SNAPSHOT) and P.ledger_values(ledger_path) != P.ledger_values(P.SNAPSHOT):
        ledger = ledger_path   # a changed ledger: its own hash, so the header shows the results are not the committed ones
    return runlog.header(
        MODEL_ID, VERSION, STATUS, code=CODE, inputs=INPUTS + [ledger],
        units="dollars a year per household unless a table says otherwise; poverty rates in percent of people; counts in millions; "
              "provision amounts in dollars per household per year, FY2030-39 average",
        price_basis="nominal dollars of the year shown (2025 survey dollars aged to 2029 with CBO's February 2026 projections)",
        year_type="income year 2025 (the CPS ASEC 2026) and the 2029 current-law baseline; fiscal years for the provision amounts",
        baseline_vintage="CPS ASEC 2026 (income year 2025); CBO February 2026 economic projections; P.L. 119-21 in force; the budget model's ledger "
                         "(snapshot/ledger.json)",
        scoring_convention="static: no behavioral or macroeconomic response; full take-up of new benefits; distribution on the D3 convention "
                           "(equal households, expanded cash income per square root of size)",
        scenarios=sorted(R["provisions"]["scenarios"]),
        uncertainty="90% sampling intervals from the Census's 160 replicate weights for the headline poverty, tax-rate and D3 outputs "
                    "(results section 9, intervals.json); under-reporting, top-coding and the model's assumptions are larger for most outputs and not quantified",
        commit=commit)


def r1(x):
    return round(x, 1)


def unit_distribution(B):
    """Tax units ranked by expanded cash income, quintiles of equal numbers of people (TPC's convention)."""
    us = B["units"]
    for u in us:
        u["expanded"] = u["cash"] + u["t_fica_er"]
        u["income_tax"] = u["t_income_tax"]
        u["payroll"] = u["t_payroll"]
        u["numper"] = u["n_people"]
    assign(us, "expanded", by="people")
    return average_rates(us)


def aggregates(B):
    us = B["units"]
    s = lambda k: sum(u["weight"] * u[k] for u in us) / 1e9
    return {"agi_bn": r1(s("t_agi")), "census_agi_bn": r1(s("c_agi")),
            "income_tax_bn": r1(s("t_income_tax")), "census_income_tax_bn": r1(s("c_fedtax_ac") - s("c_eitc") - s("c_actc")),
            "eitc_bn": r1(s("t_eitc")), "census_eitc_bn": r1(s("c_eitc")),
            "ctc_bn": r1(s("t_ctc_total")), "census_ctc_bn": r1(s("c_ctc") + s("c_actc")),
            "actc_bn": r1(s("t_actc")), "census_actc_bn": r1(s("c_actc")),
            "payroll_employee_bn": r1(s("t_fica_ee") + s("t_se_tax")), "census_fica_bn": r1(s("c_fica")),
            "households_m": r1(sum(h["weight"] for h in B["households"]) / 1e6)}


def poverty_block(B, with_census_field=False):
    out = {"model": {k: {kk: round(vv, 2) for kk, vv in v.items()} for k, v in rates(B["spm"], "resources_model").items()},
           "census_taxes": {k: {kk: round(vv, 2) for kk, vv in v.items()} for k, v in rates(B["spm"], "resources_census").items()}}
    if with_census_field:
        out["census_published_field"] = {k: round(v["rate"], 2) for k, v in rates(B["spm"], "resources").items()}
    return out


def provision_runs(B, ledger_path):
    led = P.ledger_values(ledger_path)
    pkg, opts = P.rows(led)
    S = P.scenarios()
    KL = P.legacy_keys()
    KM, src = P.model_keys(B)
    hh = P.mid_window_households(B)
    inc = P.model_incomes(B)
    out = {"keys": {k: {"source": src[k], "shares": [r1(x) for x in KM[k][0]], "top1": r1(KM[k][1]),
                        "legacy": KL[k][0], "legacy_top1": KL[k][1]} for k in KM},
           "households_mid_window_m": r1(hh / 1e6), "group_income_mid_window": {k: round(v) for k, v in inc.items()},
           "scenarios": {}}
    for name, (o, drop) in S.items():
        legacy = P.run(pkg, opts, o, drop, KL)[0]
        model = P.run(pkg, opts, o, drop, KM, hh, inc)[0]
        out["scenarios"][name] = {"legacy": legacy, "model": model}
    # reconciliation, scenario Q: from the legacy setup to the model's, one change at a time
    qname = next(n for n in S if n.startswith("Q."))
    o, drop = S[qname]
    steps = [("Legacy model (legacy keys, 140M households)", dict(KL), P.LEGACY_HH)]
    K = dict(KL)
    steps.append((f"Households: the CPS count grown to FY2034-35, {hh / 1e6:.1f}M", dict(K), hh))
    for k in sorted(KM, key=lambda k: k):
        if src[k] == "micro":
            K[k] = KM[k]
            steps.append((f"Key `{k}` measured on the CPS", dict(K), hh))
    rec, prev = [], None
    for label, keys, n in steps:
        res = P.run(pkg, opts, o, drop, keys, n)[0]
        row = {"step": label, **{g: res[g]["net"] for g in P.GROUPS + ["Q5x", "T1"]}}
        if prev:
            row["change_q4"] = row["Q4"] - prev["Q4"]
            row["change_q1"] = row["Q1"] - prev["Q1"]
        rec.append(row)
        prev = row
    out["reconciliation_q"] = rec
    # sensitivity (the lead's answer on #318): the housing key as typed (60% in Q1) in place of the CPS measure
    Ks = dict(KM)
    Ks["housing"] = KL["housing"]
    out["sensitivity_housing_legacy_q"] = {
        "central": {g: out["scenarios"][qname]["model"][g]["net"] for g in P.GROUPS + ["Q5x", "T1"]},
        "housing_legacy": {g: v["net"] for g, v in P.run(pkg, opts, o, drop, Ks, hh, inc)[0].items()}}
    return out


def state_medians(B):
    """Median cash income of four-person SPM units, nationally and by state (states with 40 or more such units), in
    2029 dollars: the CPS's stand-in for HHS's state median income, which FAM-2.01's lines use."""
    st = {h["hh"]: h["state"] for h in B["households"]}
    by = {}
    for s in B["spm"]:
        if s["numper"] == 4:
            by.setdefault(st[s["hh"]], []).append((s["totval_y"], s["weight"]))

    def med(v):
        v, acc = sorted(v), 0.0
        half = sum(w for _, w in v) / 2
        for x, w in v:
            acc += w
            if acc >= half:
                return x
    states = {k: med(v) for k, v in by.items() if len(v) >= 40}
    return {"national": round(med([x for v in by.values() for x in v])), "lowest": round(min(states.values())),
            "lowest_state_fips": min(states, key=states.get), "states": len(states)}



def ceiling_options(B):
    """What two fixes would cost on the 2029 households (static, full take-up), for the lead's options."""
    from collections import defaultdict
    out = {}
    for x in (500, 750):
        c = sum(u["weight"] * min(u["t_tax_before_credits"], x * (u["n_dep_u6"] + u["n_dep_6_16"] + u["n_dep_17"]))
                for u in B["units"])
        out[f"family_offset_{x}_bn"] = r1(c / 1e9)
    earn = defaultdict(float)
    for u in B["units"]:
        earn[u["spm"]] += max(u["wage_h"] + u["wage_s"] + u["se_h"] + u["se_s"] + u["dep_wages"], 0)
    out["snap_earnings_deduction_45_bn_upper"] = r1(sum(s["weight"] * 0.3 * 0.25 * earn[s["spm"]]
                                                        for s in B["spm"] if s["snap"] > 0) / 1e9)
    return out


# CCDF's school-age reach (FAM-2.04): ACF's FY2023 average of 1,622,700 children a month, 34% aged 6 to under 13 and
# 10% aged 5 to under 6 (EV-CAR-700); the plan keeps the block grant's school-age share at its FY2029 level, indexed.
CCDF_SCHOOL_AGE_CHILDREN = 1622700 * (0.34 + 0.10)


def inc4_sensitivity(B):
    """INC-4's measurement under other readings of the survey (`rules.cdctc_refundable`): spending under-reported by
    a quarter, a half or double; and CCDF's school-age reach netted again, as if the survey reported care before the
    block grant's payments (it does not: it asks what families paid). The reach is the children CCDF serves aged 5 to
    12 against the CPS's children 5 to 12 in units at or below 85% of state median income that pay for care."""
    from rules import cdctc_refundable, state_median
    us, L = B["units"], B["law"]
    tot = lambda **k: sum(u["weight"] * cdctc_refundable(u, L, **k) for u in us) / 1e9
    paying = sum(u["weight"] * u["n_dep_5_12"] for u in us if u.get("childcare", 0) > 0 and u["n_dep_5_12"]
                 and u["t_agi"] <= 0.85 * state_median(u["n_people"], L["smi4"]))
    reach = min(CCDF_SCHOOL_AGE_CHILDREN / paying, 1.0)
    gainers = [u for u in us if cdctc_refundable(u, L) > 0]
    return {"spend_x1_25_bn": round(tot(spend_scale=1.25), 2), "spend_x1_5_bn": round(tot(spend_scale=1.5), 2),
            "spend_x2_bn": round(tot(spend_scale=2.0), 2),
            "ccdf_school_age_children_m": round(CCDF_SCHOOL_AGE_CHILDREN / 1e6, 2),
            "cps_school_age_paying_eligible_m": round(paying / 1e6, 2), "ccdf_reach": round(reach, 2),
            "ccdf_netted_again_bn": round(tot(school_age_netted=reach), 2),
            "gaining_units_m": round(sum(u["weight"] for u in gainers) / 1e6, 2),
            "gain_school_age_share": round(sum(u["weight"] * cdctc_refundable(u, L) for u in gainers
                                               if u["n_dep_5_12"]) / max(sum(u["weight"] * cdctc_refundable(u, L)
                                                                             for u in gainers), 1), 3)}


def secure_floor_rules(B, ledger_path):
    """The secure floor's rules on the 2029 baseline households: what each pays in 2029 at full take-up, against the
    booked FY2030-39 yearly average; and INC-1.02's other reading (`rules.inc1_02_age_aligned`)."""
    from rules import RULES, inc1_02_age_aligned
    led = P.ledger_values(ledger_path)
    us, L = B["units"], B["law"]
    tot = lambda fn: sum(u["weight"] * fn(u, L) for u in us) / 1e9
    snap_cut = sum(h["weight"] * h["snap_cut"] for h in B["households"]) / 1e9
    out = {"inc1_childless_eitc_bn": r1(tot(RULES["inc1_childless_eitc"])), "inc1_booked_avg_bn": r1(100 * led["INC-1"]),
           "snap_cut_bn": r1(snap_cut), "inc2_booked_avg_bn": r1(100 * led["INC-2"]),
           "inc3_02_exclusions_bn_2034_prices": round(tot(RULES["ssi_exclusions_indexed"]), 2),
           "inc4_cdctc_refundable_bn": round(tot(RULES["cdctc_refundable"]), 2), "inc4_booked_avg_bn": r1(100 * led["INC-4"]),
           "smi4": round(L["smi4"])}
    out["inc4_sensitivity"] = inc4_sensitivity(B)
    alt = [(u["weight"], inc1_02_age_aligned(u, L)) for u in us]
    out["inc1_02_age_aligned"] = {"units_losing_m": round(sum(w for w, x in alt if x < 0) / 1e6, 2),
                                  "loss_bn": round(sum(w * x for w, x in alt if x < 0) / 1e9, 2),
                                  "avg_loss": round(sum(w * x for w, x in alt if x < 0) / max(sum(w for w, x in alt if x < 0), 1))}
    return out


def d3_block(B, ledger_path):
    """The D3 report's other parts (ported from the retired `incidence-make-md.py`): the revenue-mix test, the
    year-by-year paths, and the rows that move the fourth quintile, in both versions."""
    import d3
    out = {"ledger_summary": {k: v for k, v in json.load(open(ledger_path))["summary"].items()
                              if k.startswith("dynamic") or k in ("gap_mid", "gap_after_accepted")}}
    for ver, D in (("legacy", d3.D3.load(ledger_path)), ("model", d3.D3.load(ledger_path, model=B))):
        qname = next(n for n in D.SCEN if n.startswith("Q."))
        o = D.QO
        c19 = [x if x != "C19b" else "C19" for x in o]
        _, lines = D.run(o)
        items = sorted(((abs(D.per_hh(d["Q4"], "Q4")), rid, label, side, round(D.per_hh(d["Q4"], "Q4")))
                        for rid, label, side, amt, d in lines), reverse=True)[:25]
        out[ver] = {"gf": {n.split(".")[0]: list(D.gf_test(sc[0])) for n, sc in D.SCEN.items()},
                    "years": {"Q": D.series(o), "Q-C19": D.series(c19), "Q-EDU": D.series(D.QEDU)},
                    "q4_items": [{"id": i[1], "label": i[2], "side": i[3], "per_q4_household": i[4]} for i in items],
                    "scenario_q": qname}
    return out


INTERVALS = os.path.join(os.path.dirname(os.path.abspath(__file__)), "intervals.json")


def intervals_block(R):
    """The committed replicate-weight intervals (`intervals.py`), each with this run's own estimate beside the
    interval run's, so a drifted figure is visible. The half-width is a property of the sample; it is applied to this
    run's estimate when the two differ."""
    if not os.path.exists(INTERVALS):
        return None
    with open(INTERVALS) as f:
        I = json.load(f)
    pv = R["baseline_2029"]["poverty"]["model"]
    d3 = R["baseline_2029"]["distribution_d3"]
    sc = R["provisions"]["scenarios"]
    tag = {n.split(".")[0]: n for n in sc}
    now = {"poverty_2029_model": {f"rate_{k}": v["rate"] for k, v in pv.items()},
           "tax_rates_2029_d3": {}, "d3_net_per_household": {}}
    now["poverty_2029_model"]["poor_all_m"] = pv["all"]["poor_m"]
    now["poverty_2029_model"]["poor_children_m"] = pv["children"]["poor_m"]
    now["poverty_2029_model"]["gap_bn"] = R["baseline_2029"]["poverty_gap_bn"]
    for g, v in d3.items():
        lab = {"all": None, "T1": "T1"}.get(g, f"Q{g}")
        if lab:
            now["tax_rates_2029_d3"][f"income_tax_rate_{lab}"] = v["income_tax_rate"]
            now["tax_rates_2029_d3"][f"federal_rate_{lab}"] = v["federal_rate"]
    for m in I["metrics"].get("d3_net_per_household", {}):
        t, _, g = m.partition("_net_")
        if t in tag:
            now["d3_net_per_household"][m] = sc[tag[t]]["model"][g]["net"]
    out = {k: v for k, v in I.items() if k != "metrics"}
    out["metrics"] = {}
    for block, ms in I["metrics"].items():
        out["metrics"][block] = {}
        for m, v in ms.items():
            cur = now.get(block, {}).get(m)
            out["metrics"][block][m] = dict(v, current=cur,
                                            drifted=(cur is not None and abs(cur - v["value"]) > max(v["half90"] / 2, 0.06)))
    return out


def money(v):
    return ("+" if v >= 0 else "−") + f"${abs(v):,.0f}"


def markdown(R, h):
    o = []
    A = o.append
    A("# Household model: results\n")
    A(runlog.schema.markdown_header(h) + "\n")
    A("Generated by `models/tools/household/run.py` from the committed CPS extract, the budget model's ledger and the "
      "adopted incidence rows. Role: generated results of `MOD-household` (`MODEL-CARD.md`). Regenerate it; never edit "
      "it by hand. Status: working (maintenance step M3).\n")
    b25, b29 = R["baseline_2025"], R["baseline_2029"]
    A("## 1. SPM poverty, baseline\n")
    A("Percent of people below the SPM line. 2025 is the survey year; 2029 is current law aged to 2029 (`MODEL-CARD.md`, A-2 to A-6). "
      "\"Census taxes\" keeps the Census tax model's figures (at their 2025 share of cash income when aged); \"model\" puts "
      "the model's own federal income and payroll taxes in their place.\n")
    A("| Group | Census, published 2025 (P60-290) | 2025, Census taxes | 2025, model taxes | 2029, Census taxes held | 2029, model |\n| --- | --- | --- | --- | --- | --- |")
    names = {"all": "All people", "children": "Children under 18", "18_64": "Adults 18-64", "65_plus": "65 and over"}
    for k, n in names.items():
        A(f"| {n} | {CENSUS_2025[k]}% | {b25['poverty']['census_taxes'][k]['rate']:.1f}% | {b25['poverty']['model'][k]['rate']:.1f}% "
          f"| {b29['poverty']['census_taxes'][k]['rate']:.1f}% | {b29['poverty']['model'][k]['rate']:.1f}% |")
    A(f"\nPoor people in 2029 (model): {b29['poverty']['model']['all']['poor_m']:.1f} million, of whom "
      f"{b29['poverty']['model']['children']['poor_m']:.1f} million children. SPM poverty gap in 2029: "
      f"${b29['poverty_gap_bn']:.0f} billion a year.\n")
    sl = R["snap_law_2029"]
    A("### SNAP under P.L. 119-21 in the 2029 baseline (A-8)\n")
    A("The 2029 baseline applies the 2025 law's SNAP changes (`snap2025.py`): the wider work rule, calibrated to CBO's "
      "participation estimates by group, and the energy-assistance and internet-cost changes. Not applied: the state cost "
      "share's state responses and the noncitizen rule.\n")
    A(f"- SNAP in 2029, as the CPS reports it: ${sl['snap_prior_law_bn']}B at prior law, ${sl['snap_bn']}B under the law "
      f"({sl['cut_pct']}% less). About {sl['people_losing_m']} million people (on the CPS's weights) lose benefits under the "
      f"work rule. Probabilities that an at-risk adult loses benefits: 55-64 without children {sl['probabilities']['n_abawd_55_64']}, "
      f"parents whose youngest child is 14-17 {sl['probabilities']['n_parent_child14']}, 18-54 without children "
      f"{sl['probabilities']['n_abawd_prior']}.")
    pl = sl["prior_law_poverty"]
    m = b29["poverty"]["model"]
    A(f"- SPM poverty in 2029: {pl['all']['rate']:.2f}% at prior-law SNAP, {m['all']['rate']:.2f}% under the law "
      f"(children {pl['children']['rate']:.2f}% and {m['children']['rate']:.2f}%); "
      f"{(m['all']['poor_m'] - pl['all']['poor_m']) * 1000:,.0f} thousand more people poor. The CPS records under half "
      "of SNAP's benefits, so this understates the law's effect (`MODEL-CARD.md`, A-8).\n")
    A("## 2. Tax aggregates against the Census tax model, 2025 law\n")
    A("Billions of dollars, income year 2025, the same records. The Census tax model is the published companion of the "
      "CPS; the model's own calculator is what provisions run through.\n")
    A("| Item | Model | Census tax model |\n| --- | --- | --- |")
    a = b25["aggregates"]
    for lab, m, c in [("Adjusted gross income", "agi_bn", "census_agi_bn"),
                      ("Income tax after all credits", "income_tax_bn", "census_income_tax_bn"),
                      ("Earned income credit", "eitc_bn", "census_eitc_bn"),
                      ("Child tax credit and other-dependent credit, with the refundable part", "ctc_bn", "census_ctc_bn"),
                      ("  of which refundable (ACTC)", "actc_bn", "census_actc_bn"),
                      ("Employee payroll and self-employment tax", "payroll_employee_bn", "census_fica_bn")]:
        A(f"| {lab} | {a[m]:,.1f} | {a[c]:,.1f} |")
    A(f"\nIRS Statistics of Income, tax year 2023 (2023 law, all returns): earned income credit ${SOI_2023['eitc_bn']}B; child and "
      f"other-dependent credits ${SOI_2023['ctc_odc_nonref_bn']}B nonrefundable plus ${SOI_2023['actc_bn']}B refundable. "
      "`MODEL-CARD.md`, \"Benchmarks\", explains the gaps.\n")
    A("## 3. Distribution, 2029 baseline\n")
    A("### D3 convention: households by size-adjusted expanded cash income, equal numbers of households\n")
    A("| Group | Households (M) | Average expanded cash income | Income tax rate | Payroll tax rate | Federal rate (these two) | Share of income tax |\n| --- | --- | --- | --- | --- | --- | --- |")
    for g, lab in [("1", "Q1"), ("2", "Q2"), ("3", "Q3"), ("4", "Q4"), ("5", "Q5"), ("T1", "Top 1%"), ("all", "All")]:
        v = b29["distribution_d3"][g]
        A(f"| {lab} | {v['households_m']:.1f} | ${v['avg_income']:,.0f} | {v['income_tax_rate']:.1f}% | {v['payroll_rate']:.1f}% | {v['federal_rate']:.1f}% | {v['share_income_tax']:.1f}% |")
    A("\n**Deciles** (same convention): average expanded cash income and the two federal rates.\n")
    A("| Decile | " + " | ".join(str(d) for d in range(1, 11)) + " |\n| --- |" + " --- |" * 10)
    D = b29["distribution_deciles"]
    A("| Income | " + " | ".join(f"${D[str(d)]['avg_income'] / 1000:,.0f}K" for d in range(1, 11)) + " |")
    A("| Income tax | " + " | ".join(f"{D[str(d)]['income_tax_rate']:.1f}%" for d in range(1, 11)) + " |")
    A("| Payroll | " + " | ".join(f"{D[str(d)]['payroll_rate']:.1f}%" for d in range(1, 11)) + " |")
    A("\n### Benchmark: tax units, equal numbers of people (the Tax Policy Center's convention), against TPC T26-0045 (2029)\n")
    A("| Group | Model income tax | TPC income tax | Model payroll | TPC payroll |\n| --- | --- | --- | --- | --- |")
    for g, lab in [("1", "Q1"), ("2", "Q2"), ("3", "Q3"), ("4", "Q4"), ("5", "Q5"), ("T1", "Top 1%"), ("all", "All")]:
        v = b29["distribution_tpc"][g]
        t = TPC_2029[int(g) if g.isdigit() else g]
        A(f"| {lab} | {v['income_tax_rate']:.1f}% | {t[0]:.1f}% | {v['payroll_rate']:.1f}% | {t[1]:.1f}% |")
    A("\n## 4. Typical families: cents lost per added dollar of earnings, 2029 law\n")
    A("The baseline for the secure floor's 65-cent ceiling (INC-5.02). Layers: employee payroll tax, income tax after "
      "credits (with the earned income and child credits), SNAP on federal rules (no excess shelter deduction) and, where "
      "shown, the premium tax credit for a family on the marketplace. Housing's rent rule is outside the ceiling. "
      "Medicaid and CHIP end at lines, not rates (`families.py`, `cliffs`). The \"plan preview\" adds FAM-1's child benefit "
      "and INC-1.01's childless credit only; it is not the ceiling check, which is part 2. A figure above 100 marks a cliff "
      "inside the $1,000 step (SNAP's gross or net income test), not a rate.\n")
    for fk, f in FAMILIES.items():
        A(f"**{f['label']}**\n")
        A("| % of poverty | Earnings | Payroll | Income tax | SNAP | Total | With the premium credit | With a $1,400 rent (SNAP shelter deduction) | Plan preview |\n| --- | --- | --- | --- | --- | --- | --- | --- | --- |")
        for row, m, sh, pl in zip(R["families"][fk]["current"], R["families"][fk]["marketplace"], R["families"][fk]["shelter"], R["families"][fk]["plan"]):
            A(f"| {row['pct_poverty']}% | ${row['earnings']:,} | {row['payroll']:.1f} | {row['income_tax']:.1f} | {row['snap']:.1f} | **{row['total']:.1f}** | {m['total']:.1f} | {sh['total']:.1f} | {pl['total']:.1f} |")
        A("")
    pr = R["provisions"]
    A("## 5. Provisions by household group (the D3 net test), FY2030-39 average\n")
    A(f"Net dollars per household per year (benefits minus costs). \"Legacy\" gives the legacy incidence model's "
      f"figures (`d3.py`'s legacy version; the legacy scripts are retired); \"model\" measures the keys `keys.csv` marks `micro` on the "
      f"2029 CPS households and divides by the model's mid-window household count ({pr['households_mid_window_m']}M: the CPS's count grown "
      f"with CBO's households; the legacy model used 140M). Amounts are the booked ledger rows in both.\n")
    A("| Scenario | Version | Q1 | Q2 | Q3 | Q4 | Q5 | 80-99th | Top 1% |\n| --- | --- | --- | --- | --- | --- | --- | --- | --- |")
    for n, v in pr["scenarios"].items():
        for ver in ("legacy", "model"):
            r = v[ver]
            A(f"| {n.split('.')[0]} | {ver} | " + " | ".join(money(r[g]["net"]) for g in P.GROUPS + ["Q5x", "T1"]) + " |")
    A("\n### Reconciliation, scenario Q: from the legacy figures to the model's, one change at a time\n")
    A("| Step | Q1 | Q2 | Q3 | Q4 | Q5 | Top 1% | Change in Q4 |\n| --- | --- | --- | --- | --- | --- | --- | --- |")
    for row in pr["reconciliation_q"]:
        ch = money(row["change_q4"]) if "change_q4" in row else ""
        A(f"| {row['step']} | " + " | ".join(money(row[g]) for g in ["Q1", "Q2", "Q3", "Q4", "Q5", "T1"]) + f" | {ch} |")
    sv = pr["sensitivity_housing_legacy_q"]
    A("\n### Sensitivity, scenario Q: the housing key\n")
    A("The central case measures housing's key on the CPS (today's assisted households, 93% in Q1). The sensitivity "
      "keeps the legacy key (60% in Q1), for awards that reach further up than today's assistance.\n")
    A("| Housing key | Q1 | Q2 | Q3 | Q4 | Q5 |\n| --- | --- | --- | --- | --- | --- |")
    for lab, k in (("CPS-measured (central)", "central"), ("Legacy, 60% in Q1 (sensitivity)", "housing_legacy")):
        A(f"| {lab} | " + " | ".join(money(sv[k][g]) for g in P.GROUPS) + " |")
    A("\n### The keys: measured against legacy\n")
    A("Percent of each key's total by quintile, and the top 1%'s share. Only keys marked `micro` in `keys.csv` change.\n")
    A("| Key | Source | Model Q1-Q5 | Model top 1% | Legacy Q1-Q5 | Legacy top 1% |\n| --- | --- | --- | --- | --- | --- |")
    for k, v in pr["keys"].items():
        if v["source"] == "micro":
            A(f"| {k} | measured | {', '.join(f'{x:g}' for x in v['shares'])} | {v['top1']:g} | {', '.join(f'{x:g}' for x in v['legacy'])} | {v['legacy_top1']:g} |")
    A("\nThe other keys stay as the legacy model typed them; `keys.csv` says why for each.\n")
    sf = R["secure_floor_rules"]
    a102 = sf["inc1_02_age_aligned"]
    A("## 6. The secure floor's INC-1 to INC-5 on the 2029 households\n")
    A("Each is a row of the D3 test (`incidence-rows.csv`, INC1 to INC5). Its amount is the booked ledger line; the "
      "household model gives its key (`keys.csv`, `rules.py`). Model amounts are 2029, at full take-up; booked amounts "
      "are the FY2030-39 yearly average.\n")
    A("| Item | Key | Model, 2029 | Booked, yearly average |\n| --- | --- | --- | --- |")
    A(f"| INC-1: the 2021 childless credit (INC-1.01) | `eitc_childless` (rule) | ${sf['inc1_childless_eitc_bn']}B | ${sf['inc1_booked_avg_bn']}B |")
    A(f"| INC-2: SNAP's 2025 cuts repealed | `snap_cut` 43.7%, `snap` 56.3% (CBO's sections) | ${sf['snap_cut_bn']}B of cuts the model applies (CPS-reported SNAP) | ${sf['inc2_booked_avg_bn']}B |")
    A("| INC-3: SSI's limits, exclusions and the territories | `ssi` 75.5%, `ssi_exclusions` 24.5% (the booking's parts) | — | — |")
    A(f"| INC-4: the refundable dependent care credit | `cdctc` (rule) | ${sf['inc4_cdctc_refundable_bn']}B | ${sf['inc4_booked_avg_bn']}B |")
    A("| INC-5: the exclusion rule's forgone offsets | `housing` | — | — |")
    s4 = sf["inc4_sensitivity"]
    A(f"\n- **INC-4, rescoped to care no other program pays for (Espen, November 13, option B).** On the CPS's child "
      f"care spending, net of the child care guarantee (free below 85% of median income, a capped charge above; the "
      f"CPS's national median for four-person units, ${sf['smi4']:,}, stands in for state median income), "
      f"refundability pays about ${sf['inc4_cdctc_refundable_bn']}B a year to about {s4['gaining_units_m']} million "
      f"tax units, {100 * s4['gain_school_age_share']:.0f}% of it for school-age care. Most families who pay for care "
      "owe enough tax to use today's credit, and the guarantee takes over the care of the youngest children. "
      "*The school-age block grant (CCDF, FAM-2.04):* the survey asks what families paid, and the subsidies they "
      "receive are not in it, so the school-age spending it reports is already net of what CCDF pays; the plan keeps "
      "the block grant's school-age reach at today's level, so nothing more is netted. CCDF serves about "
      f"{s4['ccdf_school_age_children_m']} million children aged 5 to 12 a month (EV-CAR-700), against "
      f"{s4['cps_school_age_paying_eligible_m']} million in the CPS's units below CCDF's income line that pay for "
      f"care; netting that reach again, as if the survey reported care before CCDF's payments, would give "
      f"${s4['ccdf_netted_again_bn']}B, a lower bound. *What the CPS cannot see:* care for a disabled adult (not in "
      f"the survey), and spending it under-reports (it asks only about care while working, and misses much informal "
      f"and part-year care): with spending a quarter, a half or twice as high, the gain is "
      f"${s4['spend_x1_25_bn']}B, ${s4['spend_x1_5_bn']}B or ${s4['spend_x2_bn']}B, held down by the $3,000 and "
      "$6,000 limits and the earnings test. The full-take-up assumption pushes the other way. The booking "
      "(`dossiers/secure-floor/6-cost.md`, part 1) adds a judgment for adult care and under-reporting and takes "
      "off for take-up. *What would settle it:* IRS Statistics of Income's Form 2441 claims by income and tax owed, "
      "with the qualifying person's age.")
    A(f"- **INC-1.02 moves no money on the CPS** under the reading the rule takes: the Census already assigns each child "
      "to one tax unit by residence. If the earned income credit's age test were instead aligned to the child "
      f"benefit's (under 18), about {a102['units_losing_m']} million filing units with an 18-year-old or a student "
      f"19-23 would lose about ${-a102['loss_bn']}B a year (about ${-a102['avg_loss']:,} each). The lead confirmed "
      "the no-loss reading on #320: no family loses the credit from the shared definition.")
    A("- **INC-3.03's territory residents are not in the CPS**, nor in the D3 test's households; their benefit is "
      "spread like today's SSI.\n")
    ceiling_markdown(R, A)
    d3_markdown(R, A)
    intervals_markdown(R, A)
    cbo_markdown(R, A)
    return "\n".join(o) + "\n"


def intervals_markdown(R, A):
    I = R.get("intervals")
    A("## 9. Sampling uncertainty: 90% intervals from the CPS replicate weights\n")
    if not I:
        A("No `intervals.json`: run `intervals.py` with the Census archive.\n")
        return
    M = I["metrics"]
    drift = [f"{b}.{m}" for b, ms in M.items() for m, v in ms.items() if v.get("drifted")]
    A(f"From `intervals.py` (run {I['run_date']}, model at `{I['model_commit']}`), on the Census's 160 replicate weights "
      f"({I['persons_joined']:,} people, every one joined). Successive difference replication: SE = √(4/160 × "
      "Σ(estimate with replicate r − estimate with the base weight)²), and the 90% interval is ±1.645 SE. **Sampling "
      "error only**: the survey's under-reporting, top-coding and the model's assumptions are not in these intervals, "
      "and for most outputs they are larger. Each record's computed amounts are held fixed and reweighted; groups, "
      "measured keys and household counts are recomputed in every replicate (`intervals.py`'s docstring).\n")
    if drift:
        A("**Stale:** this run's estimate has moved by more than half an interval since the interval run for "
          + ", ".join(f"`{d}`" for d in drift) + ". The half-widths still describe the sample; rerun `intervals.py` "
          "to refresh the centers.\n")
    else:
        A("Every estimate this run also computes is within half an interval of the interval run's, so the intervals "
          "apply as they stand.\n")

    def pct(b, m, d=1):
        v = M[b][m]
        return f"{v['value']:.{d}f}% ({v['lo90']:.{d}f} to {v['hi90']:.{d}f})"
    p25, p25c, p29 = "poverty_2025_model", "poverty_2025_census", "poverty_2029_model"
    A("**SPM poverty.** The 2025 intervals match the Census's own published 90% margins for 2025 (about ±0.3 points "
      "for all people and ±0.6 for children), a check on the method.\n")
    A("| Group | 2025, Census taxes | 2025, model taxes | 2029, model |\n| --- | --- | --- | --- |")
    names = {"all": "All people", "children": "Children under 18", "18_64": "Adults 18-64", "65_plus": "65 and over"}
    for k, n in names.items():
        A(f"| {n} | {pct(p25c, 'rate_' + k)} | {pct(p25, 'rate_' + k)} | {pct(p29, 'rate_' + k)} |")
    g = M[p29]["gap_bn"]
    pa, pc = M[p29]["poor_all_m"], M[p29]["poor_children_m"]
    A(f"\nIn 2029: {pa['value']:.1f} million poor people (±{pa['half90']:.1f}), of whom {pc['value']:.1f} million "
      f"children (±{pc['half90']:.1f}); the poverty gap is ${g['value']:.0f}B (±{g['half90']:.0f}B).\n")
    T = M["tax_rates_2029_d3"]
    A("**Average federal tax rates, 2029, D3 groups** (percent of expanded cash income, ± the 90% half-width):\n")
    A("| | Q1 | Q2 | Q3 | Q4 | Q5 | Top 1% |\n| --- | --- | --- | --- | --- | --- | --- |")
    for lab, key in (("Income tax", "income_tax_rate"), ("Income and payroll", "federal_rate")):
        A(f"| {lab} | " + " | ".join(f"{T[f'{key}_{q}']['value']:.1f} ±{T[f'{key}_{q}']['half90']:.1f}"
                                    for q in ("Q1", "Q2", "Q3", "Q4", "Q5", "T1")) + " |")
    D = M.get("d3_net_per_household")
    if D:
        sc = R["provisions"]["scenarios"]
        A("\n**The D3 test: net dollars per household per year, FY2030-39, model keys** (this run's estimate, ± the "
          "interval run's 90% half-width):\n")
        A("| Scenario | Q1 | Q2 | Q3 | Q4 | Q5 | Top 1% | Q4's sign holds at 90%? |\n"
          "| --- | --- | --- | --- | --- | --- | --- | --- |")
        for name in sc:
            t = name.split(".")[0]
            if f"{t}_net_Q4" not in D:
                continue
            cells = []
            for q in ("Q1", "Q2", "Q3", "Q4", "Q5", "T1"):
                v = D[f"{t}_net_{q}"]
                cur = v["current"] if v["current"] is not None else v["value"]
                cells.append(f"{money(cur)} ±{v['half90']:,.0f}")
            q4 = D[f"{t}_net_Q4"]
            cur = q4["current"] if q4["current"] is not None else q4["value"]
            A(f"| {t} | " + " | ".join(cells) + f" | {'yes' if abs(cur) > q4['half90'] else '**no**'} |")
        A("\nThese are the sampling error of the measured keys, the household count and the groups' incomes, which "
          "move together in each replicate. The typed keys, which carry most of the costs, have none here: their "
          "uncertainty is a modeling one (`keys.csv`).\n")
    H = M.get("take_home")
    if H:
        A("**The take-home test** (`health_cost_review.take_home_micro`: the share of worker tax units whose visible "
          "health costs fall, with the package's rates and lines held fixed; "
          "`dossiers/foundations/health-household-contribution.md`). The centers are the interval run's: "
          "`health_cost_review.py` is not rerun here.\n")
        A("| Package | Workers ahead | Below 200% of poverty | With the booked 2 points | Retirees and non-workers |"
          "\n| --- | --- | --- | --- | --- |")
        for k, lab in (("recommended_2.25", "2.25%, steady-rate exemption to 250% (recommended)"),
                       ("alternative_2.5", "2.5%, steady-rate exemption to 250%"), ("package_E", "Package E")):
            if f"{k}_workers" not in H:
                continue
            c = lambda m: pct("take_home", m) if m in H else "—"   # noqa: E731
            A(f"| {lab} | {c(k + '_workers')} | {c(k + '_workers_below_200fpl')} | {c(k + '_workers_with_low2')} "
              f"| {c(k + '_others')} |")
        a25 = H.get("alternative_2.5_workers")
        if a25:
            A(f"\nAt 2.5% the interval's low end, {a25['lo90']:.1f}%, stays above Espen's 85% floor on sampling error "
              "alone. The memo's reason for 2.25% (one uncertain assumption could tip 2.5% under the floor) is about "
              "the model's assumptions, which these intervals do not measure.\n")


def cbo_markdown(R, A):
    C = R["cbo_check"]
    A("## 10. The CBO-convention check\n")
    A("CBO's distribution reports (*The Distribution of Household Income, 2022*, January 2026, SRC-4802) rank "
      "households by **income before transfers and taxes**: market income, including employers' payroll taxes and "
      "health premiums, plus Social Security, Medicare, unemployment insurance and workers' compensation. They divide "
      "it by the square root of household size, form quintiles of **equal numbers of people**, leave households with "
      "negative income out of the groups, and use the same income as the denominator of average tax rates. D3 ranks "
      "by expanded cash income (all cash income, means-tested cash included, plus the employer's payroll tax) over the "
      "square root of household size, in quintiles of **equal numbers of households**. The steps below move from D3 "
      "to CBO one convention at a time on the 2029 baseline households (`conventions.py`).\n")
    A("| Convention | D3 | CBO | The check's step |\n| --- | --- | --- | --- |")
    A("| Unit | Household | Household | Same |")
    A("| Size adjustment | Square root of size | Square root of size, for ranking only | Same |")
    A("| Groups | Equal households | Equal people | Step 1 |")
    A("| Means-tested cash (SSI, TANF) | In the ranking income | Out | Step 2 |")
    A("| Negative incomes | Ranked at the bottom | In no group | Step 2 |")
    A("| Medicare, employers' health premiums | Out (the CPS records neither) | In, at average cost | Step 3, at "
      f"working values: ${C['medicare_2029']:,} per Medicare enrollee in 2029 (CBO's 2032 cost per enrollee, "
      f"EV-CAR-061, brought back at 4.8% a year) and {C['esi_employer_ratio']:.2f} employer dollars for each premium "
      "dollar a job-covered unit reports (KFF's 26.4% worker share, EV-CAR-111, EV-CAR-112) |")
    A("| Taxes in the rates | Income and payroll | Also corporate and excise | Not a ranking convention; the D3 test "
      "carries corporate and excise taxes through its keys |")
    A("| Data at the top; transfers | The CPS (top-coded, under-reported) | Tax returns merged; transfers corrected | "
      "Data, not conventions: section 2's benchmarks |")
    inc = C["income_tn_2029"]
    A(f"\nTotal 2029 income on each measure: expanded cash income ${inc['expanded']}T; less SSI and TANF "
      f"${inc['cbo_cash']}T; with the health values ${inc['cbo_full']}T.\n")
    A("| Step | Households in another quintile than D3 | Households, Q1 / Q5 (M) | Q1 income tax / payroll | Q4 | "
      "Q5 | Top 1% | Scenario Q: Q1 net | Q4 net | Q5 net |\n| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |")
    for s in C["steps"]:
        r = s["rates"]
        cell = lambda g: f"{r[g]['income_tax']:.1f} / {r[g]['payroll']:.1f}%"   # noqa: E731
        n = s["net_q"]
        A(f"| {s['step']} | {s['moved_from_d3_pct']:.1f}% | {r['Q1']['households_m']} / {r['Q5']['households_m']} | "
          f"{cell('Q1')} | {cell('Q4')} | {cell('Q5')} | {cell('T1')} | {money(n['Q1'])} | {money(n['Q4'])} | "
          f"{money(n['Q5'])} |")
    s0, s1, s2, s3 = C["steps"]
    cb = C["cbo_2022"]
    drop = [s2["rates"][g]["income_tax"] + s2["rates"][g]["payroll"] - s3["rates"][g]["income_tax"]
            - s3["rates"][g]["payroll"] for g in ("Q1", "Q2", "Q3", "Q4", "Q5")]
    A(f"\nCBO's published rates for 2022 (another year and law, recorded on the model card): the first quintile "
      f"{cb['Q1'][0]}% income tax and {cb['Q1'][1]}% payroll; the top 1% {cb['T1'][0]}% and {cb['T1'][1]}%.\n")
    A("**What the check finds:**")
    A(f"- **The grouping is the convention that matters for the D3 answer.** Equal numbers of people move "
      f"{s1['moved_from_d3_pct']:.1f}% of households to another quintile and put {s1['rates']['Q1']['households_m']}M "
      f"households in the first quintile against {s1['rates']['Q5']['households_m']}M in the fifth, since low-income "
      f"households are smaller. Scenario Q's fourth quintile goes from {money(s0['net_q']['Q4'])} to "
      f"{money(s1['net_q']['Q4'])} a household. The sign is the same, so D3's verdict on Q does not depend on the "
      "convention, but the size of the shortfall moves by more than its sampling error (section 9).")
    A(f"- **The income definition matters little until the health values go in.** Taking out SSI and TANF and "
      f"dropping negative incomes moves another {s2['moved_from_d3_pct'] - s1['moved_from_d3_pct']:.1f}% of "
      f"households. Adding Medicare and employers' premiums moves {s3['moved_from_d3_pct']:.1f}% of households in all "
      f"from their D3 quintile: retirees on Medicare and covered workers move up. The combined rates of the second to "
      f"fifth quintiles fall by {min(drop[1:]):.1f} to {max(drop[1:]):.1f} points (a larger denominator), while the "
      f"first quintile's rises by {-drop[0]:.1f}, since the retirees who leave it paid little tax. The fourth quintile "
      f"stays at {money(s3['net_q']['Q4'])}.")
    A(f"- **The rates' shape matches CBO's; the levels differ for data reasons.** On CBO's conventions the first "
      f"quintile's income tax rate is {s3['rates']['Q1']['income_tax']:.1f}%, against CBO's −10.1% in 2022. The CPS "
      "under-reports low earnings and so the refundable credits (the model's earned income credit is $41B against "
      "SOI's $66B, section 2), and CBO also corrects under-reported transfers and counts the premium credit. The top "
      f"1%'s rate, {s3['rates']['T1']['income_tax']:.1f}%, is above CBO's {cb['T1'][0]}% because the CPS misses most of "
      "the top's capital gains, which are taxed at lower rates.")
    A("- **What it means for D3:** keep equal households, the convention D3 states its per-household results on and "
      "compares with the legacy model's. Report CBO's grouping as a sensitivity where a quintile's result is near "
      "zero.\n")


def ceiling_markdown(R, A):
    C = R["ceiling"]
    sm, chk, op = C["state_median_income_4"], C["check"], C["options"]
    A("## 7. The 65-cent ceiling check (INC-5.02, shared rule 2)\n")
    A("For the three typical families at 50% to 300% of poverty: the combined cents lost per added dollar of earnings "
      "from every federal layer under the decided plan, taxes included, against the published ceiling of 65 cents. "
      "Housing's 30% rent rule is outside it, as INC-5.02 says. Layers (`families.py`, `plan_budget`): payroll with paid "
      "leave's worker share (FAM-3.04, 0.3%); income tax at 2029 law with FAM-1's child benefit in place of today's "
      "child credit and INC-1.01's childless credit; SNAP on the rules INC-2 restores, with its earned income deduction "
      "at 45% (INC-2.02, Espen's option D, `DEC-2026-11-13-03`), with and without the excess shelter deduction; the "
      "premium tax credit on the marketplace in 2030-34, which the single plan ends from 2035; "
      "child care's charge for the child under 5 (FAM-2.01), net of INC-4's refundable credit. The charge depends on "
      f"the state's median income: the CPS's lowest state (${sm['lowest']:,} for four in 2029) and its national median "
      f"(${sm['national']:,}) stand in for HHS's figures. 2029 law and prices throughout. The 2030-34 marketplace "
      "cases at 100-138% of poverty apply in states that have not expanded Medicaid; in expansion states those "
      "adults have Medicaid instead.\n")
    lab = {"single_parent_2": "Single parent, two children", "married_2": "Married couple, two children (one earner)",
           "single_adult": "Single adult"}
    bd = C["before_inc2_02"]
    A("| Family | Case | Highest rate (cents) | At % of poverty | Above 65 at | Result | Before INC-2.02 (20%) |\n"
      "| --- | --- | --- | --- | --- | --- | --- |")
    for k, v in chk.items():
        for case, _ in CEILING_CASES:
            r = v[f"{case} | lowest-income state"]
            over = ", ".join(f"{x}%" for x in r["over"]) or "—"
            b = bd[k][case]
            A(f"| {lab[k]} | {case} | {r['max']} | {r['at']}% | {over} | {'**meets**' if r['pass'] else '**fails**'} "
              f"| {b['max']} ({'meets' if b['pass'] else 'fails'}) |")
    A("\nThe typical state gives the same highest rates: the charge starts above 300% of poverty there, and where it "
      "does reach these families (the lowest-income state, from about 240%), their rate is 26-32 cents from 2035 and "
      "39-46 cents in 2032-34 with the premium credit. Paid leave at "
      "its 1.10% ceiling adds 0.25 cents everywhere. Steps that cross SNAP's net income test (the single adult at 125% "
      "with the rent) are cliffs, not rates, and exist under current law.\n")
    sp = {r["pct_poverty"]: r for r in chk["single_parent_2"][CEILING_CASES[1][0] + " | lowest-income state"]["rows"]}
    r = sp[100]
    A(f"**What INC-2.02 fixes:** before it, the single parent at 100% of poverty, 2035 on, with the rent, reached "
      f"{bd['single_parent_2'][CEILING_CASES[1][0]]['max']} cents: SNAP took 36 cents, not memo 7's 24, because each "
      "dollar also shrinks the shelter deduction, and FAM-1 replaces the child credit whose nonrefundable part today "
      "offsets the 10% bracket at these incomes (+10 cents). With the deduction at 45%, SNAP counts 55 cents of each "
      "earned dollar, so it takes about 17 cents, and up to about 25 where the shelter deduction still shrinks with "
      "income (the married couple at 125%): the same family is at "
      f"payroll {r['payroll']}, income tax {r['income_tax']}, SNAP {r['snap']}, total **{r['total']}**.\n")
    mr = {x["pct_poverty"]: x for x in chk["married_2"][CEILING_CASES[3][0] + " | lowest-income state"]["rows"]}[125]
    A(f"**The one case still above the ceiling:** the married couple with two children and one earner, on the "
      f"marketplace in 2030-34 with the rent, at 125% of poverty: payroll {mr['payroll']}, income tax "
      f"{mr['income_tax']}, SNAP {mr['snap']}, the premium credit {mr['ptc']}, total **{mr['total']}**. It applies "
      "only in states that have not expanded Medicaid, and only until the single plan ends the premium credit in 2035. "
      "INC-5.02's monitoring rule covers it (a family type above the ceiling for two years triggers a review by the "
      "owning dossiers); it is not fixed here.\n")
    A("**The options Espen weighed** (2029, static, full take-up):\n")
    A(f"- a nonrefundable family offset against income tax of $750 a child: about ${op['family_offset_750_bn']}B a "
      f"year (${op['family_offset_500_bn']}B at $500). Not chosen;")
    A(f"- SNAP's earned income deduction from 20% to 45% (option D, chosen): up to about "
      f"${op['snap_earnings_deduction_45_bn_upper']}B a year on the CPS's annual earnings of SNAP households, an upper "
      "bound (SNAP counts monthly income only in months on SNAP; the CPS's annual earnings include months off it). The "
      "booking uses SNAP's own records instead (`dossiers/secure-floor/6-cost.md`, part 1): about $12 billion in "
      "FY2030, range $8-16 billion.\n")


def d3_markdown(R, A):
    D = R["d3"]
    sc = R["provisions"]["scenarios"]
    LS = D["ledger_summary"]
    tn = lambda v: ("−" if v < 0 else "") + f"${abs(v):.2f}T"
    q = {ver: sc[D[ver]["scenario_q"]][ver] for ver in ("legacy", "model")}
    A("## 8. The D3 report: the revenue-mix test, the years, and what moves the fourth quintile\n")
    A("This section carries the parts of the retired legacy report (`legacy/index/revenue-household-incidence-model.md`, "
      "last generated November 13, 2026) that section 5 does not: D3's revenue-mix test, the year-by-year paths, the rows "
      "that move the fourth quintile, the open choices, dynamic effects and the limits. D3's test: every income group "
      "below the top comes out ahead on net from the agenda's combined taxes, fees and benefits, and new general-fund "
      "revenue comes mostly from the top 1% and corporations. The engine is `d3.py`; \"legacy\" is the typed keys over "
      "140 million households, which the budget model's readers still use, and \"model\" the measured keys.\n")
    ok = {ver: all(q[ver][g]["net"] > 0 for g in P.GROUPS[:4]) for ver in q}
    A(f"- **Scenario Q, the decided package: the household test {'passes' if ok['model'] else 'does not pass'}.** "
      f"On the measured keys Q1 to Q4 are {', '.join(money(q['model'][g]['net']) for g in P.GROUPS[:4])} a household a "
      f"year, FY2030-39 average (legacy keys: {', '.join(money(q['legacy'][g]['net']) for g in P.GROUPS[:4])})."
      + ("" if ok["model"] else " The fourth quintile is the group behind."))
    gq = D["model"]["gf"]["Q"]
    every = all(D[v]["gf"][n][3] > 50 for v in ("legacy", "model") for n in D[v]["gf"])
    A(f"- **The revenue-mix test {'passes in every scenario' if every else 'passes on scenario Q'}:** the top 1% (by "
      f"incidence) and corporations (statutory) bear {gq[3]}% of new general-fund revenue on scenario Q (legacy keys "
      f"{D['legacy']['gf']['Q'][3]}%; the rule is more than half). The EDU-9B fund's contribution and SAF-R2 are not "
      "general-fund revenue and are left out of it, and so are health's contributions (`DEC-2026-11-15-29`: the "
      "household and employer contributions and the taxes folded into them, as replacements for premiums).")
    A(f"- **The employer health-exclusion cap is the swing:** at the median premium (C19, the fallback) the fourth "
      f"quintile reads {money(sc[next(n for n in sc if n.startswith('Q-C19'))]['model']['Q4']['net'])}, against "
      f"{money(q['model']['Q4']['net'])} at the 75th percentile (C19b, decided). Once the employer groups move (2033-35) "
      "the exclusion ends (HX), so the cap stops applying; the settlement must take that overlap out.")
    h7 = sc[next(n for n in sc if n.startswith("Q-H7"))]["model"]
    h7_ok = all(h7[g]["net"] > 0 for g in P.GROUPS[:4])
    qg = sc[next(n for n in sc if n.startswith("Q-G"))]["model"]
    qg_ok = all(qg[g]["net"] > 0 for g in P.GROUPS[:4])
    A(f"- **Scenario Q-G is the package the gap books since stage G's settlement** (step 7; `models/data/inputs/settlement.json`). "
      "It is Q-H7 below without ICB (the 2 points folded into the health contribution), with the health contribution at "
      "the settlement's base rate and avoidance allowance (HCUg, HCUwg), the 0.9% re-derived (HCAg), the wealth tax net "
      "of the stack cap (HS2g), the education fund at 1.65 points counted gross (EDUPg) and GX narrowed (GXg); and G24 B's "
      "sources as booked in stage G step 12 (`DEC-2026-11-28-01`): the outside fix and the deduction limits from FY2037 "
      "(OUTg, DEDg, on the surtax key), the 2.88% VAT gross from FY2035 (VATg, on consumption; the revenue-mix test counts it "
      "net of the 25% offset) and its rebate under G30 (VATRg, on the `vat_rebate` key); and since December 1, D3's "
      "health contribution exemption (HXMg, `DEC-2026-12-01-08`), the narrow C2 credit (H7cm, `-07`), every booked "
      "household line under the E standard (`-09`: the SS-7.01 fallback, paid leave as booked, housing stage 2, the "
      "states' long-term care payment on state income taxes paid, and the other lines `household_reconciliation.py` "
      "checks) and the minimum wage as an estimate (MW, MWc, `-13`). "
      f"Q1 to Q4 are {', '.join(money(qg[g]['net']) for g in P.GROUPS[:4])} a household a year, FY2030-39 average: "
      f"{'every quintile below the top comes out ahead' if qg_ok else 'not every quintile below the top comes out ahead'}. "
      f"Its revenue-mix test is {D['model']['gf']['Q-G'][3]}%. D3 has no rows for the settlement's defense lines or the "
      "$300 credit.")
    A(f"- **Scenario Q-H7 was the package the gap booked before the settlement** (case `mixed`; financing audit part D, item 2). It takes Q "
      "without C19b and C20, which `mixed` does not book, and adds the single plan's household rows on the corrected "
      "path (premiums and out-of-pocket costs households stop paying, employer premiums that become pay, HX's tax and "
      "the worker transition credit), long-term care (H9) and package E: the unified household contribution, the "
      "fold-in of the worker's HI, the 0.9% and H1b's wage half, the employer contribution (borne by workers, as "
      "premiums are) with the tax it takes from HX, and the four new streams (H1a is a row of Q, with both funds' "
      "shares). It also adds the education fund as `mixed` books it (EDUP, 1.4 points of payroll net of its tax "
      "offset, all on workers; EDUB, its new benefits) and the two indexed income contributions (ICH, 4 points above "
      "$100K/$200K; ICB, 2 points above $20K/$40K). "
      f"On the measured keys Q1 to Q4 are {', '.join(money(h7[g]['net']) for g in P.GROUPS[:4])} a household a year, "
      f"FY2030-39 average: {'every quintile below the top comes out ahead' if h7_ok else 'not every quintile below the top comes out ahead'}. "
      f"Its revenue-mix test, health's contributions left out, is {D['model']['gf']['Q-H7'][3]}%. The household record "
      "for health stays the cost review's take-home tests (`dossiers/foundations/health-household-contribution.md`); "
      "this is the same package on D3's keys and window.")
    A(f"- **The education fund (EDU-9B, as `mixed` books it)** in place of C19b and C20, without health, gives the fourth quintile "
      f"{money(sc[next(n for n in sc if n.startswith('Q-EDU'))]['model']['Q4']['net'])}. Its contribution (about 1.4 "
      "points of payroll) is counted entirely on workers.")
    A("- **Averages hide losers inside the fourth quintile**: a household without children, marketplace or Medicare "
      "coverage, and with employer coverage above the 75th-percentile premium, gets few of the benefits and most of the "
      "costs. Within-quintile spread is the household model's next addition.\n")
    A("**Revenue-mix test by scenario** (percent of new general-fund revenue from the top 1% and corporations):\n")
    A("| Scenario | Legacy keys | Measured keys |\n| --- | --- | --- |")
    for n in D["model"]["gf"]:
        A(f"| {n} | {D['legacy']['gf'][n][3]}% | {D['model']['gf'][n][3]}% |")
    A("\n### By year\n")
    A("Each row's ten-year total spread over 2030-39 by its phase-in profile (`models/data/inputs/incidence-phase-in.csv`: "
      "about 4% annual growth for every row, plus ramps; the climate rows follow the climate account's own path). Rows "
      "without a profile of their own, the secure floor's INC1 to INC5 among them, take the flat profile. Child care "
      "reaches the full cap in 2032; the single plan's wave 1 starts in 2031 and its employer and Medicaid waves in "
      "2033-35; paid-leave benefits start in 2031 while contributions start in 2030; the carbon fee, the dividend and "
      "the transition share follow the fee's price path. Net dollars per household, nominal.\n")
    A("| Year | Q: Q1 | Q2 | Q3 | Q4 | Q4, legacy keys | Q-C19: Q4 | Q-EDU: Q4 |\n| --- | --- | --- | --- | --- | --- | --- | --- |")
    ym, yl = D["model"]["years"], D["legacy"]["years"]
    for y in sorted(ym["Q"], key=int):
        r = ym["Q"][y]
        A(f"| {y} | {money(r['Q1'])} | {money(r['Q2'])} | {money(r['Q3'])} | **{money(r['Q4'])}** | {money(yl['Q'][y]['Q4'])} "
          f"| {money(ym['Q-C19'][y]['Q4'])} | {money(ym['Q-EDU'][y]['Q4'])} |")
    yrs = sorted(ym["Q"], key=int)
    first = next((y for y in yrs if all(ym["Q"][z]["Q4"] > 0 for z in yrs if int(z) >= int(y))), None)
    y5 = all(ym["Q"][yrs[4]][g] > 0 for g in P.GROUPS[:4])
    A(f"\n- The fourth quintile is {money(ym['Q'][yrs[0]]['Q4'])} in 2030 on the decided package"
      + (f", and positive from {first} on." if first else ", and not positive in every later year."))
    A(f"- **Year five (2034) {'passes' if y5 else 'does not pass'} for every quintile below the top**, D3's interim test.")
    A("- The 2030-33 shortfall is partly sequencing: the carbon fee, leave contributions and the exclusion cap arrive "
      "before the public option and full child care. The levers are to start C19b and the carbon fee in 2031, to "
      "front-load the Climate Dividend, or to start leave contributions with benefits in 2031; each costs about a year "
      "of revenue and needs a D4 check. A shortfall that persists after 2034 is not sequencing: it is the package's "
      "costs against the fourth quintile's benefits, the financing settlement's question. None is decided.\n")
    A("### What moves the fourth quintile (scenario Q, measured keys)\n")
    A("| Item | Benefit or cost | Per Q4 household a year |\n| --- | --- | --- |")
    for it in D["model"]["q4_items"]:
        v = it["per_q4_household"]
        A(f"| {it['id']}: {it['label']} | {it['side']} | ${abs(v):,}{' (negative)' if v < 0 else ''} |")
    A("\n### Open choices this test informs\n")
    A("These are options with their effects, not edits to any canonical file: (1) the early-year dip, by the "
      "sequencing levers above; (2) EDU-9B as a closer (a D3 and D4 decision: a middle-reaching contribution and a new "
      "dedicated fund); (3) SAF-R2, dropping the alcohol excise (scenario Q-SAF); (4) the Climate Dividend's share of "
      "the transition money (CLI-2C), which helps every quintile equally; (5) which rows give way for health's first "
      "call on booked revenue (`DEC-2026-11-15-20`), stage G's choice, which scenario Q-H7 does not yet show; (6) the "
      "65-cent ceiling (section 7).\n")
    A("### Dynamic effects\n")
    A(f"The ledger carries a dynamic sensitivity (not in any total): about {tn(LS['dynamic_mid'])} over 2030-39 "
      f"({tn(LS['dynamic_lo'])} to {tn(LS['dynamic_hi'])}) under CBO/JCT-style conventions, and about "
      f"{tn(LS['dynamic_optimistic'])} under Talarico-style assumptions (estimates). It does not change the quintile "
      "results: most of it is revenue (lower investment and more avoidance at the top), which lands on the top "
      "quintile and the gap; the household-facing pieces roughly offset (the care labor-supply gain against small "
      "hours effects from coverage and the child benefit); and the wage effect of corporate taxes is already in (25% "
      "on workers, the JCT/CBO convention). A dynamic gap closed with middle-reaching revenue (C19 or C20) would move "
      "the quintiles and should be run as its own scenario.\n")
    A("### Limits\n")
    A("- **Shares:** the measured keys are the household model's (`keys.csv`); the rest are typed estimates, anchored to "
      "published patterns, until tax data replace them.\n- **Year profiles are shapes, not scored annual paths.**\n"
      "- **No behavior:** coverage shifts, avoidance beyond the ledger's haircuts and macro effects are left out (the "
      "maternal-employment effect of child care, plausibly $25-45B a year of federal revenue at maturity, is not "
      "counted).\n- **Public goods are left out** on both sides: the agency rebuild, transit service, climate credits "
      "to firms, defense, education research (EDU-8) and the civic and information rows.\n- **Full pass-through** of "
      "carbon, border, transport and alcohol charges to households, which is conservative for the middle.\n"
      "- **Corporate taxes:** 25% labor, 75% capital (JCT/CBO).\n- **Not modeled:** the minimum wage (LAB-4), the H-1B "
      "fee, COM-5's bank-fee limits, veterans health (NSC-10) and immigration's legalization effects.\n"
      "- **Typed inputs kept:** 2034 group incomes of $23K, $60K, $105K, $180K and $520K and $4.3M for the top 1% "
      "(legacy version); 30% of Medicare Advantage capture passed to enrollees; 30% of clean-energy credits to "
      "households; Part B premiums at 28% of HLT-2; EDU-9B at about 1.4 points of uncapped payroll ($2.27T over "
      "2030-39) with $0.63T of benefits beyond the chosen rows (`legacy/domains/domain-education.md`). Every row and "
      "its basis is in `models/data/inputs/incidence-rows.csv`; every typed key in `incidence-keys.csv`.\n")
    A("Sources for the typed keys and conventions: CBO, *The Distribution of Household Income, 2022* "
      "(cbo.gov/publication/62300); CBO's budget option on employment-based health benefits (cbo.gov/budget-options/60953); "
      "Fremstad and Paul, PERI WP434; TPC TaxVox on health-related tax expenditures; the Tax Foundation on JCT's "
      "corporate incidence convention; CBO budget option 52284 (alcohol); "
      "`legacy/sources/education-transforming-education-act-analysis-and-trust-fund.md`.\n")


def main():
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("--ledger", default=None, help="the budget model's ledger.json (default: build/ledger.json if it exists, else the snapshot)")
    ap.add_argument("--out", default=HERE)
    ap.add_argument("--record", action="store_true", help="stamp the commit and append a RUN- row to models/runs.csv")
    ap.add_argument("--update-snapshot", action="store_true", help="copy the ledger's amounts into snapshot/ledger.json first")
    a = ap.parse_args()
    ledger = a.ledger or P.default_ledger()
    if a.update_snapshot:
        P.refresh_snapshot(ledger)
        print("snapshot/ledger.json updated from", ledger)
    print("ledger:", os.path.relpath(ledger))
    R = {}
    B25 = baseline(2025)
    R["baseline_2025"] = {"aggregates": aggregates(B25), "poverty": poverty_block(B25, True)}
    B0 = baseline(2029, snap_law=False)
    R["snap_law_2029"] = {"prior_law_poverty": poverty_block(B0)["model"]}
    B = baseline(2029)
    R["snap_law_2029"].update(B["snap_law"])
    H = B["households"]
    assign(H, "size_adjusted", n=10)
    deciles = average_rates(H, n=10)
    assign(H, "size_adjusted")
    from poverty import gap
    R["baseline_2029"] = {
        "law": {k: B["law"][k] for k in ("std", "ctc", "ctc_refundable", "eitc_earned", "ss_wage_base", "fpl")},
        "aggregates": aggregates(B), "poverty": poverty_block(B),
        "poverty_gap_bn": r1(gap(B["spm"]) / 1e9),
        "distribution_d3": {str(k): {kk: r1(vv) for kk, vv in v.items()} for k, v in average_rates(H).items()},
        "distribution_deciles": {str(k): {kk: r1(vv) for kk, vv in v.items()} for k, v in deciles.items()},
        "distribution_tpc": {str(k): {kk: r1(vv) for kk, vv in v.items()} for k, v in unit_distribution(B).items()},
    }
    R["families"] = {k: {"current": marginal_rates(f), "marketplace": marginal_rates(f, marketplace=True),
                         "shelter": marginal_rates(f, shelter=1400 * 1.107), "plan": marginal_rates(f, plan=True)}
                     for k, f in FAMILIES.items()}
    R["provisions"] = provision_runs(B, ledger)
    sm = state_medians(B)
    before = ceiling_check(sm["lowest"], sm["national"], snap_earn_ded=0.20)
    R["ceiling"] = {"state_median_income_4": sm, "check": ceiling_check(sm["lowest"], sm["national"]),
                    "before_inc2_02": {k: {c.split(" | ")[0]: {"max": r["max"], "at": r["at"], "pass": r["pass"]}
                                           for c, r in v.items() if c.endswith("lowest-income state")}
                                       for k, v in before.items()},
                    "options": ceiling_options(B)}
    R["secure_floor_rules"] = secure_floor_rules(B, ledger)
    R["d3"] = d3_block(B, ledger)
    R["intervals"] = intervals_block(R)
    import conventions
    R["cbo_check"] = conventions.steps(B, ledger)
    commit = runlog.commit_for(CODE + INPUTS) if a.record else None
    h = header(R, ledger, commit)
    out = runlog.stamp(R, h)
    os.makedirs(a.out, exist_ok=True)
    runlog.write_json(os.path.join(a.out, "results.json"), out)
    with open(os.path.join(a.out, "results.md"), "w") as f:
        f.write(markdown(R, h))
    if a.record:
        cmd = "python3 models/tools/household/run.py --record" + ("" if os.path.abspath(a.out) == HERE else f" --out {a.out}")
        print("recorded", runlog.record(os.path.join(a.out, "results.json"), cmd))
    print("household model: results written to", a.out)


if __name__ == "__main__":
    main()
