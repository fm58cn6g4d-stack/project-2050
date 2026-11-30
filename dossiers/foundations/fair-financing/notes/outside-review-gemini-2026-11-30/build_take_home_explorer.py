#!/usr/bin/env python3
"""Build a standalone interactive HTML explorer for Project 2050's FY2040 take-home test.

Reads project-2050 CPS microdata (72,979 tax units) and committed modules read-only,
and writes /Users/espenswanson/Documents/Gemini/take-home-explorer.html.
"""
import json
import sys
from pathlib import Path

REPO = Path('/Users/espenswanson/Documents/GitHub/project-2050')
sys.path[:0] = [
    str(REPO / 'models/tools'),
    str(REPO / 'models/bookings'),
    str(REPO / 'models/tools/household'),
    str(REPO / 'models/tools/financing-protection'),
]

import fiscal_revision as FR
import health_cost_review as HC
import budget as HBUD
from params import econ
from rules import afa_child_benefit


def main():
    _orig_hh = FR.K.Household
    FR.K.Household = lambda ledger=None: _orig_hh(
        ledger or (REPO / 'models/tools/household/snapshot/ledger.json')
    )
    mat = FR.Mature()
    th = FR.TakeHome(mat)
    price = th.hctx['price_2040']

    # Baseline for child benefit (2029 dollars -> 2026 dollars)
    b29 = HBUD.baseline(2029)
    cpi_29_26 = econ('cpiu', 2029) / econ('cpiu', 2026)

    # Surcharge + H1b fold-in (independent of R)
    o_r0 = HC.unified_package(th.hctx, th.case, HC.unified_spec(R=0.0, S=5.0 + th.fold, hi=2.5, form='linear'))
    o_r1 = HC.unified_package(th.hctx, th.case, HC.unified_spec(R=1.0, S=5.0 + th.fold, hi=2.5, form='linear'))

    # Columnar arrays for all worker tax units
    cols = {
        'w': [],      # CPS weight
        'q': [],      # quintile 1..5
        'fb': [],     # FPL band 0..5
        'kd': [],     # insurance kind 0=job, 1=own, 2=medicaid, 3=medicare, 4=uninsured
        'agi': [],    # FY2040 AGI in 2026$
        'fs': [],     # 0=single, 1=joint
        'nad': [],    # adults in unit
        'tod': [],    # today's visible health cost (2026$)
        'p0': [],     # plan fixed part at R=0 (surcharge + copay + tax_prem, 2026$)
        'pr': [],     # plan slope per 1.0% of R (2026$)
        'vpt': [],    # gross VAT per 1% VAT rate (2026$, with 1.70x scaling)
        'exc': [],    # excess AGI above $100K/$200K (2026$)
        'emp': [],    # estimated after-tax employer premium savings if 100% passed through (2026$)
        'chd': [],    # net AFA child benefit above current CTC (2026$)
    }

    kind_map = {'job': 0, 'own': 1, 'medicaid': 2, 'medicare': 3, 'uninsured': 4}

    for u in th.units:
        if not HC._is_worker(u):
            continue
        members = th.hh_units[u['hh']]
        share = max(u['n_people'], 1) / sum(max(v['n_people'], 1) for v in members)
        q_num = th.g5.get(u['hh'], 3)
        q = 'Q%d' % q_num
        n_ad = max(u['n_people'] - u['n_dep'], 1)
        agi = u['t_agi'] * th.igrow
        fs = 'joint' if u['t_fs'] == 'joint' else 'single'
        nn = max(u['n_people'], 1)
        kind = (
            'job' if u['n_employer_cov'] > 0 else
            'own' if u['n_marketplace'] > 0 else
            'medicaid' if u['n_medicaid'] > 0 else
            'medicare' if u['n_medicare'] > 0 else 'uninsured'
        )
        prem = u['premiums_paid'] * th.hgrow
        oop = th.oop
        oo = (
            u['n_employer_cov'] * oop['esi']
            + u['n_marketplace'] * oop['ng_sub']
            + u['n_medicaid'] * oop['medicaid']
            + u['n_medicare'] * oop['medicare']
            + max(nn - u['n_employer_cov'] - u['n_marketplace'] - u['n_medicaid'] - u['n_medicare'], 0) * oop['uninsured']
        ) + u['n_medicare'] * th.partb

        today, plan0 = HC.visible(
            agi, fs, nn, kind,
            prem if kind == 'job' else 0.0,
            oo + (prem if kind != 'job' else 0.0),
            o_r0, HC.fpl200(nn),
            earn=HC.earn_unit(u) * th.igrow, low2=False
        )
        _, plan1 = HC.visible(
            agi, fs, nn, kind,
            prem if kind == 'job' else 0.0,
            oo + (prem if kind != 'job' else 0.0),
            o_r1, HC.fpl200(nn),
            earn=HC.earn_unit(u) * th.igrow, low2=False
        )

        fpl_ratio = agi / (HC.fpl200(nn) / 2)
        if fpl_ratio < 1.38:
            fb = 0
        elif fpl_ratio < 2.0:
            fb = 1
        elif fpl_ratio < 2.5:
            fb = 2
        elif fpl_ratio < 4.0:
            fb = 3
        elif agi <= (200_000 if fs == 'joint' else 100_000):
            fb = 4
        else:
            fb = 5

        # Employer premium pass-through (KFF 2026: $8,132 single, $20,832 family, grown by REAL_HEALTH_2040,
        # taxed at marginal income + 7.65% payroll if converted to cash wages)
        if u['n_employer_cov'] > 0:
            emp_26 = 8132.0 if u['n_employer_cov'] == 1 else 20832.0
            emp_40_gross = emp_26 * HC.REAL_HEALTH_2040
            marg = HC._marginal(max(agi - HC.STD['joint' if fs == 'joint' else 'single'], 0.0), fs)
            emp_net = emp_40_gross * max(0.0, 1.0 - marg - 0.0765)
        else:
            emp_net = 0.0

        # Net child benefit above current CTC (2026$)
        chd_29 = max(0.0, afa_child_benefit(u, b29['law']))
        chd_26 = chd_29 / cpi_29_26

        cols['w'].append(round(u['weight'], 2))
        cols['q'].append(q_num)
        cols['fb'].append(fb)
        cols['kd'].append(kind_map[kind])
        cols['agi'].append(round(agi))
        cols['fs'].append(1 if fs == 'joint' else 0)
        cols['nad'].append(n_ad)
        cols['tod'].append(round(today, 1))
        cols['p0'].append(round(plan0, 1))
        cols['pr'].append(round(plan1 - plan0, 1))
        cols['vpt'].append(round(th.per_point[q] / price * share, 1))
        cols['exc'].append(round(th.excess(u), 1))
        cols['emp'].append(round(emp_net, 1))
        cols['chd'].append(round(chd_26, 1))

    meta = {
        'n_units': len(cols['w']),
        'price_2040': round(price, 4),
        'excess_total': round(th.excess_total, 2),
        'top_bn': 313.0,
        'bias_ratio': round(1.41 / 1.70, 4),
    }

    data_json = json.dumps({'meta': meta, 'cols': cols}, separators=(',', ':'))

    html = f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8" />
