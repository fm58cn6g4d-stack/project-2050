"""Copies two tables from the regional check (dossiers/clean-power/regional/bills.md) for the page: home electric bills by region, and cleaner supply in the Mid-Atlantic.
They are that check's results, not this simulator's: it takes its wind, solar and storage totals from the project's energy model.   python3 -m gridsim.regional_bills"""
import json, os, re
HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); SRC = os.path.join(HERE, '../../../dossiers/clean-power/regional/bills.md')


def tables(text):
    out, cur = [], []
    for line in text.splitlines()+['']:
        if line.startswith('|'): cur.append([c.strip().replace('**', '') for c in line.strip().strip('|').split('|')])
        elif cur: out.append([cur[0]]+cur[2:]); cur = []
    return out


def span(s):
    v = [float(('-' if a in '−-' and a else '')+b) for a, b in re.findall(r'([+−-]?)\$(\d+)', s)]; assert len(v) in (1, 2), s; return [v[0], v[-1]]


def read(path=SRC):
    with open(path, encoding='utf-8') as f: bills, mid = tables(f.read())
    assert bills[0] == ['Region', 'Bill in 2024', '2035', '2040'] and mid[0][1] == 'Mid-Atlantic clean share', 'the tables in bills.md changed: read them again'
    B = [dict(n=r[0], now=span(r[1])[0], y35=span(r[2]), y40=span(r[3])) for r in bills[1:]]; assert len(B) == 15 and B[-1]['n'] == 'All'
    M = [dict(n=r[0], clean=float(r[1].rstrip('%')), gas=float(r[2]), newgas=float(r[3]), nation=float(r[4].rstrip('%'))) for r in mid[1:]]
    return dict(bills=B, mid=M)


if __name__ == '__main__':
    d = read(); json.dump(d, open(HERE+'/web/data/bills.json', 'w'), ensure_ascii=False, separators=(',', ':')); print(*d['bills'], *d['mid'], sep='\n')
