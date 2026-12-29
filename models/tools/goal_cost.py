#!/usr/bin/env python3
"""The "cost to the goals" line and the debt account's check (Fable review 2b, stage 1).

Role: makes the booking rule of `DEC-2026-12-03-02` run by itself. Every booking that adds net cost names its offset
or carries Espen's OK; this tool writes the one sentence that shows the cost, and checks the table that keeps count.
Status: current. Design: `dossiers/foundations/notes/fable-2b-design.md` part 2; Espen approved it on December 3, 2026
("go with fable's recommendations on all six"). Project arithmetic on exploratory models, not an official score.

Three jobs:
  1. The line for a booking PR: this checkout's booked figures against a base revision (default origin/main).
         python3 models/tools/goal_cost.py [--base REV]
  2. A quick estimate for a decision-sheet option, before anything is built, from the rules of thumb in
     `models/data/debt-rules-of-thumb.csv` (a cost is positive, a saving negative):
         python3 models/tools/goal_cost.py --estimate once:2030:100     # $100B once, in FY2030
         python3 models/tools/goal_cost.py --estimate yearly:2035:0.38  # 0.38% of GDP every year from FY2035
  3. The debt account's check (`models/data/debt-account.csv`), run by the common rebuild through test_goal_cost.py:
         python3 models/tools/goal_cost.py --check
     with the checkpoints (`DEC-2026-12-05-14`): the chosen package's booked FY2040 and FY2050 debt (CHECKPOINTS);
     and the rules of thumb themselves, rebuilt after the common rebuild's fiscal-model step:
         python3 models/tools/goal_cost.py --rules-out build/debt-rules-of-thumb.csv

The measure is debt held by the public as booked: Social Security's surplus is invested in Treasury bonds and lowers
what the government borrows from others (Espen, December 3). The goal is under 100% of GDP in FY2056
(`DEC-2026-12-03-01`).

The debt account's rules (the design's part 2.3, with Espen's answers 1 to 3):
  * one row for every PR that moves booked FY2056 debt (a PR may add one row of each kind: a booking with its
    offset, or with an approval); the last row must equal the booked figures;
  * a `booking` row that adds 0.05 point or more names an offset row by PR number or carries Espen's OK (a DEC- ID);
  * rows already on main are history: they may not change, and a correction is a new row;
  * a `re-estimate` row (an error fixed, a new baseline, a better estimate of something decided) needs neither, but
    stays on the balance, as does a booking Espen OK'd, until an `offset` row pays for it;
  * bookings under 0.05 point need no separate OK, but once those without one sum past 0.25 point the check fails
    until Espen has seen them: an `approval` row, which moves no figure and carries the decision ID, starts the
    count again;
  * an offset pays once: the bookings that name an offset row cannot add up to more than it saved.

The checkpoints (`DEC-2026-12-05-14`; fable-2b-design.md part 2.5): P4's booked FY2040 and FY2050 debt, set when R07-R17
stage 2 closed (batch 11), with the B3 guard's option B booked: 110.38% and 101.71% of GDP (`DEC-2026-12-08-06`; 110.04%
and 100.79% before it). G20 B's path for Congress steers to the same line (memo G20). The line reports them beside
FY2056. While booked debt runs 0.05 point or more above a checkpoint, a new booking row needs Espen's OK (its own
decision ID), even if it names an offset: an offset that lands after the checkpoint year does not bring the path back
to it. Re-estimates and offsets are reported against the checkpoints but not stopped, as the account's rules say.
"""
import argparse
import csv
import io
import json
import re
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
BUDGET = 'models/data/whole-federal-budget.csv'
ACCOUNT = 'models/data/debt-account.csv'
RULES = 'models/data/debt-rules-of-thumb.csv'
GOALS = 'models/data/goals.csv'
RECOVERY = 'models/data/recovery-budget.json'
TAKE_HOME = 'dossiers/foundations/fair-financing/notes/take-home-views.md'
HOUSEHOLDS = 'dossiers/foundations/fair-financing/notes/household-distribution.md'