<meta name="viewport" content="width=device-width, initial-scale=1" />
<title>Project 2050 — FY2040 Worker Take-Home Explorer</title>
<style>
  :root {{
    --bg: #f7f8fa;
    --card: #ffffff;
    --ink: #17202a;
    --muted: #5b6775;
    --border: #dfe4ea;
    --accent: #1d4ed8;
    --accent-soft: #eff6ff;
    --good: #15803d;
    --good-bg: #dcfce7;
    --warn: #b45309;
    --bad: #b91c1c;
    --bad-bg: #fee2e2;
  }}
  * {{ box-sizing: border-box; }}
  body {{
    margin: 0;
    font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, sans-serif;
    background: var(--bg);
    color: var(--ink);
    line-height: 1.45;
  }}
  .wrap {{ max-width: 1180px; margin: 0 auto; padding: 24px 20px 48px; }}
  header {{ margin-bottom: 18px; }}
  h1 {{ font-size: 1.55rem; margin: 0 0 6px; }}
  .sub {{ color: var(--muted); font-size: 0.94rem; margin: 0; }}
  .presets {{
    display: flex; flex-wrap: wrap; gap: 8px; margin: 16px 0 18px;
  }}
  .preset-btn {{
    border: 1px solid var(--border);
    background: var(--card);
    color: var(--ink);
    padding: 7px 12px;
    border-radius: 8px;
    font-size: 0.85rem;
    cursor: pointer;
    font-weight: 500;
  }}
  .preset-btn:hover {{ border-color: var(--accent); color: var(--accent); }}
  .preset-btn.active {{
    background: var(--accent); color: #fff; border-color: var(--accent);
  }}
  .grid {{
    display: grid;
    grid-template-columns: 340px 1fr;
    gap: 18px;
    align-items: start;
  }}
  @media (max-width: 900px) {{
    .grid {{ grid-template-columns: 1fr; }}
  }}
  .panel {{
    background: var(--card);
    border: 1px solid var(--border);
    border-radius: 12px;
    padding: 16px 18px;
  }}
  .ctrl {{ margin-bottom: 14px; }}
  .ctrl:last-child {{ margin-bottom: 0; }}
  .ctrl-head {{
    display: flex; justify-content: space-between; align-items: baseline;
    font-size: 0.88rem; font-weight: 600; margin-bottom: 4px;
  }}
  .ctrl-val {{ color: var(--accent); font-variant-numeric: tabular-nums; }}
  input[type=range] {{ width: 100%; accent-color: var(--accent); cursor: pointer; }}
  select {{
    width: 100%; padding: 6px 8px; border: 1px solid var(--border);
    border-radius: 6px; font-size: 0.88rem; background: #fff;
  }}
  .chk {{
    display: flex; align-items: flex-start; gap: 8px; font-size: 0.86rem;
    cursor: pointer; margin-top: 8px;
  }}
  .chk input {{ margin-top: 3px; accent-color: var(--accent); }}
  .kpis {{
    display: grid;
    grid-template-columns: repeat(5, 1fr);
    gap: 10px;
    margin-bottom: 16px;
  }}
  @media (max-width: 900px) {{ .kpis {{ grid-template-columns: repeat(2, 1fr); }} }}
  .kpi {{
    background: var(--card);
    border: 1px solid var(--border);
    border-radius: 12px;
    padding: 12px 14px;
  }}
  .kpi-label {{ font-size: 0.78rem; color: var(--muted); text-transform: uppercase; letter-spacing: 0.03em; }}
  .kpi-val {{ font-size: 1.65rem; font-weight: 700; margin: 4px 0 2px; font-variant-numeric: tabular-nums; }}
  .kpi-sub {{ font-size: 0.78rem; color: var(--muted); }}
  .section-title {{ font-size: 1rem; font-weight: 650; margin: 0 0 10px; }}
  .tables {{ display: grid; gap: 16px; }}
  table {{ width: 100%; border-collapse: collapse; font-size: 0.86rem; }}
  th, td {{ padding: 7px 8px; border-bottom: 1px solid var(--border); text-align: right; }}
  th:first-child, td:first-child {{ text-align: left; }}
  th {{ color: var(--muted); font-weight: 600; font-size: 0.8rem; }}
  .bar-cell {{ width: 130px; }}
  .bar-bg {{
    background: #edf1f5; border-radius: 999px; height: 9px; overflow: hidden;
  }}
  .bar-fill {{ height: 100%; border-radius: 999px; transition: width 0.12s ease; }}
  .pos {{ color: var(--good); font-weight: 600; }}
  .neg {{ color: var(--bad); font-weight: 600; }}
  .note {{
    margin-top: 14px; padding: 12px 14px; border-radius: 10px;
    background: var(--accent-soft); font-size: 0.84rem; color: #1e3a8a;
  }}
