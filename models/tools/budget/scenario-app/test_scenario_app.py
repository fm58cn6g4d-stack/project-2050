#!/usr/bin/env python3
"""test_scenario_app.py: checks for the scenario app (R24.4a).

Role: proves the page's own arithmetic (the CORE block of `scenario-template.html`, run under Node) against the
repository: the whole budget with no edits equals `whole-federal-budget.csv`; the what-if cases reproduce the figures
their sources publish; the debt rule matches the engine and PR #573's rule of thumb; a group edit is stored by account,
spread in proportion to baseline, and shows the same change in both views; an edited line holds its FY2036 share of GDP
after FY2036; and the committed page is current. Status: R24.4a draft. Standard library and Node.js only.

    python3 models/tools/budget/scenario-app/test_scenario_app.py
"""
import csv, json, os, re, subprocess, sys, unittest

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import build_scenario_app as A   # noqa: E402

PAGE, DATA = A.render()


def core_js():
    with open(A.TEMPLATE) as f:
        t = f.read()
    return t[t.index("/*CORE-START*/"):t.index("/*CORE-END*/")]


def node(script, data=None):
    """Run `script` with Core initialized on the page's data (or on `data`); it must print one JSON value."""
    js = core_js() + "\nCore.init(" + json.dumps(DATA if data is None else data) + ");\n" + script
    r = subprocess.run(["node", "-"], input=js, capture_output=True, text=True, timeout=120)
    if r.returncode:
        raise AssertionError(r.stderr)
    return json.loads(r.stdout)


