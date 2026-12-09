"""Model-output figures for "The state of the plan": read from generated files when the page is built, never typed.

Role: stage H, the plain public brief (`DEC-2026-12-04-27`, item 24). It extends the front door's two kinds
(`../day/outputs.py`: `cell`, one cell of a CSV; `passage`, a figure stated in a booking record's line) with four
more, each read from a file the common rebuild writes:
  - `table`: one cell of a generated Markdown table: `file`, `section` (the `## ` heading it sits under), `row` (the
    row's first cell, exactly), optional `match` (other columns' cells, where the first cell repeats), `column` (the
    header cell, exactly), `format`, optional `sign`. The household note
    and the risk register are tables the rebuild writes, so this reads them as it reads a CSV;
  - `count`: how many rows of a CSV match `where` (column: [allowed values]), with `format`;
  - `derived`: `op` "sub" of two operands (output ids or plain numbers), with `format`: the gap to the aim, the room
    under the goal. Its statement names the operands, and the register shows the sum;
  - `series`: a column of a CSV over a range of years, for a chart: `file`, `where`, `x`, `y`, `from`, `to`;
  - `peak`: a series' highest point and its year (`format` with {value} and {year});
  - `levels`: the agenda register's adopted items (`statuses`) counted by home dossier and level.
Status: draft for Espen's review; not published. Standard library only.
"""
import csv
import re
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / 'day'))
import outputs as day_outputs  # noqa: E402

OutputError = day_outputs.OutputError
NUM = re.compile(r'[−-]?\$?\d[\d,]*(?:\.\d+)?')


def number(text):
    """The first number in a cell's text, as a float (a Unicode minus counts as a sign)."""
    m = NUM.search(text.replace('**', ''))
    if not m:
        raise OutputError(f'no number in {text!r}')
    s = m.group(0).replace('−', '-').replace('$', '').replace(',', '')
    return float(s)


def fmt(spec, value):
    text = spec['format'].format(abs(value) if spec.get('sign') else value)
    if spec.get('sign'):
        text = ('+' if value > 0 else '−' if value < 0 else '') + text
    return text


def md_table(lines, start):
    """The rows of the first Markdown table at or after line index `start`: [[cell, ...], ...], header first."""
    rows, i = [], start
    while i < len(lines) and not lines[i].startswith('|'):
        if lines[i].startswith('## ') and i > start:
            break
        i += 1
    while i < len(lines) and lines[i].startswith('|'):
        cells = [c.strip() for c in lines[i].strip().strip('|').split('|')]
        if not all(re.fullmatch(r':?-+:?', c) for c in cells):
            rows.append(cells)
        i += 1
    return rows


def _table(spec, root):
    path = Path(root) / spec['file']
    if not path.is_file():
        raise OutputError(f'{spec["file"]} does not exist')
    lines = path.read_text(encoding='utf-8').splitlines()
    heads = [i for i, line in enumerate(lines) if line.strip() == '## ' + spec['section']]
    if len(heads) != 1:
        raise OutputError(f'{spec["file"]}: {len(heads)} sections headed {spec["section"]!r} (want one)')
    rows = md_table(lines, heads[0])
    if not rows:
        raise OutputError(f'{spec["file"]}: no table under {spec["section"]!r}')
    header = rows[0]
    if spec['column'] not in header:
        raise OutputError(f'{spec["file"]}: no column {spec["column"]!r} under {spec["section"]!r}')
    match = spec.get('match', {})
    for k in match:
        if k not in header:
            raise OutputError(f'{spec["file"]}: no column {k!r} to match under {spec["section"]!r}')
    hits = [r for r in rows[1:] if r and r[0].replace('**', '') == spec['row']
            and all(r[header.index(k)] == v for k, v in match.items())]
    if len(hits) != 1:
        raise OutputError(f'{spec["file"]}: {len(hits)} rows {spec["row"]!r} under {spec["section"]!r} (want one)')
    raw = hits[0][header.index(spec['column'])]
    value = number(raw)
    line = next(i for i, x in enumerate(lines, start=1)
                if i > heads[0] and x.startswith('|') and [c.strip() for c in x.strip().strip('|').split('|')] == hits[0])
    return {'raw': raw.replace('**', ''), 'value': value, 'text': fmt(spec, value), 'line': line}


def _rows(spec, root):
    path = Path(root) / spec['file']
    if not path.is_file():
        raise OutputError(f'{spec["file"]} does not exist')
    with path.open(newline='', encoding='utf-8') as fh:
        return list(csv.DictReader(fh))


