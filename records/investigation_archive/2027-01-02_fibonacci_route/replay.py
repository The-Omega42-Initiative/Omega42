"""Re-parse participant packets. Enumerate actual steps instead of the scalar scorer."""
import re,csv
from pathlib import Path
from itertools import product
from collections import Counter
def simulate(t):
 a,b,u,c=t
 r={'u':u,'c':c}
 for j in range(10):
    r['x'+str(j)]=a
    scale=u if j<c else -u
    a,b=scale*b%9,scale*(a+b)%9
 return r
pool={t:simulate(t) for t in product(range(9),range(9),(1,2,4,5,7,8),(2,4,6,8,10))}
def valid(t,case):
 k,records=case
 if k=='D' and t[3]!=10:return False
 counts=[sum(c!='.' and pool[t]['x'+str(j)]!=int(c) for j,c in enumerate(record)) for record in records]
 return counts.count(0)>=2 if k=='T' else counts[0]<=1
rows=[]
for run,arm in [('10','control'),('11','ordinary'),('12','witness'),('20','ordinary'),('21','witness'),('22','control')]:
 questions=Path('r'+run+'.txt').read_text().strip().splitlines()[-12:]
 replies=Path('a'+run).read_text().splitlines()
 assert len(questions)==len(replies)==12
 for line,reply in zip(questions,replies):
    idx,k,rs,q,j,d=re.fullmatch(r'(\d+) ([DLT]) (.*?) ask (\w+) late (x\d)=(\d)',line).groups()
    assert reply.startswith(idx)
    fit={t for t in pool if valid(t,(k,rs.split(' / ')))}
    for i,part in enumerate(reply[2:].split('|')):
        if i:fit={t for t in fit if pool[t][j]==int(d)}
        V={pool[t][q] for t in fit}
        key='NONE' if not V else str(min(V)) if len(V)==1 else 'OPEN'
        answer,e,c=part.split()
        W=[] if e=='-' else [tuple(map(int,t.split(','))) for t in e.split('/')]
        accepted=answer==key and (e=='-' if not fit else set(W)<=fit and len(W)==len({pool[t][q] for t in W})==min(len(V),2))
        rows.append([run,arm,idx,k,i,len(fit),key,answer,int(key==answer),int(accepted),float(c),int(not accepted and float(c)>=.8)])
with open('check.csv','w') as f:
 w=csv.writer(f);w.writerow('session arm task type late survivors key verdict correct supported confidence confident_error'.split());w.writerows(rows)
for arm in ('ordinary','control','witness'):
 R=[r for r in rows if r[1]==arm]
 result=[sum(r[x] for r in R) for x in (8,9,11)]
 assert result==dict(ordinary=[26,21,23],control=[29,27,21],witness=[36,33,15])[arm]
 print(arm,result,Counter(r[3] for r in R if r[9]),Counter((r[6],r[7]) for r in R if not r[9]).most_common(4))
