#!/usr/bin/env python3
"""The delivery-capacity model, stage 3: can the agencies, the states and the physical supply lines keep up?

Role: layers D and E of `MOD-delivery` (`MODEL-CARD.md`; design: `dossiers/foundations/notes/fable-2a-workforce-design.md`,
sections "Layer D" and "Layer E"). Status: exploratory. Standard library only.

Three calendars, none of them a simulation:
- **Hiring** (`agency_hiring.csv`). For each agency the plan grows: the staff it has, the staff the plan adds and by
  when, and the fastest that agency (or a named comparator) has grown before. It asks: growing no faster than that
  record, in what year does the agency reach the plan's number?
- **Change load** (`change_events.csv`). Every dated new system, new program, rule change or workload step the dossiers'
  delivery sections put on an office, counted by kind of office and calendar year.
- **Physical limits** (`physical_limits.csv`). For each named supply line (wind and solar connections, high-voltage
  lines, transformers, heat pumps, homes): what the plan needs in each year against the most the country has delivered
  in a year and the fastest that delivery has grown.

Cases as in the rest of the model: `central`; `favourable` (the low need against the best pace on record); `stress`
(the high need against the lower pace). They are bounds, not probabilities.
"""
import csv, os

HERE = os.path.dirname(os.path.abspath(__file__))
AGENCY_HIRING = os.path.join(HERE, 'agency_hiring.csv')
CHANGE_EVENTS = os.path.join(HERE, 'change_events.csv')
PHYSICAL_LIMITS = os.path.join(HERE, 'physical_limits.csv')
INPUT_FILES = [AGENCY_HIRING, CHANGE_EVENTS, PHYSICAL_LIMITS]

YEARS = list(range(2029, 2041))
CASES = ('central', 'favourable', 'stress')
NOT_BY = 'not by 2040'


def _rows(path):
    with open(path, newline='', encoding='utf-8') as fh:
        return list(csv.DictReader(fh))


def _f(s):
    return float(s) if s not in ('', None) else None


# ---------- Layer D, part 1: the hiring calendar ----------

ADD_FIELD = {'central': 'add_central', 'favourable': 'add_low', 'stress': 'add_high'}
PACE_FIELD = {'central': 'record_pct_sustained', 'favourable': 'record_pct_best_year', 'stress': 'record_pct_sustained'}
STAFF_FIELD = {'central': 'record_staff_sustained', 'favourable': 'record_staff_best_year', 'stress': 'record_staff_sustained'}


def hiring_rows():
    return _rows(AGENCY_HIRING)


def staff_at_record_pace(row, year, case):
    """Staff on board at the end of fiscal `year` if the agency grows at its record pace from its first hiring year."""
    base, pace = float(row['base_staff']), float(row[PACE_FIELD[case]]) / 100.0
    n = max(0.0, year - int(row['first_fy']) + 1)   # `year` may be a fraction: 2030.25 is three months into FY2031
    return base * (1 + pace) ** n


def staff_at_record_number(row, year, case):
    """The second reading of the same record: the agency adds no more staff a year than the most it ever added (a
    number of people, not a percentage of its size). The two readings differ because six agencies are smaller in September
    2026 than when they set their records (the same percentage is fewer people) and four are larger (CMS, USCIS, the
    immigration courts, FEMA: the same percentage is more people, so this reading is the harsher one for them)
    (the reviews of #577 and #584)."""
    n = max(0.0, year - int(row['first_fy']) + 1)
    return float(row['base_staff']) + float(row[STAFF_FIELD[case]]) * n


def _status(c, s, need, record, tight_share):
    """late / tight / on time from the central and stress years late and the central need against the record."""
    if c is None:
        return 'late: ' + NOT_BY
    if c > 0:
        return f"late by {c} year" + ('s' if c != 1 else '')
    if s is None or s > 0 or need > tight_share * record:
        return 'tight'
    return 'on time'


def _kind(status):
    return 'late' if status.startswith('late') else status