GOAL = 100.0            # under 100% of GDP in FY2056 (DEC-2026-12-03-01)
SMALL = 0.05            # a booking under this many points of FY2056 debt needs no separate OK
SMALL_SUM = 0.25        # ... until those without one sum past this
TOLERANCE = 0.005       # the last row against the booked figure, points. The test is on the level, not on each
                        # PR's change, so movement with no row can never sum past this, however many PRs it takes.
CHECKPOINTS = ((2040, 112.959), (2050, 106.425))   # % of GDP: the path on MOD-energy 0.8.0 (this booking resets them to it, for Espen to confirm with the PR's label); 112.921 and 106.362 on the path on MOD-energy 0.7.0 (#824; DEC-2026-12-29-07, "labeled 824"); 112.779 and 106.183 on the path on MOD-energy 0.6.0 (#816; DEC-2026-12-29-02, "Labeled, keep goals"); 112.915 and 106.302 on the path with CLI-11 rebooked on memo 11 B (#803; DEC-2026-12-29-01, "Labeled and yes"); 112.919 and 106.306 on the path on MOD-energy 0.5.0 (#798; DEC-2026-12-28-01); 113.001 and 106.385 on the path with option C for the clean standard's payments (DEC-2026-12-24-05: BAAJA in every case, the standard on sales, CLI-1's matching credits; #784 resets them to it, as #734, #738 and #753 did, for Espen to confirm with the PR's label); 112.339 and 105.129 on the path with the December 22 climate answers, booked on Espen's OK (DEC-2026-12-22-15; #753 resets them to it, as DEC-2026-12-20-01 and -21-01 did for #734 and #738, for Espen to confirm with the PR's label); 112.268 and 105.050 on the path with the Corps' expansion, option C (DEC-2026-12-21-01); 112.191 and 104.893 before it, the path with NIH's, NSF's and the Corps' restores booked on Espen's OK (DEC-2026-12-19-01, -03; reset to it as DEC-2026-12-16-02 and -18-01 did, for Espen to confirm with the PR's label); 112.038 and 104.616 before them, the path with G6's option D and its pay-fors booked (DEC-2026-12-18-01, -02: the checkpoints reset to it), with #730's review fixes (the deferral's share rising after FY2040, the portable home cap, the $1M band on the phased-out exemption, the estate step's deduction on the gains tax paid, GX and C35 on their own annual paths); 111.998 and 104.538 before those fixes; 111.265 and 103.549 before it, the path with education booked (#710; DEC-2026-12-16-02, "Yes and yes": the checkpoints reset to it); 110.377 and 101.710 before it, P4 as booked at R07-R17 stage 2's close, with the B3 guard's option B (DEC-2026-12-08-06: "Reset the checkpoints to B's path"); 110.042 and 100.791 before it
CHECKPOINT_DEC = 'DEC-2026-12-05-14'
KINDS = ('opening', 'booking', 're-estimate', 'offset', 'approval')
COLUMNS = ['pr', 'date', 'kind', 'decisions', 'what', 'fy2040_deficit_bn', 'fy2040_debt_pct', 'fy2056_debt_pct',
           'offset', 'espen_ok', 'note']
DEC = re.compile(r'^DEC-\d{4}-\d{2}-\d{2}-\d{2}$')


# ------------------------------------------------------------------------------------------------
# Reading the committed files, here or at a revision
# ------------------------------------------------------------------------------------------------
def read(path, rev=None):
    """The file's text in this checkout, or at `rev`; None when it is not there."""
    if rev is None:
        p = ROOT / path
        return p.read_text(encoding='utf-8') if p.exists() else None
    r = subprocess.run(['git', '-C', str(ROOT), 'show', f'{rev}:{path}'], capture_output=True, text=True)
    return r.stdout if r.returncode == 0 else None


def booked(text):
    """{'deficit_2040', 'deficit_pct_2040', 'debt_2040', 'debt_2050', 'debt_2056'} of the booked plan from
    whole-federal-budget.csv."""
    by = {int(r['year']): r for r in csv.DictReader(io.StringIO(text)) if r['scenario'] == 'booked_plan'}
    return {'deficit_2040': float(by[2040]['deficit_bn']), 'deficit_pct_2040': float(by[2040]['deficit_pct_gdp']),
            'debt_2040': float(by[2040]['debt_public_pct_gdp']), 'debt_2050': float(by[2050]['debt_public_pct_gdp']),
            'debt_2056': float(by[2056]['debt_public_pct_gdp'])}


