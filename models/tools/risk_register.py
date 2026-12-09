#!/usr/bin/env python3
"""The whole-plan risk register: sizes every risk against the debt goal and writes one page.

Role: stage 3 of Fable review 2b (`dossiers/foundations/notes/fable-2b-design.md`, part 3; `DEC-2026-12-03-06`,
`-12`). Status: current. The register is `dossiers/foundations/risk/risks.csv`: one row a risk, written by hand,
with its backup plan, the backup's standing and where the backup lands. This script adds the sizes and writes
`dossiers/foundations/risk/risk-register.md`. Nobody types a size: each row's `size` cell says how it is computed.

  app:CASE                       the scenario app's what-if case of that name (`models/tools/budget/scenario-app/`),
                                 so the table and the app cannot disagree
  items:S07 or items:S15+S16     the booked settlement lines are lost (`models/data/inputs/settlement-paths.csv`)
  anchors:START;2040=B,2045=B    a cost in $B in the named years, from the source in `size_source`: a constant
                                 share of GDP from START to the first year, a straight line in share between
                                 years, constant after the last
  not_sized                      no size yet; `size_source` names who owns it

The last two kinds are rolled into debt with the rules of thumb the cost line uses
(`models/data/debt-rules-of-thumb.csv`): the cost carries interest at the model's marginal rate, with GDP and
rates unchanged. The page gives no probabilities: the project has no basis for them.

Usage (from the repository root):
  python3 models/tools/risk_register.py --check                 check the register (IDs, columns, links to the dossiers)
  python3 models/tools/risk_register.py --out FILE              write the page (the common rebuild does this)
      [--rules FILE] [--budget FILE] [--audit FILE]             freshly rebuilt inputs, when the rebuild passes them
"""
import argparse
import csv
import importlib.util
import io
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / 'models/tools'))
import goal_cost as G   # noqa: E402

REGISTER = 'dossiers/foundations/risk/risks.csv'
A2_MAP = 'dossiers/foundations/risk/a2-dependencies.csv'
PAGE = 'dossiers/foundations/risk/risk-register.md'
PATHS = 'models/data/inputs/settlement-paths.csv'
APP = ROOT / 'models/tools/budget/scenario-app/build_scenario_app.py'

COLUMNS = ['id', 'risk', 'kind', 'rests_on', 'size', 'size_source', 'households', 'fails_with', 'early_sign', 'backup',
           'standing', 'lands_on', 'app_case', 'home']
KINDS = ('legal', 'revenue yield', 'cost', 'delivery and workers', 'prices and interest', 'behavior',
         'politics (what-if only)')
# How firm the backup is. "in the law" means the plan's own proposed statute does it without a new decision.
STANDINGS = ('in the law', 'decided', 'named only', 'not yet written', 'none')
A2_COLUMNS = ['item', 'decided_by', 'assumes', 'if_it_fails', 'also_holds_up', 'risk']
ID = re.compile(r'^RSK-\d{2}$')
CITED = re.compile(r'\bRSK-\d{2}\b')
# Folders whose files may name RSK ids freely: the register's own folder and the design notes beside it. They are
# skipped, not read, so they are derived from REGISTER rather than spelled out: a spelled-out notes folder would make
# .github/scripts/check_path.py (test 5) treat every design note as read by the full checks.
_RISK_DIR = REGISTER.rsplit('/', 1)[0] + '/'
SKIPPED = (_RISK_DIR, _RISK_DIR[:-len('risk/')] + 'notes/')
YEARS = range(2029, 2057)


def register(text=None):
    return list(csv.DictReader(io.StringIO(text if text is not None else G.read(REGISTER))))


def a2_map(text=None):
    return list(csv.DictReader(io.StringIO(text if text is not None else G.read(A2_MAP))))


def ids(cell):
    return [x for x in (cell or '').split(';') if x]


