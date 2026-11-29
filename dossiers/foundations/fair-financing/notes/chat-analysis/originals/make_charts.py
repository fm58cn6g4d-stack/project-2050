import json
from pathlib import Path

ROOT=Path(__file__).parent
OUT=ROOT/'output'
D=json.loads((OUT/'data.json').read_text())
AN={r['year']:r for r in D['annual']}
FMT={'style':'decimal','maximumFractionDigits':2}
PCT={'style':'percent','maximumFractionDigits':1}
def chart(cid,title,spec,rows,description='',height=300):
    return dict(id=cid,title=title,spec=spec,rows=rows,description=description,height=height)
def block(key,config):
    return '<script type="application/json" data-viz-chart data-state="'+key+'">'+json.dumps(config,ensure_ascii=False).replace('<','\\u003c')+'</script>'

money=[]
for year in [2030,2035,2040,2050,2056]:
    for side in ['revenue','spending']:
        groups=D['drivers'][str(year)][side]
        rows=[{'Category':k,'USD trillions':v/1000} for k,v in sorted(groups.items(),key=lambda kv:kv[1],reverse=True)]
        c=chart('money-drivers',('Revenue changes' if side=='revenue' else 'Primary spending changes')+' in FY'+str(year),
            dict(type='horizontalBar',y='Category',x='USD trillions',xLabel='Nominal $ trillions per year, versus current law',showValues=True,valueFormat=FMT),rows,
            'Net audit categories; negative spending values are savings. Matched dedicated flows are presentation proxies. Health shifts private payments into federal accounts.',430 if side=='revenue' else 390)
        money.append(block(str(year)+'-'+side,c))
(OUT/'money.payload').write_text('\n'.join(money))

budget=[]
for units in ['gdp','dollars']:
    configs=[]
    for metric in ['debt','deficit']:
        rows=[]
        for y in range(2029,2057):
            a=AN[y];b=D['baseline'][str(y)]
            bp=b['base_debt'] if metric=='debt' else b['base_deficit']
            factor=1/a['gdp_bn'] if units=='gdp' else .001
            rows.append({'FY':y,'Booked plan':a[metric+'_bn']*factor,'Current law':bp*factor})
        configs.append(chart('budget-'+metric,('Debt held by the public' if metric=='debt' else 'Annual federal deficit'),
            dict(type='line',x='FY',y=['Booked plan','Current law'],xScale='linear',xLabel='Fiscal year',yLabel='Share of GDP' if units=='gdp' else 'Nominal $ trillions',valueFormat=PCT if units=='gdp' else FMT),rows,
            'Whole federal budget. Public debt excludes intragovernmental holdings; this is not gross national debt.',280))
    budget.append(block(units,{'charts':configs}))
(OUT/'budget.payload').write_text('\n'.join(budget))

funds=[]
labels={'ss':'Combined Social Security (OASDI)','education':'Education and child care','leave':'Paid leave','health_fund':'New health fund','hi':'Medicare Hospital Insurance before fold-in'}
descriptions={
 'ss':'Integrated mixed-case package, including SS-5 and the SS-7 fallback; SSA economic basis. Model depletion 2093; no joint SSA package score.',
 'education':'Includes general-fund grants as well as the phased 1.65-point payroll contribution. Reserve is not a measure of total program cost.',
 'leave':'Integrated high-take-up case; contribution rises from 0.60% to 1.10% of covered payroll. No Treasury loan in this case.',
 'health_fund':'New reserve only, excluding baseline health flows and HI’s pre-fold credit. General-fund transfers continue; reserve interest is not modeled.',
 'hi':'Shown only through FY2034: the plan folds HI into the new health account in 2035. Post-2035 HI depletion in legacy outputs is a comparison, not a separate operating plan fund.'}