def f2_worst(cell):
    """The thinnest F2 result in the note's cell: the one amount when the goal is met, the worst of the listed
    losses when it is not ("not met: Q1 in FY2030 (−$1,000); Q4 in FY2035 (−$10)" is −1000)."""
    amounts = [(-1 if sign in '−-' else 1) * int(n.replace(',', '')) for sign, n in re.findall(r'\(([+−-])\$([\d,]+)\)', cell)]
    return min(amounts) if amounts else None


def tests(rev=None, recovery=None):
    """The other goals, read from the generated files: {'ss75', 'a2', 'b3', 'f2'}; a value is None when its
    source does not carry it (test_goal_cost.py fails if that happens on the committed files). `recovery` is the
    text of a freshly rebuilt recovery-budget.json, when the rebuild passes one."""
    out = {'ss75': None, 'a2': None, 'b3': None, 'f2': None}
    t = recovery if recovery is not None else read(RECOVERY, rev)
    if t:
        d = json.loads(t)
        out['ss75'] = d['cases'][d['adoption']['selected_architecture_case']]['summary'].get('ss_actuarial_balance')
    t = read(TAKE_HOME, rev) or ''
    m = re.search(r'^\| \*\*Q1-Q4 workers, A2 \(the headline\)\*\* \| \*\*([\d.]+)%\*\*', t, re.M)
    out['a2'] = float(m.group(1)) if m else None
    t = read(HOUSEHOLDS, rev) or ''
    m = re.search(r'^\| B3 guardrail .*\| \*\*([\d.]+)%\*\*', t, re.M)
    out['b3'] = float(m.group(1)) if m else None
    m = re.search(r'^\| F2 .*\| \*\*((?:met|not met)[^|]*)\*\* \|\s*$', t, re.M)
    out['f2'] = f2_worst(m.group(1)) if m else None
    return out


GOAL_COLUMNS = ['goal', 'value', 'unit', 'passes', 'what', 'source']


def goals_rows(now, t):
    """The goals in one small table (models/data/goals.csv), for the merge gate's headline list: the gate reads
    committed files only, so it cannot run this script. `passes` is filled only where the goal is a pass-or-fail
    test today: B3 passes at 10% or fewer (DEC-2026-12-04-08); A2 is reported as a value."""
    yn = lambda ok: 'yes' if ok else 'no'
    need = {k: v for k, v in t.items() if v is None}
    if need:
        raise SystemExit(f'goals not readable from the generated notes: {", ".join(sorted(need))}')
    return [
        {'goal': 'debt_fy2056', 'value': f'{now["debt_2056"]:.3f}', 'unit': '% of GDP', 'passes': yn(now['debt_2056'] < GOAL),
         'what': 'Debt held by the public in FY2056; the goal is under 100% (DEC-2026-12-03-01)', 'source': BUDGET},
        {'goal': 'debt_fy2040', 'value': f'{now["debt_2040"]:.3f}', 'unit': '% of GDP', 'passes': '',
         'what': 'Debt held by the public in FY2040', 'source': BUDGET},
        {'goal': 'ss75', 'value': f'{t["ss75"]:.3f}', 'unit': '% of taxable payroll', 'passes': yn(t['ss75'] >= 0),
         'what': "Social Security's 75-year actuarial balance; the test is zero or better", 'source': RECOVERY},
        {'goal': 'a2', 'value': f'{t["a2"]:.1f}', 'unit': '% of Q1-Q4 workers', 'passes': '',
         'what': 'A2: workers in the bottom four fifths who come out ahead', 'source': TAKE_HOME},
        {'goal': 'b3', 'value': f'{t["b3"]:.1f}', 'unit': '% of households', 'passes': yn(t['b3'] <= 10),
         'what': 'B3: working-age households without children in Q1-Q4 losing more than 3% of income (DEC-2026-12-04-08)', 'source': HOUSEHOLDS},
        {'goal': 'f2', 'value': f'{t["f2"]:.0f}', 'unit': 'dollars a year', 'passes': yn(t['f2'] >= 0),
         'what': 'F2: the thinnest gain of any fifth below the top in any year from FY2030', 'source': HOUSEHOLDS},
    ]


