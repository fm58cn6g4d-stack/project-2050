"""Turns the page's money from the model's 2025 dollars into 2026 dollars. The model, its inputs and its saved runs stay in 2025 dollars.
Consumer prices, BLS CPI-U (data/cpi_monthly.csv): the months published in both years, January to September and November. October 2025 was never published and December 2026 isn't out, so this is an estimate.
Run it last, after export, sources, pages and regional_bills; a file already in 2026 dollars is left alone.   python3 -m gridsim.dollars"""
import csv, glob, json, os
HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); W = HERE+'/web/data'; YEAR = 2026
_m = [(float(r['2025']), float(r['2026'])) for r in csv.DictReader(open(HERE+'/data/cpi_monthly.csv')) if r['2025'] and r['2026']]; assert len(_m) == 10
USD = round(sum(b for a, b in _m)/sum(a for a, b in _m), 4)
NAT = lambda k: k in ('price', 'gasprice', 'carbon', 'cesprice', 'cost_use') or k.startswith('cost_') or k.endswith('_bn')      # every money series in a run's yearly results


def up(v, d=3): return None if v is None else round(v*USD, d) if isinstance(v, (int, float)) else [up(x, d) for x in v] if isinstance(v, list) else {k: up(x, d) for k, x in v.items()}


def runs_(o):
    for r in o['runs'].values(): n = r.get('nat', r); n.update({k: up(n[k]) for k in n if NAT(k)})


def extras(o): runs_(o); o['worth'] = up(o['worth'])


def detail(o):
    o['z']['price'] = up(o['z']['price'], 2)
    for c in o['coal']: c[4] = up(c[4], 1)
    for l in o['lines']:
        if l['o'] != 'named' and l.get('usd'): l['usd'] = up(l['usd'], 2)      # an announced line keeps its builder's own figure


def meta(o):
    for c in o['coal']: c['f'] = up(c['f'])


def bills(o):
    for b in o['bills']: b['y35'], b['y40'] = up(b['y35'], 0), up(b['y40'], 0)


def constants(o): o['usd'] = USD      # design mode solves in 2025 dollars and shows its answers in 2026 ones


def main():
    n = 0
    for f, fn in [(W+'/surface.json', runs_), (W+'/extras.json', extras), (W+'/meta.json', meta), (W+'/bills.json', bills), (W+'/design/constants.json', constants), *[(q, detail) for q in sorted(glob.glob(W+'/s/*.json'))]]:
        o = json.load(open(f, encoding='utf-8'))
        if o.get('dollars') == YEAR: continue
        fn(o); o['dollars'] = YEAR; json.dump(o, open(f, 'w', encoding='utf-8'), ensure_ascii=False, separators=(',', ':')); n += 1
    print('times', USD, 'files changed', n)


if __name__ == '__main__': main()
