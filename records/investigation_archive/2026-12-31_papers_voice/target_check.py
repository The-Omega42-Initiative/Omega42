"""Small noiseless target certificate, residues 0..8. Optional package comparison via argv."""
from itertools import product
from collections import Counter,defaultdict
from math import gcd
import sys
def series(a,b):
 s=[]
 for _ in range(24):
  s.append(a);a,b=b,(a+b)%9
 return tuple(s)
states={x:series(*x) for x in product(range(9),repeat=2)}
targets={'state':lambda x:x,'shallow':lambda x:tuple(i%3 for i in x),'norm_squared':lambda x:(x[0]**2+x[0]*x[1]-x[1]**2)**2%9}
def decide(readings,goal,budget):
 if goal not in targets or any(type(t)!=int or not 0<=t<24 or type(v)!=int or not 0<=v<9 for t,v in readings):raise ValueError('unknown goal or non-residue')
 if any(type(t)!=int or not 0<=t<24 or type(c)!=int or c<=0 for t,c in budget.items()):raise ValueError('expected positive query costs')
 f=targets[goal]
 compatible=[x for x,s in states.items() if all(s[t]==v for t,v in readings)]
 if not compatible:return dict(status='INCONSISTENT',count=0)
 x=compatible[0]
 y=next((u for u in compatible if f(u)!=f(x)),None)
 if y is None:return dict(status='DETERMINED',count=len(compatible),value=f(x))
 solves=[]
 for t,c in budget.items():
  # A single next reading must settle this target in every nonempty branch.
  if len({(states[u][t],f(u)) for u in compatible})==len({states[u][t] for u in compatible}):solves.append((c,t))
 return dict(status='AMBIGUOUS',count=len(compatible),witness=(x,y),next_cost_phase=min(solves,default=None))
if __name__=='__main__':
 if len(sys.argv)>1:
  sys.path.insert(0,sys.argv[1])
  from omegacompletion_ext import linear_fibre_size
 total=Counter()
 for i,j in product(range(24),repeat=2):
  W=[[states[1,0][t],states[0,1][t]] for t in (i,j)]
  n=gcd(states[0,1][(j-i)%24],9)
  if len(sys.argv)>1:assert linear_fibre_size(W,9)==n
  pairs=defaultdict(list)
  for x,s in states.items():pairs[s[i],s[j]].append(x)
  for a,b in states:
   possible=pairs[a,b]
   assert len(possible) in (0,n)
   for goal,f in targets.items():
    data=[(i,a),(j,b)]
    out=decide(data,goal,{})
    truth={f(x) for x in possible}
    assert out['count']==len(possible)
    if not truth:assert out['status']=='INCONSISTENT'
    elif len(truth)==1:assert out['status']=='DETERMINED' and out['value'] in truth
    else:
     x,y=out['witness']
     assert out['status']=='AMBIGUOUS' and x in possible and y in possible and f(x)!=f(y)
    total[goal,out['status']]+=1
 print(total,sum(total.values()))
 for g in targets:print(g,decide([(0,2),(4,1)],g,{8:1,5:2,1:3}))
 assert decide([(0,2),(4,1)],'state',{8:1,5:2,1:3})['next_cost_phase']==(2,5)
 assert decide([(0,2),(4,1)],'state',{8:1})['next_cost_phase'] is None
 print('inconsistent',decide([(0,2),(4,2)],'state',{}))
