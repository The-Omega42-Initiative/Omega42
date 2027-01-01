from itertools import product,combinations
from collections import Counter
Q=list(product(range(9),repeat=2))
def val(v,x):return (v[0]*x[0]+v[1]*x[1])%9
f=[(1,0),(0,1)]
while len(f)<12:f.append(tuple((u+v)%9 for u,v in zip(f[-1],f[-2])))
def largest(R):
    ok={v for v in Q if all(val(r,v) for r in R)}
    def valid(x,y):return ((x[0]-y[0])%9,(x[1]-y[1])%9) in ok
    adj={x:{y for y in ok if valid(x,y)} for x in ok}
    best=[(0,0)]
    def grow(S,B):
        nonlocal best
        if len(S)>len(best):best=S
        while B and len(S)+len(B)>len(best) and len(best)<9:
            x=min(B); B.remove(x)
            grow(S+[x],B&adj[x])
    grow(best,ok)
    return best
import numpy as np, scipy.optimize as op, json
def fam(R):
    ok={v for v in Q if all(val(r,v) for r in R)}
    graph=[{j for j,(c,d) in enumerate(Q) if ((a-c)%9,(b-d)%9) in ok} for a,b in Q]
    def extend(A,P,X):
        if not P and not X:
            yield tuple(A);return
        for i in sorted(P-graph[next(iter(P|X))]):
            yield from extend(A+[i],P&graph[i],X&graph[i])
            P.remove(i);X.add(i)
    return list(extend([],set(range(81)),set()))
for k in (8,7,6,5,4):
    sets=fam(f[:k])
    print(k,Counter(map(len,sets)),flush=True)
    L=max(map(len,sets));lb=(80+L)//L
    A=np.zeros((81,len(sets)))
    for i,g in enumerate(sets):A[list(g),i]=1
    r=op.milp(np.ones(len(sets)),integrality=1,bounds=op.Bounds(0,1),constraints=op.LinearConstraint(A,1,np.inf),options={'time_limit':18,'mip_rel_gap':0})
    print(k,lb,r.fun,r.mip_dual_bound,flush=True)
    if r.x is not None:json.dump([g for x,g in zip(r.x,sets) if x>.5],open(str(k)+'.json','w'))