</style>
</head>
<body>
<div class="wrap">
  <header>
    <h1>Project 2050 — FY2040 Worker Take-Home Explorer</h1>
    <p class="sub">Live simulation across all {meta['n_units']:,} CPS worker tax units in Project 2050 (amounts shown in constant 2026 dollars per year).</p>
  </header>

  <div class="presets">
    <button class="preset-btn active" data-preset="booked">Booked G24 B + G30 (54.6%)</button>
    <button class="preset-btn" data-preset="orig">Original 2.25% Target (88.7%)</button>
    <button class="preset-btn" data-preset="novat">Base Settlement, No VAT (69.0%)</button>
    <button class="preset-btn" data-preset="nobias">Booked + Fix VAT Scaling Bias</button>
    <button class="preset-btn" data-preset="passthru50">Booked + 50% Employer Pass-Through</button>
    <button class="preset-btn" data-preset="fullcash">Booked + 50% Pass-Through + Child Benefit</button>
  </div>

  <div class="grid">
    <aside class="panel">
      <div class="ctrl">
        <div class="ctrl-head">
          <span>Health contribution base rate (R)</span>
          <span class="ctrl-val" id="v-R">3.80%</span>
        </div>
        <input type="range" id="R" min="2.00" max="5.00" step="0.05" value="3.80" />
      </div>

      <div class="ctrl">
        <div class="ctrl-head">
          <span>Broad VAT rate</span>
          <span class="ctrl-val" id="v-vat">2.88%</span>
        </div>
        <input type="range" id="vat" min="0.00" max="5.00" step="0.02" value="2.88" />
      </div>

      <div class="ctrl">
        <div class="ctrl-head">
          <span>VAT rebate ($ / adult / VAT point, 2040$)</span>
          <span class="ctrl-val" id="v-reb">$150</span>
        </div>
        <input type="range" id="reb" min="0" max="300" step="25" value="150" />
      </div>

      <div class="ctrl">
        <div class="ctrl-head">
          <span>Rebate income phase-out (single / joint)</span>
        </div>
        <select id="lim">
          <option value="none">No income limit</option>
          <option value="100">$100K / $200K</option>
          <option value="75">$75K / $150K</option>
          <option value="60" selected>$60K / $120K (booked G30)</option>
          <option value="40">$40K / $80K</option>
        </select>
      </div>

      <div class="ctrl">
        <div class="ctrl-head">
          <span>Employer premium wage pass-through</span>
          <span class="ctrl-val" id="v-emp">0%</span>
        </div>
        <input type="range" id="emp" min="0" max="100" step="10" value="0" />
      </div>

      <div class="ctrl">
        <label class="chk">
          <input type="checkbox" id="fixBias" />
          <span>Fix VAT scaling bias (1.41× income vs 1.70× GDP)</span>
        </label>
        <label class="chk">
          <input type="checkbox" id="incTop" checked />
          <span>Count top-end SUR + DED + OUT ($313B)</span>
        </label>
        <label class="chk">
          <input type="checkbox" id="incChild" />
          <span>Include net Child Benefit gain (FAM-1 above CTC)</span>
        </label>
      </div>

      <div class="note">
        <strong>How to read this:</strong> The repo's 54.6% test counts visible health costs plus all new taxes, with 0% wage pass-through from eliminated employer premiums and $0 in non-health cash benefits.
      </div>
    </aside>

    <main>
      <div class="kpis">
        <div class="kpi">
          <div class="kpi-label">All Workers Ahead</div>
          <div class="kpi-val" id="k-all">—</div>
          <div class="kpi-sub">Includes Q5 (top 20%)</div>
        </div>
        <div class="kpi">
          <div class="kpi-label">Q1–Q4 Combined</div>
          <div class="kpi-val" id="k-q14">—</div>
          <div class="kpi-sub">Bottom 75% of workers</div>
        </div>
        <div class="kpi">
          <div class="kpi-label">Below 200% FPL</div>
          <div class="kpi-val" id="k-low">—</div>
          <div class="kpi-sub">19.7% of workers</div>
        </div>
        <div class="kpi">
          <div class="kpi-label">Q4 (Upper-Middle)</div>
          <div class="kpi-val" id="k-q4">—</div>
          <div class="kpi-sub">25.6% of workers</div>
        </div>
        <div class="kpi">
          <div class="kpi-label">Employer-Insured</div>
          <div class="kpi-val" id="k-job">—</div>
          <div class="kpi-sub">66.5% of workers</div>
        </div>
      </div>

      <div class="tables">
        <div class="panel">
          <div class="section-title">By Income / FPL Band (FY2040, 2026$)</div>
          <table id="t-fpl"></table>
        </div>
        <div class="panel">
          <div class="section-title">By Household Quintile (FY2040, 2026$)</div>
          <table id="t-q"></table>
        </div>
        <div class="panel">
          <div class="section-title">By Current Insurance Type (FY2040, 2026$)</div>
          <table id="t-kd"></table>
        </div>
      </div>
    </main>
  </div>