class TestScenarioApp(unittest.TestCase):
    def test_page_is_current(self):
        with open(A.OUT) as f:
            cur = f.read()
        self.assertEqual(cur, PAGE, "scenario-app.html is stale: run build_scenario_app.py")

    def test_no_edits_is_the_booked_whole_budget(self):
        t = node("console.log(JSON.stringify(Core.totals([], [])));")
        wfb = A.whole_budget()["booked_plan"]
        for i, y in enumerate(A.YB):
            for k in ("revenue", "interest", "deficit", "debt_public"):
                self.assertAlmostEqual(t[k][i], wfb[y][k + "_bn"], places=2, msg="FY%d %s" % (y, k))
        self.assertAlmostEqual(100 * t["debt_public"][-1] / t["gdp"][-1], 102.63, places=1)   # 102.56 before MOD-energy 0.8.0; 102.38 before MOD-energy 0.7.0; 102.51 before MOD-energy 0.6.0; 102.59 before MOD-energy 0.5.0; 100.94 before option C (MOD-energy 0.4.0: BAAJA in every case, the standard on sales; C3A, CXA, CLI-1); 100.86 before the December 22 climate answers (climate_r1_booking.py); 100.65 before the Corps' expansion, option C (DEC-2026-12-20-02); 100.3 before the NIH, NSF and Corps restores (DEC-2026-12-19-01, -03); 100.2 before GX and C35 were booked on their own annual paths, unchanged at one decimal by the rest of #730's review fixes (DEC-2026-12-18-01, -02: D's pricing, then the estate step's deduction on the gains tax paid); 99.8 before G6's option D and its pay-fors (DEC-2026-12-18-01, -02); 99.1 before the HS3-G6 joint re-estimate (DEC-2026-12-17-04); 99.0 before the fuel-tax steps moved to January 1 (DEC-2026-12-17-03); 99.1 before EDU-10.03's fixed amount (DEC-2026-12-17-01); 96.6 before the education booking (stage I step I-4); 95.3 before batch 10 (the B3 guard, option B: INC-1U, DEC-2026-12-08-05); 112.7 before batches 7-9 (P4's trims); 120.2 before batch 6 (P4's top-end measures: the surtax from FY2037, its third point, G11's band and tier); 119.8 before batch 5 (the other decided items); 115.6 before batch 4 (the states keep 10%, the holdout states' gap); 115.5 before the restorations' re-estimates (RF-493, RF-496); 116.6 before batch 3b (the child care and long-term care delays); 118.6 before batch 3 (the audit's C3-C5, C7); 113.5 before M1 A (DEC-2026-12-05-15)

    def test_what_ifs_reproduce_their_sources(self):
        # PR #571's re-check: joint case 151.0% in FY2056; debt-gap-results.md part 5: +100 bp from FY2035, 136.1%
        js = "var o={};%s.forEach(function(id){var t=Core.totals([], [id]);o[id]=[Core.pct(t,'debt_public',2056),Core.pct(t,'deficit',2040)];});console.log(JSON.stringify(o));"
        o = node(js % json.dumps([c["id"] for c in DATA["whatifs"]]))
        # The what-if adds its fixed increment to the booked path: 151.0 on the path before M1 A (DEC-2026-12-05-15, +5.1 points)
        self.assertAlmostEqual(o["states"][0], 134.95, places=1)   # 134.88 before MOD-energy 0.8.0; 134.70 before MOD-energy 0.7.0; 134.81 before MOD-energy 0.6.0; 134.91 before MOD-energy 0.5.0; 133.26 before option C (MOD-energy 0.4.0: BAAJA in every case, the standard on sales; C3A, CXA, CLI-1); 133.17 before the December 22 climate answers (climate_r1_booking.py); 132.97 before the Corps' expansion, option C (DEC-2026-12-20-02); 132.6 before the NIH, NSF and Corps restores (DEC-2026-12-19-01, -03); 132.5 before GX and C35 were booked on their own annual paths, unchanged at this precision by the rest of #730's review fixes (DEC-2026-12-18-01, -02: D's pricing, then the estate step's deduction on the gains tax paid) (132.4 with D's pricing fixes alone); 132.1 before G6's option D and its pay-fors (DEC-2026-12-18-01, -02); 131.4 before the December 17 bookings (#723; mostly the HS3-G6 joint re-estimate (DEC-2026-12-17-04)); 129.0 before the education booking (stage I step I-4); 127.7 before batch 10 (the B3 guard, option B: INC-1U, DEC-2026-12-08-05); 145.0 before batches 7-9 (P4's trims); 152.5 before batch 6 (P4's top-end measures); 152.1 before batch 5 (the other decided items); unchanged by batch 4: struck, the whole payment is lost whatever share the states keep; 152.0 before the restorations' re-estimates; 153.6 before batch 3b; 156.1 before batch 3
        self.assertAlmostEqual(o["rates"][0], 123.97, places=1)   # 123.90 before MOD-energy 0.8.0; 123.72 before MOD-energy 0.7.0; 123.86 before MOD-energy 0.6.0; 123.97 before MOD-energy 0.5.0; 122.12 before option C (MOD-energy 0.4.0: BAAJA in every case, the standard on sales; C3A, CXA, CLI-1); 122.02 before the December 22 climate answers (climate_r1_booking.py); 121.79 before the Corps' expansion, option C (DEC-2026-12-20-02); debt-gap-results.md part 5 as regenerated; 121.4 before the NIH, NSF and Corps restores (DEC-2026-12-19-01, -03); 121.3 before GX and C35 were booked on their own annual paths; unchanged at this precision by #730's review fixes (DEC-2026-12-18-01, -02: D's pricing, then the estate step's deduction on the gains tax paid) (121.2 with D's pricing fixes alone); 120.8 before G6's option D and its pay-fors (DEC-2026-12-18-01, -02); 120.0 before the HS3-G6 joint re-estimate (DEC-2026-12-17-04); 119.9 before the fuel-tax steps moved to January 1 (DEC-2026-12-17-03); 120.0 before EDU-10.03's fixed amount (DEC-2026-12-17-01); 117.2 before the education booking (stage I step I-4); 115.8 before batch 10 (the B3 guard, option B: INC-1U, DEC-2026-12-08-05); 135.0 before batches 7-9; 143.4 before batch 6; 143.0 before batch 5; 138.4 before batch 4; 138.3 before the restorations' re-estimates; 139.6 before batch 3b; 141.8 before batch 3; 136.1 before M1 A (DEC-2026-12-05-15)
        for c in DATA["whatifs"]:   # the page and the Python check agree
            self.assertAlmostEqual(o[c["id"]][0], c["check"]["debt_pct_2056"], places=1, msg=c["id"])
        vat = next(c for c in DATA["whatifs"] if c["id"] == "vat")
        # S15 lost and S21 (the offset's gross-up, C5) with it: -260.064 - 86.688
        self.assertAlmostEqual(vat["rev"][A.YB.index(2040)], -260.064 - 86.688, places=1)
        # S16 not paid, nor S20 (the price step on indexed outlays, C5): -73.7 - 120.1
        self.assertAlmostEqual(vat["out"][A.YB.index(2040)], -73.7 - 120.1, places=1)
        # without the VAT its net price step (+$33.4B in FY2040) goes too, so the case nets C5 out
        self.assertAlmostEqual(vat["rev"][A.YB.index(2040)] - vat["out"][A.YB.index(2040)], -260.064 + 73.7 - 86.688 + 120.1, places=0)
        st = next(c for c in DATA["whatifs"] if c["id"] == "states")
        self.assertAlmostEqual(st["out"][A.YB.index(2040)], 682.7, places=0)          # 90% of about $771B (#571; the states keep 10%, DEC-2026-12-04-09), less the holdout states' $13B (S22)
        pt = next(c for c in DATA["whatifs"] if c["id"] == "passthrough")
        self.assertTrue(120 < -pt["rev"][A.YB.index(2040)] < 135)                    # care 6-cost: about $130B

    def test_debt_rule_matches_the_rule_of_thumb(self):
        # PR #573 (debt-rules-of-thumb.csv): $100B once in FY2030 is 0.3011 points of FY2056 debt
        D = json.dumps(DATA)
        o = node("var T=Core.totals([], []);var rec={kind:'plan',id:'x',parts:[{a:'x',p:1,d:%s}]};"
                 "var t=Core.totals([rec],[]);console.log(JSON.stringify(Core.pct(t,'debt_public',2056)-Core.pct(T,'debt_public',2056)));"
                 % json.dumps([100000.0 if y == 2030 else 0.0 for y in A.YB]))
        self.assertAlmostEqual(o, 0.3011, places=3)

    def test_group_edit_is_stored_by_account_and_both_views_agree(self):
        o = node("""
var g=Core.grp('PRG-NIH'), r=Core.makeRecord('group','PRG-NIH',{type:'pct',pct:10,from:2030});
var gb=Core.groupBase(g), gd=Core.groupDelta([r],g), y36=%d, b36=%d;
var sum=0; r.parts.forEach(function(p){sum+=Core.accountDelta([r],p.a)[b36];});
var big=r.parts.slice().sort(function(a,b){return Math.abs(b.d[7])-Math.abs(a.d[7]);})[0];
var share=Core.acctBase(big.a)[y36]*big.p/gb[y36];
console.log(JSON.stringify({n:r.parts.length,members:g.members.length,group:gd[b36],want:0.1*gb[y36],accounts:sum,
  prop:big.d[7]/gd[b36],share:share,before:gd[%d]}));""" % (DATA["meta"]["years"].index(2036), A.YB.index(2036), A.YB.index(2029)))
        self.assertGreater(o["n"], 1)
        self.assertAlmostEqual(o["group"], o["want"], delta=1.0)        # the group shows +10%
        self.assertAlmostEqual(o["accounts"], o["want"], delta=1.0)     # the accounts add to the same change
        self.assertAlmostEqual(o["prop"], o["share"], places=4)         # spread in proportion to baseline
        self.assertEqual(o["before"], 0)                                 # nothing before the start year

    def test_title_groups_by_appropriation_title(self):
        # round 3, step 4: defense and VA groups by appropriation title, built from the ledger's account names
        tg = [g for g in DATA["groups"] if g["id"].startswith("TT-")]
        self.assertEqual({g["id"] for g in tg if g["id"].startswith("TT-DOD-")},
                         {"TT-DOD-MILPERS", "TT-DOD-OM", "TT-DOD-PROC", "TT-DOD-RDTE", "TT-DOD-MILCON"})
        self.assertTrue(all(g["basis"] and "appropriation title" in g["basis"][0] for g in tg))
        acc = {a[0]: a for a in DATA["accounts"]}
        for code, agency, _, _ in A.TITLE_AGENCIES:
            seen = {}
            for g in (g for g in tg if g["id"].startswith("TT-%s-" % code)):
                for k, share in g["members"]:
                    self.assertNotIn(k, seen, "%s is in %s and %s" % (k, seen.get(k), g["id"]))   # titles never overlap
                    seen[k] = g["id"]
                    self.assertEqual(share, 1)
                    self.assertEqual(acc[k][2], agency)
                    self.assertEqual(acc[k][8], 0)                                               # no offsetting receipt or interest
                    self.assertFalse(A.is_offset_or_interest(k, acc[k][4]))
        cov = {c["agency"]: c for c in DATA["meta"]["title_coverage"]}
        d = cov["Department of Defense--Military Programs"]
        self.assertGreater(d["covered_share"], 0.8)
        self.assertAlmostEqual(d["covered_bn"] + d["left_over_bn"], d["outlays_bn"], delta=0.02)
        proc = next(g for g in tg if g["id"] == "TT-DOD-PROC")
        self.assertTrue(all("procurement" in acc[k][1].lower() or "shipbuilding" in acc[k][1].lower() for k, _ in proc["members"]))
        # "cut defense procurement 10%" is one edit in the percent-of-path editor, and it moves only those accounts
        o = node("""
var g=Core.grp('TT-DOD-PROC'), r=Core.makeRecord('group','TT-DOD-PROC',{type:'pct',pct:-10,from:2030});
var gb=Core.groupBase(g), gd=Core.groupDelta([r],g), i=%d;
console.log(JSON.stringify({edits:1,group:gd[%d],want:-0.1*gb[i],n:r.parts.length,members:g.members.length}));""" % (DATA["meta"]["years"].index(2036), A.YB.index(2036)))
        self.assertTrue(1 < o["n"] <= o["members"])   # accounts with no spending in the path are skipped
        self.assertAlmostEqual(o["group"], o["want"], delta=1.0)
        # no edits is the booked plan exactly: the new groups add no change, and the whole budget is the booked one (above)
        z = node("var T=Core.totals([],[]), g=Core.grp('TT-DOD-PROC'); console.log(JSON.stringify({d:Core.groupDelta([],g).reduce(function(a,b){return a+Math.abs(b);},0)}));")
        self.assertEqual(z["d"], 0)

    def test_partial_share_group_counts_dollars_once(self):
        # Head Start is 83% of its account: a +$1B group edit adds $1B to the account and $1B to the group, and the
        # account-wide view of that edit is the same $1B (never 1/0.83)
        o = node("""
var g=Core.grp('PRG-HEAD-START'), b=%d, vals={}; [2029,2030,2031,2032,2033,2034,2035,2036].forEach(function(y){vals[y]=null;});
var base=Core.groupBase(g), i=%d; vals[2036]=base[i]/1000+1;
var r=Core.makeRecord('group','PRG-HEAD-START',{type:'values',from:2029,values:vals});
var t=Core.totals([r],[]), T=Core.totals([],[]);
console.log(JSON.stringify({group:Core.groupDelta([r],g)[b],acct:Core.accountDelta([r],r.parts[0].a)[b],outlays:(t.outlays[b]-T.outlays[b])*1000,p:r.parts[0].p}));
""" % (A.YB.index(2036), DATA["meta"]["years"].index(2036)))
        self.assertLess(o["p"], 1)
        for k in ("group", "acct"):
            self.assertAlmostEqual(o[k], 1000, delta=0.5)
        self.assertGreater(o["outlays"], 1000)   # plus the interest on it
        self.assertLess(o["outlays"], 1100)

    def test_edits_hold_their_fy2036_share_of_gdp(self):
        o = node("""
var r=Core.makeRecord('account',%s,{type:'pct',pct:-20,from:2031});
var f=Core.fullDelta(r.parts[0],r), Y=%s;
console.log(JSON.stringify(Y.map(function(y,i){return f[i]/Core.gdpM(y);})));""" % (json.dumps(DATA["accounts"][0][0]), json.dumps(A.YB)))
        i36 = A.YB.index(2036)
        for v in o[i36 + 1:]:
            self.assertAlmostEqual(v, o[i36], places=12)

    def test_plan_line_edit_reaches_every_account_and_year(self):
        o = node("""
var p=Core.pln('HLT-9'), r=Core.makeRecord('plan','HLT-9',{type:'pct',pct:-50,from:2030});
var t=Core.recordTotal(r), b=Core.planBase(p), Y=%s;
console.log(JSON.stringify({ratio:t[Y.indexOf(2050)]/b[Y.indexOf(2050)], parts:r.parts.length, n:p.parts.length, before:t[0]}));""" % json.dumps(A.YB))
        self.assertAlmostEqual(o["ratio"], -0.5, places=6)
        self.assertEqual(o["parts"], o["n"])
        self.assertEqual(o["before"], 0)

    def test_replaced_health_lines_are_flagged(self):
        # Espen's artifact comment (December 3): the plan is booked net, so these lines show current law; the page
        # labels them and warns that a cut after the switch counts twice
        o = node("console.log(JSON.stringify([Core.replaced('group','PRG-ACA-PREMIUM-CREDITS'), Core.replaced('account','075-0512:mandatory'),"
                 "Core.replaced('group','PRG-MEDICARE'), Core.replaced('group','PRG-NIH'), Core.replaced('plan','HLT-7')]));")
        self.assertEqual(o, [True, True, True, False, False])
        self.assertIn("would count that saving twice", PAGE)

    def test_restore_works_on_current_law(self):
        # Espen's answer C (v2): restore the current-law program to its reference level, the plan's change kept on top;
        # benefit programs default to a share of GDP, agency budgets to real terms
        Y, E = DATA["meta"]["years"], DATA["meta"]["edit_years"]
        k = next(a[0] for a in DATA["accounts"] if a[0].endswith(":discretionary") and a[6] and abs(a[6][Y.index(2034)] or 0) > 100
                 and (a[5][Y.index(2019)] or 0) > 100)
        o = node("""
var k=%s, rule={type:'restore',ref:2019,mode:'real',from:2030}, r=Core.makeRecord('account',k,rule), law=Core.acctLaw(k), i=%d, j=%d;
console.log(JSON.stringify({got:r.parts[0].d[j], want:Core.target(rule, law)[j]-law[i],
  modes:[Core.defaultMode('account',k), Core.defaultMode('group','PRG-MEDICARE'), Core.defaultMode('group','PRG-NIH')]}));""" % (
            json.dumps(k), Y.index(2034), E.index(2034)))
        self.assertAlmostEqual(o["got"], o["want"], delta=0.001)
        self.assertEqual(o["modes"], ["real", "gdp", "real"])

    def test_json_export_carries_the_exact_changes_and_round_trips(self):
        # Espen's answer E (v2): rules, the exact yearly changes to FY2056, what-ifs, the package and the inputs hash
        import scenario_reform as SR
        o = node("""
var r=Core.makeRecord('group','PRG-NIH',{type:'pct',pct:10,from:2030}), sc={name:'J',records:[r],whatifs:['vat','backup-vat'],pkg:{on:false}};
console.log(JSON.stringify({j:Core.exportJSON(sc), reform:Core.reform(sc)}));""")
        j = o["j"]
        self.assertEqual(j["inputs_sha256"], DATA["meta"]["inputs_sha256"])
        self.assertEqual(j["edits"][0]["rule"]["pct"], 10)
        self.assertIn("2056", j["edits"][0]["outlays"])
        self.assertEqual([c["counted"] for c in j["whatif_cases"]], [True, True])
        self.assertEqual(SR.reform_from_scenario(j, DATA)["rows"], o["reform"]["rows"])   # the JSON is a scenario file
        self.assertIn('id="jsonBtn"', PAGE)

    def test_small_fixes_from_the_review(self):
        # Fable's scenario-app review, small fixes 2, 5, 7, 9, 10, 11
        import re as _re, scenario_reform as SR
        bare = [p["id"] for p in DATA["plan_lines"] if _re.fullmatch(r"[A-Z]+-\d+[A-Za-z]?(\.\d+)?", p["label"])]
        self.assertEqual(bare, [])                                                              # 2
        self.assertEqual(next(c for c in DATA["whatifs"] if c["id"] == "rates")["label"], "Interest rates one point higher")   # 5
        self.assertEqual({g["id"] for g in DATA["groups"] if g["id"].startswith("FN-")}, {"FN-050", "FN-650", "FN-700", "FN-150"})   # 10
        self.assertTrue(all(a[8] for a in DATA["accounts"] if a[0].endswith(":net_interest")))   # 9
        self.assertTrue(any(a[9] for a in DATA["accounts"] if a[0].endswith(":discretionary")))  # 11
        k = DATA["accounts"][0][0]
        o = node("""
var mk=function(after){var r=Core.makeRecord('account',%s,{type:'values',from:2029,values:{2036:1},after:after});return r;};
var a=mk(true), b=mk(false), Y=%s;
console.log(JSON.stringify({a:Core.recordTotal(a)[Y.indexOf(2045)], b:Core.recordTotal(b)[Y.indexOf(2045)], b36:Core.recordTotal(b)[Y.indexOf(2036)], rec:b}));""" % (json.dumps(k), json.dumps(A.YB)))
        self.assertNotEqual(o["a"], 0)                                                          # 7: continued by default
        self.assertEqual(o["b"], 0)                                                             # 7: stopped when asked
        self.assertNotEqual(o["b36"], 0)
        py = SR.full_delta(o["rec"]["parts"][0], o["rec"], DATA["meta"], DATA["totals"]["booked_plan"]["gdp"])
        self.assertEqual(py[A.YB.index(2045)], 0.0)
        self.assertIn("Continue the FY2036 change after FY2036", PAGE)
        self.assertIn("(illustrative)", PAGE)                                                   # 1
        self.assertIn('id="strip"', PAGE)                                                       # 3

    def test_a_package_recompute_survives_the_page(self):
        # Codex P2 on #640: the page's own check of a loaded recompute must key the package too, or a package
        # scenario's recompute is cleared at once; and the key must move when the package changes
        calls = re.findall(r"Core\.recomputeKey\(\{[^}]*\}\)", PAGE)
        self.assertTrue(calls)
        self.assertTrue(all("pkg" in c for c in calls), calls)
        o = node("""
var st=D_SET, pk={on:true,footing:st.footing,top:st.top,vat:st.vat,hold:st.hold,trims:st.trims}, sc={records:[],whatifs:[],pkg:pk};
var pk2=JSON.parse(JSON.stringify(pk)); pk2.trims=pk2.trims.concat(['30']);
console.log(JSON.stringify([Core.recomputeKey(sc)===Core.recomputeKey({records:[],whatifs:[],pkg:pk}), Core.recomputeKey(sc)!==Core.recomputeKey({records:[],whatifs:[]}),
  Core.recomputeKey(sc)!==Core.recomputeKey({records:[],whatifs:[],pkg:pk2})]));""".replace("D_SET", json.dumps(next(x for x in DATA["p4"]["sets"] if x["id"] == "p4-espen"))))
        self.assertEqual(o, [True, True, True])

    def test_out_of_range_years_leave_the_line_unchanged(self):
        # the reviewer's nit on #574: a stored rule with a year outside the page's range must not give NaN
        o = node("""
var b=Core.acctBase(%s), r1=Core.target({type:'gdp',from:2050},b), r2=Core.target({type:'restore',ref:2005,mode:'real',from:2030},b);
console.log(JSON.stringify(r1.concat(r2).every(function(v){return isFinite(v);}) && Core.makeRecord('account',%s,{type:'restore',ref:2005,mode:'real',from:2030}).parts[0].d.every(function(v){return v===0;})));""" % (json.dumps(DATA["accounts"][0][0]), json.dumps(DATA["accounts"][0][0])))
        self.assertTrue(o)

    def test_overlapping_edits_add_and_are_named(self):
        # Espen, December 4: keep group and account edits additive; the page names the other edits on a line
        o = node("""
var a=Core.makeRecord('group','PRG-HEAD-START',{type:'pct',pct:10,from:2030}), b=Core.makeRecord('group','PRG-CHILD-CARE-EARLY-ED',{type:'pct',pct:10,from:2030});
var k=a.parts[0].a, i=%d, ab=Core.accountDelta([a,b],k)[i], ba=Core.accountDelta([b,a],k)[i], sum=Core.accountDelta([a],k)[i]+Core.accountDelta([b],k)[i];
console.log(JSON.stringify({order:Math.abs(ab-ba), add:Math.abs(ab-sum), named:Core.overlapping([a,b],'group','PRG-HEAD-START').length}));""" % A.YB.index(2036))
        self.assertLess(o["order"], 1e-9)
        self.assertLess(o["add"], 1e-9)
        self.assertEqual(o["named"], 1)

    def test_a_line_that_pays_for_itself_scales_its_receipts(self):
        # Espen's answer B (v2): a plan-line edit on a line carrying its own receipts scales them with it
        o = node("""
var id='LINE-PAID-LEAVE-ACTUAL-CONTRIBUTIONS-AND-BENE', p=Core.pln(id), r=Core.makeRecord('plan',id,{type:'pct',pct:-50,from:2030}), Y=%s, i=Y.indexOf(2040);
var T=Core.totals([r],[]), B=Core.totals([],[]), t=Core.recordTotal(r);
console.log(JSON.stringify({rev:r.rev[i]/p.rec[i], dRev:T.revenue[i]-B.revenue[i], want:r.rev[i]/1000, dOut:T.primary_spending[i]-B.primary_spending[i], wantOut:t[i]/1000,
  rows:Core.reform({records:[r],whatifs:[]}).rows.map(function(x){return x.side;})}));""" % json.dumps(A.YB))
        self.assertAlmostEqual(o["rev"], -0.5, places=6)
        self.assertAlmostEqual(o["dRev"], o["want"], places=6)
        self.assertAlmostEqual(o["dOut"], o["wantOut"], places=6)
        self.assertEqual(o["rows"], ["outlays", "revenue"])

    def test_fund_paid_lines_count_in_full_with_the_rule_as_an_alternative(self):
        """Espen's answer B (v2) locked the lines a dedicated fund pays for; version 4 (diagnosis F2) counts them. Both funds'
        rates are held (DEC-2026-12-06-03, -04), so by default the whole change reaches the general fund with no response;
        the alternative lets the fund's rule answer as package P4's memo nets its trims: from the rule's first year its
        rate answers its share in receipts. Lines whose payment answers to another booked line (S16, S05) stay locked."""
        nt = DATA["p4"]["net"]
        o = node("""
var a=Core.makeRecord('plan','HLT-7',{type:'pct',pct:-20,from:2030}), h=Core.makeRecord('plan','HLT-7',{type:'pct',pct:-20,from:2030,hold:false});
var e=Core.makeRecord('plan','EDU-1',{type:'pct',pct:-10,from:2030,hold:false}), k=%s, s16=Core.makeRecord('account',k,{type:'pct',pct:-20,from:2030});
var v=Core.makeRecord('plan','SETTLEMENT-S16',{type:'pct',pct:-20,from:2030});
var B=Core.totals([],[]), T=Core.totals([s16,v],[]), R=Core.reform({records:[a,s16,v],whatifs:[]}), R2=Core.reform({records:[h],whatifs:[]});
var d=function(x){return Core.pct(Core.totals(x,[]),'debt_public',2056)-Core.pct(B,'debt_public',2056);};
console.log(JSON.stringify({a:a,h:h,e:e,ta:Core.recordTotal(h),te:Core.recordTotal(e),lockA:Core.locked(a),lockS:!!Core.locked(s16),lockV:!!Core.locked(v),
  same:T.debt_public.every(function(x,i){return Math.abs(x-B.debt_public[i])<1e-9;}), rows:R.rows.map(function(r){return r.id+'|'+r.side;}),
  rows2:R2.rows.map(function(r){return r.id+'|'+r.side;}), skipped:R.scenario.not_recomputed, flags:R.scenario.flags, dA:d([a]), dH:d([h])}));""" % json.dumps(DATA["locked_accounts"][0]))
        self.assertIsNone(o["lockA"])
        self.assertEqual(o["a"]["fund"], "health fund")
        self.assertTrue(all(v == 0 for v in o["a"]["fundrev"]))   # held, as decided: no response, the whole change counts
        for i, y in enumerate(A.YB):
            self.assertAlmostEqual(o["h"]["fundrev"][i], (1 - nt["HF"][1]) * o["ta"][i] if y >= nt["HF"][0] else 0, delta=0.01)
            self.assertAlmostEqual(o["e"]["fundrev"][i], (1 - nt["EF"][1]) * o["te"][i] if y >= nt["EF"][0] else 0, delta=0.01)
        self.assertLess(o["dA"], o["dH"])   # a cut lowers debt more with the rate held than with the rule answering
        self.assertAlmostEqual(nt["HF"][1], 0.704456, places=6)   # 1 - the contribution's share (settlement.json, G27 A)
        self.assertTrue(o["lockS"] and o["lockV"] and o["same"])
        self.assertEqual(o["rows"], ["plan:HLT-7|outlays"])
        self.assertEqual(o["rows2"], ["plan:HLT-7|outlays", "plan:HLT-7:fund|revenue"])
        self.assertTrue(any("held, as decided (DEC-2026-12-06-03, -04)" in f for f in o["flags"]))
        self.assertEqual(o["skipped"], ["locked:account:" + DATA["locked_accounts"][0], "locked:plan:SETTLEMENT-S16"])
        self.assertTrue({"SETTLEMENT-S16", "SETTLEMENT-S05"} == {p["id"] for p in DATA["plan_lines"] if p["locked"]})
        self.assertTrue({"HLT-7", "EDU-1", "FAM-2"} <= {p["id"] for p in DATA["plan_lines"] if p["fund"]})

    def test_p4_sets_reproduce_the_memo(self):
        # scenario app v2 (Espen's answer A): each ready-made P4 set gives the FY2056 debt that the memo's own pricing
        # script gives (R07-R17-P4-trims-pricing.py, goal_cost.py --estimate), to 0.01 point
        sets = DATA["p4"]["sets"]
        o = node("""var out = {}; %s.forEach(function (s) { out[s.id] = Core.pct(Core.totals([], [], {on: true, footing: s.footing, top: s.top,
                 vat: s.vat, hold: s.hold, trims: s.trims}), 'debt_public', 2056); }); console.log(JSON.stringify(out));""" % json.dumps(sets))
        self.assertEqual(len(sets), 6)
        for s in sets:
            self.assertAlmostEqual(o[s["id"]], s["check"], delta=0.01, msg=s["id"])
        self.assertIn("Draft, not decided", PAGE)
        esp = next(s for s in sets if s["id"] == "p4-espen")
        self.assertNotIn("4", esp["trims"])                    # meals kept universal
        self.assertEqual(esp["trims"], A.ESPEN_P4)
        # the lead, December 6: Espen's set is 98.6% with row 30 (uncertain) off; the recommended way on is about 94.65%.
        # Since M1 A (DEC-2026-12-05-15) the booked path carries C1 and C2 from the full model (+5.12 points, the quick
        # estimate's +4.6), so the sets start from it: 99.1% and about 95.2%.
        self.assertAlmostEqual(esp["check"], 103.12, places=1)   # 103.06 before MOD-energy 0.8.0; 102.87 before MOD-energy 0.7.0; 102.98 before MOD-energy 0.6.0; 103.08 before MOD-energy 0.5.0; 101.44 before option C (MOD-energy 0.4.0: BAAJA in every case, the standard on sales; C3A, CXA, CLI-1); 101.35 before the December 22 climate answers (climate_r1_booking.py); 101.14 before the Corps' expansion, option C (DEC-2026-12-20-02); 100.79 before the NIH, NSF and Corps restores (DEC-2026-12-19-01, -03); 100.69 before GX and C35 were booked on their own annual paths, unchanged at this precision by the rest of #730's review fixes (DEC-2026-12-18-01, -02: D's pricing, then the estate step's deduction on the gains tax paid) (100.62 with D's pricing fixes alone); 100.32 before G6's option D and its pay-fors (DEC-2026-12-18-01, -02); 99.56 before the December 17 bookings (#723; mostly the HS3-G6 joint re-estimate (DEC-2026-12-17-04)); 97.13 before the education booking (stage I step I-4); 95.84 before batch 10 (the B3 guard, option B: INC-1U, DEC-2026-12-08-05); 96.48 before batches 7-9 (P4's trims booked from the full model, their quick arguments out of the menu); 97.93 before batch 6 (P4's top-end measures booked from the full model, their quick arguments out of the starting point; G11's $50M-$1B tier, -14, was never in the set); 97.72 before batch 5 (rows 3, 4, 7-12, 15, 16 booked: full model +0.37 points, their quick arguments out of the starting point); 97.65 before the restorations' re-estimates; 97.45 before batch 3b booked the unbooked list's rows 1 and 2 (full model -1.09 points, quick -1.2); 99.1 before batch 3 booked C3, C4, C5 and C7 (full model -2.00 points, quick -0.3)
        self.assertNotIn("30", esp["trims"])
        self.assertAlmostEqual(next(s for s in sets if s["id"] == "p4-recommended")["check"], 95.68, places=1)   # 95.61 before MOD-energy 0.8.0; 95.43 before MOD-energy 0.7.0; 95.54 before MOD-energy 0.6.0; 95.64 before MOD-energy 0.5.0; 94.00 before option C (MOD-energy 0.4.0: BAAJA in every case, the standard on sales; C3A, CXA, CLI-1); 93.91 before the December 22 climate answers (climate_r1_booking.py); 93.70 before the Corps' expansion, option C (DEC-2026-12-20-02); 93.36 before the NIH, NSF and Corps restores (DEC-2026-12-19-01, -03); 93.25 before GX and C35 were booked on their own annual paths; 93.26 before #730's review fixes (DEC-2026-12-18-01, -02: D's pricing, then the estate step's deduction on the gains tax paid) (93.18 with D's pricing fixes alone); 92.89 before G6's option D and its pay-fors (DEC-2026-12-18-01, -02); 92.12 before the December 17 bookings (#723; mostly the HS3-G6 joint re-estimate (DEC-2026-12-17-04)); 89.69 before the education booking (stage I step I-4); 88.4 before batch 10 (the B3 guard, option B: INC-1U, DEC-2026-12-08-05); 92.52 before batches 7-9; 93.98 before batch 6; 93.77 before batch 5; 93.69 before the restorations' re-estimates; 93.53 before batch 3b; 95.16 before batch 3
        self.assertTrue(next(t for t in DATA["p4"]["trims"] if t["id"] == "30")["uncertain"])
        self.assertIn('id="pkgRow30"', PAGE)
        # a fund line nets: the health-fund row counts less when the fund's rate is not held (row 14, in reserve: row 17 is
        # booked from R07-R17 stage 2 batch 8, so its quick arguments are out of the menu)
        n = node("var t=Core.pkgParts({on:true,trims:['14']}).trims, h=Core.pkgParts({on:true,hold:['HF'],trims:['14']}).trims;"
                 "console.log(JSON.stringify([t[%d], h[%d]]));" % (A.YB.index(2050), A.YB.index(2050)))
        self.assertLess(abs(n[0]), abs(n[1]))
        self.assertAlmostEqual(n[0] / n[1], DATA["p4"]["net"]["HF"][1], places=5)

    def test_page_never_calls_a_margin_a_surplus(self):
        self.assertNotIn("general-fund surplus", PAGE.lower())
        self.assertIn("never shown here as a surplus", PAGE)

    def test_labels(self):
        self.assertEqual(PAGE.count("What-if, not a booking"), 1)   # one template string, rendered on every case
        self.assertIn("FY2036 share of GDP", PAGE)
        # v2: one case per sized register risk (the reviewer on #640: counted from the register, so a new risk needs no edit)
        self.assertEqual(len([c for c in DATA["whatifs"] if not c.get("backup_of")]),
                         sum(1 for r in A.risk_rows() if r["size"] != "not_sized"))

    def test_every_sized_risk_is_a_what_if_with_its_backup(self):
        # Espen's answer D (v2): sourced from the register; a backup counts only while its risk is on
        sized = {r["id"] for r in A.risk_rows() if r["size"] != "not_sized"}
        self.assertEqual({c["risk"] for c in DATA["whatifs"] if c.get("risk")}, sized)
        bk = {c["backup_of"]: c["id"] for c in DATA["whatifs"] if c.get("backup_of")}
        self.assertEqual(set(bk), {"healthcap", "vat", "risk-rsk-02"})
        o = node("""
var b=%s, o={}, B=Core.pct(Core.totals([],[]),'debt_public',2056); Object.keys(b).forEach(function(k){ o[k]=[Core.pct(Core.totals([],[k,b[k]]),'debt_public',2056), Core.pct(Core.totals([],[b[k]]),'debt_public',2056)-B,
  Core.reform({records:[],whatifs:[b[k]]}).rows.length]; });
console.log(JSON.stringify(o));""" % json.dumps(bk))
        for k, (both, alone, rows) in o.items():
            self.assertAlmostEqual(both, DATA["meta"]["booked_debt_fy2056"], places=1, msg=k)    # covers its risk in full
            self.assertAlmostEqual(alone, 0, places=9, msg=k)   # nothing without its risk
            self.assertEqual(rows, 0)
        r8 = next(c for c in DATA["whatifs"] if c.get("risk") == "RSK-08")
        self.assertTrue(r8["out"][A.YB.index(2050)] > 0 and r8["lines"] == ["SETTLEMENT-S07"])


