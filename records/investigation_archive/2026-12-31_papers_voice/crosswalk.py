from pathlib import Path
import json,csv,re,collections,sys
from lxml import html
d=Path('records/papers')
R={x['path']:x['id'] for x in json.load(open(d/'register.json'))['papers']}
sections={'identification':r'identifiab|distinguish|ambigu|indistinguish|unique recovery|collision','evidence':r'receipt|witness|replay|provenance|audit','planning':r'cost|next question|optim[ai]|adaptiv|budget','translation':r'natural language|semantic|translat|meaning|linguist','scope':r'counterexample|obstruction|unresolved|conditional|refut','qualification':r'qualif|holdout|held.out|blind|sham|benchmark','agency':r'consent|flourish|dignity|human agency|sovereign'}
count=collections.Counter()
with open('crosswalk.csv','w') as f:
 w=csv.writer(f,lineterminator='\n')
 w.writerow(['id','path','section count','first matching line per theme (retrieval only)'])
 for p in sorted(set((d/'drafts').glob('*.md')) | {d/name for name in R}):
  name=str(p.relative_to(d));idx=R.get(name,'unregistered');lines=p.read_text().splitlines()
  hits=[]
  for k,v in sections.items():
   n=next((i for i,t in enumerate(lines,1) if re.search(v,t,re.I)),None)
   if n:count[k]+=1;hits.append(k+' L'+str(n))
  w.writerow([idx,name,sum(t.startswith('#') for t in lines),', '.join(hits)])
print(len(R),len(list((d/'drafts').glob('*.md'))),count)
A,B=[json.loads((Path(sys.argv[1])/'records'/p).read_text()) for p in ['construct/seed_offsets.json','instruments/preservation/primordial_actual_seed_offsets_cb602.json']]
def pair(v,k):
 return next(j for j in v if all(a==-b for a,b in zip(v[k],v[j])))
with open('seed-map.csv','w') as f:
 w=csv.writer(f,lineterminator='\n');w.writerow(['label','published MP range','Construct X frozen A','partner A','worksheet linked B','partner B'])
 for t in html.fromstring(Path('web/companion-part-231.html').read_text()).xpath('//main//p'):
  m=re.match(r'^(\w+): source (MP!\w+:\w+); offset',t.text_content())
  if m:
   k=m[1];w.writerow([k,m[2],A[k],pair(A,k),B[k],pair(B,k)])
