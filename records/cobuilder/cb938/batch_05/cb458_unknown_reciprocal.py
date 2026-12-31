# Independent check of CB-458: all four couplings (l,h,e,f) and state (a,b,r,q) unknown mod 3; shared post-update register pairs.
from itertools import product
from collections import defaultdict, Counter
def F(x,P,m):
    a,b,r,q=x; l,h,e,f=P; s=(r+a+l*q)%m; t=(q+b+h*s)%m
    return (b,(a+b+e*s+f*t)%m,s,t)
m=3; hist=defaultdict(list)
recs={}
for P in product(range(m),repeat=4):
    for x0 in product(range(m),repeat=4):
        x=x0; R=[]
        for i in range(8): x=F(x,P,m); R.append((x[2],x[3]))
        recs[(P,x0)]=R
for n in range(1,9):
    cl=defaultdict(list)
    for k,R in recs.items(): cl[tuple(R[:n])].append(k)
    singles=sum(1 for L in cl.values() if len(L)==1)
    stateknown=sum(len(L) for L in cl.values() if len(set(x for P,x in L))==1)
    print(f"CB458 n={n} classes={len(cl)} singleton={singles} state-identifiable={stateknown}")
    if n==6:
        c6=Counter(f"{len(L)}/{len(set(x for P,x in L))}" for L in cl.values()); print("  six-pair census",dict(c6))
        amb=sum(len(L) for L in cl.values() if len(set(x for P,x in L))>1); print("  combinations with state ambiguity",amb)
# constant (1,1) history example
for m in (3,9):
    laws=[(l,l,e,(l-e)%m) for l in range(m) for e in range(m)]
    ok=all(all(F(((-l)%m,(-l)%m,1,1),P,m)==((-l)%m,(-l)%m,1,1) for _ in [0]) for P in laws for l in [P[0]])
    print(f"CB458 m={m} constant-(1,1) laws={len(laws)} stationary states verified={ok} distinct states={len(set(P[0] for P in laws))}")
m=3; const=[k for k,R in recs.items() if all(r==(1,1) for r in R)]
print("CB458 m=3 brute constant-(1,1) combinations",len(const),"distinct laws",len(set(P for P,x in const)),"distinct states",len(set(x for P,x in const)))
