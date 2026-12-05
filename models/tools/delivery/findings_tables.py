#!/usr/bin/env python3
"""Writes the generated tables of the delivery-capacity findings note from the committed results.

Role: keeps `dossiers/foundations/delivery-capacity/findings.md`'s three tables (the real-resource calendar, the
two readings of the agency hiring test, and the readings behind each verdict) equal to `results.json`. Status: exploratory. Standard library only.

    python3 models/tools/delivery/findings_tables.py            # rewrites the blocks in findings.md
    python3 models/tools/delivery/findings_tables.py --check    # exit 1 if the note is stale
"""
import json, os, sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, '..', '..', '..'))
NOTE = os.path.join(ROOT, 'dossiers', 'foundations', 'delivery-capacity', 'findings.md')
RESULTS = os.path.join(HERE, 'results.json')
MARK = {'calendar': ('<!-- generated:calendar:start -->', '<!-- generated:calendar:end -->'),
        'readings': ('<!-- generated:readings:start -->', '<!-- generated:readings:end -->'),
        'agencies': ('<!-- generated:agencies:start -->', '<!-- generated:agencies:end -->')}
YEARS = [str(y) for y in range(2029, 2041)]


def calendar(r):
    c = r['cases']['central']['groups']
    care = {y: sum(c[g]['years'][y]['demand'] for g in ('home_care', 'early_ed', 'rn', 'physicians')) for y in YEARS}
    build = {y: sum(c[g]['years'][y]['demand'] for g in ('construction', 'electricians', 'line_workers', 'hvac')) for y in YEARS}
    short = r['cases']['central']['total_shortfall_k']
    staff = r['institutions']['hiring']['added_staff_central']
    off = r['institutions']['change_load']['offices']
    st = {y: sum(o['years'][y]['major'] for o in off.values() if o['level'] == 'state') for y in YEARS}
    fed = {y: sum(o['years'][y]['major'] for o in off.values() if o['level'] == 'federal') for y in YEARS}
    hi = {y: len(r['institutions']['change_load']['by_year'][y]['offices_high']) for y in YEARS}
    ws = r['physical_limits']['wind_solar']
    e = r['economy']['cases']['central']['years']
    rows = [('Care and health workers the plan needs (thousands)', lambda y: f"{care[y]:,.0f}"),
            ('Building-trades workers the plan needs (thousands)', lambda y: f"{build[y]:,.0f}"),
            ('Workers short at the central growth ceilings (thousands)', lambda y: f"{short[y]:,.0f}"),
            ('Agency staff added on the plan\'s path, ten agencies (thousands)', lambda y: f"{staff[y] / 1e3:,.0f}"),
            ('Major changes landing on state offices', lambda y: str(st[y])),
            ('Major changes landing on federal offices', lambda y: str(fed[y])),
            ('Kinds of office with three or more major changes', lambda y: str(hi[y])),
            (f"Wind and solar to connect, GW (record {ws['record']:.0f})", lambda y: f"{ws['years'][y]['need']:.0f}" if y in ws['years'] else ''),
            ('New claim on workers and materials (% of potential output)', lambda y: f"{e[y]['real_claim_pct']:.1f}"),
            ('Push on demand (% of potential output)', lambda y: f"{e[y]['demand_push_pct']:.1f}"),
            ('Economy-wide flag', lambda y: e[y]['flag'])]
    out = ['| | ' + ' | '.join(YEARS) + ' |', '| --- |' + ' ---: |' * len(YEARS)]
    out += ['| ' + n + ' | ' + ' | '.join(f(y) for y in YEARS) + ' |' for n, f in rows]
    return '\n'.join(out)


def readings(r):
    out = ['| Line | Reading | Growth needed a year against the most judged feasible (range) | Central, favourable, stress |',
           '| --- | --- | --- | --- |']
    for s in r['initiatives']:
        d = s['delivered_year']
        out.append(f"| {s['id']} ({s['group_name'].lower()}) | {s['status']} | {s['required_pts']['central']:.1f} points against {s['ceiling_pts']['central']:.1f} "
                   f"({s['ceiling_pts']['stress']:.1f} to {s['ceiling_pts']['favourable']:.1f}) | staffed {d['central']}, {d['favourable']}, {d['stress']} |")
    cp = r['care_pool']['cases']['central']
    out.append(f"| Home care, child care and nursing assistants as one pool | over | {cp['required_pts']:.1f} points against {cp['ceiling_pts']:.1f} | |")
    for a in r['institutions']['hiring']['agencies'].values():
        c = a['cases']
        out.append(f"| {a['agency']}: +{c['central']['added']:,.0f} staff by FY{a['due_fy']} | {a['status']} | {c['central']['growth_needed_pct']:.1f}% against {c['central']['record_pct']:.1f}% "
                   f"(best single year {c['favourable']['record_pct']:.1f}%) | reached FY{c['central']['reached_fy']}, {c['favourable']['reached_fy']}, {c['stress']['reached_fy']} |".replace('FYnot', 'not'))
    for v in r['physical_limits'].values():
        if v['status'] == 'not sized':
            out.append(f"| {v['item']} | not sized | lead time: {v['lead_time']} | |")
        else:
            ya = v['years_above_record']
            out.append(f"| {v['item']} | {v['status']} | peak need {v['peak_need']:,.1f} {v['unit']} in {v['peak_year']} against a record of {v['record']:,.1f} ({v['record_year']}) "
                       f"| {'above the record in ' + str(ya[0]) + '-' + str(ya[-1]) if ya else 'never above the record'} |")
    return '\n'.join(out)


def agencies(r):
    """Both readings of each agency's hiring record, side by side (the review of #577)."""
    def reached(x):
        return f"FY{x}" if isinstance(x, int) else x
    out = ['| Agency (staff, September 2026; added by) | Record read as a percentage of its size | Record read as staff added a year | The two readings |',
           '| --- | --- | --- | --- |']
    for a in r['institutions']['hiring']['agencies'].values():
        c = a['cases']['central']
        n = c['by_number']
        out.append(f"| {a['agency']} ({a['base_staff']:,.0f}; +{c['added']:,.0f} by FY{a['due_fy']}) "
                   f"| {a['status']}: needs {c['growth_needed_pct']:.1f}% a year, record {c['record_pct']:.1f}%; reached {reached(c['reached_fy'])} "
                   f"| {a['status_by_number']}: needs {n['needed_a_year']:,.0f} a year, record {n['record_a_year']:,.0f}; reached {reached(n['reached_fy'])} "
                   f"| {a['readings_agree']} |")
    return '\n'.join(out)


def blocks():
    with open(RESULTS, encoding='utf-8') as fh:
        r = json.load(fh)
    return {'calendar': calendar(r), 'readings': readings(r), 'agencies': agencies(r)}


def apply(text):
    for k, body in blocks().items():
        a, b = MARK[k]
        i, j = text.index(a), text.index(b)
        text = text[:i] + a + '\n' + body + '\n' + text[j:]
    return text


if __name__ == '__main__':
    with open(NOTE, encoding='utf-8') as fh:
        s = fh.read()
    new = apply(s)
    if '--check' in sys.argv:
        sys.exit(0 if new == s else 1)
    with open(NOTE, 'w', encoding='utf-8') as fh:
        fh.write(new)