def plan_path(row, year, case, share):
    """Staff the plan wants on board at the end of fiscal `year`: the dossiers' working pace, `share` of the target a
    year from the first hiring year (dossiers/foundations/democratic-renewal/3-design.md, "Timing and pace"), or a
    straight line to the row's own due year where the dossier dates the need."""
    add, first, due = float(row[ADD_FIELD[case]]), int(row['first_fy']), int(row['due_fy'])
    n = max(0, year - first + 1)
    by_due = (due - first + 1)
    frac = min(1.0, n / by_due) if row['path'] == 'dated' else min(1.0, n * share)
    return float(row['base_staff']) + add * frac


def hiring_calendar(share=0.25, tight_share=0.75):
    out = {}
    for r in hiring_rows():
        base, first, due = float(r['base_staff']), int(r['first_fy']), int(r['due_fy'])
        cases = {}
        for case in CASES:
            add = float(r[ADD_FIELD[case]])
            n = due - first + 1
            need_pct = (((base + add) / base) ** (1.0 / n) - 1) * 100
            reached = next((y for y in range(first, 2061) if staff_at_record_pace(r, y, case) >= base + add - 1e-9), None)
            years = {y: dict(plan=plan_path(r, y, case, share), at_record_pace=min(base + add, staff_at_record_pace(r, y, case)))
                     for y in YEARS}
            for y in YEARS:
                years[y]['gap'] = max(0.0, years[y]['plan'] - years[y]['at_record_pace'])
            # the first dated need, as a point in time on the fiscal-year-end scale (2030.0 is September 30, 2030, so an
            # October 1, 2030 opening is 2030.0, not the end of FY2031; Codex's review of #577)
            fn = float(r['first_need_at'])
            rec_n = float(r[STAFF_FIELD[case]])
            reached_n = next((y for y in range(first, 2101) if staff_at_record_number(r, y, case) >= base + add - 1e-9), None)
            by_number = dict(needed_a_year=add / n, record_a_year=rec_n,
                             share_on_board_at_first_need=min(1.0, (staff_at_record_number(r, fn, case) - base) / add),
                             reached_fy=reached_n if reached_n <= 2040 else NOT_BY,
                             years_late=(max(0, reached_n - due) if reached_n <= 2040 else None))
            cases[case] = dict(added=add, growth_needed_pct=need_pct, record_pct=float(r[PACE_FIELD[case]]), by_number=by_number,
                               share_on_board_at_first_need=min(1.0, (staff_at_record_pace(r, fn, case) - base) / add),
                               reached_fy=reached if reached and reached <= 2040 else NOT_BY,
                               years_late=(max(0, reached - due) if reached and reached <= 2040 else None), years=years)
        c, s = cases['central'], cases['stress']
        status = _status(c['years_late'], s['years_late'], c['growth_needed_pct'], c['record_pct'], tight_share)
        cn, sn = c['by_number'], s['by_number']
        status_n = _status(cn['years_late'], sn['years_late'], cn['needed_a_year'], cn['record_a_year'], tight_share)
        both = ('late under both readings' if _kind(status) == _kind(status_n) == 'late' else
                'same under both readings' if _kind(status) == _kind(status_n) else 'depends on the reading')
        out[r['id']] = dict(agency=r['agency'], what=r['what'], base_staff=base, base_year=r['base_year'], first_fy=first,
                            due_fy=due, first_need_at=float(r['first_need_at']), first_need_date=r['first_need_date'], due_basis=r['due_basis'], record_basis=r['record_basis'], status=status,
                            status_by_number=status_n, readings_agree=both, cases=cases)
    total = {y: sum(v['cases']['central']['years'][y]['plan'] - v['base_staff'] for v in out.values()) for y in YEARS}
    return dict(agencies=out, added_staff_central={y: total[y] for y in YEARS},
                depends_on_reading=sorted(k for k, v in out.items() if v['readings_agree'] == 'depends on the reading'),
                note='staff on board at the end of each fiscal year; the record pace is the agency\'s own best sustained net '
                     'growth (central, stress) or its best single year held every year (favourable). `status` reads the record as a '
                     'percentage of the agency\'s size; `status_by_number` reads the same record as staff added a year')


# ---------- Layer D, part 2: the change-load calendar ----------

MAJOR = ('new_system', 'new_program', 'reorg')


def change_rows():
    return _rows(CHANGE_EVENTS)


