#!/usr/bin/env python3
"""Scratch pricing of memo R07-R17-P4-trims (read-only on the repository; prints results; books nothing).

Role: the reproducible record behind `R07-R17-P4-trims.md`. Status: analysis, not part of the common rebuild.
It prices every trim on the menu with `models/tools/goal_cost.py --estimate` (quick estimates, not model runs), then
package P4 at three VAT ceilings: the unbooked list and the audit's central corrections, P2's top-end measures, and a
set of trims, against the 95% target. It reuses the lists in `R07-R17-packages-pricing.py`.
Run from the repository root:
    python3 dossiers/foundations/fair-financing/memos/R07-R17-P4-trims-pricing.py
"""
import subprocess, re, sys
from pathlib import Path
HERE = Path(__file__).resolve().parent
sys.argv = sys.argv[:1] + ['97', '1', 'nohh']
exec(open(HERE / 'R07-R17-packages-pricing.py').read().split("target = float")[0])
G=54167.0
def y(start,bn): return f"yearly:{start}:{-bn/G*100:.4f}"
C=[
("1 AI-4 held out",[y(2031,17.7)]),
("2 NSC-10 held out",[y(2030,9.3)]),
("3 EDU-5 low end",[y(2030,10)]),
("4 EDU-3 community elig",[y(2030,21)]),
("5 LAB-10 run rate",[y(2030,2.5)]),
("6 CAP-7 bottom-up",[y(2033,5)]),
("7 surge to midpoint",["once:2030:-4.5","once:2031:-7.6","once:2032:-8.3","once:2033:-7.6","once:2034:-6.4","once:2035:-3.8"]),
("8 small L1 held",[y(2030,13.6)]),
("9 IDEA/TitleI old increment",[y(2033,28.6)]),
("10 teacher+para held",[y(2033,16)]),
("11 FAM-1 -5%",[y(2031,11.0)]),
("11b FAM-1 -10%",[y(2031,22.0)]),
("12 FAM-2 -10%",[y(2034,24.3)]),
("13 HLT-9 tiers -10% more",[y(2035,21)]),
("14 HLT-9 resident 30%",[y(2035,5)]),
("15 HLT-4.08 dropped",[y(2035,14)]),
("16 HLT-7 own cap",[f"yearly:{yr}:-0.01" for yr in range(2041,2057)]),
("17 HLT-7 hospitals 1.10",[y(2036,126)]),
("17b HLT-7 physicians 1.00",[y(2036,172)]),
("18 HLT-7 cost sharing 2%",[y(2031,70.6)]),
("19 HLT-10 floor -10%",[y(2035,5.4)]),
("20 leave -10%",[y(2031,19.7)]),
("21 HOU-4D half",[y(2035,10.8)]),
("22 HOU-4A 750k",[y(2031,5.6)]),
("23 HOU-4.08 2yr delay",["once:2039:-8","once:2040:-15","once:2041:-17"]),
("24 CAP-7 0.10%",[y(2032,10.8)]),
("25 CLI-9 -25%",["once:2036:-32.4"]),
("26 CLI-5H half",[y(2040,5.0)]),
("27 S19 dropped",["once:2035:-10","once:2036:-15.5","once:2037:-17","once:2038:-18.5","once:2039:-20","once:2040:-21.9"]+[f"once:{yr}:-22" for yr in range(2041,2050)]),
("28 G11.1 reversed",[y(2030,6.5)]),
("29 crop deeper",[y(2031,3)]),
("30 DHS balances 50%",["once:2031:-54"]),
("31 INC-2B 32.5%",[y(2030,8.1)]),
("32 LAB-9 half",[y(2030,3.4)]),
("33 EDU-5 phase-in",["once:2030:-19.3","once:2031:-9.8"]),
("34 MOV-31 -10%",[y(2032,2.9)]),
]

C = dict((n.split()[0], a) for n, a in C)
G = 54167.0                                           # FY2040 GDP, $B
C['4'] = ['yearly:2032:%.4f' % (-21 / G * 100)]       # school meals trim from FY2032, so F2's thin FY2030 year is untouched
C['17h'] = ['yearly:2036:%.4f' % (-86 / G * 100)]     # physicians at 1.025x Medicare: half of row 17b
FEWER = ['1', '2', '3', '5', '24', '7', '8', '10', '32', '34', '33']
BASE = UNBOOKED + CORR + LEVERS['SURMOVE'] + LEVERS['SUR3'] + LEVERS['G11L']
SETS = {
    '5%, recommended': (2.12, FEWER + ['17', '4', '9', '12', '13', '21']),
    '4%, recommended (physicians at 1.025x)': (1.12, FEWER + ['17', '17h', '4', '9', '12', '13']),
    '4%, alternative (benefits route)': (1.12, FEWER + ['17', '4', '9', '12', '13', '21', '11', '15', '31', '22', '14', '26']),
    '2.88%, recommended': (0.0, FEWER + ['17', '17b', '4', '9', '12']),
    '5% without provider rates': (2.12, FEWER + ['4', '9', '12', '13', '21', '11', '15', '31', '22', '14', '26']),
    '2.88% without provider rates (everything else)': (0.0, FEWER + ['4', '9', '12', '13', '21', '11b', '15', '31', '22', '14', '26', '27', '28', '29']),
}
def line(items):
    a = []
    for i in items: a += ['--estimate', i]
    return subprocess.run(['python3', 'models/tools/goal_cost.py'] + a, capture_output=True, text=True).stdout.split('. About')[-1].strip()
if __name__ == '__main__':
    print('== each trim alone')
    for k, args in C.items():
        print('%-4s | %s' % (k, line(args)))
    print('== P4 before trims, by VAT ceiling')
    for step in (0.0, 1.12, 2.12):
        print('VAT %.2f%% | %s' % (2.88 + step, line(BASE + (vat(step) if step else []))))
    print('== P4 with each set')
    for lab, (step, ids) in SETS.items():
        print('%-48s | %s' % (lab, line(BASE + (vat(step) if step else []) + sum((C[i] for i in ids), []))))
