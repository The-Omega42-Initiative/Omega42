"""Run with the packaged engine/pentome folder as the sole argument."""
import sys, json
from itertools import product
from pathlib import Path
from math import comb
sys.path.insert(0,str(Path(sys.argv[1]).resolve()))
import evaluate
if not __debug__ or not evaluate.pins_ok():raise SystemExit("check integrity and enable assertions")
def run(p):
 out=evaluate.dispatch(dict(op='inquiry',params=p))
 assert out['execution']=='EXECUTED',out
 return out['result']
def delta(V,i,j):
 return sum((-1)**(i+j-a-b)*comb(i,a)*comb(j,b)*(V[9*a+b]-a-b)
            for a in range(i+1) for b in range(j+1))%9
pairs=list(product(range(9),repeat=2))
count=0
for r,s,t,u in product(range(3),range(9),range(3),range(3)):
 V=[(a+b+3*r*a*a*b+s*b**3+3*t*a*b*b+3*u*a*a*b*b*b)%9 for a,b in pairs]
 out=run(dict(task='apply',values=V,seed=[2,5],steps=24))
 assert out['accepted'] and out['observed_reversible']
 terms={(i,j):v for i,j,v in out['terms_ijc']}
 assert all(terms.get((i,j),0)==delta(V,i,j) for i,j in pairs if i+j<=5)
 assert all(y==[b,V[9*a+b]] for (a,b),y in zip(out['trajectory'],out['trajectory'][1:]))
 count+=1
print(count,'coefficient choices passed, 24 transitions each')
V=[(a+b+3*a*a*b+2*b**3)%9 for a,b in pairs]
print('mixed rule',run(dict(task='invent',values=V)))
for k,(i,j) in enumerate(pairs):
 W=V.copy();W[k]=(W[k]+1)%9
 r=run(dict(task='apply',values=W,seed=[2,5],steps=1))
 assert not r['accepted'] and 'trajectory' not in r,(i,j)
print('81 single-cell edits rejected')
# Starting at the next total degree, no fitting point sees the extra term.
for i in range(7):
 W=[(x+comb(a,i)*comb(b,6-i))%9 for (a,b),x in zip(pairs,V)]
 assert not run(dict(task='invent',values=W))['accepted']
print('all seven pure degree-six challenges refuted')
def read(seed,law):
 a,b=seed
 for s in law:
  a,b=b*s%9,(a+b)*s%9
  yield a
def replay(seed,law,scope,faults=0):
 req=dict(task='schedule',seed=seed,marks=list(read(seed,law)),scope=scope,answers=[],budget=19,faults=faults)
 while True:
  res=run(req)
  if res['status']!='request reading':return res
  t,z=res['next_tick'],list(res['next_seed'])
  v=list(read(z,law))[t-1]
  if faults and not req['answers']:v=(v+1)%9
  req['answers'].append([t,z,v])
for a,b,u,c in product(range(9),range(9),(1,2,4,5,7,8),(2,4,6,8,10)):
 law=[u if i<c else 9-u for i in range(9)]
 for scope,f in [('switch',0),('units',0),('units',1)]:
  assert list(replay([a,b],law,scope,f)['law'])==law
print('7290 interactive investigations completed, including 2430 with a damaged first reply')
