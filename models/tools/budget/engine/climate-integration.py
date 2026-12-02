"""Consume decided Package A/O5 annual accounts, nominal $B; no aggregate double count.
The research export remains a delta against the pre-Package-A $150 baseline.
"""
import hashlib, json
from pathlib import Path
import os as _os, sys as _sys
# Moved to models/tools/budget/engine/ (stage H step H4). The shared input readers (inputs.py, scenarios.py) stay in
# models/tools/, which the household model also reads; run-all.sh copies them beside this file in build/.
_TOOLS = _os.path.normpath(_os.path.join(_os.path.dirname(_os.path.abspath(__file__)), "..", ".."))
if not _os.path.exists(_os.path.join(_os.path.dirname(_os.path.abspath(__file__)), "inputs.py")) and _TOOLS not in _sys.path:
    _sys.path.append(_TOOLS)
from inputs import path, offset_rate, read
CONFIG=json.loads(Path(path('climate-adoption.json')).read_text())
ROOT=Path(path('climate-adoption.json')).resolve().parents[3]
SOURCE=ROOT/CONFIG['source']
if hashlib.sha256(SOURCE.read_bytes()).hexdigest()!=CONFIG['source_sha256']:
    raise ValueError('Climate pricing export changed: explicitly reconcile climate-adoption.json before consumption')
DATA=json.loads(SOURCE.read_text()); CASE=CONFIG['case']
ITEMS={r['id']:r for r in DATA['budget']['items']}

def item(i,y,case=CASE):
    if y<2030:return 0.
    return ITEMS[i]['path_bn'][case][str(min(y,2050))]*1.022**max(0,y-2050)

# DEC-2026-12-02-05 (A3): the carbon fee is first charged in January 2031 (carbon-parameters.csv c1_first_year), so the
# O5 account's fee-linked flows (process receipts, the combustion change, the added receipts, the dividend and its
# diversion, the transition share and the offset on them) are zero before it; the general fund's net cost takes the
# receipts it no longer gets (CXP and CLI-2O below fall to zero), so delta_rows still adds to the account.
FEE_LINKED=('added_receipts_bn','process_receipts_bn','combustion_receipts_change_bn','dividend_bn','dividend_vs_d7_bn',
            'process_dividend_diversion_bn','transition_allocation_bn','cx_cost_bn')
FIRST_FEE_YEAR=int(float(next((r['value'] for r in read('carbon-parameters.csv') if r['key']=='c1_first_year'),2030)))

def account(y,case=CASE):
    annual=DATA['budget']['payment']['O5']['cases'][case]['annual']
    if y<2030:return {k:0. for k in annual['2030']}
    # Explicit constant-real-flow extension, not a new emissions projection.
    a={k:v*1.022**max(0,y-2050) for k,v in annual[str(min(y,2050))].items()}
    if y<FIRST_FEE_YEAR:
        a['general_fund_net_cost_bn']-=offset_rate(y)*a['added_receipts_bn']+a['dividend_bn']-a['added_receipts_bn']
        a.update({k:0. for k in FEE_LINKED})
    return a

def delta_rows(y,case=CASE):
    a=account(y,case)
    rows={rid:item(i,y,case) for i,rid in CONFIG['item_rows'].items()}
    rows.update({rid:share*item('credits',y,case) for rid,share in CONFIG['credit_split'].items()})
    # CXP at JCT's offset rate (excise-offset.csv, DEC-2026-11-12-08). The pinned export computes its O5
    # accounts at the same rate since its rebuild (#289), so the booking and the export now agree.
    rows['CXP']=offset_rate(y)*a['added_receipts_bn']
    rows['CLI-2O']=a['dividend_bn']-a['added_receipts_bn']
    return rows

def capital_tn(case=CASE):return sum(account(y,case)['d4b_net_cost_bn'] for y in range(2030,2040))/1000

def apply(rows,B,row_path,profiles):
    """Replace changed row paths once; retain the baseline profile before adding exact deltas."""
    for r in rows:
        rid=r['id']
        if rid not in delta_rows(2030):continue
        baseline=(row_path(B,CONFIG['legacy_gf_tn'][rid],profiles[rid],rid)
                  if rid in CONFIG['legacy_gf_tn'] else {y:0 for y in B})
        expected=sum(r['gf'][y] for y in range(2030,2040))
        for key in ('gf','uni'):
            r[key]={y:baseline[y]+delta_rows(y)[rid] for y in r[key]}
        if abs(sum(r['gf'][y] for y in range(2030,2040))-expected)>0.001:
            raise ValueError('Climate annual/ledger calibration mismatch: '+rid)
    return rows

def disclosure():
    return {'CLI-7C_contingent_liability_bn':CONFIG['contingent_liability_bn'],
            'contingent_scored':False,'climate_case':CASE,
            'climate_post2050_assumption':CONFIG['post2050']}