# ------------------------------------------------------------------------------------------------
# Checks on the hand-written register
# ------------------------------------------------------------------------------------------------
def parse_size(cell):
    """('app', case) | ('items', [ids]) | ('anchors', start, {year: $B}) | ('not_sized',); ValueError if malformed."""
    if cell == 'not_sized':
        return ('not_sized',)
    kind, _, rest = cell.partition(':')
    if kind == 'app' and re.fullmatch(r'[a-z]+', rest):
        return ('app', rest)
    if kind == 'items' and re.fullmatch(r'S\d{2}(\+S\d{2})*', rest):
        return ('items', rest.split('+'))
    if kind == 'anchors':
        start, _, pts = rest.partition(';')
        pairs = {int(k): float(v) for k, v in (p.split('=') for p in pts.split(','))}
        start = int(start)
        if not pairs or list(pairs) != sorted(pairs) or not 2029 <= start <= min(pairs) or max(pairs) > 2056:
            raise ValueError(cell)
        return ('anchors', start, pairs)
    raise ValueError(cell)


def dossier_citations(root=ROOT):
    """{path: {RSK ids}} for every dossier file that cites one, outside the register's own folder and the design notes."""
    out = {}
    for p in sorted((root / 'dossiers').rglob('*.md')):
        rel = p.relative_to(root).as_posix()
        if rel.startswith(SKIPPED):
            continue
        found = set(CITED.findall(p.read_text(encoding='utf-8', errors='replace')))
        if found:
            out[rel] = found
    return out


def check(rows, a2rows, citations=None, root=ROOT, cases=None):
    """Problems as sentences. `citations` is dossier_citations(); `cases` the scenario app's case names, when known."""
    errs = []
    known = [r['id'] for r in rows]
    if rows and list(rows[0]) != COLUMNS:
        errs.append(f'{REGISTER}: the columns must be {", ".join(COLUMNS)}')
        return errs
    if known != [f'RSK-{i:02d}' for i in range(1, len(rows) + 1)]:
        errs.append(f'{REGISTER}: IDs must run RSK-01, RSK-02, ... in order with none repeated or skipped (an ID is '
                    f'never reused: a retired risk keeps its row)')
    by = {r['id']: r for r in rows}
    for r in rows:
        rid = r['id']
        if not ID.match(rid):
            errs.append(f'{rid}: the ID must look like RSK-01')
        for col in ('risk', 'kind', 'rests_on', 'size', 'size_source', 'early_sign', 'backup', 'standing', 'home'):
            if not r[col].strip():
                errs.append(f'{rid}: {col} is empty')
        if r['kind'] not in KINDS:
            errs.append(f'{rid}: kind "{r["kind"]}" is not one of: {"; ".join(KINDS)}')
        if r['standing'] not in STANDINGS:
            errs.append(f'{rid}: standing "{r["standing"]}" is not one of: {"; ".join(STANDINGS)}')
        if r['standing'] != 'none' and not r['lands_on'].strip():
            errs.append(f'{rid}: a backup needs "lands_on": where its cost falls')
        if r['standing'] == 'none' and r['backup'].strip().lower().split(';')[0] != 'none':
            errs.append(f'{rid}: standing is "none" but a backup is written; give the backup its standing')
        try:
            size = parse_size(r['size'])
        except (ValueError, KeyError):
            errs.append(f'{rid}: size "{r["size"]}" is not app:CASE, items:Snn+Snn, anchors:START;YEAR=BN,... or not_sized')
            size = None
        if size and size[0] == 'app':
            if r['app_case'] != size[1]:
                errs.append(f'{rid}: sized from the app\'s case "{size[1]}" but app_case says "{r["app_case"]}"')
            if cases is not None and size[1] not in cases:
                errs.append(f'{rid}: the scenario app has no what-if case "{size[1]}"')
        elif r['app_case'] and cases is not None and r['app_case'] not in cases:
            errs.append(f'{rid}: the scenario app has no what-if case "{r["app_case"]}"')
        for other in ids(r['fails_with']):
            if other not in by:
                errs.append(f'{rid}: fails_with names {other}, which is not in the register')
            elif other == rid:
                errs.append(f'{rid}: fails_with names itself')
            elif rid not in ids(by[other]['fails_with']):
                errs.append(f'{rid}: fails_with names {other}, but {other} does not name {rid} back')
        home = root / r['home']
        if not home.is_file():
            errs.append(f'{rid}: home {r["home"]} is not a file')
    if a2rows and list(a2rows[0]) != A2_COLUMNS:
        errs.append(f'{A2_MAP}: the columns must be {", ".join(A2_COLUMNS)}')
    for a in a2rows:
        for other in ids(a.get('risk')):
            if other not in by:
                errs.append(f'{A2_MAP}: "{a["item"]}" names {other}, which is not in the register')
    # The dossier stays the home of the evidence: an ID written in a dossier must be in the register, and a risk
    # whose home is a dossier's "what would change our minds" section must be marked there.
    for path, found in (citations or {}).items():
        for rid in sorted(found - set(by)):
            errs.append(f'{path}: cites {rid}, which is not in the register')
    for r in rows:
        if Path(r['home']).name.startswith('8-') and r['id'] not in (citations or {}).get(r['home'], set()):
            errs.append(f'{r["id"]}: its home {r["home"]} does not carry the ID; write ({r["id"]}) beside the risk there')
    return errs


