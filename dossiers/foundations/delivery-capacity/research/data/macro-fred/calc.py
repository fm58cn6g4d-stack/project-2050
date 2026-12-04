import csv,os
import os; D=os.path.join(os.path.dirname(os.path.abspath(__file__)), '')
def L(s):
    r=list(csv.reader(open(D+s+'.csv')))[1:]
    return {a:float(b) for a,b in r if b not in('','.')}
def yavg(s,y):
    d=L(s); v=[x for k,x in d.items() if k.startswith(str(y))]; return sum(v)/len(v)
def pt(s,d): return L(s)[d]
def pch(s,a,b): d=L(s); return (d[b]/d[a]-1)*100
def ann(s,a,b,yrs): d=L(s); return ((d[b]/d[a])**(1/yrs)-1)*100
print('== annual: defense/GDP, fed exp/GDP(NIPA), unrate, CPI dec/dec, TB3MS, gap')
gdp=L('GDP');fd=L('FDEFX');fe=L('FGEXPND');g1=L('GDPC1');gp=L('GDPPOT');cpi=L('CPIAUCSL')
for y in list(range(1948,1956))+list(range(1963,1972))+list(range(1978,1988))+list(range(2018,2025)):
    q=[k for k in gdp if k.startswith(str(y))]
    dsh=sum(fd[k] for k in q)/sum(gdp[k] for k in q)*100
    esh=sum(fe[k] for k in q)/sum(gdp[k] for k in q)*100
    gap=[(g1[k]/gp[k]-1)*100 for k in q if k in gp]
    gap=sum(gap)/len(gap) if gap else float('nan')
    c=(cpi[f'{y}-12-01']/cpi[f'{y-1}-12-01']-1)*100
    ca=(yavg('CPIAUCSL',y)/yavg('CPIAUCSL',y-1)-1)*100
    extra=''
    for s in ['FEDFUNDS','GS10','NROU']:
        try: extra+=f' {s}={yavg(s,y):.2f}'
        except Exception: pass
    for s in ['FYONGDA188S','FYFSGDA188S']:
        try: extra+=f' {s}={L(s)[f"{y}-01-01"]:.1f}'
        except Exception: pass
    try: extra+=f' corePCEdd={(pt("PCEPILFE",f"{y}-12-01")/pt("PCEPILFE",f"{y-1}-12-01")-1)*100:.1f}'
    except Exception: pass
    print(f'{y} def/GDP={dsh:.1f} fedexp/GDP={esh:.1f} U={yavg("UNRATE",y):.1f} CPIdecdec={c:.1f} CPIavg={ca:.1f} TB3={yavg("TB3MS",y):.2f} gap={gap:.1f}{extra}')
print('== Korean detail')
print('CPI Jun50->Feb51 %',pch('CPIAUCSL','1950-06-01','1951-02-01'),'12m to Feb51',pch('CPIAUCSL','1950-02-01','1951-02-01'))
for q in ['1950-04-01','1951-01-01','1952-01-01','1953-04-01','1953-07-01']: print(q,'def/GDP',fd[q]/gdp[q]*100,'gap',(g1[q]/gp[q]-1)*100)
print('U min 1953',min((v,k) for k,v in L('UNRATE').items() if k[:4]=='1953'))
print('== Vietnam detail')
for q in ['1965-04-01','1967-01-01','1968-04-01','1969-10-01']: print(q,'def/GDP',fd[q]/gdp[q]*100,'gap',(g1[q]/gp[q]-1)*100)
for a,b in [('1964-12-01','1965-12-01'),('1968-12-01','1969-12-01')]: print('coreCPI',b,pch('CPILFESL',a,b))
print('FF 1965-01',pt('FEDFUNDS','1965-01-01'),'1969-08',pt('FEDFUNDS','1969-08-01'),'GS10 65-01',pt('GS10','1965-01-01'),'69-12',pt('GS10','1969-12-01'))
print('== 2021-22')
for q in ['2019-10-01','2020-04-01','2021-01-01','2021-10-01','2022-01-01','2022-10-01','2023-10-01']: print(q,'gap',(g1[q]/gp[q]-1)*100)
print('GDP 2021 nominal avg',yavg('GDP',2021),'1900/GDP2021 %',1900/yavg('GDP',2021)*100, 'GDP2020',yavg('GDP',2020))
for b in ['2021-02-01','2021-12-01','2022-02-01','2022-06-01','2022-09-01','2022-12-01','2023-12-01']:
    y=int(b[:4]); a=f'{y-1}{b[4:]}'
    print(b,'corePCE yoy',round(pch('PCEPILFE',a,b),2),'PCE yoy',round(pch('PCEPI',a,b),2),'CPI yoy',round(pch('CPIAUCSL',a,b),2),'U',pt('UNRATE',b),'FF',pt('FEDFUNDS',b),'GS10',pt('GS10',b))
print('== Construction')
def cmp(a,b,ser):
    for s in ser:
        try: print(f'  {s} {a}->{b}: {pch(s,a,b):.1f}%')
        except Exception as e: print('  ',s,'n/a',e)
cmp('2003-12-01','2006-12-01',['CES2000000008','AHETPI','WPUSI012011','CPIAUCSL','PCEPI'])
cmp('2004-12-01','2006-12-01',['PCU236221236221'])
cmp('2020-12-01','2023-12-01',['CES2000000008','AHETPI','CES2000000003','CES0500000003','WPUSI012011','PCU236221236221','WPUIP2312301','CPIAUCSL','PCEPI','ECICONWAG' if 0 else 'CPILFESL'])
cmp('2020-12-01','2022-12-01',['WPUSI012011','PCU236221236221','WPUIP2312301','CPIAUCSL','CES2000000003','CES0500000003'])
cmp('2020-10-01','2023-10-01',['ECICONWAG','CIU2020000000000I','CIU2026200000000I'])
cmp('2003-10-01','2006-10-01',['ECICONWAG','CIU2020000000000I'])
cmp('2008-12-01','2010-12-01',['WPUSI012011','CES2000000008','AHETPI','CPIAUCSL','PCU236221236221'])
print('== Transformers')
cmp('2020-01-01','2024-12-01',['PCU335311335311','WPU1174','CPIAUCSL'])
cmp('2020-12-01','2024-12-01',['PCU335311335311','WPU1174','CPIAUCSL'])
cmp('2020-01-01','2026-10-01',['PCU335311335311','WPU1174','CPIAUCSL'])
cmp('2015-01-01','2020-01-01',['PCU335311335311','WPU1174','CPIAUCSL'])
print('== Health/educ AHE all employees, tuition+childcare CPI')
cmp('2020-12-01','2023-12-01',['CES6500000003','CES0500000003','CUSR0000SEEB'])
print('home health emp',pt('CES6562160001','2020-02-01'),pt('CES6562160001','2021-12-01'),pt('CES6562160001','2023-12-01'),'childcare emp',pt('CES6562440001','2020-02-01'),pt('CES6562440001','2021-12-01'),pt('CES6562440001','2023-12-01'))
