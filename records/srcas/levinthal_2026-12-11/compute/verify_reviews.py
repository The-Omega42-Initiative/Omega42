# Recomputes the mathematical claims of ChatGPT's Levinthal navigation (CB-371), of CB-372 and of the CB-373 review,
# and writes them to verify_reviews.json. Standard library and numpy.
import json, math, re, sys, os
import numpy as np
R=0.0019872043; T=298; RT=R*T; out={"RT_298":RT}
def mfpt(eps,N=100,nu=1e8):
    a=lambda k: nu/2*(N-k); b=lambda k: nu*k*math.exp(-eps/RT); d=1/a(0); tot=d
    for k in range(1,N): d=(1+b(k)*d)/a(k); tot+=d
    return tot
ind={}
for e in [0,1,2,3,4]:
    p=(1/(1+2*math.exp(-e/RT)))**100; ind[str(e)]={"mfpt_s":mfpt(e),"P_all_preferred":p,"dG_effective":-RT*math.log(p/(1-p))}
out["independent_site_cb371"]=ind
lo,hi=0,40
for _ in range(100):
    m=(lo+hi)/2; p=(1/(1+2*math.exp(-m/RT)))**100; lo,hi=(m,hi) if -RT*math.log(p/(1-p))>-10 else (lo,m)
out["epsilon_for_minus10"]=hi
out["levinthal"]={"three_pow_100":3**100,"years":3**100*1e-13/3.15576e7,"bits":100*math.log2(3),"TdS_298":100*RT*math.log(3),
  "pN_minus10":1/(1+math.exp(-10/RT)),"dF_barrier_1e6":RT*math.log(1e6),"blocks_work":10*3**10}
# native lumpability and orbit first passage (CB-371/373)
S=[(a,b) for a in range(9) for b in range(9)]; Tm=lambda s:(s[1],(s[0]+s[1])%9); Ti={Tm(s):s for s in S}
def rates(slow=None,k=0.01):
    K={}
    for s in S:
        for t in (Tm(s),Ti[s]): K[(s,t)]=K.get((s,t),0)+(k if slow and (s==slow or t==slow) else 1.0)
    return K
cls=lambda s:(s[0]%3,s[1]%3)
def exact_classes(K):
    n=0
    for c in set(map(cls,S)):
        prof=set()
        for s in S:
            if cls(s)!=c: continue
            p={}
            for (x,y),r in K.items():
                if x==s and cls(y)!=c: p[cls(y)]=p.get(cls(y),0)+r
            prof.add(tuple(sorted(p.items())))
        n+=len(prof)==1
    return n
out["lumpability_mod3"]={"uniform":exact_classes(rates()),"seed_restricted":exact_classes(rates((2,5)))}
orb=[(2,5)]
while Tm(orb[-1])!=orb[0]: orb.append(Tm(orb[-1]))
def orbit_mfpt(slow):
    n=len(orb); A=np.zeros((n,n)); b=np.ones(n)
    for i in range(n):
        if i==12: A[i,i]=1; b[i]=0; continue
        for j in ((i+1)%n,(i-1)%n):
            r=0.01 if slow and (orb[i]==(2,5) or orb[j]==(2,5)) else 1.0; A[i,i]+=r; A[i,j]-=r
    return float(np.linalg.solve(A,b)[0])
out["orbit_first_passage"]={"antipode":list(orb[12]),"uniform":orbit_mfpt(False),"restricted":orbit_mfpt(True)}
# CB-372: three-state network
def three(u,v,w):
    d=u*v+w*(u+v); return ((v+2*w)/d,(u+2*w)/d)
out["cb372"]={str(w):{"(1,1)":three(1,1,w)[0],"(0,2)":three(0,2,w)[0],"uniform_start_(0,2)":sum(three(0,2,w))/2} for w in (0.01,1,100)}
# ring frustration (12 binary spins) and treewidth table
def ring(frustrated):
    best=None; cnt=0
    for m in range(4096):
        s=[1 if (m>>i)&1 else -1 for i in range(12)]; J=[1]*12
        if frustrated: J[11]=-1
        u=sum(1 for i in range(12) if s[i]*s[(i+1)%12]!=J[i])
        if best is None or u<best: best,cnt=u,1
        elif u==best: cnt+=1
    return best,cnt
out["ring12"]={"compatible":ring(False),"frustrated":ring(True)}
out["treewidth_work"]={str(w):100*3**(w+1) for w in (1,3,5,10,20,99)}
out["loops150_vs_levinthal"]={"two_pow_minus150":2**-150,"three_pow_minus100":3**-100,"ratio":2**-150/3**-100}
# Qwen's own table sums (CB-373)
q=sys.argv[1] if len(sys.argv)>1 else None
if q and os.path.exists(q):
    rows=[l for l in open(q,encoding='utf-8') if re.match(r'^\d+\s+\|',l)]
    out["qwen_table"]={"rows":len(rows),"letters":sum(int(r.split('|')[2]) for r in rows),"syllables":sum(int(r.split('|')[3]) for r in rows)}
json.dump(out,open('verify_reviews.json','w'),indent=1,default=float); print(json.dumps(out,indent=1,default=float)[:3000])