</div>

<script>
const DATA = {data_json};
const M = DATA.meta;
const C = DATA.cols;
const N = M.n_units;

const FPL_LABELS = [
  '1. <138% FPL (exempt)',
  '2. 138–200% FPL',
  '3. 200–250% FPL',
  '4. 250–400% FPL',
  '5. 400% FPL to $100K/$200K',
  '6. Above $100K/$200K (surtax)'
];
const Q_LABELS = ['Q1 (Bottom 20%)', 'Q2', 'Q3', 'Q4', 'Q5 (Top 20%)'];
const KD_LABELS = ['Employer-insured (job)', 'Individual / Marketplace (own)', 'Medicaid', 'Medicare (working)', 'Uninsured'];
const LIMITS = {{
  none: null,
  '100': [100000, 20000, 200000, 40000],
  '75': [75000, 20000, 150000, 40000],
  '60': [60000, 20000, 120000, 40000],
  '40': [40000, 20000, 80000, 40000]
}};

const el = id => document.getElementById(id);

function rebateFactor(agi, fs, lim) {{
  if (!lim) return 1.0;
  const t = fs ? lim[2] : lim[0];
  const w = fs ? lim[3] : lim[1];
  return Math.min(1.0, Math.max(0.0, 1.0 - (agi - t) / w));
}}

