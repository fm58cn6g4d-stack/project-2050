import csv, json, math
from pathlib import Path
from collections import defaultdict

ROOT=Path(__file__).parent
SRC=ROOT/'source'
OUT=ROOT/'output'
OUT.mkdir(exist_ok=True)
SHA='b41ab8ad114eb294cba8b1868dbf5230616c61ac'
R=json.loads((SRC/'models/data/recovery-budget.json').read_text())
H=json.loads((SRC/'models/tools/household/results.json').read_text())
M=R['cases']['mixed']
annual={r['year']:r for r in M['rows']}
audit=[r for r in csv.DictReader((SRC/'legacy/sources/recovery-budget-audit.csv').open()) if r['case']=='mixed']

def sid(line,n): return line.startswith('Settlement S%02d:'%n)
def revenue_group(line):
    if line in ['HCU','HCW','HCA','HCP','HCH'] or any(sid(line,n) for n in [2,3,6]): return 'Household health contribution, net of replaced taxes'
    if line in ['HEC','HEX']: return 'Employer health contribution, net of tax offset'
    if line=='HX': return 'Taxes on former employer premiums converted to pay'
    if line.startswith('SS actual'): return 'Social Security reforms, net of income-tax offset'
    if line.startswith('EDU replacement'): return 'Education payroll contribution, net of tax offset'
    if line.startswith('Paid leave'): return 'Paid-leave contributions, net of tax offset'
    if sid(line,15): return 'VAT, net of displaced income and payroll taxes'
    if line=='New indexed income contributions' or sid(line,14): return 'AGI surtaxes'
    if line=='Matched dedicated uses (gross presentation proxy)': return 'Dedicated receipts matched to spending'
    if line in ['G1','G5','G7','HS4']: return 'Corporate rate, minimum, buyback and foreign-income taxes'
    if line=='HS2' or sid(line,4): return 'Wealth tax, after stack cap'
    if line in ['G3','G6','G9','G11','H1a','H1b','G10','HS1','HS3','GX','G8','C18','C35','C38','C39','C40','C41','C43'] or any(sid(line,n) for n in [1,10,12,13]) or line=='IRS yield allowance with smaller capacity budget': return 'Other income, capital, estate, financial taxes and enforcement'
    return 'Other fees, environmental receipts and tax offsets'

def spending_group(line):
    if line.startswith('HLT-') and int(line.split('-')[1])<=8 or line=='HI H1a and Part A HLT-6 share': return 'Health coverage and health savings'
    if line in ['HLT-9','HLT-10','HLT-11'] or sid(line,5): return 'Long-term care, net of states’ payment'
    if line.startswith('EDU-') or line=='FAM-2' or line.startswith('EDU replacement'): return 'Education, child care and pre-K'
    if line=='FAM-1' or line.startswith('INC-'): return 'Child benefit and income security'
    if line.startswith('Paid leave'): return 'Paid-leave benefits and administration'
    if line.startswith('HOU-') or line=='housing_extra' or sid(line,11): return 'Housing'
    if line.startswith('CLI-') or sid(line,17): return 'Clean power, excluding matched dedicated uses'
    if line=='Matched dedicated uses (gross presentation proxy)': return 'Spending matched to dedicated receipts'
    if sid(line,7) or sid(line,8): return 'Defense savings'
    if sid(line,16): return 'VAT rebate'
    return 'Other programs, capacity and spending adjustments'

drivers={}
for y in range(2029,2057):
    rev=defaultdict(float); spend=defaultdict(float)
    for r in audit:
        if int(r['year'])!=y: continue
        rev[revenue_group(r['line'])]+=float(r['revenue_change_bn'])
        spend[spending_group(r['line'])]+=float(r['primary_outlay_change_bn'])
    assert abs(sum(rev.values())-annual[y]['revenue_change_bn'])<1e-7
    assert abs(sum(spend.values())-annual[y]['primary_outlay_change_bn'])<1e-7
    drivers[y]={'revenue':dict(rev),'spending':dict(spend)}

qg=next(v['model'] for k,v in H['provisions']['scenarios'].items() if k.startswith('Q-G.'))
inc=H['provisions']['group_income_mid_window']
base_total=sum(inc['Q'+str(q)] for q in range(1,6))
proxy_total=sum(inc['Q'+str(q)]+qg['Q'+str(q)]['net'] for q in range(1,6))
households=[]
for q in range(1,6):
    k='Q'+str(q); before=inc[k]; delta=qg[k]['net']; after=before+delta
    households.append(dict(group=k,before=before,benefit=qg[k]['benefit'],cost=qg[k]['cost'],delta=delta,after_proxy=after,
        change_pct=100*delta/before,before_share=100*before/base_total,after_proxy_share=100*after/proxy_total))
assert abs(sum(x['before_share'] for x in households)-100)<1e-9
assert abs(sum(x['after_proxy_share'] for x in households)-100)<1e-9

