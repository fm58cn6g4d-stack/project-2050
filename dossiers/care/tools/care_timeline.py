#!/usr/bin/env python3
"""The care dossier's delivery timeline for parts B-D, as the fiscal-year path reads it.

Role: the one place the dates in `dossiers/care/5bcd-delivery.md` part 3 (and the provisions in
`4bcd-specification.md` that carry them) become numbers for `care_bcd_path.py` and `status_rule.py`, so the cost
path cannot drift from the timeline. Status: current, December 7, 2026 (R07-R17 stage 2, batch 3b), on Espen's
decisions of December 4 after the delivery-capacity findings (#577; `dossiers/foundations/delivery-capacity/
findings.md` part 3):

- `DEC-2026-12-04-50`: the long-term care transfer moves to January 1, 2036. The home and community care benefit, the
  care part of institutional care, the states' long-term care payment and the floor in the plan's rates start with
  it; the bridge and the floor in Medicaid run one more year, to December 31, 2035. The health plan's last state
  cohort stays January 1, 2035, and so does the nursing home staffing standard (HLT-11.02).
- `DEC-2026-12-04-16`: everyone meeting the line is served by January 1, 2039, not 2037. New users enter as the home
  care workforce can be hired (working choice): the share served each calendar year is the delivery model's central
  hiring ceiling against the new users' workforce need (`models/tools/delivery/results.json`, run
  RUN-delivery-2026-12-04-h, group `home_care`: 1,501.5, 1,775.9 and 2,067.8 thousand of 2,265.6 thousand new
  workers feasible in 2036, 2037 and 2038; all from 2039).
- `DEC-2026-12-04-15`: "every child offered a place" moves from 2033-34 to about 2037-38, following the findings'
  option (a): every 3-year-old in pre-K in the 2036-37 school year and the under-3 guarantee in 2037-38. Until then
  places grow with the staff hired, in equal steps of the mature program each program year from 2030-31's first
  year (working choice; the findings' 3.4-3.9 points of hiring a year). Early educators' pay parity is pulled
  forward from 2036-37; this file's working date is the 2034-35 school year, midway between memo 15 A (parity in
  2032-33) and memo 15 B as decided (2036-37), with the salary scale's steps in 2033-34 and 2034-35.

Calendar years for long-term care; program (school) years starting in the fall for child care and pre-K, as in
`care_bcd_path.py`. Run `python3 dossiers/care/tools/care_timeline.py` to print the dates.
"""

# ---------------- Long-term care (part B and the floor, part D) ----------------
LTC_START = 2036            # the benefit and the transfer, January 1 (DEC-2026-12-04-50; was 2035)
BRIDGE_LAST_CY = 2035       # the bridge (HLT-4.01) and the floor in Medicaid end December 31 of this year
ALL_SERVED = 2039           # everyone meeting the line served from January 1 (DEC-2026-12-04-16; was 2037)
NEW_USERS_SERVED = {2036: 0.663, 2037: 0.784, 2038: 0.913}   # share of new users served, calendar years

# ---------------- Child care and pre-K (part C) and early educators' pay (part D) ----------------
CC_FULL_PY = 2037           # every child under 3 offered a place, the 2037-38 school year (DEC-2026-12-04-15)
PREK_FULL_PY = 2036         # every 3-year-old in pre-K, 2036-37
PARITY_PY = 2034            # early educators at parity, 2034-35 (working date; pulled forward from 2036-37)
SCALE_FIRST_PY = 2033       # the salary scale's first step, 2033-34, as decided (memo 15 B)

# The dates before December 4, for the record and for the comparison the booking reports
BEFORE = dict(LTC_START=2035, BRIDGE_LAST_CY=2034, ALL_SERVED=2037, NEW_USERS_SERVED={2035: 0.5, 2036: 0.8},
              CC_FULL_PY=2033, PREK_FULL_PY=2033, PARITY_PY=2036)


def served(y):
    """Share of the benefit's new users served in calendar year y (0 before the start, 1 from ALL_SERVED)."""
    if y < LTC_START:
        return 0.0
    if y >= ALL_SERVED:
        return 1.0
    return NEW_USERS_SERVED[y]


def places(py, first_share, full_py):
    """Share of the mature program's places offered in program year py: the first year's share in 2030-31, then
    equal steps to all places in full_py."""
    if py >= full_py:
        return 1.0
    return first_share + (1.0 - first_share) * (py - 2030) / (full_py - 2030)


if __name__ == '__main__':
    print(f'Long-term care benefit and transfer: January 1, {LTC_START}; bridge to December 31, {BRIDGE_LAST_CY}; '
          f'everyone served January 1, {ALL_SERVED}')
    print('  new users served: ' + ', '.join(f'{y} {served(y):.0%}' for y in range(LTC_START, ALL_SERVED + 1)))
    print(f'Pre-K for every 3-year-old: {PREK_FULL_PY}-{PREK_FULL_PY - 1999}; every child under 3 offered a place: '
          f'{CC_FULL_PY}-{CC_FULL_PY - 1999}; early educators at parity: {PARITY_PY}-{PARITY_PY - 1999}')
