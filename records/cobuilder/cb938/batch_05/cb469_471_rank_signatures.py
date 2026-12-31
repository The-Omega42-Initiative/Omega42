# Independent check of CB-469 (adaptive residual tests), CB-470 (rank selection, digital-root audit), CB-471 (A_d signatures).
from itertools import product
from collections import Counter
from math import gcd
def row(a,b,s,m): return ((b*b-s*a*a)%m,(b*(a+b)-s*a*b)%m,((a+b)**2-s*b*b)%m)
def greedy(m,s):
    surv=list(product(range(m),repeat=3)); counts=[len(surv)]; chosen=[]
    while True:
        best=None
        for a,b in product(range(m),repeat=2):
            r=row(a,b,s,m); n=sum(1 for u,v,w in surv if (r[0]*u+r[1]*v+r[2]*w)%m==0)
            if best is None or n<best[0]: best=(n,(a,b),r)
        if best[0]>=len(surv): break
        r=best[2]; surv=[c for c in surv if (r[0]*c[0]+r[1]*c[1]+r[2]*c[2])%m==0]; counts.append(len(surv)); chosen.append(best[1])
    return chosen,counts
for m in (3,9,27):
    for s in (1,-1): print("CB469 m",m,"s",s,*greedy(m,s))
for s,budget in ((1,3),(-1,2)):
    h=Counter()
    for pts in product(product(range(3),repeat=2),repeat=budget):
        rows=[row(a,b,s,3) for a,b in pts]
        h[sum(1 for c in product(range(3),repeat=3) if all((r[0]*c[0]+r[1]*c[1]+r[2]*c[2])%3==0 for r in rows))]+=1
    print("CB469 random baseline s",s,"budget",budget,"total",sum(h.values()),"hist",dict(sorted(h.items())))
# CB-470 rank-based scan over F3, lexicographic states
def rank3(R):
    R=[list(r) for r in R]; rk=0; col=0
    for col in range(3):
        piv=next((i for i in range(rk,len(R)) if R[i][col]%3),None)
        if piv is None: continue
        R[rk],R[piv]=R[piv],R[rk]; inv=pow(R[rk][col],-1,3)
        for i in range(len(R)):
            if i!=rk and R[i][col]%3:
                f=R[i][col]*inv%3; R[i]=[(x-f*y)%3 for x,y in zip(R[i],R[rk])]
        rk+=1
    return rk
for s in (1,-1):
    sel=[]
    for a,b in product(range(3),repeat=2):
        if rank3([row(*p,s,3) for p in sel]+[row(a,b,s,3)])>rank3([row(*p,s,3) for p in sel]) if sel else rank3([row(a,b,s,3)])>0: sel.append((a,b))
    print("CB470 rank selection s",s,sel)
dr=lambda n:0 if n==0 else 1+(n-1)%9
def v3(n):
    v=0
    while n%3==0 and n: n//=3; v+=1
    return v
for k in (1,2,3,4,10):
    H=3**(3*k); L=8*3**(k-1); pc=L*(L-1)//2; inv=3*L*L//8; th=L//4+1
    print("CB470 k",k,"dr H,L,pairs,invertible,threshold",dr(H),dr(L),dr(pc),dr(inv),dr(th),"v3",v3(H),v3(L),v3(pc),v3(inv),v3(th))
print("CB470 counterexamples",dr(229),dr(80),dr(7),"displayed",dr(395),dr(3951),dr(39506))
# CB-471
def mul(X,Y,m): return ((X[0]*Y[0]+X[1]*Y[2])%m,(X[0]*Y[1]+X[1]*Y[3])%m,(X[2]*Y[0]+X[3]*Y[2])%m,(X[2]*Y[1]+X[3]*Y[3])%m)
def sig(d,m):
    A=(0,1,1,d%m); I=(1,0,0,1); X=A; n=1; lags=[]
    while X!=I:
        lags.append(X[1]); X=mul(X,A,m); n+=1
        if n>10*m*m: return None
    return n,Counter(gcd(x,m) if x else m for x in lags)
for k in range(1,6):
    m=3**k; ref=sig(1,m); match=[d for d in range(m) if sig(d,m)==ref]
    print("CB471 m",m,"Fibonacci order",ref[0],"matching d count",len(match),"residues mod 9",sorted(set(d%9 for d in match)))
d=5; m=10**6
A=(0,1,1,d); A2=mul(A,A,m); A4=mul(A2,A2,m); print("CB471 A^4 identity",A4==(((d*d+1)+0)%m,(d*(d*d+2))%m,(d*(d*d+2))%m,((d*d+1)+d*(d*d+2)*d)%m))
