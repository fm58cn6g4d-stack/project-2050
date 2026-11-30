#!/usr/bin/env python3
"""Break down Uninsured and Medicaid workers in Project 2050 by FPL band.

Reads take-home-explorer.html's embedded CPS dataset and writes
/Users/espenswanson/Documents/Gemini/uninsured-medicaid-breakdown.md.
"""
import json
import re
from pathlib import Path

FPL_LABELS = [
    '1. <138% FPL (exempt)',
    '2. 138–200% FPL',
    '3. 200–250% FPL',
    '4. 250–400% FPL',
    '5. 400% FPL to $100K/$200K',
    '6. Above $100K/$200K (surtax)',
]


def rf(agi, fs):
    t, w = (120000, 40000) if fs else (60000, 20000)
    return min(1.0, max(0.0, 1.0 - (agi - t) / w))


def main():
    html = Path('/Users/espenswanson/Documents/Gemini/take-home-explorer.html').read_text()
    m = re.search(r'const DATA = (\{.*?\});\n', html)
    d = json.loads(m.group(1))
    C, M = d['cols'], d['meta']
    N = M['n_units']

    # Uninsured = 4, Medicaid = 2
    groups = {4: 'Uninsured workers', 2: 'Medicaid workers'}
    lines = [
        '# Uninsured & Medicaid Workers: Where the ~28% Cash Loss Happens',
        '',
        'Basis: Booked G24 B + G30 (`R = 3.80%`, `VAT = 2.88%`, `$60K/$120K` rebate limit), with the VAT scaling bias fixed (`1.41×` vs `1.70×`). Amounts in constant 2026 dollars/year.',
        '',
    ]

    for kd, title in groups.items():
        buckets = {i: [0.0, 0.0, 0.0, 0.0] for i in range(6)}  # w, ok, diff, ok_with_child
        tot_w = 0.0
        for i in range(N):
            if C['kd'][i] != kd:
                continue
            w = C['w'][i]
            tot_w += w
            fb = C['fb'][i]
            plan = C['p0'][i] + 3.80 * C['pr'][i]
            vat_eff = 2.88 * M['bias_ratio']
            extra = (
                vat_eff * C['vpt'][i]
                - (2.88 * 150 / M['price_2040']) * rf(C['agi'][i], C['fs'][i]) * C['nad'][i]
                + (M['top_bn'] * 1e9 / M['price_2040'] / M['excess_total']) * C['exc'][i]
            )
            diff = (plan + extra) - C['tod'][i]
            diff_chd = (plan + extra - C['chd'][i]) - C['tod'][i]
            b = buckets[fb]
            b[0] += w
            b[1] += w * (diff <= 0)
            b[2] += w * diff
            b[3] += w * (diff_chd <= 0)

        lines += [
            f'## {title}',
            '',
            '| FPL Band | Share of group | % Ahead (health + tax) | % Ahead (+ child benefit) | Avg net change (2026$/yr, − = saves) |',
            '| --- | ---: | ---: | ---: | ---: |',
        ]
        for fb in range(6):
            w, ok, df, okc = buckets[fb]
            if w == 0:
                continue
            lines.append(
                f'| {FPL_LABELS[fb]} | {100*w/tot_w:.1f}% | {100*ok/w:.1f}% | {100*okc/w:.1f}% | ${df/w:+,.0f} |'
            )
        tot_ok = sum(b[1] for b in buckets.values())
        tot_okc = sum(b[3] for b in buckets.values())
        tot_df = sum(b[2] for b in buckets.values())
        lines.append(
            f'| **Total** | **100.0%** | **{100*tot_ok/tot_w:.1f}%** | **{100*tot_okc/tot_w:.1f}%** | **${tot_df/tot_w:+,.0f}** |'
        )
        lines.append('')

    out = Path('/Users/espenswanson/Documents/Gemini/uninsured-medicaid-breakdown.md')
    out.write_text('\n'.join(lines) + '\n')
    print('\n'.join(lines))


if __name__ == '__main__':
    main()
