"""Run inside this directory. Optional argument is the original 923c32b9 ledger.json."""
import csv,json,hashlib,sys
from collections import Counter
from pathlib import Path
def read(name):return json.loads(Path(name).read_text())
rows=list(csv.DictReader(open('register.csv',encoding='utf-8')))
numbers=[x['id'] for x in rows]
assert len(rows)==len(set(numbers))==259
assert [int(x['number']) for x in rows]==list(range(1,260))
if len(sys.argv)>1:
 a=[x for x in read(sys.argv[1])['items'] if x['by']=='Claude' and x['status']=='PROPOSED' and int(x['id'][3:])<=935]
 assert [(x['id'],x['claim']) for x in a]==[(x['id'],x['claim at 923c32b9']) for x in rows]
v=Counter(x['review'] for x in rows)
d=read('progress.json')
for code,key in zip('VPUC',('verified','partial','unresolved','correction')):assert v[code]==d[key]
assert sum(v.values())==d['reviewed']==259
assert d['not_fully_verified']==259-v['V'] and d['untouched']==0
s=read('manifest.json');l=read('replays.json');o=read('run-output.json')
for x in rows:
 assert all(p in s for p in x['source paths retrieved (see source manifest)'].split(' | '))
assert l.keys()==o.keys()
for p,a in l.items():
 assert p in s and len(a)==len(o[p])
 for (_,c,args,h,_),(rc,ar,out) in zip(a,o[p]):
  assert (rc,ar)==(c,args) and hashlib.sha256(out.encode()).hexdigest()==h
print(len(rows),v,len(s),len(l),sum(map(len,l.values())),Counter(a[-1][1] for a in l.values()))