# ------------------------------------------------------------------------------------------------
# Sizes
# ------------------------------------------------------------------------------------------------
def roll(path_bn, rules):
    """(FY2040 points, FY2056 points) of debt for a yearly cost path {year: $B}, by the rules of thumb: the path as
    a share of GDP is a sum of steps, each a constant share from its year on, and the roll-forward is linear."""
    by = {int(r['year']): r for r in rules}
    p40 = p56 = prev = 0.0
    for y in YEARS:
        share = 100.0 * path_bn.get(y, 0.0) / float(by[y]['gdp_bn'])        # % of GDP
        step = share - prev
        prev = share
        p56 += step / 0.1 * float(by[y]['fy2056_points_per_0p1pct_gdp_yearly_from'])
        p40 += step / 0.1 * float(by[y]['fy2040_points_per_0p1pct_gdp_yearly_from'])
    return p40, p56


def anchors_path(start, pairs, rules):
    gdp = {int(r['year']): float(r['gdp_bn']) for r in rules}
    yrs = sorted(pairs)
    share = {y: pairs[y] / gdp[y] for y in yrs}
    out = {}
    for y in YEARS:
        if y < start:
            continue
        if y <= yrs[0]:
            s = share[yrs[0]]
        elif y >= yrs[-1]:
            s = share[yrs[-1]]
        else:
            a = max(k for k in yrs if k <= y)
            b = min(k for k in yrs if k > y)
            s = share[a] + (share[b] - share[a]) * (y - a) / (b - a)
        out[y] = s * gdp[y]
    return out


def items_path(names, paths_text):
    """What losing booked settlement lines costs: minus their booked effect on the deficit, year by year."""
    rows = {r['id']: r for r in csv.DictReader(io.StringIO(paths_text))}
    missing = [n for n in names if n not in rows]
    if missing:
        raise SystemExit(f'settlement-paths.csv has no line {", ".join(missing)}')
    return {y: -sum(float(rows[n].get(f'y{y}') or 0.0) for n in names) for y in YEARS}


def app_cases(budget=None, audit=None):
    """{case: {'label', 'cost_2040', 'd40', 'd56'}} from the scenario app's own builder: the case's first-round
    cost in FY2040 ($B: lost receipts plus added outlays plus interest the case adds directly) and the change in
    debt held by the public in FY2040 and FY2056 (points of GDP), on the page's own arithmetic. `budget`: a freshly
    rebuilt whole-federal-budget.csv, read by the app's builder in place of the committed one (Codex on #602: an
    interest shock must see the rebuilt debt stock)."""
    spec = importlib.util.spec_from_file_location('build_scenario_app', APP)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    wfb = mod.whole_budget(budget) if hasattr(mod, 'whole_budget') else None
    data = mod.page_data(budget, audit)
    yb = data['meta']['budget_years']
    i40 = yb.index(2040)
    tot = data['totals']['booked_plan']
    debt = lambda y: 100.0 * tot['debt_public'][yb.index(y)] / tot['gdp'][yb.index(y)]
    out = {}
    for c in data['whatifs']:
        if wfb is not None:
            p = mod.case_path(wfb, c)
            d40, d56 = p[2040]['debt_pct'] - debt(2040), p[2056]['debt_pct'] - debt(2056)
        else:
            d40, d56 = None, c['check']['debt_pct_2056'] - debt(2056)
        out[c['id']] = {'label': c['label'], 'd40': d40, 'd56': d56,
                        'cost_2040': c['out'][i40] - c['rev'][i40] + c.get('int', [0.0] * len(yb))[i40]}
    return out


