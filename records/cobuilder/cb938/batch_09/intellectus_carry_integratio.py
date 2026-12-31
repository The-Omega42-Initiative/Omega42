# Independent recompute: OmegaINTELLECTUS I and II, first-principles carry, OmegaINTEGRATIO I (in the ratified record) and II orbit table.
import json
from collections import Counter
from itertools import product
out={}
m9=lambda v:tuple(x%9 for x in v)
def ap(M,v): return ((M[0]*v[0]+M[1]*v[1])%9,(M[2]*v[0]+M[3]*v[1])%9)
A=(0,1,1,1)
GL=[M for M in product(range(9),repeat=4) if (M[0]*M[3]-M[1]*M[2])%3]
out['GL2_Z9']=len(GL)
h=Counter()
for x in product(range(9),repeat=2):
    Ax=ap(A,x); A2x=ap(A,Ax)
    c1=[M for M in GL if ap(M,x)==Ax]; c2=[M for M in c1 if ap(M,Ax)==A2x]
    h[f"{len(c1)},{len(c2)}"]+=1
out['intellectus_I']=dict(h)
# II: two-step reachability
x=(2,5); hist=Counter()
for b in product(range(9),repeat=2):
    Ab=ap(A,b); A2x=ap(A,ap(A,x))
    T={((A2x[0]+Ab[0]*u0+b[0]*u1)%9,(A2x[1]+Ab[1]*u0+b[1]*u1)%9) for u0 in range(9) for u1 in range(9)}
    hist[len(T)]+=1
out['intellectus_II_hist']=dict(hist)
b=(1,0); Ab=ap(A,b); A2x=ap(A,ap(A,x))
out['intellectus_II_A2x']=A2x
out['intellectus_II_controls_to_00']=[(u0,u1) for u0 in range(9) for u1 in range(9) if ((A2x[0]+Ab[0]*u0+b[0]*u1)%9,(A2x[1]+Ab[1]*u0+b[1]*u1)%9)==(0,0)]
def reach(x0):
    R={x0}; seq=[1]
    for t in range(12):
        R={((y2[0]+u*b[0])%9,(y2[1]+u*b[1])%9) for y in R for y2 in [ap(A,y)] for u in (0,1)}; seq.append(len(R))
    return seq
out['intellectus_II_binary']=reach((2,5))
out['intellectus_II_binary_same_for_all_x']=len({tuple(reach(x0)) for x0 in product(range(9),repeat=2)})==1
# carry
res={}
for q in (3,9,27):
    states=list(product(range(q),repeat=2)); W={s:() for s in states}; P=dict((s,s) for s in states); first=None; counts={}
    for n in range(1,60):
        for s in states:
            a,b2=P[s]; W[s]+=(1 if a+b2>=q else 0,); P[s]=(b2,(a+b2)%q)
        counts[n]=len(set(W.values()))
        if counts[n]==q*q and first is None: first=n; break
    res[q]=first
    if q==9: out['carry_mod9_counts']=[counts[k] for k in (1,2,3,4,5,6,8,9,10)]
out['carry_first_injective']=res
# INTEGRATIO I: R(a,b)=(-b,a+b) on Z9^2, L=6I-adjacency, D=+-e1,+-e2,+-(e2-e1)
S=list(product(range(9),repeat=2)); idx={s:i for i,s in enumerate(S)}
R=lambda v:((-v[1])%9,(v[0]+v[1])%9)
D=[(1,0),(8,0),(0,1),(0,8),(8,1),(1,8)]
nb=[[idx[((s[0]+d[0])%9,(s[1]+d[1])%9)] for d in D] for s in S]
orb=[];lab={}
for s in S:
    if s in lab: continue
    o=[];y=s
    while y not in o: o.append(y); y=R(y)
    for y in o: lab[y]=len(orb)
    orb.append(o)
K=len(orb)
out['integratio_I_orbit_sizes']=dict(Counter(len(o) for o in orb))
# equitable: count of neighbors in each orbit same for all members
Q=[[0]*K for _ in range(K)]; eq=True
for i,o in enumerate(orb):
    rows=[tuple(Counter(lab[S[w]] for w in nb[idx[s]]).get(j,0) for j in range(K)) for s in o]
    eq&=len(set(rows))==1
    for j in range(K): Q[i][j]=rows[0][j]
out['integratio_I_equitable']=eq
mism=0; checks=0
for base in range(K):
    f=[1 if lab[s]==base else 0 for s in S]; g=[1 if i==base else 0 for i in range(K)]
    for t in range(120):
        f=[6*f[i]-sum(f[w] for w in nb[i]) for i in range(81)]
        g=[6*g[i]-sum(Q[i][j]*g[j] for j in range(K)) for i in range(K)]
        for i,s in enumerate(S):
            checks+=1; mism+= f[i]!=g[lab[s]]
out['integratio_I_checks_mismatches']=[checks,mism]
out['integratio_I_update_counts']=[K*120*81,K*120*K,6*K*120*81,6*K*120*K,round(100*(1-K/81),5)]
# INTEGRATIO II harmonic orbit table
seen=set();tab=[]
for s in S:
    if s in seen: continue
    o=[];y=s
    while y not in o: o.append(y); y=(y[1],(y[0]+y[1])%9)
    seen|=set(o); tab.append((min(o),len(o)))
out['integratio_II_orbits']=sorted(tab)
print(json.dumps(out))