class TestTaxEditing(unittest.TestCase):
    """R24.6: editing by tax source (DEC-2026-12-04-11, DEC-2026-12-06-08): tax lines change over time by rule, edits add
    together with every other edit and what-if, the plan's own tax lines can be scaled, tax expenditures stay out of
    every total, and the run.py reform carries each tax edit as one revenue row."""
    T = DATA["taxes"]
    I = {y: i for i, y in enumerate(A.YB)}

    def test_current_law_by_source_is_the_whole_budgets(self):
        """The 17 lines (customs after the tariff ruling) add up to the report's current-law receipts, every year."""
        wfb = A.whole_budget()["current_law"]
        ty = self.T["years"]
        for y in A.YB:
            s = sum(l["law"][ty.index(y)] for l in self.T["lines"]) / 1000
            self.assertAlmostEqual(s, wfb[y]["revenue_bn"], delta=0.0025, msg="FY%d" % y)
        self.assertEqual(len(self.T["lines"]), 17)

    def test_rules(self):
        o = node("""
var g=function(y){return Core.gdpM(y);}, L=Core.taxLaw('iit'), TY=Core.taxYears(), BY=%s;
var a=Core.makeRecord('tax','iit',{type:'pct',pct:10,from:2030});
var b=Core.makeRecord('tax','corp',{type:'gdppts',pct:0.5,from:2035});
var c=Core.makeRecord('tax','estate_gift',{type:'gdp',from:2031});
var d=Core.makeRecord('tax','customs',{type:'values',values:{2036:100},after:false});
var e=Core.makeRecord('tax','customs',{type:'values',values:{2036:100},after:true});
var f=Core.makeRecord('tax','exc_tobacco',{type:'real',from:2030});
[d,e,f].forEach(function(x){x.net=x.rev; x.rev=x.gross;});   // the rule's own change (an offset line's gross; tested apart)
console.log(JSON.stringify({a:a,b:b,c:c,d:d,e:e,f:f,L:L,TY:TY,g:BY.map(g),
  C:Core.taxLaw('customs'),E:Core.taxLaw('estate_gift'),T:Core.taxLaw('exc_tobacco'),defl:%s}));""" % (json.dumps(A.YB), json.dumps(self.T["defl"])))
        TY, I = o["TY"], self.I
        law = lambda key, y: o[key][TY.index(y)]
        for y in A.YB:
            i = I[y]
            self.assertAlmostEqual(o["a"]["rev"][i], 0.1 * law("L", y) if y >= 2030 else 0, delta=0.002)
            self.assertAlmostEqual(o["b"]["rev"][i], 0.005 * o["g"][i] if y >= 2035 else 0, delta=0.002)
            if y >= 2031:
                self.assertAlmostEqual(o["c"]["rev"][i], law("E", 2030) * o["g"][i] / (DATA["meta"]["gdp_m"][DATA["meta"]["years"].index(2030)]) - law("E", y), delta=0.01)
            d = o["defl"]
            if y >= 2030:
                self.assertAlmostEqual(o["f"]["rev"][i], law("T", 2029) * d[TY.index(y)] / d[TY.index(2029)] - law("T", y), delta=0.002)
        # a typed FY2036 value: stops after FY2036 when asked, else keeps its FY2036 change as a share of GDP
        c36 = 100000 - law("C", 2036)
        self.assertAlmostEqual(o["d"]["rev"][I[2036]], c36, delta=0.002)
        self.assertEqual(o["d"]["rev"][I[2040]], 0)
        self.assertAlmostEqual(o["e"]["rev"][I[2040]], c36 / o["g"][I[2036]] * o["g"][I[2040]], delta=0.01)
        for k in "abcdef":
            self.assertEqual(o[k]["parts"], [])   # a tax edit reaches no account: receipts only

    def test_rate_points(self):
        """Version 4 (diagnosis U2): a tax line with one main rate changes by points of it. The corporate rate's point is
        CBO's option 64 score ($15.7B in FY2034) as a share of that year's receipts, every year; payroll points move
        receipts in proportion to the rate (12.4% for Social Security, 2.9% for Medicare); other lines have no rate rule."""
        lines = {l["id"]: l for l in self.T["lines"]}
        TY = self.T["years"]
        corp = lines["corp"]["rate"]
        self.assertAlmostEqual(corp["share"] * lines["corp"]["law"][TY.index(2034)] / 1000, 15.7, delta=0.001)
        self.assertEqual((corp["rate"], lines["pay_ss"]["rate"]["rate"], lines["pay_medicare"]["rate"]["rate"]), (21.0, 12.4, 2.9))
        self.assertAlmostEqual(lines["pay_ss"]["rate"]["share"], 1 / 12.4, places=6)
        self.assertIsNone(lines["iit"]["rate"])
        o = node("""
var a=Core.makeRecord('tax','corp',{type:'ratepts',pct:3,from:2030}), b=Core.makeRecord('tax','pay_ss',{type:'ratepts',pct:1,from:2031});
var c=Core.makeRecord('tax','iit',{type:'ratepts',pct:3,from:2030});
console.log(JSON.stringify({a:a.rev,b:b.gross,c:c.rev,C:Core.taxLaw('corp'),S:Core.taxLaw('pay_ss')}));""")
        for y in A.YB:
            i = self.I[y]
            self.assertAlmostEqual(o["a"][i], 3 * corp["share"] * o["C"][TY.index(y)] if y >= 2030 else 0, delta=0.002)
            self.assertAlmostEqual(o["b"][i], o["S"][TY.index(y)] * lines["pay_ss"]["rate"]["share"] if y >= 2031 else 0, delta=0.002)
            self.assertEqual(o["c"][i], 0)   # no rate rule on a line without one rate: unchanged
        # 3 points on the corporate rate is about 8.7% of receipts, not the 14.3% a proportional rule would give
        self.assertAlmostEqual(o["a"][self.I[2034]] / 1000, 3 * 15.7, delta=0.01)

    def test_income_tax_offset(self):
        """Version 4 (diagnosis F6): a payroll, excise or customs edit counts in receipts net of CBO's and JCT's income
        and payroll tax offset (25%); the corporate and individual income taxes have none."""
        o = node("""
var a=Core.makeRecord('tax','pay_ss',{type:'pct',pct:10,from:2030}), b=Core.makeRecord('tax','exc_alcohol',{type:'pct',pct:50,from:2030}),
    c=Core.makeRecord('tax','corp',{type:'pct',pct:10,from:2030});
console.log(JSON.stringify({a:a,b:b,c:c}));""")
        self.assertEqual(DATA["funds"]["offset"], 0.25)
        for k in "ab":
            for g, n in zip(o[k]["gross"], o[k]["rev"]):
                self.assertAlmostEqual(n, 0.75 * g, delta=0.002)
        self.assertNotIn("gross", o["c"])

    def test_social_security_trust_funds(self):
        """Version 4 (diagnosis F1): with no edits the page's redo of the funds model gives the booked plan's 75-year
        balance (+0.24% of taxable payroll), its reserves and no depletion; a Social Security payroll-tax point raises the
        balance by its gross (the offset falls on income taxes); a benefit cut on OASI raises it; a non-Social Security
        edit leaves it alone; and the change in balance is linear (edits add)."""
        import json as _j
        with open(A.RECOVERY_JSON) as f:
            ss = _j.load(f)["cases"]["mixed"]["ss"]
        o = node("""
var q0=Core.socialSecurity([]), pt=Core.makeRecord('tax','pay_ss',{type:'ratepts',pct:1,from:2030}),
    cut=Core.makeRecord('account','028-8006:mandatory',{type:'pct',pct:-5,from:2030}), nih=Core.makeRecord('group','PRG-NIH',{type:'pct',pct:10,from:2030});
var q1=Core.socialSecurity([pt]), q2=Core.socialSecurity([cut]), q3=Core.socialSecurity([nih]), q12=Core.socialSecurity([pt,cut]);
var big=Core.socialSecurity([Core.makeRecord('tax','pay_ss',{type:'ratepts',pct:-4,from:2030})]);
console.log(JSON.stringify({q0:q0,q1:q1,q2:q2,q3:q3,q12:q12,big:big,j:Core.exportJSON({records:[pt],whatifs:[],pkg:{on:false}}).social_security}));""")
        self.assertAlmostEqual(o["q0"]["balance"], ss["balance"], places=6)
        self.assertAlmostEqual(o["q0"]["balance"], 0.241, places=3)
        self.assertIsNone(o["q0"]["depletion"])
        self.assertFalse(o["q0"]["touched"])
        self.assertAlmostEqual(o["q0"]["reserve_2056"], ss["rows"][2056 - 2026]["reserve"], delta=0.01)
        self.assertGreater(o["q1"]["balance"], o["q0"]["balance"] + 0.5)   # about a point of payroll on capped earnings
        self.assertGreater(o["q2"]["balance"], o["q0"]["balance"])
        self.assertAlmostEqual(o["q3"]["balance"], o["q0"]["balance"], places=9)
        self.assertFalse(o["q3"]["touched"])
        self.assertAlmostEqual(o["q12"]["balance"] - o["q0"]["balance"], (o["q1"]["balance"] - o["q0"]["balance"]) + (o["q2"]["balance"] - o["q0"]["balance"]), places=9)
        self.assertLess(o["big"]["balance"], 0)          # a 4-point cut fails the test and empties the funds
        self.assertIsNotNone(o["big"]["depletion"])
        self.assertLess(o["big"]["payable"], 100)
        self.assertAlmostEqual(o["j"]["actuarial_balance_pct_payroll"], o["q1"]["balance"], places=5)

    def test_budget_by_category_adds_up(self):
        """Version 4 (diagnosis F3): current law, the booked plan and a scenario by category each add up exactly to the
        whole budget's primary spending, interest and receipts; an edit lands in its own category (a corporate edit in
        corporate taxes, a payroll edit's gross in payroll and its offset in individual income taxes, a discretionary
        account in discretionary)."""
        o = node("""
var acc=Core.acc('075-0849:discretionary') ? '075-0849:discretionary' : null;
var r=[Core.makeRecord('tax','corp',{type:'ratepts',pct:2,from:2030}), Core.makeRecord('tax','pay_ss',{type:'pct',pct:5,from:2030}),
       Core.makeRecord('account',acc,{type:'pct',pct:10,from:2030}), Core.makeRecord('plan','HLT-7',{type:'pct',pct:-5,from:2030})];
var Q=Core.byCategory(r,['vat'],{on:false}), Q0=Core.byCategory([],[],{on:false}), T=Core.totals(r,['vat']), B=Core.totals([],[]), L=Core.law();
console.log(JSON.stringify({Q:Q,Q0:Q0,T:T,B:B,L:L,r:r.map(function(x){return {rev:x.rev,gross:x.gross||null,t:Core.recordTotal(x)};})}));""")
        Q, T, B, L = o["Q"], o["T"], o["B"], o["L"]
        cats = ["rev_individual", "rev_payroll", "rev_corporate", "rev_customs", "rev_other", "unpl_rev"]
        for i, y in enumerate(A.YB):
            for col, tot in (("law", L), ("booked", B), ("scen", T)):
                c = Q[col]
                self.assertAlmostEqual(c["mand"][i] + c["disc"][i] + c["unpl_out"][i], tot["primary_spending"][i], delta=0.01, msg="%s FY%d" % (col, y))
                self.assertAlmostEqual(sum(c[k][i] for k in cats), tot["revenue"][i], delta=0.01, msg="%s FY%d" % (col, y))
                self.assertAlmostEqual(c["interest"][i], tot["interest"][i], delta=1e-6)
            self.assertAlmostEqual(Q["law"]["unpl_out"][i], 0, delta=1e-9)
            d = lambda k: Q["scen"][k][i] - Q["booked"][k][i]
            self.assertAlmostEqual(d("rev_corporate"), o["r"][0]["rev"][i] / 1000, delta=1e-6)
            self.assertAlmostEqual(d("rev_payroll"), o["r"][1]["gross"][i] / 1000, delta=1e-6)
            self.assertAlmostEqual(d("rev_individual"), (o["r"][1]["rev"][i] - o["r"][1]["gross"][i]) / 1000, delta=1e-6)
            self.assertAlmostEqual(d("disc"), o["r"][2]["t"][i] / 1000, delta=1e-6)

    def test_edits_add_together(self):
        """A tax line, one of the plan's tax lines, a spending edit and a what-if: the change in debt is the sum of each
        one's alone (the debt rule is linear), so the result does not depend on the order (DEC-2026-12-04-11)."""
        o = node("""
var r=[Core.makeRecord('tax','iit',{type:'pct',pct:5,from:2030}), Core.makeRecord('plantax','SETTLEMENT-S14',{type:'pct',pct:-50,from:2037}),
       Core.makeRecord('group','PRG-NIH',{type:'pct',pct:10,from:2030}), Core.makeRecord('tax','iit',{type:'gdppts',pct:0.2,from:2033})];
r[3].id='iit'; var B=Core.pct(Core.totals([],[]),'debt_public',2056), d=function(x,w){return Core.pct(Core.totals(x,w||[]),'debt_public',2056)-B;};
var all=d(r,['healthcap']), one=d([r[0]])+d([r[1]])+d([r[2]])+d([r[3]])+d([],['healthcap']);
var rev=Core.totals(r,[]).revenue.map(function(v,i){return v-Core.totals([],[]).revenue[i];});
console.log(JSON.stringify({all:all,one:one,rev:rev,r:r,fwd:Core.totals(r,[]).debt_public,rev2:Core.totals(r.slice().reverse(),[]).debt_public}));""")
        self.assertAlmostEqual(o["all"], o["one"], places=9)
        for a, b in zip(o["fwd"], o["rev2"]):   # the order the edits were made in does not matter
            self.assertAlmostEqual(a, b, places=6)
        want = [sum(x.get("rev", [0] * len(A.YB))[i] for x in o["r"]) / 1000 for i in range(len(A.YB))]
        for i in range(len(A.YB)):
            self.assertAlmostEqual(o["rev"][i], want[i], places=6)
        self.assertTrue(o["one"] < 0)   # more receipts than the NIH edit costs and S14's half

    def test_every_plan_line_has_a_plain_name(self):
        # v5 (diagnosis N1): 40 of the plan's 70 tax lines showed only a code (HEC, G1, C38); every line now has a name
        for p in DATA["taxes"]["plan"] + DATA["plan_lines"]:
            name = p["label"][len(p["id"]) + 2:] if p["label"].startswith(p["id"] + ": ") else p["label"]
            self.assertNotEqual(name, p["id"], p["id"])
            self.assertFalse(re.fullmatch(r"[A-Z0-9-]+", name), p["id"])
        g1 = next(p for p in DATA["taxes"]["plan"] if p["id"] == "G1")
        self.assertEqual(g1["label"], "G1: Corporate rate 21% to 28%")

    def test_economy_feedback_reproduces_the_dynamic_layer(self):
        # v5 (diagnosis F5): the page's feedback is fiscal_dynamic.run (reading A, no channels), year by year, on the
        # booked plan and on current law, at each end (to 0.0001 point: the page carries totals to $0.001B); with no
        # edits the scenario's range is zero
        sys.path.insert(0, os.path.join(A.ROOT, "models", "bookings")); sys.path.insert(0, os.path.join(A.ROOT, "models", "tools"))
        import fiscal_dynamic as FD
        bk = FD.FP.Booked()
        law = {y: bk.rows[y]["baseline_debt_bn"] for y in FD.YEARS}
        o = node("var o={};['low','central','high'].forEach(function(e){o[e]=[Core.feedback(Core.totals([],[]),e),Core.feedback(Core.law(),e)];});"
                 "o.none=Core.feedbackRange(Core.totals([],[]));console.log(JSON.stringify(o));")
        for e in ("low", "central", "high"):
            p, b = FD.run(bk, bk.debt, bk.gdp, None, fb_end=e, reference="A"), FD.run(bk, law, bk.gdp, None, fb_end=e, reference="A")
            for i, y in enumerate(A.YB):
                self.assertAlmostEqual(o[e][0][i], p[y]["debt_gdp"], places=4, msg="plan %s FY%d" % (e, y))
                self.assertAlmostEqual(o[e][1][i], b[y]["debt_gdp"], places=4, msg="law %s FY%d" % (e, y))
        for e in ("conv", "low", "central", "high"):
            self.assertAlmostEqual(o["none"][e], 0, places=9)
        # a scenario that lowers debt gets lower debt still from the feedback, more at the high end
        r = node("var t=Core.totals([Core.makeRecord('tax','iit',{type:'pct',pct:5,from:2030,values:{}})],[]);console.log(JSON.stringify(Core.feedbackRange(t)));")
        self.assertTrue(r["conv"] < 0 and r["high"] < r["central"] < r["low"] < r["conv"], r)

    def test_people_response_is_a_labeled_range_by_tax(self):
        R = DATA["response"]
        k = R["tau"] / (1 - R["tau"])
        o = node("var mk=function(id,t,p){return Core.makeRecord('tax',id,{type:t,pct:p,from:2030,values:{}});};"
                 "var ss=mk('pay_ss','ratepts',1), iit=mk('iit','pct',5), cr=mk('corp','ratepts',3), cp=mk('corp','pct',5), cu=mk('customs','pct',5);"
                 "var B=Core.pct(Core.totals([],[]),'debt_public',2056), d=function(r){return Core.pct(Core.totals([r],[]),'debt_public',2056)-B;};"
                 "console.log(JSON.stringify({ss:Core.response(ss),iit:Core.response(iit),cr:Core.response(cr),cp:Core.response(cp),cu:Core.response(cu),"
                 "pr:Core.peopleRange([ss,iit,cr]),dss:d(ss),diit:d(iit),tot:Core.pct(Core.totals([ss,iit,cr],[]),'debt_public',2056)-B,"
                 "pl:Core.response(Core.makeRecord('plantax','G1',{type:'pct',pct:-10,from:2030,values:{}}))}));")
        for e in ("low", "central", "high"):
            self.assertAlmostEqual(o["ss"][e], R["payroll"][e] * k, places=9)
            self.assertAlmostEqual(o["iit"][e], R["individual"][e] * k, places=9)
            # the response adds back its share of each sized edit's own FY2056 effect; the corporate rate is already conventional
            self.assertAlmostEqual(o["pr"][e], -(o["ss"][e] * o["dss"] + o["iit"][e] * o["diit"]), places=9)
        self.assertTrue(0 < o["pr"]["low"] < o["pr"]["central"] < o["pr"]["high"] < -o["tot"])
        self.assertEqual(o["cr"]["kind"], "included")
        self.assertEqual(o["pl"]["kind"], "included")
        self.assertEqual(o["cp"]["kind"], "unsized")
        self.assertEqual(o["cu"]["kind"], "unsized")
        self.assertAlmostEqual(R["tau"], 0.280)   # CBO publication 61882, table 2, 2030: 27.996 (SRC-1151)
        # the totals never include it: the same edits' totals are the static ones
        t = node("console.log(JSON.stringify(Core.pct(Core.totals([Core.makeRecord('tax','pay_ss',{type:'ratepts',pct:1,from:2030,values:{}})],[]),'debt_public',2056)));")
        self.assertAlmostEqual(t, o["dss"] + node("console.log(JSON.stringify(Core.pct(Core.totals([],[]),'debt_public',2056)));"), places=9)

    def test_group_budget_authority(self):
        # v5 (diagnosis F7): a group's budget authority is the share-weighted sum of its members' that carry it
        acc = {a[0]: a for a in DATA["accounts"]}
        g = next(g for g in DATA["groups"] if g["label"].startswith("Defense"))
        o = node("console.log(JSON.stringify(Core.groupBA(%s)));" % json.dumps(g["members"]))
        have = [m for m in g["members"] if acc[m[0]][9]]
        self.assertEqual(o["n"], len(have))
        self.assertTrue(0 < len(have) < len(g["members"]))
        i = DATA["meta"]["years"].index(2026)
        self.assertAlmostEqual(o["ba"][i], sum(m[1] * (acc[m[0]][9][i] or 0) for m in have), places=3)
        self.assertAlmostEqual(o["out"][i], sum(m[1] * (acc[m[0]][5][i] or 0) for m in have), places=3)
        mand = next(g for g in DATA["groups"] if all(not acc[m[0]][9] for m in g["members"]))
        self.assertIsNone(node("console.log(JSON.stringify(Core.groupBA(%s)));" % json.dumps(mand["members"])))

    def test_plan_tax_lines(self):
        s15 = next(p for p in self.T["plan"] if p["id"] == "SETTLEMENT-S15")
        self.assertEqual(s15["cat"], "rev_other")
        self.assertAlmostEqual(s15["rec"][self.I[2040]] / 1000, 260.064, places=0)   # the VAT as booked
        o = node("""
var v=Core.makeRecord('plantax','SETTLEMENT-S15',{type:'pct',pct:-100,from:2029}), h=Core.makeRecord('plantax','HCU',{type:'pct',pct:-10,from:2030});
var B=Core.totals([],[]);
console.log(JSON.stringify({v:v,lk:Core.locked(h),fl:Core.flags({records:[v,h],whatifs:['vat']}),hv:Core.totals([h],[]).revenue[11]-B.revenue[11],
  vv:Core.totals([v],[]).revenue[11]-B.revenue[11]}));""")
        self.assertAlmostEqual(o["vv"], -260.064, places=0)                      # the VAT's receipts gone
        self.assertTrue(o["lk"] and "health" in o["lk"])                          # the health contribution: the fund's rule sets it
        self.assertEqual(o["hv"], 0)                                               # a locked edit is not counted
        self.assertTrue(any("counted twice" in f and "SETTLEMENT-S15" in f for f in o["fl"]))

    def test_reform_carries_each_tax_edit_as_a_revenue_row(self):
        import scenario_reform as SR
        o = node("""
var sc={name:'Tax',records:[Core.makeRecord('tax','pay_ss',{type:'gdppts',pct:0.3,from:2031}), Core.makeRecord('plantax','G11',{type:'pct',pct:20,from:2030}),
  Core.makeRecord('plantax','HCU',{type:'pct',pct:-10,from:2030})],whatifs:[],pkg:{on:false}};
console.log(JSON.stringify({rf:Core.reform(sc), j:Core.exportJSON(sc)}));""")
        rows = o["rf"]["rows"]
        self.assertEqual([(r["id"], r["side"]) for r in rows], [("tax:pay_ss", "revenue"), ("plantax:G11", "revenue")])
        self.assertIn("locked:plantax:HCU", o["rf"]["scenario"]["not_recomputed"])
        self.assertTrue(any("trust fund" in f for f in o["rf"]["scenario"]["flags"]))
        py = SR.reform_from_scenario(o["j"], DATA)
        self.assertEqual(py["rows"], rows)                                         # the page and run.py's hand-off agree
        self.assertEqual(py["scenario"]["flags"], o["rf"]["scenario"]["flags"])
        self.assertEqual(py["scenario"]["not_recomputed"], o["rf"]["scenario"]["not_recomputed"])

    def test_tax_expenditures_are_never_in_totals(self):
        self.assertEqual(len(self.T["te"]), 181)
        o = node("console.log(JSON.stringify(Core.totals([],[]).revenue));")
        wfb = A.whole_budget()["booked_plan"]
        for i, y in enumerate(A.YB):
            self.assertAlmostEqual(o[i], wfb[y]["revenue_bn"], places=2)
        self.assertIn("never in them", PAGE)
        self.assertNotIn("\"te\"", re.sub(r"function teTable[\s\S]*?function renderTaxDetail", "", core_js()))   # Core never reads them