# Infer the marginal rates from the model's committed incremental-debt recurrence,
# then verify that recurrence before using it for mechanical financing sensitivities.
prev=0.0; rates={}
for y in sorted(annual):
    r=annual[y]; p=r['program_primary_bn']; interest=r['interest_bn']-r['baseline_interest_bn']
    denom=prev+p/2
    rate=interest/denom if abs(denom)>1e-8 else 0
    if y>=2029: assert 0<rate<0.15
    new=prev+p+interest
    assert abs(new-(r['debt_bn']-r['baseline_debt_bn']))<1e-6
    rates[y]=rate;prev=new

paths=list(csv.DictReader((SRC/'models/data/inputs/settlement-paths.csv').open()))
vat=next(r for r in paths if r['id']=='S15');rebate=next(r for r in paths if r['id']=='S16')
net_vat={y:-float(vat['y'+str(y)])-float(rebate['y'+str(y)]) for y in annual}
def sensitivity(label,primary):
    debt_delta=0;rows=[]
    for y in sorted(annual):
        p=primary.get(y,0); interest=rates[y]*debt_delta+rates[y]*p/2;debt_delta+=p+interest
        a=annual[y]
        rows.append(dict(year=y,primary_cost_bn=p,extra_interest_bn=interest,extra_debt_bn=debt_delta,
            debt_gdp=(a['debt_bn']+debt_delta)/a['gdp_bn']*100,
            deficit_bn=a['deficit_bn']+p+interest,
            agenda_gf_gap_bn=a['agenda_gf_primary_bn']+p))
    return dict(label=label,rows=rows)
sens={
    'no_vat':sensitivity('No VAT and no VAT rebate; all other policies unchanged',net_vat),
    'half_vat':sensitivity('VAT 1.44%, rebate per point unchanged; all other policies unchanged',{y:v/2 for y,v in net_vat.items()}),
    'early_delivery':sensitivity('Illustrative extra $100B in each FY2030–32, financed by borrowing',{y:100 if 2030<=y<=2032 else 0 for y in annual}),
    'half_vat_early':sensitivity('VAT 1.44%, proportional rebate, plus extra $100B in each FY2030–32',{y:v/2+(100 if 2030<=y<=2032 else 0) for y,v in net_vat.items()}),
}

for r in annual.values():
    assert abs(r['revenue_bn']+r['deficit_bn']-r['outlays_bn'])<1e-6
    assert abs(r['primary_outlays_bn']+r['interest_bn']-r['outlays_bn'])<1e-6

data=dict(sha=SHA,annual=list(annual.values()),baseline=R['baseline'],drivers=drivers,households=households,
    funds={k:M[k] for k in ['education','ss','hi','leave','health_fund']},sensitivities=sens,
    notes={
      'income':'Expanded cash income at the FY2034–35 midpoint plus FY2030–39 average net valued benefits is an illustrative resource overlay, not projected earnings or actual after-tax income. Fixed baseline household quintiles, equal household counts. No re-ranking.',
      'debt':'Debt held by the public; gross federal debt is not modeled. Nominal fiscal-year dollars.',
      'ss':'Combined OASDI in the integrated mixed case, including SS-5, joint-interaction allowance and SS-7 fallback; own SSA economic basis. Not a joint SSA score.',
      'audit':'Grouped audit lines reconcile exactly to committed revenue and primary spending changes; matched gross flows are presentation proxies, not new deficit savings.',
      'sensitivity':'Independent mechanical arithmetic using the committed model’s marginal interest recurrence; GDP, rates, all other taxes and benefits held unchanged. No behavioral, inflation, political or dynamic rate feedback. Not adopted policy or an official score.'})
(OUT/'data.json').write_text(json.dumps(data,indent=2))
for name,rows in [('budget',list(annual.values())),('household-resource-proxy',households)]:
    with (OUT/(name+'.csv')).open('w',newline='') as f:
        w=csv.DictWriter(f,fieldnames=list(rows[0]));w.writeheader();w.writerows(rows)
with (OUT/'financial-drivers.csv').open('w',newline='') as f:
    w=csv.writer(f);w.writerow(['year','side','category','nominal_bn'])
    for y,dd in drivers.items():
        for side,groups in dd.items():
            for group,value in groups.items():w.writerow([y,side,group,value])
print('Verified: audit sums, budget identities, debt recurrence, income-share denominators.')
print('HOUSEHOLDS',json.dumps(households,indent=2))
for y in [2030,2035,2040,2056]:print('DRIVERS',y,json.dumps(drivers[y],indent=2))
for k,s in sens.items():
    print('SENSITIVITY',k)
    for r in s['rows']:
        if r['year'] in [2040,2050,2056]:print({k:round(v,3) if isinstance(v,float) else v for k,v in r.items()})