for key in labels:
    if key=='health_fund':
        rows=[{'FY':y,'Reserve':AN[y]['health_fund_reserve_bn']} for y in range(2030,2057)]
    else:
        rows=[{'FY':r['year'],'Reserve':r['reserve']} for r in D['funds'][key]['rows'] if 2029<=r['year']<=(2034 if key=='hi' else 2056)]
    c=chart('fund-reserve',labels[key]+' reserve',dict(type='line',x='FY',y='Reserve',xScale='linear',xLabel='Fiscal year',yLabel='Nominal $ billions, fund’s own economic basis',showLegend=False,valueFormat=FMT),rows,descriptions[key],300)
    funds.append(block(key,c))
(OUT/'funds.payload').write_text('\n'.join(funds))

households=[]
for mode in ['levels','shares','changes']:
    if mode=='levels':
        rows=[{'Fifth':r['group'],'Baseline expanded cash income':r['before'],'Income plus net-valued-benefit proxy':r['after_proxy']} for r in D['households']]
        title='Income and an illustrative resource overlay';spec=dict(type='bar',x='Fifth',y=['Baseline expanded cash income','Income plus net-valued-benefit proxy'],yLabel='Nominal dollars per household per year',valueFormat={'style':'currency','currency':'USD','maximumFractionDigits':0})
    elif mode=='shares':
        rows=[{'Fifth':r['group'],'Share of model baseline income':r['before_share']/100,'Share of resource proxy':r['after_proxy_share']/100} for r in D['households']]
        title='Shares within the model’s household universe';spec=dict(type='bar',x='Fifth',y=['Share of model baseline income','Share of resource proxy'],yLabel='Share of corresponding modeled total',valueFormat=PCT)
    else:
        rows=[{'Fifth':r['group'],'Net valued benefits':r['delta']} for r in D['households']]
        title='Booked net valued benefits by household fifth';spec=dict(type='bar',x='Fifth',y='Net valued benefits',yLabel='Nominal $ per household per year, FY2030–39 average',valueFormat={'style':'currency','currency':'USD','maximumFractionDigits':0},showValues=True)
    c=chart('household-chart',title,spec,rows,'Fixed baseline quintiles of equal household counts. Baseline income uses FY2034–35 midpoint values; benefits average FY2030–39. The overlay is not earnings or actual after-tax income. Omitted adopted policies and survey top-income undercoverage limit the result.',320)
    households.append(block(mode,c))
(OUT/'households.payload').write_text('\n'.join(households))

rows=[{'Financing case':'Booked: VAT 2.88%','Debt / GDP':AN[2056]['debt_gdp']/100}]
for k,label in [('half_vat','VAT 1.44%'),('half_vat_early','VAT 1.44% + $300B early delivery'),('no_vat','No VAT or VAT rebate')]:
    r=next(r for r in D['sensitivities'][k]['rows'] if r['year']==2056)
    rows.append({'Financing case':label,'Debt / GDP':r['debt_gdp']/100})
rows.append({'Financing case':'Current law','Debt / GDP':D['baseline']['2056']['base_debt_pct']/100})
c=chart('strategy-chart','FY2056 debt under mechanical financing comparisons',dict(type='horizontalBar',y='Financing case',x='Debt / GDP',xLabel='Debt held by the public / GDP',showValues=True,valueFormat=PCT),rows,'Illustrations, not adopted or fully rescored alternatives. GDP and marginal interest rates fixed. Half-rate case halves the rebate too. Early delivery adds $100B in each FY2030–32. Exact debt target is missed; stress and household checks must be rerun.',260)
(OUT/'strategy.payload').write_text(block('strategy',c))

# All authored HTML files start as literal fragments. Insert only strict JSON payloads.
for name in ['money','budget','funds','households','strategy']:
    path=OUT/(name+'.html')
    if path.exists():
        text=path.read_text();marker='<!-- CHART_PAYLOAD -->'
        if marker in text: path.write_text(text.replace(marker,(OUT/(name+'.payload')).read_text()))
print('Generated 22 fixed chart states; all chart rows preserve source values.')
