"""hs3-g6-heirs-runs.py: household runs for the HS3-G6 memo (hs3-g6-heirs-memo.md), on the booking-3 branch's inputs, by patching D3 rows in place and restoring.

Role: reproduces the memo's household columns. Status: analysis; books nothing (it restores the inputs it patches).
Usage (from the repository root, after a rebuild): python3 dossiers/foundations/fair-financing/notes/hs3-g6-heirs-runs.py CASE_JSON
CASE: {"k": share of G6 and G6D's tax moved to the capital key (heirs below the top fifth pay 0.15*k of it),
       "inc": multiplier on INC1U's household amount (the B3 guard), "defer": [factor by year FY2030-39] or null}
Prints JSON: b3 average, B3 by year, f2 thinnest (and where), A2.
"""
import json, os, re, sys, subprocess, shutil, csv, io
ROOT = os.getcwd()
IR = os.path.join(ROOT, 'models/data/inputs/incidence-rows.csv')
PH = os.path.join(ROOT, 'models/data/inputs/incidence-phase-in.csv')
case = json.loads(sys.argv[1])
orig_ir, orig_ph = open(IR).read(), open(PH).read()
try:
    L = orig_ir.split('\n'); cols = next(csv.reader([L[0]]))
    for i, l in enumerate(L[1:], 1):
        if not l.strip():
            continue
        d = dict(zip(cols, next(csv.reader([l]))))
        if d['id'] in ('G6', 'G6D') and case.get('k') is not None:   # k = 0 too: the whole row on death_gains (Codex review of #730)
            k = case['k']
            m = (sum(case['defer']) / len(case['defer'])) if case.get('defer') else 1.0   # a deferral lowers the window's total
            d['parts'] = ('death_gains' if k == 0 else
                          'death_gains %g*x; capital %g*x' % (1 - k, k * m) if (k < 1 or m != 1) else 'capital')
        elif d['id'] == 'INC1U' and case.get('inc', 1) != 1:
            d['amount'] = repr(float(d['amount']) * case['inc'])
        else:
            continue
        o = io.StringIO(); csv.writer(o, lineterminator='').writerow([d[c] for c in cols]); L[i] = o.getvalue()
    open(IR, 'w').write('\n'.join(L))
    if case.get('defer'):
        # the death-gains rows' year shape: G6's ramp is flat in D3, so a deferral scales its years (normalized to FY2039)
        f = case['defer']
        lines = orig_ph.rstrip('\n').split('\n')
        for rid in ('G6', 'G6D'):
            lines.append('%s,norm,,%s,spousal deferral (memo run)' % (rid, ','.join('%.4f' % (x / f[-1]) for x in f)))
        open(PH, 'w').write('\n'.join(lines) + '\n')
    code = r'''
import importlib.util, json, re, os
def load(n, p):
    s = importlib.util.spec_from_file_location(n, p); m = importlib.util.module_from_spec(s); s.loader.exec_module(m); return m
H = load('H', 'models/bookings/household_distribution.py')
D = H.build(); by = D['by_year']['years']
g = H.goals(D)
V = load('V', 'models/bookings/take_home_views.py')
md = V.markdown(V.build())
a2 = float(re.search(r'Q1-Q4 workers, A2 \(the headline\)\*\* \| \*\*([0-9.]+)%', md).group(1))
print(json.dumps(dict(b3=round(g['b3'], 2), b3_by_year={y: round(by[y]['b3'], 2) for y in H.YEARS},
                      b3_max=round(max(by[y]['b3'] for y in H.YEARS), 2), f2=round(g['f2']), f2_where=g['f2_where'], a2=a2)))
'''
    r = subprocess.run([sys.executable, '-W', 'ignore', '-c', code], capture_output=True, text=True, env=dict(os.environ, BUILD='build'))
    print(r.stdout.strip().splitlines()[-1] if r.returncode == 0 else r.stderr[-1500:])
finally:
    open(IR, 'w').write(orig_ir); open(PH, 'w').write(orig_ph)