function renderTable(tableId, labels, buckets, totW) {{
  const tbl = el(tableId);
  let html = '<thead><tr><th>Group</th><th>Share</th><th>% Ahead</th><th class="bar-cell">Pass Rate</th><th>Avg Net Change</th></tr></thead><tbody>';
  for (let i = 0; i < labels.length; i++) {{
    const b = buckets[i];
    if (!b || b[0] === 0) continue;
    const w = b[0], ok = b[1], df = b[2];
    const pct = 100 * ok / w;
    const avg = df / w; // + means pays more, - means saves
    const cls = avg <= 0 ? 'pos' : 'neg';
    const sign = avg <= 0 ? '-' : '+';
    const color = pct >= 80 ? '#15803d' : (pct >= 60 ? '#2563eb' : (pct >= 45 ? '#d97706' : '#dc2626'));
    html += `<tr>
      <td>${{labels[i]}}</td>
      <td>${{(100 * w / totW).toFixed(1)}}%</td>
      <td><strong>${{pct.toFixed(1)}}%</strong></td>
      <td class="bar-cell"><div class="bar-bg"><div class="bar-fill" style="width:${{pct.toFixed(1)}}%;background:${{color}}"></div></div></td>
      <td class="${{cls}}">${{sign}}$${{Math.abs(Math.round(avg)).toLocaleString()}}/yr</td>
    </tr>`;
  }}
  html += '</tbody>';
  tbl.innerHTML = html;
}}