def goals_text(rows):
    buf = io.StringIO()
    w = csv.DictWriter(buf, GOAL_COLUMNS, lineterminator='\n')
    w.writeheader()
    w.writerows(rows)
    return buf.getvalue()


# ------------------------------------------------------------------------------------------------
# The debt account
# ------------------------------------------------------------------------------------------------
def account(text):
    rows = list(csv.DictReader(io.StringIO(text)))
    for r in rows:
        for k in ('fy2040_deficit_bn', 'fy2040_debt_pct', 'fy2056_debt_pct'):
            r[k] = float(r[k])
    return rows


def changes(rows):
    """[(row, change in FY2056 debt, points)] for every row after the opening one, at the file's three decimals
    (so a change of exactly 0.05 is 0.05, not a binary float just under it)."""
    return [(r, round(r['fy2056_debt_pct'] - p['fy2056_debt_pct'], 3)) for p, r in zip(rows, rows[1:])]


def balance(rows):
    """Points of FY2056 debt still to be offset: everything added since the opening figure, less offsets."""
    return round(rows[-1]['fy2056_debt_pct'] - rows[0]['fy2056_debt_pct'], 3)


def offsets_named(r, rows):
    """The offset rows a booking row names in its `offset` cell: PR numbers that have a row of kind "offset". A PR
    may carry a booking and its offset as two rows, so a booking may name its own PR number."""
    offsets = {x['pr'] for x in rows if x['kind'] == 'offset'}
    return [ref for ref in re.findall(r'#\d+', r['offset']) if ref in offsets]


def check_account(rows, now, decisions=None, base_rows=None):
    """Problems with the debt account against the booked figures `now`; an empty list passes.
    `decisions` is the set of DEC- IDs in the log, when the caller has it. `base_rows` is the account as it stands on
    main, when the caller has it: those rows are history and may not change."""
    errs = []
    if not rows or rows[0]['kind'] != 'opening':
        return ['the first row must be the opening figure (kind "opening")']
    for i, b in enumerate(base_rows or []):
        if i >= len(rows) or any(rows[i][k] != b[k] for k in COLUMNS if k not in ('what', 'note')):
            errs.append(f'row {i + 1} ({b["pr"]}) is already on main and may not be changed or removed: '
                        f'a correction is a new row of kind re-estimate')
    seen, seen_kind = set(), set()
    for i, r in enumerate(rows):
        where = f'row {i + 1} ({r["pr"]})'
        if r['kind'] not in KINDS or (i and r['kind'] == 'opening'):
            errs.append(f'{where}: kind "{r["kind"]}" is not one of booking, re-estimate, offset, approval')
        if not re.match(r'^#\d+$', r['pr']) or (r['pr'], r['kind']) in seen_kind:
            errs.append(f'{where}: pr must be a PR number like #562, with one row of each kind at most')
        seen_kind.add((r['pr'], r['kind']))
        seen.add(r['pr'])
        if i and r['date'] < rows[i - 1]['date']:
            errs.append(f'{where}: rows run oldest first')
        for d in filter(None, r['decisions'].split(';') + [r['espen_ok']]):
            if not DEC.match(d) or (decisions is not None and d not in decisions):
                errs.append(f'{where}: {d} is not a decision in charter/decisions.md')
    small = 0.0
    room = {r['pr']: round(-ch, 3) for r, ch in changes(rows) if r['kind'] == 'offset'}   # what each offset still covers
    for r, ch in changes(rows):
        where = f'{r["pr"]}'
        cell = r['offset'].strip()
        if r['kind'] == 'booking':
            named = offsets_named(r, rows)
            if cell and cell.lower() != 'none' and not named:
                errs.append(f'{where}: its offset cell reads "{cell}", which names no offset row: write the PR number '
                            f'of a row of kind offset, or "none"')
            left = max(ch, 0.0)             # an offset pays once: each booking draws down the offsets it names
            for ref in named:
                used = min(left, max(room.get(ref, 0.0), 0.0))
                room[ref] = round(room[ref] - used, 3)
                left = round(left - used, 3)
            if left > 0 and not r['espen_ok']:      # Espen's OK covers whatever the named offsets do not
                if left >= SMALL:
                    short = (f'the offset rows it names ({", ".join(named)}) cover all but {left:.2f} points of its '
                             f'{ch:+.2f} (an offset pays for a cost once), and it has no OK from Espen' if named else
                             f'adds {left:+.2f} points of FY2056 debt with no offset named and no OK from Espen')
                    errs.append(f'{where}: {short} (DEC-2026-12-03-02): name an offset row that covers it, or record '
                                f'the decision ID of Espen\'s OK')
                else:
                    small += left
        if r['kind'] == 'offset':
            if ch >= 0:
                errs.append(f'{where}: an offset row must lower FY2056 debt (it changes it by {ch:+.2f})')
            for ref in re.findall(r'#\d+', cell):
                if not any(x['pr'] == ref and x['kind'] != 'offset' for x in rows):
                    errs.append(f'{where}: it says it pays for {ref}, which has no row of its own')
        if r['kind'] == 'approval':         # Espen has seen the small bookings so far: the count starts again
            if ch != 0 or not r['espen_ok']:
                errs.append(f'{where}: an approval row moves no figure and carries the decision ID of Espen\'s OK')
            else:
                small = 0.0
        small = round(small, 3)     # at the file's precision: 25 bookings of 0.01 are 0.25, not a float just past it
    if small > SMALL_SUM:           # judged on the account as it ends, so the PR that crosses the line can carry the approval
        errs.append(f'small bookings since the last approval sum to {small:.2f} points, past {SMALL_SUM}: bring them to '
                    f'Espen as one item and add a row of kind approval with the decision ID')
    last = rows[-1]
    for label, k, v, tol in (('FY2056 debt', 'fy2056_debt_pct', now['debt_2056'], TOLERANCE),
                             ('FY2040 debt', 'fy2040_debt_pct', now['debt_2040'], TOLERANCE),
                             ('the FY2040 deficit', 'fy2040_deficit_bn', now['deficit_2040'], 0.1)):
        if abs(last[k] - v) > tol:
            errs.append(f'booked {label} is {v:.3f} but the debt account\'s last row ({last["pr"]}) says {last[k]:.3f}: '
                        f'a PR that moves the booked debt adds its row to {ACCOUNT} '
                        f'(python3 models/tools/goal_cost.py prints the figures)')
    return errs


