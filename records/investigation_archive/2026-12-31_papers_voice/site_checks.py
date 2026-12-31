"""Run after crawl.py from audit directory with lxml. Pass a repository root for the bank checks."""
from pathlib import Path
from lxml import html
from collections import Counter
import json,sys,re
web=Path('web')
data=json.load(open('crawl.json'))
assert all(data.values())
rev=Counter();missing=[];duplicates=[];links=Counter()
for k,v in data.items():
 x=html.fromstring((web/k).read_text())
 rev[tuple(x.xpath('//meta[@name="omega42-revision"]/@content'))]+=1
 if not x.xpath('//h1'):missing.append(k)
 duplicates.extend((k,a) for a,n in Counter(v['ids']).items() if n>1)
 for dest,anchor in v['links']:
  assert dest in data
  if not anchor or anchor in data[dest]['ids']:links['normal']+=1
  elif dest=='strike.html' and anchor.startswith('q='):links['question hash']+=1
  elif dest=='lab/index.html' and 'v-'+anchor in data[dest]['ids']:links['lab route']+=1
  else:links['inspect']+=1
print(len(data),rev,links,'missing H1',sorted(missing),'duplicate IDs',duplicates)
A,B=[json.loads((Path(sys.argv[1])/'records'/p).read_text()) for p in ['construct/seed_offsets.json','instruments/preservation/primordial_actual_seed_offsets_cb602.json']]
L=json.loads(re.search('const OFFSETS = (.*?);',(web/'lab/index.html').read_text())[1])
def pairs(x):
 return {(i,j) for i in x for j in x if i<j and all(a==-b for a,b in zip(x[i],x[j]))}
for k,x in [('frozen',A),('linked',B)]:
 print(k,sum(x[i]==L[i] for i in L),'matching lab vectors;',len(pairs(x)),'pairs;',len(set(tuple(v%9 for v in r) for r in x.values())),'residue vectors')
print('only frozen',sorted(pairs(A)-pairs(B)),'only linked',sorted(pairs(B)-pairs(A)))
