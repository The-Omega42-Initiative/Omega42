# Independent check of CB-416 (zero-set census, class faults), CB-418 (E counts, weight enumerator, R(B)), CB-420 (R_F(B)).
from itertools import combinations
def pisano(q):
    a,b,t=0,1,0
    while True:
        a,b=b,(a+b)%q; t+=1
        if (a,b)==(0,1): return t
def rank(q):  # rank of apparition: least t>0 with F_t = 0 mod q
    a,b,t=0,1,0
    while True:
        a,b=b,(a+b)%q; t+=1
        if a==0: return t
def zero_sets(q):
    P=pisano(q); sets=set(); empty=0
    for x0 in range(q):
        for y0 in range(q):
            if x0==0 and y0==0: continue
            x,y=x0,y0; z=[]
            for t in range(P):
                if x==0: z.append(t)
                x,y=y,(x+y)%q
            sets.add(tuple(z)); empty+= (len(z)==0)
    return len(sets), empty
pairs=[(2,e) for e in range(1,6)]+[(3,e) for e in range(1,6)]+[(5,1),(5,2),(7,1),(7,2),(11,1),(13,1),(17,1),(19,1),(41,1),(43,1)]
Z={}
for p,e in pairs:
    Z[(p,e)]=zero_sets(p**e)[0]
print("CB416 Z", {f"{p}^{e}":Z[(p,e)] for p,e in pairs})
print("CB416 ranks mod 2^e", [[rank(2**j) for j in range(1,e+1)] for e in range(1,6)][-1])
# formula: sum distinct ranks + indicator(alpha(p^e) < (p+1)p^(e-1))
bad=[(p,e) for p,e in pairs if Z[(p,e)]!=sum(set(rank(p**j) for j in range(1,e+1)))+(rank(p**e)<(p+1)*p**(e-1))]
print("CB416 formula failures", bad)
# class faults mod 9: one observation per class, classes t mod 4
q=9
def word(s,phases):
    x,y=s; out=[]; t=0; ph=set(phases); m=max(phases)
    for t in range(m+1):
        if t in ph: out.append(x)
        x,y=y,(x+y)%q
    return out
states=[(a,b) for a in range(9) for b in range(9)]
for m in (2,3,4):
    W=[word(s,list(range(m))) for s in states]
    d=min(sum(u!=v for u,v in zip(W[i],W[j])) for i,j in combinations(range(81),2))
    print("CB416 classes",m,"pairs",81*80//2,"block distance",d)
print("CB416 witness",word((0,0),[0,1,2]),word((0,3),[0,1,2]))
# CB418 E counts
print("CB418 E",{q:zero_sets(q)[1] for q in (8,32,128,81,243,125,49,121,169,289)})
# weight enumerator mod 9 full cycle 24, classes t mod 4
from collections import Counter
full=[word(s,list(range(24))) for s in states]
nz=[w for s,w in zip(states,full) if s!=(0,0)]
enum=Counter(tuple(sum(1 for t in range(24) if t%4==c and w[t]!=0) for c in range(4)) for w in nz)
print("CB418 enumerator",dict(enum))
# R(B) formula vs brute over all subsets of first 12 phases, B=0..4
mism=0;checks=0
for mask in range(4096):
    S=[t for t in range(12) if mask>>t&1]
    occ=sorted(Counter(t%4 for t in S).values()); mcls=len(occ)
    for B in range(5):
        formula=sum(occ[:max(0,mcls-B-1)])
        best=None
        for D in [set(c) for r in range(B+1) for c in combinations(range(4),r)]:
            for w in nz:
                v=sum(1 for t in S if t%4 not in D and w[t]!=0)
                best=v if best is None else min(best,v)
        checks+=1; mism+= (best!=formula)
print("CB418 R(B) checks",checks,"mismatches",mism)
print("CB418 full-cycle R(B)",[min(sum(1 for t in range(24) if t%4 not in D and w[t]!=0) for D in [set(c) for r in range(B+1) for c in combinations(range(4),r)] for w in nz) for B in range(5)])
# CB420 R_F(B) for four families on full period 24 (supports as phase sets)
def RF(F,B):
    best=None
    for r in range(B+1):
        for c in combinations(range(len(F)),r):
            U=set().union(*[F[i] for i in c]) if c else set()
            for w in nz:
                v=sum(1 for t in range(24) if t not in U and w[t]!=0)
                best=v if best is None else min(best,v)
    return best
C=[set(t for t in range(24) if t%4==j) for j in range(4)]
fams={"partition":C,"adjacent unions":[C[j]|C[(j+1)%4] for j in range(4)],
      "overlapping pairs":[{0,1},{1,2},{2,3},{3,0}],"singletons":[{0},{1},{2},{3}]}
for n,F in fams.items(): print("CB420",n,[RF(F,B) for B in range(5)])
