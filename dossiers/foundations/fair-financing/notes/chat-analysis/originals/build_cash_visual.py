import json,math
from pathlib import Path
root=Path('/workspace/project-2050-fy2029')
data=json.loads((root/'models/data/fy2029-cash-estimates.json').read_text())
base={r['year']:r for r in json.loads((root/'models/data/recovery-budget.json').read_text())['cases']['mixed']['rows']}
p=Path('/workspace/analysis-2050/output/fy2029-cash-picture.html')
text=p.read_text();blocks=[];readouts={};configs={}
labels={'debt':'Debt held by the public','deficit':'Overall annual deficit','revenue':'Federal revenue','outlays':'Federal spending'}
for name,case in data['cases'].items():
 by={r['year']:r for r in case['rows']}
 readouts[name]={'primary':by[2029]['primary_change_bn'],'debt':by[2056]['debt_pct_gdp'],'added':by[2056]['debt_change_bn']}
 for metric,label in labels.items():
  rows=[]
  for r in case['rows']:
   old=base[r['year']];g=r['gdp_bn']
   law={'debt':old['baseline_debt_bn'],'deficit':r['baseline_deficit_bn'],'revenue':old['baseline_revenue_bn'],'outlays':old['baseline_primary_outlays_bn']+old['baseline_interest_bn']}[metric]
   values=[law/g,old[metric+'_bn']/g,r[metric+'_bn']/g]
   assert all(math.isfinite(v) for v in values)
   rows.append([r['year']]+values)
  config={'id':'fy29-budget','title':label+' as a share of GDP','description':'Current law, booked Project2050, and the selected unbooked first-year-delivery estimate. GDP grows each year.','height':330,
          'spec':{'type':'line','x':'FY','y':['Current law','Booked plan','Working scenario'],'xLabel':'Fiscal year','yLabel':'Share of GDP','showLegend':True,'startAtZero':True,'valueFormat':{'style':'percent','maximumFractionDigits':2},'colors':{'Working scenario':'var(--chart-1)','Booked plan':'var(--chart-2)','Current law':'var(--chart-3)'}},
          'columns':['FY','Current law','Booked plan','Working scenario'],'rows':rows}
  configs[name+'|'+metric]=config
for metric in labels:
 maximum=max(v for key,c in configs.items() if key.endswith('|'+metric) for row in c['rows'] for v in row[1:])
 for key,c in configs.items():
  if key.endswith('|'+metric):c['spec']['yDomain']=[0,math.ceil(maximum*1.05*100)/100]
for key,config in configs.items():
 blocks.append('<script type="application/json" data-viz-chart data-key="'+key+'">'+json.dumps(config,separators=(',',':')).replace('<','\\u003c')+'</script>')
blocks.append('<script type="application/json" data-readouts>'+json.dumps(readouts,separators=(',',':'))+'</script>')
assert '<!-- CHART_PAYLOADS -->' in text
p.write_text(text.replace('<!-- CHART_PAYLOADS -->','\n'.join(blocks)))
assert p.stat().st_size<1_000_000
print(len(configs),'fixed control configurations;',len(readouts),'readouts;',p.stat().st_size,'bytes')