class TestOneSearch(unittest.TestCase):
    """Round 3, step 3: one search across everything (word edges, the registry's synonyms, levers first, each once)."""

    @classmethod
    def setUpClass(cls):
        import levers as LV
        cls.LEVERS = {}
        for r in LV.read():
            cls.LEVERS.setdefault(r["lever_id"], {"area": r["area"], "syn": [x.strip() for x in r["synonyms"].split(";") if x.strip()], "name": r["name"]})

    @staticmethod
    def find(q):
        return node("console.log(JSON.stringify(Core.find(%s)));" % json.dumps(q))

    def test_matches_on_word_edges_not_letters_inside_words(self):
        r = self.find("VAT")
        self.assertEqual([x["id"] for x in r["levers"]], ["VAT"])
        for x in r["programs"] + r["accounts"]:   # no "Innovation", "Private Lands", "Conservation"
            self.assertTrue(re.search(r"\bvat", x["title"].lower() + " " + x["id"].lower() + " " + x["sub"].lower()), x)
        self.assertFalse([x for x in r["accounts"] if "innovation" in x["title"].lower()])
        # a typed word begins a word: "child" finds "children", "ildren" finds nothing
        self.assertTrue(self.find("child")["levers"])
        self.assertEqual(self.find("ildren")["levers"], [])
        # a punctuated word is its words: "value-added" and "value added" are the same search
        self.assertEqual([x["id"] for x in self.find("value-added")["levers"]], [x["id"] for x in self.find("value added")["levers"]])
        self.assertEqual(node("console.log(JSON.stringify([Core.wordRank(['vat'],Core.words('Innovation')),Core.wordRank(['vat'],Core.words('The VAT and its rebate')),Core.wordRank(['sales','tax'],Core.words('sales tax'))]));"), [None, 2, 0])

    def test_the_synonyms_find_their_lever(self):
        for q, lid in (("VAT", "VAT"), ("value-added tax", "VAT"), ("sales tax", "VAT"), ("child tax credit", "CHILD-BENEFIT"),
                       ("CTC", "CHILD-BENEFIT"), ("AFA", "CHILD-BENEFIT"), ("surtax", "SURTAX"), ("millionaire", "SURTAX"), ("food stamps", "SNAP-DEDUCTION")):
            ids = [x["id"] for x in self.find(q)["levers"]]
            self.assertIn(lid, ids, q)
            if q in ("VAT", "value-added tax", "sales tax", "CTC", "AFA", "child tax credit"):
                self.assertEqual(ids[0], lid, q)   # its own synonym puts it first
        # every synonym of every lever finds that lever, one query per synonym
        qs = [(lid, syn) for lid, v in self.LEVERS.items() for syn in v["syn"]]
        got = node("var o=%s.map(function(x){return Core.find(x[1]).levers.map(function(l){return l.id;});});console.log(JSON.stringify(o));" % json.dumps(qs))
        for (lid, syn), ids in zip(qs, got):
            self.assertIn(lid, ids, syn)

    def test_results_are_grouped_levers_programs_accounts(self):
        r = self.find("child")
        self.assertEqual([k for k in r if k in ("levers", "programs", "accounts")], ["levers", "programs", "accounts"])
        self.assertTrue(r["levers"] and r["programs"] and r["accounts"])
        self.assertEqual({x["kind"] for x in r["levers"]}, {"lever"})
        self.assertTrue({x["kind"] for x in r["programs"]} <= {"plan", "plantax", "group", "tax"})
        self.assertEqual({x["kind"] for x in r["accounts"]}, {"account"})
        self.assertLessEqual(len(r["programs"]), 25)
        self.assertLessEqual(len(r["accounts"]), 25)
        self.assertEqual(self.find("")["levers"] + self.find("  ")["programs"] + self.find("!!")["accounts"], [])   # nothing typed, nothing found
        self.assertEqual(self.find("zzzqx"), dict(self.find("zzzqx"), levers=[], programs=[], accounts=[]))

    def test_nothing_is_listed_twice_and_a_lever_is_listed_once(self):
        qs = ["VAT", "tax", "child", "paid leave", "health", "FAM-1E", "Medicare", "education", "SNAP", "defense", "S15", "a"]
        got = node("var o=%s.map(function(q){return Core.find(q);});console.log(JSON.stringify(o));" % json.dumps(qs))
        for q, r in zip(qs, got):
            for key, name in (("levers", "id"), ("programs", None), ("accounts", "id")):
                ks = [x["id"] if name else x["kind"] + ":" + x["id"] for x in r[key]]
                self.assertEqual(len(ks), len(set(ks)), (q, key))
        vat = next(x for x in self.find("VAT")["levers"] if x["id"] == "VAT")
        self.assertGreaterEqual(vat["reaches"], 4)   # S15, S16, S20, S21: four lines, one result
        self.assertEqual(len([x for x in self.find("VAT")["levers"] if x["id"] == "VAT"]), 1)

    def test_presentation_lines_and_timing_rows_sit_behind_their_policy(self):
        S = DATA["search"]
        self.assertEqual(S["fold"]["FAM-1E"], "plan:FAM-1")
        self.assertEqual(S["fold"]["HLT-1E"], "plan:HLT-1")
        self.assertEqual(S["fold"]["LINE-FY2029-LINE-FAM-1E-FISCAL-FY2029-CSV"], "plan:FAM-1")
        self.assertEqual(S["fold"]["LINE-PAID-LEAVE-ACTUAL-CONTRIBUTIONS-AND-BENE"], "lever:PAID-LEAVE")
        self.assertEqual(S["fold"]["LINE-SS-ACTUAL-2031-START-HIGH-BASE-PACKAGE-A"], "lever:T-SOCIAL-SECURITY")
        for q in ("FAM-1E", "child benefit", "paid leave", "actual contributions", "2029"):
            r = self.find(q)
            ids = [x["id"] for x in r["programs"]]
            self.assertNotIn("FAM-1E", ids, q)
            self.assertFalse([i for i in ids if i.startswith("LINE-")], q)
        r = self.find("FAM-1E")
        fam = [x for x in r["programs"] if x["id"] == "FAM-1"]   # the row that matched shows its policy, with the timing row folded in
        self.assertEqual(len(fam), 1)
        self.assertIn("FAM-1E", fam[0]["folded"])
        self.assertIn("PAID-LEAVE", [x["id"] for x in self.find("actual contributions")["levers"]])
        # a presentation line with no bill of its own is left out and counted
        r = self.find("housing extra")
        self.assertEqual((r["programs"], r["hidden"]), ([], 1))

    def test_every_lever_opens_a_line_the_page_has(self):
        S = DATA["search"]
        have = {"plan": {p["id"] for p in DATA["plan_lines"]}, "plantax": {p["id"] for p in DATA["taxes"]["plan"]}, "tax": {t["id"] for t in DATA["taxes"]["lines"]}}
        self.assertEqual({lv["id"] for lv in S["levers"]}, set(self.LEVERS))
        for lv in S["levers"]:
            self.assertTrue(lv["lines"], lv["id"])
            for kind, lid in lv["lines"]:
                self.assertIn(lid, have[kind], (lv["id"], lid))
            self.assertEqual(len(lv["lines"]), len({tuple(x) for x in lv["lines"]}), lv["id"])
        plan = {p["id"] for p in DATA["plan_lines"]}
        for k, v in S["fold"].items():
            kind, tid = v.split(":")
            self.assertTrue(tid in plan if kind == "plan" else tid in {lv["id"] for lv in S["levers"]}, (k, v))

    def test_browse_lists_every_lever_once_under_its_plan_area(self):
        b = node("console.log(JSON.stringify(Core.browse()));")
        areas = [a["area"] for a in b]
        self.assertEqual(len(areas), len(set(areas)))
        self.assertEqual(set(areas), {v["area"] for v in self.LEVERS.values()})
        ids = [l["id"] for a in b for l in a["levers"]]
        self.assertEqual(sorted(ids), sorted(self.LEVERS))
        for a in b:
            for l in a["levers"]:
                self.assertEqual(self.LEVERS[l["id"]]["area"], a["area"])
        order = [a for a in A.SEARCH_AREAS if a in areas]   # the design's order first
        self.assertEqual(areas[:len(order)], order)

    def test_search_changes_no_figure(self):
        o = node("""
var before = JSON.stringify([Core.totals([], []), Core.totals([], []).debt_public, Core.law(), Core.totals([Core.makeRecord('plan','FAM-1',{type:'pct',pct:10,from:2030,values:{}})], [])]);
var qs = ['VAT','sales tax','child','CTC','paid leave','a','tax','health','FAM-1E','defense','S15','x y z','','Pell'];
qs.forEach(function (q) { Core.find(q); }); Core.browse();
var after = JSON.stringify([Core.totals([], []), Core.totals([], []).debt_public, Core.law(), Core.totals([Core.makeRecord('plan','FAM-1',{type:'pct',pct:10,from:2030,values:{}})], [])]);
console.log(JSON.stringify({same: before === after, n: before.length}));""")
        self.assertTrue(o["same"])
        # no edits is still the booked plan, with the search loaded
        t = node("console.log(JSON.stringify(Core.totals([], [])));")
        wfb = A.whole_budget()["booked_plan"]
        for i, y in enumerate(A.YB):
            self.assertAlmostEqual(t["debt_public"][i], wfb[y]["debt_public_bn"], places=2)
        # and the page's search reaches no function that edits: it calls find and browse, then opens a line
        self.assertNotRegex(re.search(r"// One search across everything[\s\S]*?Core\.find = find;[^\n]*", core_js()).group(0), r"makeRecord|S\.records|records\.push")


