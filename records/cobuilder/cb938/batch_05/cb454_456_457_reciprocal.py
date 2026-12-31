# Independent check of CB-454/456/457: reciprocal model s=r+a+L*q, t=q+b+M*s, F(a,b,r,q)=(b,a+b+E*s+H*t,s,t) mod m.
import sys, random
from collections import Counter, defaultdict
from itertools import product
def F(x,P,m):
    a,b,r,q=x; L,M,E,H=P; s=(r+a+L*q)%m; t=(q+b+M*s)%m
    return (b,(a+b+E*s+H*t)%m,s,t)
def transcripts(P,m,steps):
    A=[defaultdict(int) for _ in range(steps)];B=[defaultdict(int) for _ in range(steps)];J=[defaultdict(int) for _ in range(steps)]
    for x0 in product(range(m),repeat=4):
        x=x0; ra=[];rb=[]
        for i in range(steps):
            x=F(x,P,m); ra.append(x[2]); rb.append(x[3])
            A[i][tuple(ra)]+=1; B[i][tuple(rb)]+=1; J[i][tuple(ra+rb)]+=1
    return [len(c) for c in A],[len(c) for c in B],[len(c) for c in J]
def inv_ok(P,m):
    L,M,E,H=P; ok=0
    for x in product(range(m),repeat=4):
        c,d,s,t=F(x,P,m); b=c; a=(d-c-E*s-H*t)%m; q=(t-b-M*s)%m; r=(s-a-L*q)%m
        ok+= (a,b,r,q)==x
    return ok
# CB-454 mod 3 census
h=Counter(); checks=0; jointok=True
for P in product(range(3),repeat=4):
    A,B,J=transcripts(P,3,4); h[(A[3],B[3])]+=1; jointok&= J[1]==81; checks+=inv_ok(P,3)
print("CB454 mod3 (A,B) classes after 4:",dict(h),"joint 81 after 2:",jointok,"inverse checks",checks)
for P in [(0,0,0,0),(0,0,1,1)]:
    A,B,J=transcripts(P,9,4); print("CB454 mod9",P,"A",A,"B",B,"joint",J,"inverse ok",inv_ok(P,9))
# kernel size of observation matrix over Z/3^k via Smith-type elimination
def v3(x):
    if x==0: return 99
    v=0
    while x%3==0: x//=3; v+=1
    return v
def kernel_size(Mx,k):
    m=3**k; Mx=[[x%m for x in row] for row in Mx]; n=len(Mx); size=1; rows=list(range(n)); cols=list(range(n))
    R=[row[:] for row in Mx]; used_r=set(); used_c=set(); ranks=0
    for _ in range(n):
        best=None
        for i in range(n):
            if i in used_r: continue
            for j in range(n):
                if j in used_c: continue
                vv=v3(R[i][j])
                if vv<k and (best is None or vv<best[0]): best=(vv,i,j)
        if best is None: break
        vv,i,j=best; p=R[i][j]; u=pow(p//3**vv,-1,m)
        for i2 in range(n):
            if i2!=i and i2 not in used_r and R[i2][j]%m:
                f=(R[i2][j]//3**vv)*u%m
                R[i2]=[(R[i2][c]-f*R[i][c])%m for c in range(n)]
        for j2 in range(n):
            if j2!=j and j2 not in used_c and R[i][j2]%m:
                f=(R[i][j2]//3**vv)*u%m
                for i2 in range(n): R[i2][j2]=(R[i2][j2]-f*R[i2][j])%m
        used_r.add(i); used_c.add(j); size*=3**vv; ranks+=1
    return size*m**(n-ranks)
def mat(P,m):
    L,M,E,H=P
    cols=[F(e,P,m) for e in [(1,0,0,0),(0,1,0,0),(0,0,1,0),(0,0,0,1)]]
    return [[cols[j][i] for j in range(4)] for i in range(4)]
def mul(X,Y,m): return [[sum(X[i][l]*Y[l][j] for l in range(4))%m for j in range(4)] for i in range(4)]
def obs(P,m,reg):
    Fm=mat(P,m); rows=[]; Pw=Fm
    for j in range(4): rows.append(Pw[reg][:]); Pw=mul(Fm,Pw,m)
    return rows
def DA(L,H): return (L+1)*H-L**3-3*L*L-L
def DB(M,E): return (1-M)*E+M**3-M*M-M
from math import gcd
for k in (1,2,3):
    m=3**k; cont=Counter(); fail=0
    Ps=list(product(range(m),repeat=4))
    for P in Ps:
        ka=kernel_size(obs(P,m,2),k); kb=kernel_size(obs(P,m,3),k)
        L,M,E,H=P; fail+= (ka!=gcd(m,DA(L,H)%m) or gcd(m,DA(L,H)%m)==0) and not (DA(L,H)%m==0 and ka==m)
        fail+= (kb!=gcd(m,DB(M,E)%m)) and not (DB(M,E)%m==0 and kb==m)
        cont[(ka,kb)]+=1
    print(f"CB456/457 m={m} couplings={len(Ps)} gcd-formula failures={fail} contingency={dict(sorted(cont.items()))}")
# brute-force kernel check on a sample at m=9 (transcript fiber sizes)
mm=9; bad=0; rng=random.Random(1000); samp=[tuple(rng.randrange(9) for _ in range(4)) for i in range(60)]
for P in samp:
    A,B,J=transcripts(P,9,4); bad+= (6561//A[3]!=kernel_size(obs(P,9,2),2)) + (6561//B[3]!=kernel_size(obs(P,9,3),2))
print("CB456 brute transcript vs kernel, 60 couplings x 2 observers mod 9, mismatches",bad)
# pair-marginal counts and probabilities
for k in (1,2,3):
    m=3**k; c=Counter(gcd(m,DA(L,H)%m) if DA(L,H)%m else m for L in range(m) for H in range(m)); cb=Counter(gcd(m,DB(M,E)%m) if DB(M,E)%m else m for M in range(m) for E in range(m))
    print("CB457 pair marginals m",m,dict(sorted(c.items())),dict(sorted(cb.items())))