def checkpoints(now):
    """[(year, checkpoint, booked, points above it)] for the checkpoint years `now` carries."""
    return [(y, cp, now[f'debt_{y}'], round(now[f'debt_{y}'] - cp, 3)) for y, cp in CHECKPOINTS if f'debt_{y}' in now]


def check_checkpoints(rows, now, base_rows=None):
    """Problems with the checkpoints; an empty list passes. While booked debt runs SMALL or more above a checkpoint,
    every new booking row (one not on main; when main's account is not to hand, every row of the last row's PR, so a
    booking that sits before its PR's offset row is still checked) needs Espen's OK."""
    above = [(y, cp, v, d) for y, cp, v, d in checkpoints(now) if d >= SMALL]
    if not above or not rows:
        return []
    had = {(x['pr'], x['kind']) for x in base_rows} if base_rows is not None else None
    if had is not None:
        new = [r for r in rows if (r['pr'], r['kind']) not in had]
    else:
        new = [r for r in rows if r['pr'] == rows[-1]['pr']]
    where = '; '.join(f'FY{y} {v:.2f}%, {d:.2f} points above its checkpoint of {cp:.2f}%' for y, cp, v, d in above)
    return [f'{r["pr"]}: a booking while booked debt runs above the checkpoints ({where}; {CHECKPOINT_DEC}) needs '
            f'Espen\'s OK: record the decision ID in its espen_ok cell'
            for r in new if r['kind'] == 'booking' and not r['espen_ok']]


def checkpoints_text(now):
    """'FY2040 110.38% (booked 110.38%), FY2050 101.71% (booked 101.71%)', or '' when `now` carries neither year."""
    return ', '.join(f'FY{y} {cp:.2f}% (booked {v:.2f}%' + (f', {signed(d, ".2f")} points)' if abs(d) >= 0.005 else ')')
                     for y, cp, v, d in checkpoints(now))


