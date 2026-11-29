from html.parser import HTMLParser
from pathlib import Path
import json, math, subprocess

ROOT=Path(__file__).parent
class Fragment(HTMLParser):
    def __init__(self):super().__init__();self.scripts=[];self.ids=[];self.current=None;self.buffer=[]
    def handle_starttag(self,tag,attrs):
        a=dict(attrs)
        if 'id' in a:self.ids.append(a['id'])
        if tag=='script':self.current=a;self.buffer=[]
    def handle_data(self,data):
        if self.current is not None:self.buffer.append(data)
    def handle_endtag(self,tag):
        if tag=='script' and self.current is not None:
            self.scripts.append((self.current,''.join(self.buffer)));self.current=None

payloads=charts=0
for path in (ROOT/'output').glob('*.html'):
    text=path.read_text();p=Fragment();p.feed(text)
    assert len(p.ids)==len(set(p.ids)),path
    assert len(text.encode())<1024*1024,path
    assert '<!-- CHART_PAYLOAD -->' not in text
    assert '<!doctype' not in text.lower()
    assert '\\"' not in text
    states=[]
    for attrs,body in p.scripts:
        if 'data-viz-chart' in attrs:
            cfg=json.loads(body);payloads+=1;states.append(attrs['data-state'])
            for c in cfg.get('charts',[cfg]):
                charts+=1
                assert c['id'] and c['title']
                assert 120<=c['height']<=800
                rows=c['rows']; spec=c['spec']
                assert len(rows)<=2000
                for field in [spec.get('x'),spec.get('y')]:
                    for f in field if isinstance(field,list) else [field]:
                        assert f is not None and all(f in r for r in rows),(path,f)
                for r in rows:
                    for v in r.values():
                        if isinstance(v,(int,float)):assert math.isfinite(v)
        elif attrs.get('type')=='module':
            script=ROOT/'output'/(path.stem+'-check.mjs');script.write_text(body)
            subprocess.run(['node','--check',str(script)],check=True,capture_output=True)
            script.unlink()
    assert len(states)==len(set(states)),path
    print(path.name,len(text.encode()),'bytes;',len(states),'checked states')
assert payloads==21 and charts==23,(payloads,charts)
print('PASS:',payloads,'chart states,',charts,'individual charts; JSON bindings, finite numbers, DOM IDs and module syntax.')
