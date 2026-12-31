# Independent recompute: OmegaCRUCIBLE I and II censuses (case coefficients as in the deposited sources),
# and OmegaINTEGRATIO IV optimum by an independent weighted independent-set solver on a re-generated instance.
import json
from functools import lru_cache
out={}
# CRUCIBLE I: homogeneous quadratic r(x,y)=N(ax+by,cx+dy)-s N(x,y); three probes vs exhaustive
rows=[]
for k in range(1,6):
    m=3**k; N=lambda a,b:(a*a+a*b-b*b)%m; agree=0; full=0
    for j in range(24):
        a,b,c,d=(j*7+1)%m,(j*j+2)%m,(j*11+3)%m,(j*13+5)%m; s=1 if j%2 else -1
        r=lambda x,y:(N((a*x+b*y)%m,(c*x+d*y)%m)-s*N(x,y))%m
        zero=all(r(x,y)==0 for x in range(m) for y in range(m)); full+=m*m
        agree+= zero==all(r(x,y)==0 for x,y in ((1,0),(0,1),(1,1)))
    rows.append(dict(m=m,agree=agree,full=full,compact=72))
out['crucible_I']=rows
# CRUCIBLE II
rows=[]
for m in (3,9,27,81):
    fa={'zero':0,'quadratic':0,'affine':0,'cubic':0,'null':0}; ge=0; full=0; gr=0
    for j in range(24):
        c=1+j%(m-1)
        fs={'zero':lambda x,y:0,'quadratic':lambda x,y:c*x*y%m,'affine':lambda x,y:c*x*(x-1)%m,'cubic':lambda x,y:c*x*(x-1)*(x+1)%m,'null':lambda x,y:(m//3)*x*(x-1)*(x+1)%m}
        for kd,f in fs.items():
            p=all(f(x,y)==0 for x,y in ((1,0),(0,1),(1,1))); t=all(f(x,y)==0 for x in range(m) for y in range(m)); full+=m*m
            if p and not t: fa[kd]+=1
            g=p if kd in ('zero','quadratic') else t; ge+= g!=t; gr+= 3 if kd in ('zero','quadratic') else m*m
    rows.append(dict(m=m,falseAccept=sum(fa.values()),byKind=fa,guardErrors=ge,full=full,guardReads=gr))
out['crucible_II']=rows
# INTEGRATIO IV: regenerate instances (LCG seed 42017, p=.38, group sizes 2+i%3) and solve weighted MIS on base graph
seed=42017
def rnd():
    global seed
    seed=(seed*1664525+1013904223)%2**32; return seed/4294967296
res=[]
for n in (12,18,30,42):
    adj=[0]*n
    for i in range(n):
        for j in range(i+1,n):
            if rnd()<.38: adj[i]|=1<<j; adj[j]|=1<<i
    w=[2+i%3 for i in range(n)]
    twins=len(set(adj))<n
    @lru_cache(None)
    def best(S):
        if S==0: return 0
        # pick lowest-index vertex v; branch take/skip
        v=(S&-S).bit_length()-1
        if adj[v]&S==0: return w[v]+best(S&~(1<<v))
        return max(w[v]+best(S&~(1<<v)&~adj[v]), best(S&~(1<<v)))
    opt=best((1<<n)-1); best.cache_clear()
    res.append(dict(N=sum(w),K=n,optimum=opt,base_twins=twins))
out['integratio_IV']=res
print(json.dumps(out))
