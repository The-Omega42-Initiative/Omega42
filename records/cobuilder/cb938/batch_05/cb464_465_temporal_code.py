# Independent check of CB-464/465: rows C_i = first coordinate of T^i, i<L=8*3^(k-1), over Z/3^k.
from math import gcd, comb
from collections import Counter
from itertools import combinations, product
def rows(k):
    m=3**k; L=8*3**(k-1); R=[]; a,b=1,0   # row (x,y): reading = x*a0 + y*b0 ; T^i e1-row = (F_{i-1},F_i)
    x,y=1,0
    for i in range(L): R.append((x,y)); x,y=y,(x+y)%m
    return m,L,R
tot=0
for k in (1,2,3,4):
    m,L,R=rows(k); h=Counter()
    for (i,r),(j,s) in combinations(enumerate(R),2):
        d=(r[0]*s[1]-r[1]*s[0])%m; h[gcd(d,m) if d else m]+=1
    tot+=sum(h.values())
    dirs=Counter(((r[0]%3,r[1]%3) if (r[0]%3,r[1]%3) in [(1,0),(0,1),(1,1),(1,2)] else ((2*r[0])%3,(2*r[1])%3)) for r in R)
    # projective points over Z/m: normalize primitive row by unit scaling
    def proj(r):
        x,y=r
        if x%3: u=pow(x,-1,m); return (1,y*u%m)
        u=pow(y,-1,m); return (x*u%m,1)
    pc=Counter(proj(r) for r in R)
    print(f"k={k} L={L} pair fiber hist {dict(sorted(h.items()))} mod3 directions {sorted(dirs.values())} projective points {len(pc)} (size of P^1: {4*3**(k-1)}) multiplicities {set(pc.values())} threshold L/4+1={L//4+1}")
print("total pairs",tot)
# k=2: minimum Hamming distance of the full-cycle code, all 81 words
m,L,R=rows(2)
w={ (a,b):tuple((r[0]*a+r[1]*b)%m for r in R) for a in range(9) for b in range(9)}
print("k=2 words distinct",len(set(w.values())),"min distance",min(sum(1 for t in w[(a,b)] if t) for a in range(9) for b in range(9) if (a,b)!=(0,0)),"3L/4",3*L//4)
# reconstruction iff >=2 mod-3 directions; success probability formula vs brute (k=1, all subsets)
m,L,R=rows(1)
def recon(S):
    imgs=set(tuple((R[i][0]*a+R[i][1]*b)%m for i in S) for a in range(m) for b in range(m)); return len(imgs)==m*m
ok=True
for r in range(1,L+1):
    good=sum(1 for S in combinations(range(L),r) if recon(S))
    ok&= good==comb(L,r)-4*comb(L//4,r)
print("k=1 success-probability formula 1-4C(L/4,r)/C(L,r) exact for all r:",ok)
m,L,R=rows(2); bad=0
for r in (1,2,3,6,7):
    import random; rng=random.Random(r); 
    for _ in range(300):
        S=rng.sample(range(L),r); dirset=set(i%4 for i in S)
        imgs=set(tuple((R[i][0]*a+R[i][1]*b)%m for i in S) for a in range(m) for b in range(m))
        bad+= (len(imgs)==81)!=(len(dirset)>=2)
print("k=2 reconstruct iff >=2 directions (1500 random subsets): mismatches",bad)