# ---------------------------------------------------------------- round 3, step 2: the lever card
LV = A._module("sa_levers_test", A.LEVERS_PY)
REG = LV.read(A.LEVERS_CSV)
BOOKED = LV.booked_rows()
I40 = A.YB.index(2040)


def with_lever_copy(src_id, new_id):
    """The page's data with one lever copied under a new ID: it moves the same lines, so two levers share them."""
    d = json.loads(json.dumps(DATA))
    lv = next(l for l in d["levers"]["levers"] if l["id"] == src_id)
    d["levers"]["levers"].append(dict(json.loads(json.dumps(lv)), id=new_id, name=lv["name"] + " (copy)"))
    return d


class TestLeverCard(unittest.TestCase):
    def test_the_page_reads_the_registry(self):
        lv = DATA["levers"]["levers"]
        self.assertEqual(len(lv), LV.LEVER_COUNT)
        self.assertEqual(sum(len(l["params"]) for l in lv), len(REG))
        for l in lv:   # one plain sentence each, and every parameter carries its badge, range and the plan's value
            self.assertTrue(l["sentence"].endswith("."), l["id"])
            for p in l["params"]:
                self.assertIn(p["badge"], LV.BADGES)
                self.assertTrue(p["min"] <= p["plan"] <= p["max"], (l["id"], p["id"]))
        self.assertIn("2.88%", next(l for l in lv if l["id"] == "VAT")["sentence"])   # the sentence is built from the registry's plan value

    def test_every_moved_row_is_the_registrys_booked_row(self):
        """The page's own paths for the rows a lever moves are the registry's booked rows (to the page's $M rounding)."""
        rows = sorted({(m[0], m[1]) for l in DATA["levers"]["levers"] for p in l["params"] for m in p["moves"]})
        o = node("var out={};%s.forEach(function(k){var r=Core.leverRows(k[0],k[1]); out[k.join('|')]=!r?null:r.kind==='out'?r.parts.reduce(function(a,pt){return a.map(function(v,i){return v+pt.path[i];});},pt0()):r.path;});console.log(JSON.stringify(out));function pt0(){var z=[];for(var i=0;i<%d;i++)z.push(0);return z;}" % (json.dumps(rows), len(A.YB)))
        for (rid, side) in rows:
            got = o["%s|%s" % (rid, side)]
            self.assertIsNotNone(got, "%s:%s" % (rid, side))
            want = BOOKED[(rid, side)]
            for i, y in enumerate(A.YB):
                self.assertAlmostEqual(got[i], want[y] * 1000, delta=max(25.0, 0.002 * abs(want[y]) * 1000), msg="%s:%s FY%d" % (rid, side, y))   # a line of many accounts, each rounded to $M

    def test_no_edits_is_the_booked_plan_and_a_lever_at_the_plans_numbers_changes_nothing(self):
        o = node("""
var T0=Core.totals([],[]), out={};
Core.levers().forEach(function(l){ var v={}; l.params.forEach(function(p){v[p.id]=p.plan;});
  var r=Core.makeLever(l.id,v), T=Core.totals([r],[]);
  out[l.id]={values:Object.keys(r.rule.values).length, parts:r.parts.length, rev:!!r.rev, same:JSON.stringify(T)===JSON.stringify(T0), none:JSON.stringify(Core.totals([Core.makeLever(l.id,{})],[]))===JSON.stringify(T0)};});
console.log(JSON.stringify(out));""")
        self.assertEqual(len(o), LV.LEVER_COUNT)
        for lid, x in o.items():
            self.assertEqual((x["values"], x["parts"], x["rev"], x["same"], x["none"]), (0, 0, False, True, True), lid)

    def test_a_lever_set_back_to_the_plans_numbers_leaves_no_change(self):
        o = node("""
var T0=Core.totals([],[]), r=Core.makeLever('VAT',{rate:2.5}), T1=Core.totals([r],[]);
var back=Core.makeLever('VAT',{rate:2.88}), T2=Core.totals([back],[]);
console.log(JSON.stringify({moved:Core.pct(T1,'debt_public',2056)-Core.pct(T0,'debt_public',2056), n:Object.keys(back.rule.values).length, same:JSON.stringify(T2)===JSON.stringify(T0)}));""")
        self.assertGreater(o["moved"], 0.5)   # 2.5% raises FY2056 debt by about 0.9 points (the blunt percent cut of S15 alone gave 1.5)
        self.assertLess(o["moved"], 1.3)
        self.assertEqual((o["n"], o["same"]), (0, True))

    def test_each_live_response_kind_reproduces_its_registry_figure(self):
        """per_unit and scale_booked: one step more of a parameter moves FY2040's deficit by the registry's per-unit figure
        times the step; shift, stretch and a larger step of every parameter equal the registry's reference rule `delta()`
        in every year (the page rounds paths to $M)."""
        kinds = {}
        o = node("""
var out={};
Core.levers().forEach(function(l){ l.params.forEach(function(p){
  var live=Core.leverLive(p), up=p.plan+(p.response==='shift'||p.response==='stretch'?2:3*(p.step||1)); if(up>p.max) up=p.plan-(up-p.plan);
  var one=p.plan+(p.step||1); if(one>p.max) one=p.plan-(p.step||1);
  var a=Core.makeLever(l.id,(function(){var v={};v[p.id]=up;return v;})()), b=Core.makeLever(l.id,(function(){var v={};v[p.id]=one;return v;})());
  var q=function(r){var t=Core.recordTotal(r), v=Core.recordRev(r); return t.map(function(x,i){return (x-v[i])/1000;});};
  out[l.id+'|'+p.id]={live:live, up:up, one:one, d:q(a), d1:q(b)[%d], pu:p.per_unit, step:p.step, resp:p.response};});});
console.log(JSON.stringify(out));""" % I40)
        checked = 0
        for r in REG:
            x = o["%s|%s" % (r["lever_id"], r["param_id"])]
            kinds[r["response"]] = kinds.get(r["response"], 0) + 1
            if not x["live"]:
                continue
            ref = LV.delta(r, x["up"], BOOKED)
            for i, y in enumerate(A.YB):
                self.assertAlmostEqual(x["d"][i], ref[y], delta=max(0.04, 0.002 * abs(ref[y])), msg="%s.%s FY%d" % (r["lever_id"], r["param_id"], y))
            if x["resp"] in ("per_unit", "scale_booked") and x["pu"] is not None:
                step = x["one"] - float(r["plan_value"])
                self.assertAlmostEqual(x["d1"], x["pu"] * step, delta=max(0.01, 0.002 * abs(x["pu"] * step)), msg="%s.%s per unit" % (r["lever_id"], r["param_id"]))
            checked += 1
        self.assertEqual(set(kinds), {"shift", "stretch", "per_unit", "scale_booked", "runs", "threshold"})   # every live kind is in the registry and was run
        self.assertGreater(checked, 170)

    def test_a_threshold_card_moves_its_line_by_the_income_above_it(self):
        """Step 8: the surtax's line, C43's and HS3's are live estimates; the surtax's moves S14 and S23 only (not the stack
        cap's netting); the page's share is the reference's; people's response is a range beside, never in the totals."""
        o = node("""
var lv=Core.lever('SURTAX'), p=lv.params.filter(function(x){return x.id==='line_irs';})[0];
var r=Core.makeLever('SURTAX',{line_irs:2000000}), back=Core.makeLever('SURTAX',{line_irs:200000});
var q=Core.thresholdResponse(p,2000000), q0=Core.thresholdResponse(p,200000), sh=Core.thresholdShare(p,2000000);
var c=Core.lever('C43-BRACKET').params[0], h=Core.lever('HS3-GAINS').params[0];
var z=Core.thresholdResponse(p,2000000,0), q3=Core.thresholdResponse(p,2000000,3), q2=Core.thresholdResponse(p,2000000,2);
console.log(JSON.stringify({live:[Core.leverLive(p),Core.leverLive(c),Core.leverLive(h)], badge:[p.badge,c.badge,h.badge],
  z:z, same3:JSON.stringify(q3)===JSON.stringify(q), q2:q2.adj, rows:r.rows.map(function(x){return x[0];}), n:Object.keys(back.rule.values).length, adj:q.adj, k:q.k, q0:q0, sh:sh[%d],
  text:Core.leverText(r.rule), pts:Core.pct(Core.totals([r],[]),'debt_public',2056)-Core.pct(Core.totals([],[]),'debt_public',2056)}));""" % I40)
        self.assertEqual(o["live"], [True, True, True])
        self.assertEqual(o["badge"], ["live-estimate"] * 3)
        self.assertEqual(o["rows"], ["SETTLEMENT-S14", "SETTLEMENT-S23"])
        self.assertEqual(o["n"], 0)                       # back at the booked line: no edit
        self.assertIsNone(o["q0"])
        self.assertAlmostEqual(o["sh"], LV.threshold_share(next(r for r in REG if r["param_id"] == "line_irs"), 2_000_000)[2040], places=6)
        self.assertGreater(o["pts"], 1.0)                 # raising the line to $2M costs debt
        lo, mid, hi = o["adj"]                            # e 0.12, 0.25, 0.40: more response, less lost
        self.assertTrue(lo > mid > hi, o["adj"])
        # Codex on #695: the range follows the card's points; at zero points there is no surtax, so no response
        self.assertIsNone(o["z"])
        self.assertTrue(o["same3"])
        self.assertTrue(all(abs(a) < abs(b) for a, b in zip(o["q2"], o["adj"])), (o["q2"], o["adj"]))
        self.assertIn("The surtax's line, joint", o["text"])
        # step 7's household line and step 8's IRS line price the same line: setting both is named (page and Python alike)
        o2 = node("""
var both=Core.makeLever('SURTAX',{line_single:150000,line_irs:2000000}), one=Core.makeLever('SURTAX',{line_irs:2000000});
console.log(JSON.stringify({both:Core.leverConflicts([both]), one:Core.leverConflicts([one]), rec:both}));""")
        self.assertEqual(len(o2["both"]), 1)
        self.assertIn("sets both line_single and line_irs", o2["both"][0])
        self.assertEqual(o2["one"], [])
        import scenario_reform as SR
        self.assertEqual(SR.lever_conflicts([o2["rec"]], DATA), o2["both"])
        self.assertIn("$2,000,000", o["text"])

    def test_linked_lines_move_together(self):
        o = node("""
var r=Core.makeLever('VAT',{rate:2.5}), s=Core.makeLever('VAT',{start:2037});
var lines=function(x){var m={};x.parts.forEach(function(p){m[p.line]=1;});x.revparts.forEach(function(p){m[p.rid]=1;});return Object.keys(m).sort();};
console.log(JSON.stringify({rate:lines(r), start:lines(s), rows:r.rows.map(function(x){return x[0]+':'+x[1];}).sort()}));""")
        four = ["SETTLEMENT-S15", "SETTLEMENT-S16", "SETTLEMENT-S20", "SETTLEMENT-S21"]
        self.assertEqual(o["rate"], four)    # the VAT card moves S15, S16, S20 and S21 together
        self.assertEqual(o["start"], four)
        # the rebate's own number moves only the rebate; the surtax lever moves its two lines and S04's netting of it
        o = node("var r=Core.makeLever('VAT',{rebate:100}); var s=Core.makeLever('SURTAX',{points:2}); console.log(JSON.stringify({a:r.rows, b:s.rows.map(function(x){return x[0];})}));")
        self.assertEqual([x[0] for x in o["a"]], ["SETTLEMENT-S16"])
        self.assertEqual(o["b"], ["SETTLEMENT-S14", "SETTLEMENT-S23", "SETTLEMENT-S04-SURTAX-NETTING"])

    def test_the_vat_card_corrects_the_blunt_edit(self):
        """The design's task 3: the VAT at 2.5%. Receipts fall about $34B and the rebate about $9.7B in FY2040 (the design's
        per-point arithmetic), and the price step follows; a percent cut of S15 alone overstates the cost."""
        o = node("""
var r=Core.makeLever('VAT',{rate:2.5}), b=Core.makeRecord('plantax','SETTLEMENT-S15',{type:'pct',pct:-13.2,from:2035,values:{}});
var line=function(rid){var o=0;r.parts.forEach(function(p){if(p.line===rid)o+=p.d[%d];});var v=0;r.revparts.forEach(function(p){if(p.rid===rid)v+=p.d[%d];});return [o,v];};
var T0=Core.totals([],[]), d=function(x){return Core.pct(Core.totals(x,[]),'debt_public',2056)-Core.pct(T0,'debt_public',2056);};
console.log(JSON.stringify({s15:line('SETTLEMENT-S15'),s16:line('SETTLEMENT-S16'),s20:line('SETTLEMENT-S20'),s21:line('SETTLEMENT-S21'),lever:d([r]),blunt:d([b])}));""" % (I40, I40))
        self.assertAlmostEqual(o["s15"][1], -34.3e3, delta=0.2e3)
        self.assertAlmostEqual(o["s16"][0], -9.7e3, delta=0.2e3)
        self.assertLess(o["s20"][0], 0)
        self.assertLess(o["s21"][1], 0)
        self.assertLess(o["lever"], o["blunt"])

    def test_the_child_benefit_amounts_are_priced_by_the_household_run(self):
        """Round 3 step 7: the child benefit's two amounts carry the per-unit figures one household-model run measured
        (household-runs.csv), badged live-estimate; each moves FAM-1's rows by the run's share of them per $1 a month, and
        the two add (each was measured on the whole benefit), so $340 and $400 cost the sum of the two alone."""
        o = node("""
var ps=Core.lever('CHILD-BENEFIT').params, p=ps.filter(function(x){return x.id==='amount_6_17';})[0], q=ps.filter(function(x){return x.id==='amount_under_6';})[0];
var T0=Core.totals([],[]), d40=function(r){var t=Core.recordTotal(r), v=Core.recordRev(r); return (t[%d]-v[%d])/1000;};
var a=Core.makeLever('CHILD-BENEFIT',{amount_6_17:340}), b=Core.makeLever('CHILD-BENEFIT',{amount_under_6:400}), ab=Core.makeLever('CHILD-BENEFIT',{amount_6_17:340,amount_under_6:400});
console.log(JSON.stringify({live:[Core.leverLive(p),Core.leverLive(q)], badge:[p.badge,q.badge], pu:[p.per_unit,q.per_unit], sh:[p.pu_share,q.pu_share], a:d40(a), b:d40(b), ab:d40(ab), lines:ab.rows.map(function(x){return x[0]+':'+x[1];}).sort(),
  back:JSON.stringify(Core.totals([Core.makeLever('CHILD-BENEFIT',{amount_6_17:300,amount_under_6:360})],[]))===JSON.stringify(T0), text:Core.leverText(ab.rule)}));""" % (I40, I40))
        self.assertEqual(o["live"], [True, True])
        self.assertEqual(o["badge"], ["live-estimate", "live-estimate"])
        run = {r["param_id"]: r for r in csv.DictReader(open(os.path.join(A.ROOT, "models", "data", "budget", "scenario-app", "household-runs.csv")))}
        for i, pid in enumerate(("amount_6_17", "amount_under_6")):
            self.assertAlmostEqual(o["sh"][i], float(run[pid]["change_share"]) / float(run[pid]["per"]), places=7)
        self.assertAlmostEqual(o["a"], 40 * o["pu"][0], delta=0.05)          # $40 a month more for each child 6-17
        self.assertAlmostEqual(o["b"], 40 * o["pu"][1], delta=0.05)          # $40 a month more for each child under 6
        self.assertAlmostEqual(o["ab"], o["a"] + o["b"], delta=0.02)         # the two add
        self.assertGreater(o["a"], 25)                                       # about $7.3B per $10 a month in FY2040
        self.assertLess(o["a"], 35)
        self.assertEqual(o["lines"], ["FAM-1:out", "FAM-1:rec", "FAM-1E:out"])  # FAM-1 and its FY2029 start row together
        self.assertTrue(o["back"])
        self.assertIn("A month per child aged 6-17: $340 a month (the plan's $300 a month)", o["text"])

    def test_thresholds_are_priced_at_the_nearest_stored_run(self):
        """Round 3 step 7, part 2: the child benefit's phase-out line, the surtax's line and INC-1's upper tier's pay floor
        are `runs` parameters (badged full-run): the household model was run at a few points (household-runs.csv), and a
        value is priced at the nearest stored point, whose share moves the lever's lines; the change list says so."""
        runs = {}
        for r in csv.DictReader(open(os.path.join(A.ROOT, "models", "data", "budget", "scenario-app", "household-runs.csv"))):
            if r["kind"] == "runs":
                runs.setdefault((r["lever_id"], r["param_id"]), {})[float(r["point"])] = float(r["change_share"])
        self.assertEqual(sorted(runs), [("CHILD-BENEFIT", "phaseout_joint"), ("INC1-UPPER", "pay_floor"), ("SURTAX", "line_single")])
        o = node("""
var d40=function(r,rid){var o=0,v=0;r.parts.forEach(function(p){if(p.line===rid)o+=p.d[%d];});r.revparts.forEach(function(p){if(p.rid===rid)v+=p.d[%d];});return [o,v];};
var b=function(l,rid,side){var rw=Core.leverRows(rid,side);return side==='out'?rw.parts.reduce(function(s,p){return s+p.path[%d];},0):rw.path[%d];};
var p=Core.lever('SURTAX').params.filter(function(x){return x.id==='line_single';})[0];
var s=Core.makeLever('SURTAX',{line_single:190000}), s2=Core.makeLever('SURTAX',{line_single:200000}), k=Core.makeLever('CHILD-BENEFIT',{phaseout_joint:100000}), ka=Core.makeLever('CHILD-BENEFIT',{phaseout_joint:100000,amount_6_17:340}), ka1=Core.makeLever('CHILD-BENEFIT',{amount_6_17:340});
var T0=Core.totals([],[]);
console.log(JSON.stringify({live:Core.leverLive(p), badge:p.badge, run:Core.leverRun(p,190000), tie:Core.leverRun(p,125000), same:JSON.stringify(s.revparts)===JSON.stringify(s2.revparts),
  s14:d40(s,'SETTLEMENT-S14')[1], s14b:b('SURTAX','SETTLEMENT-S14','rec'), lines:s.rows.map(function(x){return x[0];}), k:d40(k,'FAM-1')[0], kb:b('CHILD-BENEFIT','FAM-1','out'),
  add:[d40(ka,'FAM-1')[0], d40(k,'FAM-1')[0]+d40(ka1,'FAM-1')[0]], text:Core.leverText(s.rule), plan:JSON.stringify(Core.totals([Core.makeLever('SURTAX',{line_single:100000})],[]))===JSON.stringify(T0),
  date:p.run_date}));""" % (I40, I40, I40, I40))
        sl = runs[("SURTAX", "line_single")]
        self.assertEqual((o["live"], o["badge"]), (True, "full-run"))
        self.assertEqual(o["run"], {"point": 200000, "share": sl[200000]})          # $190,000 is priced at the $200,000 run
        self.assertEqual(o["tie"]["point"], 100000)                                  # halfway: the point nearer the plan's
        self.assertTrue(o["same"])
        self.assertAlmostEqual(o["s14"], sl[200000] * o["s14b"], delta=1)           # S14's receipts move by the run's share
        self.assertEqual(o["lines"], ["SETTLEMENT-S14", "SETTLEMENT-S23"])           # the stack cap's netting stays as booked
        self.assertLess(o["s14"], 0)
        self.assertAlmostEqual(o["k"], runs[("CHILD-BENEFIT", "phaseout_joint")][100000] * o["kb"], delta=1)
        self.assertLess(o["k"], 0)                                                   # an earlier phase-out costs less
        self.assertAlmostEqual(o["add"][0], o["add"][1], delta=1)                    # with an amount: the two add
        self.assertIn("priced at the nearest stored household-model run, $200,000 of AGI", o["text"])
        self.assertTrue(o["plan"])
        self.assertRegex(o["date"], r"^\d{4}-\d{2}-\d{2}$")
        # a rate scales the threshold-adjusted cost (Codex on #697): INC-1U at 0% costs nothing whatever its pay floor
        o = node("var a=Core.recordTotal(Core.makeLever('INC1-UPPER',{rate:0,pay_floor:40000})), b=Core.recordTotal(Core.makeLever('INC1-UPPER',{rate:0})), c=Core.recordTotal(Core.makeLever('INC1-UPPER',{rate:2.545,pay_floor:40000})), d=Core.recordTotal(Core.makeLever('INC1-UPPER',{pay_floor:40000})), e=Core.recordTotal(Core.makeLever('INC1-UPPER',{rate:2.545})); console.log(JSON.stringify({a:a,b:b,c:c,d:d,e:e}));")
        for x, y in zip(o["a"], o["b"]):
            self.assertAlmostEqual(x, y, delta=1e-6)
        i = A.YB.index(2040)
        booked = o["e"][i] * -2   # half the rate removes half the booked line: the booked line is twice that saving
        self.assertAlmostEqual(o["c"][i], (booked + o["d"][i]) / 2 - booked, delta=2)   # half the rate of the threshold-adjusted cost

    def test_ask_for_a_full_run(self):
        """Round 3 step 7, part 2: the request a saved scenario carries, and the stored result shown beside the page's own
        figures (never added to them), marked as for earlier edits when the edits change. full_run.py writes the result."""
        sys.path.insert(0, HERE)
        import full_run as FR
        o = node("""
var sc={records:[Core.makeLever('INC1-UPPER',{rate:7})],whatifs:[],pkg:null}, rq=Core.fullRunRequest(sc,'2026-12-12T01:00:00Z');
var done={status:'done',key:rq.key,run_date:'2026-12-12',requested_at:rq.requested_at,budget:{model:'MOD-budget',model_version:'0.27.0',debt_2056:98.0,debt_2040:111.0,not_recomputed:[]},
  household:{model:'MOD-household',model_version:'0.19.0',b3:6.4,b3_booked:7.0,f2:287,f2_booked:181,f2_where:'Q4 in FY2030',not_in_household_run:['an account edit']},a2:null,a2_note:'A2 is not in this run.'};
var T0=JSON.stringify(Core.totals(sc.records,[])), v=Core.fullRunView(done,sc), sc2={records:[Core.makeLever('INC1-UPPER',{rate:8})],whatifs:[],pkg:null};
console.log(JSON.stringify({rq:rq, v:v, stale:Core.fullRunView(done,sc2).current, none:Core.fullRunView(null,sc).state, req:Core.fullRunView(rq,sc), same:JSON.stringify(Core.totals(sc.records,[]))===T0}));""")
        self.assertEqual(o["rq"]["status"], "requested")
        self.assertRegex(o["rq"]["key"], r"^[0-9a-f]{8}-\d+$")
        self.assertEqual((o["v"]["state"], o["v"]["current"], o["stale"], o["none"]), ("done", True, False, "none"))
        self.assertEqual((o["req"]["state"], o["req"]["current"]), ("requested", True))
        o2 = node("var a=Core.fullRunKey({records:[Core.makeLever('SURTAX',{line_single:190000})],whatifs:[]}), b=Core.fullRunKey({records:[Core.makeLever('SURTAX',{line_single:200000})],whatifs:[]}); console.log(JSON.stringify(a!==b));")
        self.assertTrue(o2)   # one stored run, two values: different requests (Codex on #697)
        rows = {r[0]: r for r in o["v"]["rows"]}
        self.assertEqual(rows["B3: households losing over 3% (%)"][2:], [6.4, 7.0])
        self.assertEqual(rows["Debt, FY2056 (% of GDP)"][2], 98.0)
        self.assertIsNone(rows["A2: Q1-Q4 workers ahead (%, an estimate)"][2])   # a run without A2 shows a dash
        self.assertTrue(any("an account edit" in n for n in o["v"]["notes"]))
        self.assertTrue(o["same"])
        # full_run.py: which documents it runs, and the shapes ArtifactData lists them in
        docs = [{"id": "a", "records": [], "full_run": {"status": "requested"}}, {"id": "b", "data": {"records": [], "full_run": {"status": "done"}}},
                {"id": "c", "data": {"records": []}}]
        self.assertEqual([i for i, _ in FR.documents(docs)], ["a", "b", "c"])
        self.assertEqual([i for i, _ in FR.documents({"docs": docs})], ["a", "b", "c"])
        self.assertEqual(FR.documents(docs)[1][1]["full_run"]["status"], "done")
        # the page's keyed pieces: a lever on INC-1U becomes the INC1U row on its key; an account edit has no key
        rows_, out = FR.extra_rows(A, DATA, {"records": node("console.log(JSON.stringify([Core.makeLever('INC1-UPPER',{rate:7}), Core.makeRecord('account', %s, {type:'pct',pct:10,from:2030})]));" % json.dumps(DATA["accounts"][0][0])), "whatifs": ["vat"]})
        self.assertEqual([r["base"] for r in rows_.values()], ["INC1U"])
        r = next(iter(rows_.values()))
        self.assertAlmostEqual(sum(r["path"].values()) / 1000, sum(c for _, c in r["parts"]), places=9)
        self.assertEqual(sorted(r["path"]), list(range(2030, 2040)))
        self.assertTrue(any("vat" in x for x in out))

    def test_the_unsettled_and_the_unmodeled_change_nothing(self):
        # a runs and a none response (none are in the registry yet) show their badge and change nothing
        d = json.loads(json.dumps(DATA))
        vat = next(l for l in d["levers"]["levers"] if l["id"] == "VAT")
        for p in vat["params"]:
            p["response"] = "runs" if p["id"] == "rate" else "none"
        o = node("var r=Core.makeLever('VAT',{rate:2.5,rebate:100,start:2037}); console.log(JSON.stringify({n:Object.keys(r.rule.values).length, live:Core.lever('VAT').params.map(Core.leverLive)}));", d)
        self.assertEqual((o["n"], o["live"]), (0, [False, False, False]))
        # the child benefit's start and phase-in are live
        o = node("var r=Core.makeLever('CHILD-BENEFIT',{'FAM-1.start':2032}); console.log(JSON.stringify({n:r.parts.length, v:r.rule.values}));")
        self.assertGreater(o["n"], 0)

    def test_stretch_and_shift_compose_in_a_fixed_order(self):
        o = node("""
var a=Core.makeLever('PAID-LEAVE',{'FAM-3.start':2032}), b=Core.makeLever('PAID-LEAVE',{'FAM-3.start':2032,'FAM-3.ramp':3});
var t=function(r){return Core.recordTotal(r);}, p=Core.pln('LINE-PAID-LEAVE-ACTUAL-CONTRIBUTIONS-AND-BENE'), base=Core.planBase(p);
console.log(JSON.stringify({a:t(a), b:t(b), base:base}));""")
        base = o["base"]
        self.assertEqual(o["a"][1], -base[1])   # FY2030: starting in FY2032 takes away the FY2030 benefits
        self.assertAlmostEqual(o["a"][3], base[1] - base[3], delta=1.0)   # FY2032 pays what FY2030 paid
        self.assertNotEqual(o["a"][3], o["b"][3])   # a longer phase-in is a different path (FY2032: the first year of the later start)

    def test_conflicts_are_named_in_your_changes(self):
        import scenario_reform as SR
        d = with_lever_copy("VAT", "VAT2")
        o = node("""
var sc=function(rs){return {name:'c',records:rs,whatifs:[],pkg:{on:false}};};
var lev=Core.makeLever('VAT',{rate:2.5}), pt=Core.makeRecord('plantax','SETTLEMENT-S15',{type:'pct',pct:-10,from:2030,values:{}}),
    pl=Core.makeRecord('plan','FAM-1',{type:'pct',pct:-10,from:2030,values:{}}), lev2=Core.makeLever('VAT2',{rate:2.0}),
    ch=Core.makeLever('CHILD-BENEFIT',{'FAM-1.start':2032}), pt2=Core.makeRecord('plantax','G11',{type:'pct',pct:10,from:2030,values:{}});
var out={};
out.lever_and_percent=Core.flags(sc([lev,pt]));
out.child_and_plan=Core.flags(sc([ch,pl]));
out.two_levers=Core.flags(sc([lev,lev2]));
out.clean=Core.flags(sc([lev,pt2,pl]));
out.whatif=Core.flags({name:'w',records:[lev],whatifs:['vat'],pkg:{on:false}});
out.json=[Core.exportJSON(sc([lev,pt])),Core.exportJSON(sc([ch,pl])),Core.exportJSON(sc([lev,lev2])),Core.exportJSON(sc([lev,pt2,pl])),Core.exportJSON({name:'w',records:[lev],whatifs:['vat'],pkg:{on:false}})];
console.log(JSON.stringify(out));""", d)
        has = lambda flags, *words: [f for f in flags if f.startswith("Conflict") and all(w in f for w in words)]
        self.assertEqual(len(has(o["lever_and_percent"], "The VAT and its rebate", "plantax:SETTLEMENT-S15", "counted twice")), 1)
        self.assertEqual(len(has(o["child_and_plan"], "The child benefit (FAM-1)", "plan:FAM-1", "counted twice")), 1)
        self.assertEqual(len(has(o["two_levers"], "(copy)", "SETTLEMENT-S15", "SETTLEMENT-S21", "keep one lever per line")), 1)
        self.assertEqual([f for f in o["clean"] if f.startswith("Conflict")], [])   # other lines: no conflict
        self.assertTrue(any("what-if vat both change SETTLEMENT-S15" in f for f in o["whatif"]))
        for fl, js in zip((o["lever_and_percent"], o["child_and_plan"], o["two_levers"], o["clean"], o["whatif"]), o["json"]):
            self.assertEqual(fl, js["flags"])   # the page's flags are the export's
            sc = dict(js, whatifs=js["whatifs"])
            self.assertEqual(SR.flags(sc, d), fl, "scenario_reform.py's flags are the page's")

    def test_the_change_list_reads_a_lever_as_a_plain_sentence(self):
        o = node("""
var r=Core.makeLever('VAT',{rate:2.5,start:2037}), c=Core.makeLever('CHILD-BENEFIT',{'FAM-1.start':2032,'FAM-1.ramp':3}), g=Core.makeLever('SURTAX',{points:4});
console.log(JSON.stringify([Core.leverText(r.rule),Core.leverText(c.rule),Core.leverText(g.rule),Core.leverFmt(9500,'$ a year'),Core.leverFmt(300,'$ a month'),Core.leverFmt(1,'years')]));""")
        self.assertEqual(o[0], "VAT rate: 2.5% (the plan's 2.88%); First year of the VAT (two-year phase-in): FY2037 (the plan's FY2035)")
        plain = {r["param_id"]: r["plain"] for r in REG}
        self.assertEqual(o[1], "%s: FY2032 (the plan's FY2030); %s: 3 years (the plan's 1 year)" % (plain["FAM-1.start"], plain["FAM-1.ramp"]))
        self.assertEqual(o[2], "Surtax points above $100K single, $200K joint: 4 points (the plan's 3.25 points)")   # 3 points before DEC-2026-12-18-02
        self.assertEqual(o[3:], ["$9,500 a year", "$300 a month", "1 year"])

    def test_a_lever_counts_in_the_trust_funds_and_the_categories(self):
        """The Social Security payroll lever is the same change as the tax-line edit by points: the same totals, the same trust
        fund balance, and a response range; the budget by category still adds up with a lever in it."""
        o = node("""
var lev=Core.makeLever('SS-PAYROLL',{rate:13.4}), tax=Core.makeRecord('tax','pay_ss',{type:'ratepts',pct:1,from:2029,values:{}});
var Tl=Core.totals([lev],[]), Tt=Core.totals([tax],[]);
var Q=Core.byCategory([lev,Core.makeLever('VAT',{rate:2.5}),Core.makeLever('CHILD-BENEFIT',{'FAM-1.start':2032})],[],{on:false}), T=Core.totals([lev,Core.makeLever('VAT',{rate:2.5}),Core.makeLever('CHILD-BENEFIT',{'FAM-1.start':2032})],[]);
console.log(JSON.stringify({debt:[Tl.debt_public,Tt.debt_public], rev:[lev.rev,tax.rev], gross:[lev.ssgross,tax.gross], ss:[Core.socialSecurity([lev]).balance, Core.socialSecurity([tax]).balance, Core.socialSecurity([]).balance],
  resp:[Core.response(lev), Core.response(tax)], Q:Q, T:T}));""")
        for a, b in zip(*o["debt"]):
            self.assertAlmostEqual(a, b, delta=0.05)
        for a, b in zip(*o["rev"]):
            self.assertAlmostEqual(a, b, delta=max(0.5, 1e-5 * abs(a)))   # the tax edit's point share is rounded to six places
        for a, b in zip(*o["gross"]):
            self.assertAlmostEqual(a, b, delta=max(0.5, 1e-5 * abs(a)))
        self.assertAlmostEqual(o["ss"][0], o["ss"][1], places=4)
        self.assertGreater(o["ss"][0], o["ss"][2])
        self.assertEqual(o["resp"][0], o["resp"][1])
        Q, T = o["Q"], o["T"]
        cats = ["rev_individual", "rev_payroll", "rev_corporate", "rev_customs", "rev_other", "unpl_rev"]
        for i in range(len(A.YB)):
            c = Q["scen"]
            self.assertAlmostEqual(c["mand"][i] + c["disc"][i] + c["unpl_out"][i], T["primary_spending"][i], delta=0.01)
            self.assertAlmostEqual(sum(c[k][i] for k in cats), T["revenue"][i], delta=0.01)

    def test_a_lever_is_remade_from_its_rule_and_exported(self):
        import scenario_reform as SR
        o = node("""
var r=Core.makeLever('PELL',{maximum:10500,'EDU-5.start':2031}), again=Core.makeRecord('lever','PELL',r.rule);
var sc={name:'L',records:[r],whatifs:[],pkg:{on:false}}, j=Core.exportJSON(sc);
console.log(JSON.stringify({same:JSON.stringify(r)===JSON.stringify(again), rule:r.rule, j:j, rf:Core.reform(sc)}));""")
        self.assertTrue(o["same"])
        self.assertEqual(o["rule"], {"lever": "PELL", "values": {"maximum": 10500, "EDU-5.start": 2031}})
        self.assertEqual(o["j"]["edits"][0]["kind"], "lever")
        py = SR.reform_from_scenario(o["j"], DATA)
        self.assertEqual(py["rows"], o["rf"]["rows"])   # the page and run.py's hand-off agree on a lever
        self.assertEqual(py["scenario"]["flags"], o["rf"]["scenario"]["flags"])

    def test_the_fund_paid_lines_count_in_full_and_say_so(self):
        o = node("var r=Core.makeLever('T-HEALTH',{'HLT-7.start':2032}); console.log(JSON.stringify({fund:r.fund||null, locked:Core.locked(r), n:r.parts.length, fundrev:r.fundrev?r.fundrev.every(function(v){return v===0;}):null}));")
        self.assertEqual(o["fund"], "health fund")
        self.assertIsNone(o["locked"])
        self.assertGreater(o["n"], 0)
        self.assertTrue(o["fundrev"])   # the fund's rate is held, as decided: no response row

    def test_the_card_accepts_the_plans_own_value_and_a_lever_shows_on_its_tax_lines(self):
        # Codex on #689: the number box's step must not be anchored to the minimum (Pell: min 7395, step 50, booked 9500), and
        # a lever's receipts must reach the tax-line views like the totals
        self.assertIn('id: "lv-" + p.id, step: "any"', PAGE)
        self.assertIn('q.rid === (kind === "tax" ? "tax:" + id : id)', PAGE)

    def test_a_start_with_a_later_nominal_year_says_so_on_the_card(self):
        # the reviewer's note on #686: SS-1 and LAB-5 carry a little money a year before their nominal start; the card shows both
        self.assertIn("the bill's nominal start FY", PAGE)
        p = next(p for l in DATA["levers"]["levers"] for p in l["params"] if p["id"] == "SS-1.start")
        self.assertIn("nominal start in provisions.csv is FY2031", p["basis"])

    def test_the_form_under_a_line_says_change_the_money_directly(self):
        self.assertIn("Change the money directly", PAGE)
        self.assertIn("Back to the plan's numbers", PAGE)
        self.assertNotIn("Change this line\"", PAGE)