function update() {{
  const R = parseFloat(el('R').value);
  const vat = parseFloat(el('vat').value);
  const rebPerPt = parseFloat(el('reb').value);
  const lim = LIMITS[el('lim').value];
  const empPct = parseFloat(el('emp').value) / 100.0;
  const fixBias = el('fixBias').checked;
  const incTop = el('incTop').checked;
  const incChild = el('incChild').checked;

  el('v-R').textContent = R.toFixed(2) + '%';
  el('v-vat').textContent = vat.toFixed(2) + '%';
  el('v-reb').textContent = '$' + rebPerPt;
  el('v-emp').textContent = Math.round(empPct * 100) + '%';

  const vatEff = fixBias ? vat * M.bias_ratio : vat;
  const rebAdult = vat * rebPerPt / M.price_2040;
  const topK = incTop ? (M.top_bn * 1e9 / M.price_2040 / M.excess_total) : 0.0;

  let totW = 0, totOk = 0, lowW = 0, lowOk = 0;
  const byF = Array.from({{length: 6}}, () => [0, 0, 0]);
  const byQ = Array.from({{length: 5}}, () => [0, 0, 0]);
  const byK = Array.from({{length: 5}}, () => [0, 0, 0]);

  for (let i = 0; i < N; i++) {{
    const w = C.w[i];
    const plan = C.p0[i] + R * C.pr[i];
    const rf = rebateFactor(C.agi[i], C.fs[i], lim);
    const extra = vatEff * C.vpt[i] - rebAdult * rf * C.nad[i] + topK * C.exc[i];
    const offset = empPct * C.emp[i] + (incChild ? C.chd[i] : 0.0);
    const diff = (plan + extra - offset) - C.tod[i];
    const ok = diff <= 0 ? 1 : 0;

    totW += w;
    totOk += w * ok;
    const fb = C.fb[i];
    if (fb <= 1) {{ lowW += w; lowOk += w * ok; }}

    byF[fb][0] += w; byF[fb][1] += w * ok; byF[fb][2] += w * diff;
    const qi = C.q[i] - 1;
    byQ[qi][0] += w; byQ[qi][1] += w * ok; byQ[qi][2] += w * diff;
    const ki = C.kd[i];
    byK[ki][0] += w; byK[ki][1] += w * ok; byK[ki][2] += w * diff;
  }}

  const q14W = byQ[0][0] + byQ[1][0] + byQ[2][0] + byQ[3][0];
  const q14Ok = byQ[0][1] + byQ[1][1] + byQ[2][1] + byQ[3][1];
  el('k-all').textContent = (100 * totOk / totW).toFixed(1) + '%';
  el('k-q14').textContent = (100 * q14Ok / q14W).toFixed(1) + '%';
  el('k-low').textContent = (100 * lowOk / lowW).toFixed(1) + '%';
  el('k-q4').textContent = (100 * byQ[3][1] / byQ[3][0]).toFixed(1) + '%';
  el('k-job').textContent = (100 * byK[0][1] / byK[0][0]).toFixed(1) + '%';

  renderTable('t-fpl', FPL_LABELS, byF, totW);
  renderTable('t-q', Q_LABELS, byQ, totW);
  renderTable('t-kd', KD_LABELS, byK, totW);
}}

const PRESETS = {{
  booked:     {{ R: 3.80, vat: 2.88, reb: 150, lim: '60',   emp: 0,  fixBias: false, incTop: true,  incChild: false }},
  orig:       {{ R: 2.25, vat: 0.00, reb: 150, lim: 'none', emp: 0,  fixBias: false, incTop: false, incChild: false }},
  novat:      {{ R: 3.80, vat: 0.00, reb: 150, lim: '60',   emp: 0,  fixBias: false, incTop: false, incChild: false }},
  nobias:     {{ R: 3.80, vat: 2.88, reb: 150, lim: '60',   emp: 0,  fixBias: true,  incTop: true,  incChild: false }},
  passthru50: {{ R: 3.80, vat: 2.88, reb: 150, lim: '60',   emp: 50, fixBias: true,  incTop: true,  incChild: false }},
  fullcash:   {{ R: 3.80, vat: 2.88, reb: 150, lim: '60',   emp: 50, fixBias: true,  incTop: true,  incChild: true }}
}};

document.querySelectorAll('.preset-btn').forEach(btn => {{
  btn.addEventListener('click', () => {{
    document.querySelectorAll('.preset-btn').forEach(b => b.classList.remove('active'));
    btn.classList.add('active');
    const p = PRESETS[btn.dataset.preset];
    el('R').value = p.R;
    el('vat').value = p.vat;
    el('reb').value = p.reb;
    el('lim').value = p.lim;
    el('emp').value = p.emp;
    el('fixBias').checked = p.fixBias;
    el('incTop').checked = p.incTop;
    el('incChild').checked = p.incChild;
    update();
  }});
}});

['R', 'vat', 'reb', 'lim', 'emp', 'fixBias', 'incTop', 'incChild'].forEach(id => {{
  el(id).addEventListener('input', () => {{
    document.querySelectorAll('.preset-btn').forEach(b => b.classList.remove('active'));
    update();
  }});
  el(id).addEventListener('change', update);
}});

update();
</script>
</body>
</html>
"""
    out = Path('/Users/espenswanson/Documents/Gemini/take-home-explorer.html')
    out.write_text(html)
    print(f'Wrote {out} ({out.stat().st_size / 1024:.1f} KB) for {meta["n_units"]:,} worker units')


if __name__ == '__main__':
    main()