def sizes(rows, rules, paths_text, cases):
    """{id: {'cost_2040', 'd40', 'd56', 'how'}}; values None where the row is not sized."""
    out = {}
    for r in rows:
        s = parse_size(r['size'])
        if s[0] == 'not_sized':
            out[r['id']] = {'cost_2040': None, 'd40': None, 'd56': None, 'how': 'not sized'}
        elif s[0] == 'app':
            c = cases[s[1]]
            out[r['id']] = {'cost_2040': c['cost_2040'], 'd40': c['d40'], 'd56': c['d56'], 'how': 'the scenario app'}
        else:
            path = items_path(s[1], paths_text) if s[0] == 'items' else anchors_path(s[1], s[2], rules)
            d40, d56 = roll(path, rules)
            out[r['id']] = {'cost_2040': path.get(2040, 0.0), 'd40': d40, 'd56': d56,
                            'how': 'booked lines' if s[0] == 'items' else 'the source\'s figures'}
    return out


def groups(rows):
    """Sets of risks joined by fails_with, each as a sorted list, largest first."""
    by = {r['id']: set(ids(r['fails_with'])) for r in rows}
    seen, out = set(), []
    for rid in by:
        if rid in seen or not by[rid]:
            continue
        comp, todo = set(), [rid]
        while todo:
            x = todo.pop()
            if x not in comp:
                comp.add(x)
                todo += list(by[x] - comp)
        seen |= comp
        out.append(sorted(comp))
    return sorted(out, key=lambda g: (-len(g), g))


# ------------------------------------------------------------------------------------------------
# The page
# ------------------------------------------------------------------------------------------------
def money(v):
    return 'not sized' if v is None else f'{G.signed(v, ",.0f")}'


def dollars(v):
    return f'{"+" if v >= 0 else G.minus("-")}${abs(v):,.0f}B'


def points(v):
    return 'not sized' if v is None else f'{G.signed(v, ".1f")}'


def a2_amounts(note_text):
    """{item label: '+$3,308'} from take-home-views.md's table of A2 items."""
    out = {}
    block = note_text.split('### What each A2 item adds', 1)[-1].split('\n### ', 1)[0]
    for line in block.splitlines():
        c = [x.strip() for x in line.split('|')]
        if len(c) >= 4 and re.fullmatch(r'[+−-]\$[\d,]+', c[2]):
            out[c[1]] = c[2]
    return out