class TestBalancer(unittest.TestCase):
    """Round 3, step 6: "What else must give?": the size of another lever that holds FY2056 debt at the booked figure
    or under the goal. It solves on the page's own arithmetic, checks itself by running it, stops at a parameter's edge,
    and adds nothing to the scenario."""

    SOLVE = """
var B=Core.balanceDebt([],[],null), vat=Core.makeLever('VAT',{rate:2.5}), recs=[vat], out=[];
Core.balanceOptions(recs).forEach(function(o){ if(o.edited) return;
  var r=Core.balance(recs,[],null,o.lever,o.param,%s), p=Core.lever(o.lever).params.filter(function(q){return q.id===o.param;})[0];
  var vv={}; vv[o.param]=r.value; var ran=Core.balanceDebt([Core.makeLever(o.lever,vv)].concat([vat]),[],null);   // applying the result by hand
  out.push({lever:o.lever,param:o.param,resp:p.response,min:p.min,max:p.max,plan:p.plan,r:r,ran:ran});});
console.log(JSON.stringify({B:B,start:Core.balanceDebt(recs,[],null),out:out}));"""

    def test_every_live_lever_kind_lands_on_the_booked_figure(self):
        o = node(self.SOLVE % "B")
        self.assertGreater(o["start"], o["B"] + 0.5)   # the VAT cut worsens FY2056 debt
        kinds, landed, edged = set(), 0, 0
        for x in o["out"]:
            r = x["r"]
            self.assertTrue(r["ok"], x["lever"])
            kinds.add(x["resp"])
            self.assertAlmostEqual(x["ran"], r["landed"], places=6, msg=x["lever"])   # the page's own number is what applying it gives
            self.assertGreaterEqual(r["value"], x["min"]); self.assertLessEqual(r["value"], x["max"])
            if r.get("edge"):
                edged += 1
                self.assertGreater(r["short"], 0.005, x["lever"])
            else:
                landed += 1
                self.assertAlmostEqual(r["landed"], o["B"], delta=0.005, msg="%s.%s lands on the booked figure" % (x["lever"], x["param"]))
        self.assertEqual(kinds, {"per_unit", "scale_booked"})   # both live kinds that can be sized are run
        self.assertGreaterEqual(landed, 8)
        self.assertGreaterEqual(edged, 1)   # Pell's maximum cannot make up a point: it ends at its floor

    def test_the_goal_aim_lands_just_under_100(self):
        o = node(self.SOLVE.replace("rate:2.5", "rate:0") % "99.9")   # the VAT gone: debt well over the goal
        self.assertGreater(o["start"], 100)
        done = [x for x in o["out"] if not x["r"].get("edge")]
        self.assertGreater(len(done), 3)
        for x in done:
            self.assertAlmostEqual(x["r"]["landed"], 99.9, delta=0.005, msg=x["lever"])
            self.assertLess(x["r"]["landed"], 100)
        for x in o["out"]:
            if x["r"].get("edge"):
                self.assertIn(x["r"]["value"], (x["min"], x["max"]))   # stopped at the edge of its range
                self.assertGreater(x["r"]["landed"], 99.9)

    def test_the_95_aim_lands_on_95(self):
        o = node(self.SOLVE.replace("rate:2.5", "rate:0") % "95")
        done = [x for x in o["out"] if not x["r"].get("edge")]
        self.assertGreaterEqual(len(done), 2)   # since G6's option D (DEC-2026-12-18-01, -02) two levers reach 95% inside their ranges with the VAT gone (three before); since the education booking (stage I step I-4) three levers reach 95% inside their ranges with the VAT gone (four before)
        for x in done:
            self.assertAlmostEqual(x["r"]["landed"], 95, delta=0.005, msg=x["lever"])
        self.assertIn("Reach the 95% target", PAGE)

    def test_a_lever_on_a_line_an_active_what_if_changes_is_blocked(self):
        o = node("""
var out={vat:Core.balanceClash(['vat'],'VAT','rate'), none:Core.balanceClash([],'VAT','rate'), other:Core.balanceClash(['vat'],'PELL','maximum'), all:{}};
Core.balanceOptions([]).forEach(function(x){ var c=Core.balanceClash(['vat','states','rates'],x.lever,x.param); if(c.length) out.all[x.lever+'.'+x.param]=c; });
console.log(JSON.stringify(out));""")
        self.assertEqual((o["vat"], o["none"], o["other"]), (["vat"], [], []))   # the VAT what-if and the VAT card change the same lines
        self.assertIn("VAT.rate", o["all"])
        self.assertIn("the what-if", PAGE)

    def test_a_size_out_of_range_stops_at_the_edge_and_says_how_far_short(self):
        o = node("""
var vat=Core.makeLever('VAT',{rate:0}), B=Core.balanceDebt([],[],null);
var r=Core.balance([vat],[],null,'PELL','maximum',B), p=Core.lever('PELL').params[0], at=Core.balanceDebt([vat,Core.makeLever('PELL',{maximum:p.min})],[],null);
console.log(JSON.stringify({r:r,min:p.min,at:at,B:B}));""")
        r = o["r"]
        self.assertEqual((r["ok"], r["edge"], r["value"]), (True, "min", o["min"]))
        self.assertAlmostEqual(r["landed"], o["at"], places=6)
        self.assertAlmostEqual(r["short"], o["at"] - o["B"], places=6)
        self.assertGreater(r["short"], 1)

    def test_the_solve_is_a_straight_line_in_the_size(self):
        o = node("""
var vat=Core.makeLever('VAT',{rate:2.5}), f=function(v){return Core.balanceDebt([vat,Core.makeLever('SURTAX',{points:v})],[],null);};
console.log(JSON.stringify([f(3.5),f(4),f(4.5),f(5.5)]));""")
        a, b, c, d = o
        self.assertAlmostEqual(b - a, c - b, delta=2e-4)
        self.assertAlmostEqual((d - c) / 1.0, (c - b) / 0.5, delta=2e-4)

    def test_no_edits_is_the_booked_plan_and_nothing_is_booked(self):
        o = node("""
var B=Core.balanceDebt([],[],null), r=Core.balance([],[],null,'SURTAX','points',B), edits=[Core.makeLever('VAT',{rate:2.5})], snap=JSON.stringify(edits), T0=JSON.stringify(Core.totals(edits,[]));
Core.balanceOptions(edits).forEach(function(o){ if(!o.edited) Core.balance(edits,[],null,o.lever,o.param,B); });
console.log(JSON.stringify({r:r,B:B,none:Core.makeLever('SURTAX',{points:r.value}).rule.values,edits:JSON.stringify(edits)===snap,T:JSON.stringify(Core.totals(edits,[]))===T0,n:edits.length,opts:Core.balanceOptions([]).filter(function(x){return x.edited;}).length}));""")
        self.assertEqual((o["r"]["already"], o["r"]["value"], o["none"], o["opts"]), (True, 3.25, {}, 0))   # the surtax at 3.25 points since DEC-2026-12-18-02; at the booked plan nothing must give, and the plan's own size is no edit
        self.assertAlmostEqual(o["B"], 102.63, places=1)   # 102.56 before MOD-energy 0.8.0; 102.38 before MOD-energy 0.7.0; 102.51 before MOD-energy 0.6.0; 102.59 before MOD-energy 0.5.0; 100.94 before option C (MOD-energy 0.4.0: BAAJA in every case, the standard on sales; C3A, CXA, CLI-1); 100.86 before the December 22 climate answers (climate_r1_booking.py); 100.65 before the Corps' expansion, option C (DEC-2026-12-20-02); 100.3 before the NIH, NSF and Corps restores (DEC-2026-12-19-01, -03); 100.2 before GX and C35 were booked on their own annual paths, unchanged at one decimal by the rest of #730's review fixes (DEC-2026-12-18-01, -02: D's pricing, then the estate step's deduction on the gains tax paid); 99.8 before G6's option D and its pay-fors (DEC-2026-12-18-01, -02); 99.1 before the HS3-G6 joint re-estimate (DEC-2026-12-17-04); 99.0 before the fuel-tax steps moved to January 1 (DEC-2026-12-17-03); 99.1 before EDU-10.03's fixed amount (DEC-2026-12-17-01); 96.6 before the education booking (stage I step I-4)
        self.assertEqual((o["edits"], o["T"], o["n"]), (True, True, 1))   # solving adds and changes nothing

    def test_a_lever_with_no_figure_is_refused_and_edited_levers_are_marked(self):
        # step 7 gave the child benefit's amounts a measured per-unit figure, so they are offered and solvable; a lever with
        # no figure (here the VAT's rate made a `runs` parameter in a copy of the data) is refused and not offered
        o = node("""
var r=Core.balance([],[],null,'CHILD-BENEFIT','amount_6_17',90), opts=Core.balanceOptions([Core.makeLever('VAT',{rate:2.5})]);
console.log(JSON.stringify({r:r,vat:opts.filter(function(x){return x.lever==='VAT';}).map(function(x){return x.edited;}),child:opts.filter(function(x){return x.lever==='CHILD-BENEFIT';}).map(function(x){return x.param;}).sort()}));""")
        self.assertTrue(o["r"]["ok"])
        self.assertEqual((o["vat"], o["child"]), ([True, True], ["amount_6_17", "amount_under_6"]))
        d = json.loads(json.dumps(DATA))
        vat = next(l for l in d["levers"]["levers"] if l["id"] == "VAT")
        for p in vat["params"]:
            if p["id"] == "rate":
                p["response"] = "runs"
        o = node("""
var r=Core.balance([],[],null,'VAT','rate',90), opts=Core.balanceOptions([]);
console.log(JSON.stringify({r:r,vat:opts.filter(function(x){return x.lever==='VAT';}).map(function(x){return x.param;})}));""", d)
        self.assertFalse(o["r"]["ok"])
        self.assertNotIn("rate", o["vat"])   # not live: not offered

    def test_the_pages_main_script_parses(self):
        """The Core tests above run only the CORE block; this catches a syntax slip in the page's own script (the balancer's panel)."""
        i = PAGE.index('<script>\n(function () {\n  "use strict";')
        j = PAGE.index("</script>", i)
        r = subprocess.run(["node", "--check", "-"], input=PAGE[i + len("<script>"):j], capture_output=True, text=True, timeout=60)
        self.assertEqual(r.returncode, 0, r.stderr)

    def test_the_page_has_the_balancer(self):
        for s in ('id="balancer"', "What else must give?", "Fill the card", "Accept the higher debt", "Package P4's trims", "Nothing is applied yet"):
            self.assertIn(s, PAGE)
        self.assertEqual(DATA["meta"]["app_version"], A.APP_VERSION)


