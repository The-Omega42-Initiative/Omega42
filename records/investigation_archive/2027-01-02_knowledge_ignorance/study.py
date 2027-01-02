from itertools import combinations
from functools import lru_cache
from pathlib import Path
import sys,json
base=Path(sys.argv[1])
def history(h,mode,n=35):
 a,b,u,c=h
 for j in range(n):
  yield a,b
  s=u if j<c or (c==10 and mode=='hold') else -u
  a,b=s*b%9,s*(a+b)%9
def value(h,q):
 return h[2] if q=='u' else h[3] if q=='c' else tuple(history(h,'hold'))[int(q[1])][0]
def study(H,q,mode):
 X=[tuple(history(h,mode)) for h in H]
 Y=[value(h,q) for h in H]
 pairs=[(a,b) for a,b in combinations(range(len(H)),2) if Y[a]!=Y[b]]
 def allowed(j):return q!='x'+str(j)
 def obs(j):return [x[j][0] for x in X]
 def cost(ticks):
  cuts={j:sum((obs(j)[a]!=obs(j)[b])<<t for t,(a,b) in enumerate(pairs)) for j in ticks}
  full=(1<<len(pairs))-1
  @lru_cache(None)
  def fixed(mask):
   if not mask:return 0
   return 1+min((fixed(mask&~c) for c in set(cuts.values()) if c&mask),default=999)
  @lru_cache(None)
  def adaptive(S):
   if len({Y[a] for a in S})==1:return 0,None
   options=[]
   for j in ticks:
    groups={}
    for a in S:groups.setdefault(X[a][j][0],[]).append(a)
    if len(groups)>1:options.append((1+max(adaptive(tuple(g))[0] for g in groups.values()),j))
   return min(options,default=(999,None))
  f=fixed(full);a,t=adaptive(tuple(range(len(X))))
  assert (f>=999)==(a>=999) and a<=f or min(a,f)>=999
  return None if f>=999 else (f,a,t)
 def first(a,b,second=False):
  return next((j for j in range(35) if (allowed(j) and X[a][j][0]!=X[b][j][0]) or (second and X[a][j][1]!=X[b][j][1])),None)
 def limit(second):
  t=[first(a,b,second) for a,b in pairs]
  return None if None in t else max(t)
 old=cost([j for j in range(10) if allowed(j)])
 alltime=cost([j for j in range(35) if allowed(j)])
 future=cost(list(range(10,35)))
 assert (limit(False)==None)==(alltime==None)
 blind=next(([H[a],H[b]] for a,b in pairs if first(a,b)==None),None)
 return dict(old=old,extended=alltime,future=future,finish=limit(False),both=limit(True),blind=blind)
out=[]
for prefix,path in zip('ABC',['key1.json','key2.json','sealed/keys.json']):
 for n,(k,R,q,i,v,S,U,old,new) in enumerate(json.loads((base/path).read_text()),1):
  if old!='OPEN':continue
  a,b=[study(S,q,m) for m in ['hold','switch']]
  print(prefix+str(n),q,a['old'],a['extended'],a['future'],a['finish'],a['both'],'alt',b['finish'],b['both'])
  out.append(dict(case=prefix+str(n),q=q,S=S,hold=a,switch=b))
Path('cases.json').write_text(json.dumps(out,indent=1)+'\n')