def page(rows, a2rows, sz, now, tests, a2note):
    gap = now['debt_2056'] - G.GOAL
    sized = [r for r in rows if sz[r['id']]['d56'] is not None]
    unsized = [r for r in rows if sz[r['id']]['d56'] is None]
    auto = [r for r in rows if r['standing'] == 'in the law']
    L = []
    w = L.append
    w('# The whole-plan risk register')
    w('')
    w('Role: every risk to the plan in one table, sized against the debt goal, with its backup plan and where the '
      'backup lands (`DEC-2026-12-03-06`, `-12`; design in `dossiers/foundations/notes/fable-2b-design.md`, part 3). '
      'Status: current; generated by `models/tools/risk_register.py` from `risks.csv` and `a2-dependencies.csv` in '
      'this folder. Do not edit this page: edit the register and rebuild. The evidence for each risk stays in its '
      'home file.')
    w('')
    w(f'**The whole federal budget first.** As booked, the overall federal deficit is ${now["deficit_2040"]:,.1f}B '
      f'({now["deficit_pct_2040"]:.2f}% of GDP) in FY2040. Debt held by the public is {now["debt_2040"]:.1f}% of GDP '
      f'in FY2040 and {now["debt_2056"]:.1f}% in FY2056, {abs(gap):.1f} points {"above" if gap >= 0 else "under"} the goal '
      f'of under {G.GOAL:.0f}%. '
      f'Every size below is a change to those figures if the risk happens and nothing replaces what is lost.')
    w('')
    w('## How to read it')
    w('')
    w(f'- **{len(rows)} risks.** {len(sized)} are sized; {len(unsized)} wait on the work named beside them.')
    w(f'- **{len(auto)} of {len(rows)} have a backup that works without a new decision** ("in the law").')
    w('- **Sizes are computed, not typed.** "The scenario app" means the same what-if case as the app, so the two '
      'cannot disagree. The others roll a yearly cost into debt the way the cost line does: interest at the '
      'model\'s marginal rate, with GDP and interest rates unchanged.')
    w('- **Sizes are for one risk at a time** unless a row under "Risks that fail together" says otherwise.')
    w('- **No probabilities.** The project has no basis for them. Rows are ranked by size.')
    w('- **Vintage.** Two rows (marked "stage G step 7 figures" in their source) use the settlement\'s own risk '
      'figures, which predate the December bookings. They are the best published sizes until those risks are re-run. '
      'Part 5 of the settlement gives the general fund\'s gap with each risk; these rows use the change, that gap less '
      'the settlement\'s own gap in the same year, since the settlement\'s own balance is already in the booked debt.')
    w('')
    w('## By size against the debt goal')
    w('')
    w('| ID | Risk | FY2040 cost, $B | FY2040 debt, points | FY2056 debt, points | Sized from | Backup | Standing |')
    w('| --- | --- | ---: | ---: | ---: | --- | --- | --- |')
    for r in sorted(sized, key=lambda r: -sz[r['id']]['d56']) + unsized:
        s = sz[r['id']]
        w(f'| {r["id"]} | {r["risk"]} | {money(s["cost_2040"])} | {points(s["d40"])} | {points(s["d56"])} | '
          f'{s["how"]} | {r["backup"]} | {r["standing"]} |')
    w('')
    w('"FY2040 cost" is the first-round cost that year, before the interest on it. For the interest-rate row it is '
      'the added interest itself.')
    w('')
    w('## By where the backup lands')
    w('')
    w('Several backups draw on the same room. The base rate is also the largest thing workers see in the take-home '
      'test (A2).')
    w('')
    w('A risk with no backup is listed under "nowhere: no backup", with where its cost falls.')
    w('')
    w('| Lands on | Risks | Their FY2056 debt, points, before any backup |')
    w('| --- | --- | --- |')
    lands = {}
    for r in rows:
        no_backup = r['standing'] == 'none' or not r['lands_on'].strip()
        lands.setdefault('nowhere: no backup' if no_backup else r['lands_on'].strip(), []).append(r)
    for place, rs in sorted(lands.items(), key=lambda kv: (-len(kv[1]), kv[0])):
        parts = ', '.join(f'{r["id"]} ({points(sz[r["id"]]["d56"])}'
                          + (f'; cost falls on {r["lands_on"].strip()}'
                             if place == 'nowhere: no backup' and r['lands_on'].strip() else '') + ')'
                          for r in rs)
        tot = [sz[r['id']]['d56'] for r in rs if sz[r['id']]['d56'] is not None]
        w(f'| {place} | {parts} | {points(sum(tot)) + " for the sized rows" if tot else "not sized"} |')
    w('')
    w('## Risks that fail together')
    w('')
    w('Rows that share a cause. The sum is the sized rows added up; it leaves out any interaction between them.')
    w('')
    w('| Group | The risks | FY2056 debt, points | Not yet sized |')
    w('| --- | --- | ---: | --- |')
    name = {r['id']: r['risk'] for r in rows}
    for g in groups(rows):
        tot = [sz[i]['d56'] for i in g if sz[i]['d56'] is not None]
        w(f'| {", ".join(g)} | {"<br>".join(name[i] for i in g)} | {points(sum(tot)) if tot else "not sized"} | '
          f'{", ".join(i for i in g if sz[i]["d56"] is None) or "—"} |')
    w('')
    w('## Each risk in full')
    w('')
    for r in rows:
        s = sz[r['id']]
        w(f'### {r["id"]}. {r["risk"]}')
        w('')
        w(f'- **Kind:** {r["kind"]}.')
        w(f'- **What rests on it:** {r["rests_on"]}.')
        if s['d56'] is None:
            w(f'- **Size:** not sized yet. {r["size_source"]}.')
        else:
            w(f'- **Size on the whole budget:** {dollars(s["cost_2040"])} in FY2040; debt {points(s["d40"])} points in '
              f'FY2040 and {points(s["d56"])} points in FY2056 (to about {now["debt_2056"] + s["d56"]:.1f}% of GDP). '
              f'Source: {r["size_source"]}.')
        w(f'- **For households:** {r["households"] or "not stated"}.')
        w(f'- **Fails together with:** {", ".join(ids(r["fails_with"])) or "none named"}.')
        w(f'- **Early sign:** {r["early_sign"]}.')
        w(f'- **Backup plan:** {r["backup"]}. **Standing:** {r["standing"]}.'
          + ((f' **Cost falls on:** {r["lands_on"]}.' if r['standing'] == 'none' else f' **Lands on:** {r["lands_on"]}.')
             if r['lands_on'].strip() else ''))
        if r['app_case']:
            w(f'- **Scenario-app case:** `{r["app_case"]}`.')
        w(f'- **Home:** `{r["home"]}`.')
        w('')
    w('## What A2 rests on')
    w('')
    w(f'A2 reads {tests["a2"]:.1f}% of workers in the bottom four fifths ahead in FY2040 '
      f'(`dossiers/foundations/fair-financing/notes/take-home-views.md`, which also supplies the averages below). '
      f'Each item, the assumption under it, and the risk in this register that would move it:')
    w('')
    w('| Item | Average, $ a year | Decided by | Rests on the assumption that… | If it fails | Also holds up | Risk |')
    w('| --- | ---: | --- | --- | --- | --- | --- |')
    amounts = a2_amounts(a2note)
    for a in a2rows:
        if a['item'] not in amounts:
            raise SystemExit(f'{A2_MAP}: "{a["item"]}" is not an item in take-home-views.md\'s A2 table; '
                             f'the items there are: {"; ".join(amounts)}')
        w(f'| {a["item"]} | {amounts[a["item"]]} | {a["decided_by"]} | {a["assumes"] or "—"} | {a["if_it_fails"] or "—"} | '
          f'{a["also_holds_up"] or "—"} | {", ".join(ids(a["risk"])) or "—"} |')
    extra = sorted(set(amounts) - {a['item'] for a in a2rows})
    if extra:
        raise SystemExit(f'{A2_MAP}: take-home-views.md has A2 items the map lacks: {"; ".join(extra)}')
    w('')
    w('Three items rest on generous counting, not on a risk: every family claims the child benefit, the minimum '
      'wage costs no jobs, and paid leave is counted at its average value. The estimation-bias audit tests them.')
    w('')
    return '\n'.join(L)