def account_on_main():
    """The debt account where this branch left main (the merge base with origin/main; in CI, main itself), or None
    when that cannot be read: a clone without origin/main, or a main from before the account existed."""
    r = subprocess.run(['git', '-C', str(ROOT), 'merge-base', 'origin/main', 'HEAD'], capture_output=True, text=True)
    if r.returncode != 0 or not r.stdout.strip():
        return None
    t = read(ACCOUNT, r.stdout.strip())
    return account(t) if t else None


def decision_ids():
    t = read('charter/decisions.md') or ''
    return set(re.findall(r'^\| (DEC-\d{4}-\d{2}-\d{2}-\d{2}) \|', t, re.M))


# ------------------------------------------------------------------------------------------------
# The line
# ------------------------------------------------------------------------------------------------
def minus(s):
    return s.replace('-', '−')


def signed(v, fmt):
    return minus(('+' if v >= 0 else '') + format(v, fmt))


def money(v, fmt):
    """A signed dollar amount: +$11.6, −$570."""
    return ('+' if v >= 0 else '−') + '$' + format(abs(v), fmt)


def moved(a, b, fmt, unit=''):
    if a is None or b is None:
        return 'not read'
    if format(a, fmt) == format(b, fmt):
        return f'{minus(format(b, fmt))}{unit} (no change)'
    return f'{minus(format(a, fmt))}{unit} → {minus(format(b, fmt))}{unit}'


def line(base, head, base_tests, head_tests, rows, base_rows, base_name):
    """The sentence a booking PR carries. `rows` is this checkout's debt account, `base_rows` the base's."""
    d56 = head['debt_2056'] - base['debt_2056']
    d40 = head['debt_2040'] - base['debt_2040']
    dd = head['deficit_2040'] - base['deficit_2040']
    parts = [f'**Cost to the goals** (against {base_name}):']
    if abs(d56) < 0.0005 and abs(d40) < 0.0005 and abs(dd) < 0.05:
        parts.append(f'none. FY2056 debt stays {head["debt_2056"]:.2f}% of GDP; '
                     f'gap to under {GOAL:.0f}%: {head["debt_2056"] - GOAL:.1f} points.')
    else:
        parts.append(f'FY2040 deficit {money(dd, ",.1f")}B, to ${head["deficit_2040"]:,.1f}B '
                     f'({base["deficit_pct_2040"]:.2f}% → {head["deficit_pct_2040"]:.2f}% of GDP).')
        parts.append(f'FY2056 debt {signed(d56, ".2f")} points ({base["debt_2056"]:.2f}% → {head["debt_2056"]:.2f}%); '
                     f'gap to under {GOAL:.0f}%: {head["debt_2056"] - GOAL:.1f} points.')
        if abs(d40) >= 0.0005:
            parts.append(f'FY2040 debt {signed(d40, ".2f")} points ({base["debt_2040"]:.2f}% → {head["debt_2040"]:.2f}%).')
        if d56 <= 0.0005 and d40 >= 0.005:
            parts.append('FY2056 debt is no higher but the FY2040 peak is, so this is not a full offset.')
    if rows:
        b0 = balance(base_rows) if base_rows is not None else None
        b1 = balance(rows)
        parts.append('Debt account: ' + (f'{b1:.2f} points to offset (no change).' if b0 is not None and abs(b0 - b1) < 0.005
                                         else f'{b0:.2f} → {b1:.2f} points to offset.' if b0 is not None
                                         else f'{b1:.2f} points to offset.'))
        if base_rows is None:
            parts.append('The debt account starts in this PR.')
        had = {x['pr'] for x in base_rows} if base_rows is not None else {r['pr'] for r in rows}
        new = [(r, ch) for r, ch in changes(rows) if r['pr'] not in had]
        for r, ch in new:
            if r['kind'] == 'booking' and ch > 0:
                named = offsets_named(r, rows)
                parts.append(f'**Offset: {", ".join(named)}.**' if named else
                             f'**Offset: none named; Espen\'s OK is {r["espen_ok"]}.**' if r['espen_ok'] else
                             '**Offset: none named; under the small-change line.**' if ch < SMALL else
                             '**Offset: none named; needs Espen\'s OK.**')
            elif r['kind'] == 're-estimate':
                parts.append('A re-estimate: it goes on the balance and needs no offset of its own.')
        if abs(d56) >= 0.0005 and not new and base_rows is not None:
            parts.append(f'**No row in the debt account yet: add one to {ACCOUNT}.**')
    if checkpoints_text(head):
        parts.append(f'Checkpoints ({CHECKPOINT_DEC}): {checkpoints_text(head)}.')
    s = head_tests.get('ss75')
    parts.append('75-year test: ' + ('not read.' if s is None else
                                     f'{"passes" if s >= 0 else "fails"} ({signed(s, ".2f")}% of taxable payroll).'))
    f0, f1 = base_tests.get('f2'), head_tests.get('f2')
    f2 = ('not read' if f1 is None else
          f'thinnest {money(f1, ",.0f")}'
          + (' (no change)' if f0 == f1 else f' (was {money(f0, ",.0f")})' if f0 is not None else ''))
    parts.append(f'Household tests: A2 {moved(base_tests.get("a2"), head_tests.get("a2"), ".1f", "%")}, '
                 f'B3 {moved(base_tests.get("b3"), head_tests.get("b3"), ".1f", "%")}, F2 {f2}.')
    return ' '.join(parts)