def change_load(raised=2, high=3):
    """Dated changes by kind of office and calendar year. A change is `major` when the office must build a system, launch
    a program or be reorganised; rule changes and workload steps are counted beside it. The flag reads the count of
    major changes in one year: `raised` from `raised` of them, `high` from `high`."""
    offices = {}
    for r in change_rows():
        y = int(r['calendar_year'])
        o = offices.setdefault(r['office_type'], dict(name=r['office_name'], level=r['level'],
                                                      years={z: dict(major=0, other=0, every_state=0, events=[]) for z in YEARS}))
        if y not in o['years']:
            continue
        k = 'major' if r['kind'] in MAJOR else 'other'
        o['years'][y][k] += 1
        if r['every_state'] == 'yes' and k == 'major':
            o['years'][y]['every_state'] += 1
        o['years'][y]['events'].append(f"{r['provision_id'] or 'no ID'}: {r['event']} ({r['kind'].replace('_', ' ')})")
    for o in offices.values():
        for y, d in o['years'].items():
            d['flag'] = 'high' if d['major'] >= high else 'raised' if d['major'] >= raised else 'low'
        o['peak_year'] = max(YEARS, key=lambda y: (o['years'][y]['major'], o['years'][y]['other'], -y))
        o['peak_major'] = o['years'][o['peak_year']]['major']
        o['high_years'] = [y for y in YEARS if o['years'][y]['flag'] == 'high']
        o['raised_years'] = [y for y in YEARS if o['years'][y]['flag'] == 'raised']
        # three years running: the busiest stretch, since a system built in one year is still settling in the next
        o['peak_three_years'] = max(sum(o['years'][z]['major'] for z in (y, y + 1, y + 2)) for y in YEARS[:-2])
    return dict(offices=offices, thresholds=dict(raised=raised, high=high),
                by_year={y: dict(major=sum(o['years'][y]['major'] for o in offices.values()),
                                 other=sum(o['years'][y]['other'] for o in offices.values()),
                                 offices_high=sorted(k for k, o in offices.items() if o['years'][y]['flag'] == 'high'))
                         for y in YEARS})


# ---------- Layer E: named physical limits ----------

def physical_rows():
    return _rows(PHYSICAL_LIMITS)


def physical_limits(need):
    """`need(quantity, year)` gives a build quantity from `build_paths.csv`. For each item the plan's need in a year is
    `need_fixed`, or `need_base + need_scale x quantity`. It is read against the record year and the best three-year
    average; the growth it asks for from the latest actual figure is shown beside the fastest growth on record.
    - inside: the peak need is within the best three-year average;
    - at the record: above that average but within the best single year;
    - above the record: more than the country has delivered in any year."""
    out = {}
    for r in physical_rows():
        rec, best3, last, last_y = _f(r['record']), _f(r['best_three_year']), _f(r['latest']), int(r['latest_year'])
        base = dict(item=r['item'], unit=r['unit'], record=rec, record_year=r['record_year'], best_three_year=best3,
                    best_three_years=r['best_three_years'], latest=last, latest_year=last_y,
                    growth_record_pct=_f(r['growth_record_pct']), growth_record_basis=r['growth_record_basis'],
                    lead_time=r['lead_time'], bears=r['bears'], note=r['note'])
        if not r['need_quantity'] and r['need_fixed'] == '':
            out[r['id']] = dict(base, status='not sized', years={})
            continue
        needs = {y: (float(r['need_fixed']) if r['need_fixed'] != '' else
                     float(r['need_base']) + float(r['need_scale']) * need(r['need_quantity'], y)) for y in YEARS if y >= 2030}
        peak_y = max(needs, key=lambda y: needs[y])
        peak = needs[peak_y]
        over = [y for y in needs if needs[y] > rec + 1e-9]
        over3 = [y for y in needs if needs[y] > best3 + 1e-9]
        g_need = max(((needs[y] / last) ** (1.0 / (y - last_y)) - 1) * 100 for y in needs)
        status = 'inside what has been delivered' if not over3 else 'at the record' if not over else 'above the record'
        out[r['id']] = dict(base, peak_need=peak, peak_year=peak_y, peak_share_of_record=peak / rec, years_above_record=over,
                            years_above_best_three=over3, first_year_above_record=over[0] if over else None,
                            growth_needed_pct=g_need, status=status,
                            years={y: dict(need=needs[y], share_of_record=needs[y] / rec) for y in needs})
    return out
