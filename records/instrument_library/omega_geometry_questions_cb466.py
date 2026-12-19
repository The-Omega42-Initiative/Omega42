from itertools import product, combinations
from collections import Counter
from math import log2
X=list(product(range(9),repeat=2))
rows=[(1,0),(0,1)]
for i in range(2,24): rows.append(tuple((a+b)%9 for a,b in zip(rows[-2],rows[-1])))
Q=[tuple((a*x+b*y)%9 for x,y in X) for a,b in rows]
h=Counter()
for i,j in combinations(range(24),2):
 f=Counter(zip(Q[i],Q[j])); h[(len(f),max(f.values()))]+=1
assert h=={(81,1):216,(27,3):48,(9,9):12}
full=(1<<81)-1
masks=sorted({sum(1<<i for i,v in enumerate(q) if v==a) for q in Q for a in range(9)})
hist=Counter(); nodes=0
stack=[(full,0)]
while stack:
 s,d=stack.pop()
 if s.bit_count()==1: hist[d]+=1;continue
 n=s.bit_count(); options=[(max((s&m).bit_count(),n-(s&m).bit_count()),m) for m in masks if s&m and s&~m]
 _,m=min(options);nodes+=1;stack.extend([(s&m,d+1),(s&~m,d+1)])
T=[x%3 for x,y in X]
def H(vals):
 c=Counter(vals);n=sum(c.values());return -sum(v/n*log2(v/n) for v in c.values())
rel=Counter(round(H(T)+H(q)-H(zip(T,q)),10) for q in Q)
sy=Counter()
for i,j in combinations(range(24),2):
 if abs(H(T)+H(Q[i])-H(zip(T,Q[i])))<1e-9 and abs(H(T)+H(Q[j])-H(zip(T,Q[j])))<1e-9:
  z=round(H(T)+H(zip(Q[i],Q[j]))-H(zip(T,Q[i],Q[j])),10);sy[z]+=1
assert len(masks)==108 and max(hist)==12 and sum(hist.values())==81
assert rel=={0:18,round(log2(3),10):6}
assert sy=={0:9,round(log2(3),10):144}
print(h, len(masks), hist, sum(k*v for k,v in hist.items())/81,nodes,rel,sy)