def main():
    ap = argparse.ArgumentParser(description=__doc__.split('\n')[0])
    ap.add_argument('--check', action='store_true', help='check the register and its links to the dossiers')
    ap.add_argument('--out', type=Path, help='write the page here')
    ap.add_argument('--screen-out', type=Path, help='also write the one-screen page for Espen (state_of_plan.py)')
    ap.add_argument('--rules', type=Path, help='a freshly rebuilt debt-rules-of-thumb.csv')
    ap.add_argument('--budget', type=Path, help='a freshly rebuilt whole-federal-budget.csv')
    ap.add_argument('--audit', type=Path, help='a freshly rebuilt recovery-budget-audit.csv (for the app\'s what-if cases)')
    ap.add_argument('--recovery', type=Path, help='a freshly rebuilt recovery-budget.json (for the goal tests)')
    a = ap.parse_args()
    rows, a2rows = register(), a2_map()
    cases = app_cases(a.budget, a.audit) if (a.out or a.screen_out) else None
    errs = check(rows, a2rows, dossier_citations(), cases=set(cases) if cases else None)
    for e in errs:
        print('error:', e)
    if a.check or errs:
        print(f'Risk register: {len(rows)} risks; {len(errs)} problem(s)')
        return 1 if errs else 0
    rules = list(csv.DictReader(io.StringIO(a.rules.read_text(encoding='utf-8') if a.rules else G.read(G.RULES))))
    budget_text = a.budget.read_text(encoding='utf-8') if a.budget else G.read(G.BUDGET)
    now = G.booked(budget_text)
    sz = sizes(rows, rules, G.read(PATHS), cases)
    goal_tests = G.tests(recovery=a.recovery.read_text(encoding='utf-8') if a.recovery else None)
    text = page(rows, a2rows, sz, now, goal_tests, G.read(G.TAKE_HOME))
    if a.screen_out:
        import state_of_plan as S
        a.screen_out.write_text(S.page(now, S.current_law(budget_text), goal_tests, G.account(G.read(G.ACCOUNT)),
                                       rows, sz, rules), encoding='utf-8')
    if a.out:
        a.out.write_text(text, encoding='utf-8')
        print(f'Risk register: {len(rows)} risks, {sum(1 for v in sz.values() if v["d56"] is not None)} sized; page written')
    return 0


if __name__ == '__main__':
    sys.exit(main())