# ------------------------------------------------------------------------------------------------
# Rules of thumb: what a cost adds to FY2056 debt, from the booked path
# ------------------------------------------------------------------------------------------------
RULE_COLUMNS = ['year', 'gdp_bn', 'fy2056_points_per_100bn_once', 'fy2040_points_per_100bn_once',
                'fy2056_points_per_0p1pct_gdp_yearly_from', 'fy2040_points_per_0p1pct_gdp_yearly_from']


def rules_of_thumb():
    """Rows for debt-rules-of-thumb.csv, from fiscal_path.py's own roll-forward of the booked path: an extra cost
    carries interest at the model's marginal rate, with GDP and rates unchanged (the conventional score). Needs the
    common rebuild's build/ folder."""
    sys.path.insert(0, str(ROOT / 'models/tools'))
    import fiscal_path as FP
    bk = FP.Booked()
    base = FP.simulate(bk)
    out = []
    for y in range(2029, 2057):
        once = FP.simulate(bk, {y: -100.0})
        yearly = FP.simulate(bk, {t: -0.001 * bk.gdp[t] for t in FP.YEARS if t >= y})
        d = lambda s, t: s[t]['debt_gdp'] - base[t]['debt_gdp']
        out.append({'year': y, 'gdp_bn': f'{bk.gdp[y]:.1f}',
                    'fy2056_points_per_100bn_once': f'{d(once, 2056):.4f}',
                    'fy2040_points_per_100bn_once': f'{d(once, 2040):.4f}' if y <= 2040 else '0.0000',
                    'fy2056_points_per_0p1pct_gdp_yearly_from': f'{d(yearly, 2056):.4f}',
                    'fy2040_points_per_0p1pct_gdp_yearly_from': f'{d(yearly, 2040):.4f}' if y <= 2040 else '0.0000'})
    return out


def rules_text(rows):
    buf = io.StringIO()
    w = csv.DictWriter(buf, RULE_COLUMNS, lineterminator='\n')
    w.writeheader()
    w.writerows(rows)
    return buf.getvalue()


def estimate(specs, rules):
    """(FY2056 points, FY2040 points, description) for a list of 'once:YEAR:$B' and 'yearly:YEAR:% of GDP' items."""
    by = {int(r['year']): r for r in rules}
    p56 = p40 = 0.0
    said = []
    for spec in specs:
        try:
            kind, year, amount = spec.split(':')
            year, amount = int(year), float(amount)
            r = by[year]
        except (ValueError, KeyError):
            raise SystemExit(f'--estimate {spec}: write once:YEAR:BILLIONS or yearly:YEAR:PERCENT_OF_GDP, FY2029 to FY2056')
        if kind == 'once':
            p56 += amount / 100 * float(r['fy2056_points_per_100bn_once'])
            p40 += amount / 100 * float(r['fy2040_points_per_100bn_once'])
            said.append(f'${abs(amount):,.0f}B {"cost" if amount >= 0 else "saving"} once in FY{year}')
        elif kind == 'yearly':
            p56 += amount / 0.1 * float(r['fy2056_points_per_0p1pct_gdp_yearly_from'])
            p40 += amount / 0.1 * float(r['fy2040_points_per_0p1pct_gdp_yearly_from'])
            said.append(f'{abs(amount):g}% of GDP {"cost" if amount >= 0 else "saving"} every year from FY{year} '
                        f'(about ${abs(amount) / 100 * float(r["gdp_bn"]):,.0f}B that year)')
        else:
            raise SystemExit(f'--estimate {spec}: the kind is once or yearly')
    return p56, p40, '; '.join(said)


