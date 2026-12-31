"""Independent checks of P0004 statements reviewed in CB519."""
from fractions import Fraction as Fr
import collections
for k in range(1,5):
    d=3**k
    for m in range(1,k+1):
        q=3**m
        W=[(a,b) for a in range(d) for b in range(d)]
        # best guess of next first coordinate (= b mod q) from a mod q, and from b mod q
        def best(obs):
            groups=collections.defaultdict(collections.Counter)
            for a,b in W: groups[obs(a,b)][b%q]+=1
            return Fr(sum(max(c.values()) for c in groups.values()),len(W))
        pa=best(lambda a,b:a%q); pb=best(lambda a,b:b%q)
        fib=collections.Counter(((a%q),(b%q)) for a,b in W)
        print('k',k,'m',m,'success a',pa,'success b',pb,'two-observation fiber sizes',set(fib.values()),'9^(k-m)',9**(k-m))
# idempotent orbit projection at d=9
d=9; T=lambda x:(x[1],(x[0]+x[1])%d); W=[(a,b) for a in range(d) for b in range(d)]
orb={}; blocks=[]
for x in W:
    if x in orb: continue
    y=x; B=[]
    while y not in orb: orb[y]=len(blocks); B.append(y); y=T(y)
    blocks.append(B)
idx={x:i for i,x in enumerate(W)}
def proj(blockof):
    E=[[Fr(0)]*81 for _ in W]
    sizes=collections.Counter(blockof.values())
    for x in W:
        for y in W:
            if blockof[x]==blockof[y]: E[idx[x]][idx[y]]=Fr(1,sizes[blockof[x]])
    return E
def mm(X,Y): return [[sum(X[i][t]*Y[t][j] for t in range(81)) for j in range(81)] for i in range(81)]
Tm=[[Fr(1) if T(W[i])==W[j] else Fr(0) for j in range(81)] for i in range(81)]
E=proj(orb); C=proj({x:x[0] for x in W})
print('orbit blocks',len(blocks),'E^2=E',mm(E,E)==E,'ET=TE',mm(E,Tm)==mm(Tm,E),'coordinate projection commutes',mm(C,Tm)==mm(Tm,C),'coord blocks',d)
