"""Model-output figures for the front door: read from the committed outputs at build time, never typed in.

Role: stage H step H10. A page block cites one with `{o:id}`; the builder puts the figure, read from the file named
in `day.json`'s `outputs`, in its place, so the page always shows the current booked figure on main (the money
scene's debt path and goal tests). Two kinds:
  - `cell`: one cell of a CSV in `models/data/` (or another generated output): `file`, `where` (column: value for
    the row), `column`, `format` (a Python format for the number, e.g. "{:.1f}%"), optional `scale`;
  - `passage`: a figure stated in a booking record's passage (`file`, `anchor`, one exact line, and `value`, which
    must appear in it digit for digit), for a figure no output file carries (B3's highest single year).
Status: draft for review; not published. Standard library only.
"""
import csv
import re
from pathlib import Path

FIGURE = re.compile(r'\d[\d,]*(?:\.\d+)?')


class OutputError(ValueError):
    pass


def _cell(spec, root):
    path = Path(root) / spec['file']
    if not path.is_file():
        raise OutputError(f'{spec["file"]} does not exist')
    with path.open(newline='', encoding='utf-8') as fh:
        rows = [r for r in csv.DictReader(fh) if all(r.get(k) == str(v) for k, v in spec['where'].items())]
    if len(rows) != 1:
        raise OutputError(f'{spec["file"]}: {len(rows)} rows match {spec["where"]} (want one)')
    raw = rows[0].get(spec['column'])
    if raw in (None, ''):
        raise OutputError(f'{spec["file"]}: no value in column {spec["column"]}')
    value = float(raw) * spec.get('scale', 1)
    text = spec['format'].format(value)
    if spec.get('sign') and value > 0:
        text = '+' + text
    return {'raw': raw, 'value': value, 'text': text, 'line': None}


def _passage(spec, root):
    path = Path(root) / spec['file']
    if not path.is_file():
        raise OutputError(f'{spec["file"]} does not exist')
    lines = path.read_text(encoding='utf-8').splitlines()
    hits = [i for i, line in enumerate(lines, start=1) if spec['anchor'] in line]
    if not hits:
        raise OutputError(f'{spec["file"]}: passage gone: {spec["anchor"][:70]!r}')
    if spec['value'] not in spec['anchor']:
        raise OutputError(f'{spec["value"]!r} is not in its passage {spec["anchor"][:70]!r}')
    return {'raw': spec['value'], 'value': None, 'text': spec['value'], 'line': hits[0]}


def resolve(content, root):
    """{id: {'text', 'raw', 'value', 'line', 'spec'}} for every output in the content; raises OutputError."""
    out, problems = {}, []
    for oid, spec in content.get('outputs', {}).items():
        try:
            kind = spec.get('kind')
            if kind == 'cell':
                got = _cell(spec, root)
            elif kind == 'passage':
                got = _passage(spec, root)
            else:
                raise OutputError('kind must be "cell" or "passage"')
            if not spec.get('statement'):
                raise OutputError('needs a statement')
            # Context figures the page may print beside the output (its year, its line) must be in its statement.
            for f in spec.get('figures', []):
                if f not in spec['statement']:
                    raise OutputError(f'context figure {f!r} is not in its statement')
            out[oid] = dict(got, spec=spec)
        except (OutputError, KeyError, ValueError) as e:
            problems.append(f'output {oid}: {e}')
    if problems:
        raise OutputError('\n  '.join(problems))
    return out


def figures_in(text):
    """The figures in an output's rendered text, as the shared claim rules count them."""
    return set(FIGURE.findall(text))
