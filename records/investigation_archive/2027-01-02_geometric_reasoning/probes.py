from itertools import combinations
import json,sys
from pathlib import Path
def seq(h):
 a,b,u,c=h
 for j in range(10):
  yield a
  s=u if j<c else -u
  a,b=s*b%9,s*(a+b)%9
def target(h,q):
 return h[2] if q=='u' else h[3] if q=='c' else tuple(seq(h))[int(q[1])]
for n,(k,R,q,i,v,S,U,old,new) in enumerate(json.loads(Path(sys.argv[1]).read_text()),1):
 if old!='OPEN':continue
 ticks=[j for j in range(10) if q!='x'+str(j)]
 edges=[{j for j in ticks if a[j]!=b[j]} for x,y in combinations(S,2) if target(x,q)!=target(y,q) for a,b in [(tuple(seq(x)),tuple(seq(y)))]]
 assert [x for x in S if tuple(seq(x))[i]==v]==U
 for size in range(1,len(ticks)+1):
  good=[]
  for J in combinations(ticks,size):
   hit=all(e.intersection(J) for e in edges)
   pairs={(tuple(tuple(seq(h))[j] for j in J),target(h,q)) for h in S}
   assert hit==(len({z for z,t in pairs})==len(pairs))
   if hit:good.append(J)
  if good:break
 print(n,q,len(S),i,new,'minimum',good or 'impossible')