class TestGoalsAndFifths(unittest.TestCase):
    """Round 3, step 5 (design part 2, screen C): the six goals in one table, badged, and who gains and who pays by income
    fifth in FY2040 from the D3 keys of the lines changed. Display only: no booked figure moves."""

    SCEN = {   # name: JS that makes the records
        "vat": "[Core.makeLever('VAT',{rate:2.5})]",
        "child": "[Core.makeRecord('plan','FAM-1',{from:2030,pct:10})]",
        "leave": "[Core.makeLever('PAID-LEAVE',{'FAM-3.start':2032})]",
        "surtax": "[Core.makeLever('SURTAX',{points:4})]",
        "g1": "[Core.makeRecord('plantax','G1',{from:2030,pct:-20})]",
        "corp": "[Core.makeRecord('tax','corp',{type:'gdppts',pct:0.5,from:2035})]",
        "hlt2": "[Core.makeRecord('plan','HLT-2',{from:2030,pct:-10})]",
        "mixed": "[Core.makeLever('VAT',{rate:2.5}),Core.makeRecord('plan','FAM-1',{from:2030,pct:10})]",
    }

    @classmethod
    def setUpClass(cls):
        js = "var o={};" + "".join("o[%s]=Core.fifths(%s,[]);" % (json.dumps(k), v) for k, v in cls.SCEN.items()) + "console.log(JSON.stringify(o));"
        cls.F = node(js)

    def test_no_edits_are_the_booked_plans_goals_and_fifths(self):
        o = node("console.log(JSON.stringify({g:Core.goals([],[]),f:Core.fifths([],[])}));")
        g = {r["id"]: r for r in o["g"]}
        with open(A.GOALS_CSV) as f:
            booked = {r["goal"]: r for r in __import__("csv").DictReader(f)}
        self.assertEqual(list(g), ["debt_fy2056", "debt_fy2040", "ss75", "a2", "b3", "f2"])
        for k in g:
            self.assertEqual(g[k]["booked"], float(booked[k]["value"]), k)
        # the page's own arithmetic on no edits gives goals.csv's figures to its three decimals
        for k in ("debt_fy2056", "debt_fy2040", "ss75"):
            self.assertAlmostEqual(g[k]["value"], float(booked[k]["value"]), delta=0.0005, msg=k)
            self.assertEqual(g[k]["badge"], "live-exact")
        # FY2056 debt is 100.30% with G6's option D: over the goal by 0.30 point, accepted for now (DEC-2026-12-18-02)
        self.assertFalse(g["debt_fy2056"]["passes"])
        self.assertTrue(g["ss75"]["passes"])
        for k in ("a2", "b3", "f2"):
            self.assertEqual(g[k]["badge"], "full-run")
            self.assertEqual(g[k]["state"], "booked")
            self.assertEqual(g[k]["value"], float(booked[k]["value"]))
        self.assertEqual(o["f"]["q"], [0, 0, 0, 0, 0])
        self.assertEqual(o["f"]["dist"], 0)
        self.assertFalse(o["f"]["any"])

    def test_every_lever_at_the_plans_values_shows_zero(self):
        o = node("var o={};Core.levers().forEach(function(lv){var v={};lv.params.forEach(function(p){v[p.id]=p.plan;});var f=Core.fifths([Core.makeLever(lv.id,v)],[]);o[lv.id]=[f.q,f.any,f.dist];});console.log(JSON.stringify(o));")
        self.assertEqual(len(o), len(DATA["levers"]["levers"]))
        for lid, (q, anyc, dist) in o.items():
            self.assertEqual(q, [0, 0, 0, 0, 0], lid)
            self.assertFalse(anyc, lid)
            self.assertEqual(dist, 0, lid)

    def test_the_fifths_add_up_to_the_change_they_distribute(self):
        hh = DATA["fifths"]["households_m"] * 1e6 / 5
        for k, f in self.F.items():
            self.assertTrue(f["any"], k)
            self.assertAlmostEqual(sum(f["q"]), f["dist"], places=6, msg=k)   # the shares are stored to 8 places
            self.assertAlmostEqual(f["dist"], sum(l["b"] * l["w"] for l in f["lines"]), places=9, msg=k)
            for q in range(5):
                self.assertAlmostEqual(f["per_hh"][q], f["q"][q] * 1e9 / hh, places=6, msg=k)
                self.assertAlmostEqual(f["q"][q], sum(l["q"][q] for l in f["lines"]), places=9, msg=k)
            self.assertEqual(f["none"], [], k)
        # a line D3 keys whole spreads the whole change; HLT-2's two rows (1.28 of benefit, 0.28 of premium) net to one
        for k in ("child", "surtax", "g1", "corp", "hlt2"):
            self.assertAlmostEqual(self.F[k]["dist"], self.F[k]["gain"], places=9, msg=k)

    def test_the_child_benefit_is_spread_on_the_measured_ctc_key(self):
        # FAM-1 +10% from FY2030: households gain 10% of its FY2040 outlays less its receipts, on the household model's
        # measured ctc key (results.json), renormalized
        with open(A.HH_RESULTS) as f:
            s = json.load(f)["provisions"]["keys"]["ctc"]["shares"]
        p = next(p for p in DATA["plan_lines"] if p["id"] == "FAM-1")
        i = A.YB.index(2040)
        gain = 0.1 * (sum(v[i] for _, v in p["parts"]) - p["rec"][i]) / 1000
        f = self.F["child"]
        for q in range(5):
            self.assertAlmostEqual(f["q"][q], gain * s[q] / sum(s), places=2)
        self.assertGreater(f["q"][0], f["q"][3])   # the child benefit reaches the bottom fifths most

    def test_signs_and_keys(self):
        f = self.F["g1"]   # the corporate rate below the plan's: receipts fall, households gain, 25/75 wages and capital
        self.assertTrue(all(x > 0 for x in f["q"]))
        self.assertGreater(f["q"][4], sum(f["q"][:4]))
        self.assertEqual(self.F["surtax"]["lines"][0]["rows"], ["SURg"])   # S14 on the surtax row
        s = self.F["surtax"]   # a fourth point: the top fifth pays nearly all of it
        self.assertLess(s["q"][4], 0)
        self.assertLess(s["q"][4], 10 * min(s["q"][:4]))
        self.assertEqual(self.F["corp"]["lines"][0]["key"], "wages 0.25*x; capital 0.75*x")
        v = self.F["vat"]   # the VAT cut moves the rebate and the price step too: four lines, the rebate and price step losses
        self.assertEqual(sorted(l["label"][:14] for l in v["lines"]), ["Settlement S15", "Settlement S16", "Settlement S20", "Settlement S21"])
        self.assertTrue(any(l["split"] for l in v["lines"]))   # S20 split over its four D3 rows by their amounts

    def test_what_the_year_hides(self):
        # paid leave two years later: the benefits not paid from FY2030 show, besides FY2040's change
        f = self.F["leave"]
        out = next(o for o in f["over"] if o["side"] == "out")
        self.assertEqual(out["from"], 2030)
        self.assertLess(out["b"], 0)
        self.assertLess(out["b"], 10 * out["b40"])   # far more than one year's

    def test_what_the_year_hides_counts_only_what_reaches_households(self):
        # Codex on #692: CLI-1 reaches households 30% (E1h), so its cumulative amounts are 30% of the line's
        o = node("var f=Core.fifths([Core.makeRecord('plan','CLI-1',{from:2030,pct:-10})],[]);console.log(JSON.stringify(f.over));")
        self.assertEqual(len(o), 2)
        for x in o:
            self.assertAlmostEqual(x["w"], 0.3, places=6)
            self.assertAlmostEqual(x["b"], 0.3 * x["line"], places=9)

    def test_the_keys_follow_d3s_reconciliation(self):
        # Codex on #692: PH3 is the household 30% of S17's held credits; the indexed income contribution line is ICH alone
        L = DATA["fifths"]["lines"]
        self.assertEqual(L["SETTLEMENT-S17"]["out"]["rows"], ["PH3"])
        self.assertAlmostEqual(L["SETTLEMENT-S17"]["out"]["w"], 0.3, places=6)
        self.assertEqual(L["LINE-NEW-INDEXED-INCOME-CONTRIBUTIONS"]["rec"]["rows"], ["ICH"])
        self.assertAlmostEqual(L["LINE-NEW-INDEXED-INCOME-CONTRIBUTIONS"]["rec"]["w"], 1.0, places=6)

    def test_payroll_and_excise_changes_are_spread_gross(self):
        # the reviewer on #692: households pay a payroll tax gross, as D3 counts it (the VAT is gross through S15 and S21)
        o = node("var r=Core.makeRecord('tax','pay_ss',{type:'pct',pct:5,from:2030});var f=Core.fifths([r],[]);var i=Core.taxYears().indexOf(2040);console.log(JSON.stringify({f:f,g:r.gross[%d],n:r.rev[%d]}));" % (A.YB.index(2040), A.YB.index(2040)))
        self.assertAlmostEqual(o["f"]["dist"], -o["g"] / 1000, places=6)
        self.assertAlmostEqual(o["n"], 0.75 * o["g"], places=2)
        self.assertEqual(o["f"]["lines"][0]["key"], "wages_cap")
        L = DATA["fifths"]["lines"]["LINE-EDU-REPLACEMENT-NET-OF-EXISTING-LAW-AND-"]["rec"]
        self.assertAlmostEqual(L["w"], 1 / 0.875, places=5)   # the education fund's contribution, grossed up as D3's map does

    def test_every_keyed_line_agrees_with_d3s_own_classification(self):
        # The reviewer and the lead on #692: every page line against models/bookings/household_reconciliation.py's whole
        # classification (D3_GROUPS with their factors, the added rows, leave_split(), CONVENTION, TIMING, PUBLIC, BOUNDED)
        F = DATA["fifths"]
        L, classes = F["lines"], A.reconciliation_classes()
        i40 = A.YB.index(2040)
        page = {p["id"]: p["label"] for p in DATA["plan_lines"]}
        for p in DATA["taxes"]["plan"]:
            page.setdefault(p["id"], p["label"])
        locked = {p["id"] for p in DATA["plan_lines"] if p["locked"]} | {p["id"] for p in DATA["taxes"]["plan"] if p["locked"]}

        def cls(pid):
            n = A.line_class_key(pid, page[pid])
            return next((v for k, v in classes.items() if n == k or (len(k) > 40 and n.startswith(k))), None)
        unclassified = [pid for pid in page if cls(pid) is None]
        self.assertEqual(unclassified, [], "page lines household_reconciliation.py does not classify")
        for pid in page:
            c, kinds = cls(pid), {x[0] for x in cls(pid)}
            sides = L.get(pid, {})
            rows = {r for sd in sides.values() for r in sd["rows"]}
            if kinds & {"D3", "ADDED", "G24"}:
                allowed = {r for x in c for r in x[1]}
                if not sides:   # only HLT-7 (its group has no booked comparison) and lines the page locks may stay unkeyed
                    self.assertTrue(pid in locked or any(x[0] == "D3" and x[2] is None for x in c), pid)
                self.assertTrue(rows <= allowed, "%s: %s not among %s" % (pid, sorted(rows - allowed), sorted(allowed)))
            elif "CONVENTION" in kinds:
                self.assertTrue(sides and all(sd["w"] == 0 for sd in sides.values()), pid)
            else:   # PUBLIC, BOUNDED, TIMING: not keyed, with D3's reason
                self.assertEqual(sides, {}, pid)
                self.assertIn(pid, F["why"])
            for x in c:   # a D3 group's own factor, as a household-gain weight
                if x[0] == "D3" and x[2] not in (None, 1.0) and len(x[1]) == 1:
                    sd = next(v for v in sides.values() if x[1][0] in v["rows"])
                    self.assertAlmostEqual(abs(sd["w"]), abs(x[2]), places=5, msg=pid)
        # the factors the reconciliation applies outside D3_GROUPS: leave_split() and S15 gross (G24_GROUP)
        pl = L["LINE-PAID-LEAVE-ACTUAL-CONTRIBUTIONS-AND-BENE"]
        self.assertAlmostEqual(pl["rec"]["w"], 1 / 0.875, places=5)
        self.assertAlmostEqual(pl["out"]["w"], 1310.7 / 1353.1, places=3)   # benefits without administration, FY2030-39
        self.assertAlmostEqual(L["SETTLEMENT-S15"]["rec"]["w"], 1 / 0.75, places=5)
        self.assertEqual(L["SETTLEMENT-S21"]["rec"]["w"], 0)
        self.assertAlmostEqual(L["SETTLEMENT-S17"]["out"]["w"], 0.3, places=6)
        # the VAT lever moves S15 and S21 together: S15 gross is S15 plus S21 to rounding, so its whole spreads either way
        v = next(l for l in self.F["vat"]["lines"] if l["label"].startswith("Settlement S15"))
        s21 = next(l for l in self.F["vat"]["lines"] if l["label"].startswith("Settlement S21"))
        self.assertAlmostEqual(v["b"] / 0.75, v["b"] + s21["b"], delta=0.05 * abs(v["b"]))

    def test_spending_with_no_household_key_is_not_modeled_and_a2_waits_for_a_full_run(self):
        o = node("var r=[Core.makeRecord('group','TT-DOD-PROC',{type:'pct',pct:-10,from:2030})];var g=Core.goals(r,[]);console.log(JSON.stringify({f:Core.fifths(r,[]),a2:g[3],d:g[0]}));") \
            if any(g["id"] == "TT-DOD-PROC" for g in DATA["groups"]) else None
        if o is None:
            gid = next(g["id"] for g in DATA["groups"] if g["id"].startswith("TT-DOD"))
            o = node("var r=[Core.makeRecord('group','%s',{type:'pct',pct:-10,from:2030})];var g=Core.goals(r,[]);console.log(JSON.stringify({f:Core.fifths(r,[]),a2:g[3],d:g[0]}));" % gid)
        self.assertEqual(o["f"]["q"], [0, 0, 0, 0, 0])
        self.assertEqual(len(o["f"]["none"]), 1)
        self.assertLess(o["f"]["none"][0]["b"], 0)
        self.assertEqual(o["a2"]["badge"], "full-run")
        self.assertEqual(o["a2"]["state"], "full-run")
        self.assertLess(o["d"]["value"], o["d"]["booked"])   # the debt still moves, live
        o2 = node("var g=Core.goals([],['vat']);console.log(JSON.stringify({a2:g[3],f:Core.fifths([],['vat'])}));")
        self.assertEqual(o2["a2"]["state"], "full-run")
        self.assertEqual(o2["f"]["cases"], ["vat"])

    def test_a2_is_an_estimate_where_every_change_has_a_key(self):
        o = node("var r=%s;var g=Core.goals(r,[]);var f=Core.fifths(r,[]);console.log(JSON.stringify({a2:g[3],d:g[0],ph:f.per_hh}));" % self.SCEN["mixed"])
        self.assertEqual(o["a2"]["badge"], "live-estimate")
        self.assertEqual(o["a2"]["state"], "estimate")
        self.assertAlmostEqual(o["a2"]["q14"], sum(o["ph"][:4]) / 4, places=6)
        self.assertEqual(o["a2"]["value"], o["a2"]["booked"])   # the share itself needs the take-home model
        self.assertEqual(o["d"]["badge"], "live-exact")         # the VAT's rate is live-exact, and a plan-line percent is the page's own rule
        o = node("var g=Core.goals(%s,[]);console.log(JSON.stringify(g[0]));" % self.SCEN["leave"])
        self.assertEqual(o["badge"], "live-estimate")           # paid leave's start is a labeled estimate, so the debt it moves is too

    def test_the_fifths_and_goals_read_only(self):
        o = node("var r=%s;var a=JSON.stringify(Core.totals(r,[]));Core.fifths(r,[]);Core.goals(r,[]);console.log(JSON.stringify([a===JSON.stringify(Core.totals(r,[])),JSON.stringify(Core.totals([],[]))===JSON.stringify(Core.totals([],[]))]));" % self.SCEN["mixed"])
        self.assertEqual(o, [True, True])

    def test_every_keyed_line_resolves_and_each_levers_key_is_among_its_lines_rows(self):
        F = DATA["fifths"]
        rows = set(F["rows"])
        for lid, sides in F["lines"].items():
            for side, s in sides.items():
                self.assertTrue(set(s["rows"]) <= rows, lid)
                self.assertAlmostEqual(sum(s["v"]), s["w"], places=6, msg=lid)
        for lv in DATA["levers"]["levers"]:
            for p in lv["params"]:
                want = {k.strip() for k in (p["key"] or "").split(";") if k.strip()}
                have = {r for m in p["moves"] for s in F["lines"].get(m[0], {}).values() for r in s["rows"]}
                self.assertTrue(want <= have, "%s.%s" % (lv["id"], p["id"]))
        # and the build fails on a key that is not there
        saved = dict(A.INCIDENCE_LINES)
        try:
            A.INCIDENCE_LINES["SETTLEMENT-S14"] = {"rec": [["NO-SUCH-ROW", 1]]}
            with self.assertRaises(SystemExit):
                A.page_data()
        finally:
            A.INCIDENCE_LINES.clear()
            A.INCIDENCE_LINES.update(saved)

    def test_the_page_shows_the_goals_and_the_fifths(self):
        self.assertIn('id="goalsBox"', PAGE)
        self.assertIn("renderGoals();", PAGE)
        self.assertIn("Who gains and who pays, FY", PAGE)
        self.assertIn("What one year's dollars hide", PAGE)


if __name__ == "__main__":
    unittest.main()