def _count(spec, root):
    want = {k: ([v] if isinstance(v, str) else v) for k, v in spec['where'].items()}
    n = sum(all(r.get(k) in vs for k, vs in want.items()) for r in _rows(spec, root))
    return {'raw': str(n), 'value': float(n), 'text': spec['format'].format(n), 'line': None}


def _series(spec, root):
    pts = []
    for r in _rows(spec, root):
        if all(r.get(k) == str(v) for k, v in spec['where'].items()) and spec['from'] <= int(r[spec['x']]) <= spec['to']:
            pts.append((int(r[spec['x']]), float(r[spec['y']])))
    pts.sort()
    if len(pts) != spec['to'] - spec['from'] + 1:
        raise OutputError(f'{spec["file"]}: {len(pts)} points for {spec["where"]} in {spec["from"]}-{spec["to"]}')
    return {'raw': f'{len(pts)} years', 'value': None, 'text': f'{spec["from"]}-{spec["to"]}', 'line': None,
            'points': pts}


def _peak(spec, root):
    """The highest point of a series and its year, e.g. the debt path's peak: `format` takes {value} and {year}."""
    year, value = max(_series(spec, root)['points'], key=lambda p: (p[1], -p[0]))
    return {'raw': f'{value} in {year}', 'value': value, 'text': spec['format'].format(value=value, year=year), 'line': None}


def _levels(spec, root):
    """Adopted items by home dossier and level: {home: {level: n}}, from the agenda register."""
    table = {}
    for r in _rows(spec, root):
        if r.get('status') in spec['statuses']:
            home = table.setdefault(r['home_dossier'], {})
            home[r['level']] = home.get(r['level'], 0) + 1
    n = sum(sum(v.values()) for v in table.values())
    return {'raw': f'{n} adopted items in {len(table)} homes', 'value': None, 'text': f'{n} items', 'line': None,
            'table': table}


def resolve(content, root, known=None):
    """{id: {'text', 'raw', 'value', 'line', 'spec'[, 'points']}} for the brief's outputs; raises OutputError.

    `known` holds outputs resolved elsewhere (the day page's), which a `derived` figure may use."""
    specs = content.get('outputs', {})
    plain = {k: v for k, v in specs.items() if v.get('kind') in ('cell', 'passage')}
    out = day_outputs.resolve({'outputs': plain}, root) if plain else {}
    for k, v in out.items():
        if v['value'] is None:  # a passage figure: its number, for a derived figure to use
            v['value'] = number(v['raw'])
    pool = dict(known or {}, **out)
    problems = []
    for oid, spec in specs.items():
        if oid in out:
            continue
        try:
            kind = spec.get('kind')
            if not spec.get('statement'):
                raise OutputError('needs a statement')
            if kind == 'table':
                got = _table(spec, root)
            elif kind == 'count':
                got = _count(spec, root)
            elif kind == 'series':
                got = _series(spec, root)
            elif kind == 'peak':
                got = _peak(spec, root)
            elif kind == 'levels':
                got = _levels(spec, root)
            elif kind == 'derived':
                continue
            else:
                raise OutputError('kind must be cell, passage, table, count, series, peak, levels or derived')
            for f in spec.get('figures', []):
                if f not in spec['statement']:
                    raise OutputError(f'context figure {f!r} is not in its statement')
            out[oid] = pool[oid] = dict(got, spec=spec)
        except (OutputError, KeyError, ValueError) as e:
            problems.append(f'output {oid}: {e}')
    for oid, spec in specs.items():
        if spec.get('kind') != 'derived':
            continue
        try:
            if spec.get('op') != 'sub' or len(spec.get('of', [])) != 2:
                raise OutputError('a derived figure is "sub" of two operands')
            vals = []
            for x in spec['of']:
                if isinstance(x, (int, float)):
                    vals.append(float(x))
                elif x in pool and pool[x].get('value') is not None:
                    vals.append(round(pool[x]['value'], 6))
                elif x in pool:
                    vals.append(number(pool[x]['raw']))
                else:
                    raise OutputError(f'operand {x!r} is not a resolved figure')
            value = vals[0] - vals[1]
            names = [str(x) if isinstance(x, (int, float)) else pool[x]['text'] for x in spec['of']]
            out[oid] = pool[oid] = {'raw': f'{names[0]} less {names[1]}', 'value': value, 'text': fmt(spec, value),
                                    'line': None, 'spec': spec}
        except (OutputError, KeyError, ValueError) as e:
            problems.append(f'output {oid}: {e}')
    if problems:
        raise OutputError('\n  '.join(problems))
    return out