def estimate_line(specs, rules, now):
    p56, p40, said = estimate(specs, rules)
    after = now['debt_2056'] + p56
    return (f'**Cost to the goals** (quick estimate, not a model run): {said}. About {signed(p56, ".1f")} points of '
            f'FY2056 debt ({now["debt_2056"]:.1f}% → about {after:.1f}%); gap to under {GOAL:.0f}%: about '
            f'{after - GOAL:.1f} points. FY2040 debt about {signed(p40, ".1f")} points. Household tests: not estimated here.')


def main():
    ap = argparse.ArgumentParser(description=__doc__.split('\n')[0])
    ap.add_argument('--base', default='origin/main', help='the revision to compare with (default origin/main)')
    ap.add_argument('--estimate', action='append', metavar='KIND:YEAR:AMOUNT',
                    help='once:YEAR:BILLIONS or yearly:YEAR:PERCENT_OF_GDP; a saving is negative; may repeat')
    ap.add_argument('--check', action='store_true', help='check the debt account against the booked figures')
    ap.add_argument('--rules-out', type=Path, help='write the rules of thumb here (after the common rebuild)')
    ap.add_argument('--budget', type=Path, help='with --check: a freshly rebuilt whole-federal-budget.csv to check '
                    'against, so a booking and its row can be regenerated in one run (run-all.sh passes its build copy)')
    ap.add_argument('--goals-out', type=Path, help='write the goals table here (the merge gate reads the committed copy)')
    ap.add_argument('--recovery', type=Path, help='with --goals-out: a freshly rebuilt recovery-budget.json')
    a = ap.parse_args()
    if a.rules_out:
        a.rules_out.write_text(rules_text(rules_of_thumb()), encoding='utf-8')
        return 0
    now = booked(a.budget.read_text(encoding='utf-8') if a.budget else read(BUDGET))
    if a.goals_out:
        rec = a.recovery.read_text(encoding='utf-8') if a.recovery else None
        a.goals_out.write_text(goals_text(goals_rows(now, tests(recovery=rec))), encoding='utf-8')
        return 0
    if a.estimate:
        print(estimate_line(a.estimate, list(csv.DictReader(io.StringIO(read(RULES)))), now))
        return 0
    rows = account(read(ACCOUNT))
    if a.check:
        on_main = account_on_main()
        errs = check_account(rows, now, decision_ids(), on_main) + check_checkpoints(rows, now, on_main)
        for e in errs:
            print('error:', e)
        print(f'Debt account: {len(rows) - 1} rows since the opening figure; {balance(rows):.2f} points of FY2056 debt '
              f'to offset; checkpoints {checkpoints_text(now)}; {len(errs)} problem(s)'
              + ('' if on_main is not None else '; rows on main not compared (no account at the merge base with origin/main)'))
        return 1 if errs else 0
    base_text = read(BUDGET, a.base)
    if base_text is None:
        raise SystemExit(f'{BUDGET} is not readable at {a.base}: fetch it first (git fetch origin main)')
    sha = subprocess.run(['git', '-C', str(ROOT), 'rev-parse', '--short', a.base], capture_output=True, text=True).stdout.strip()
    base_acc = read(ACCOUNT, a.base)
    print(line(booked(base_text), now, tests(a.base), tests(), rows, account(base_acc) if base_acc else None,
               f'{a.base.replace("origin/", "")} `{sha}`'))
    return 0


if __name__ == '__main__':
    sys.exit(main())
