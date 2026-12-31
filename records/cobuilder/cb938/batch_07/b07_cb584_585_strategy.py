"""CB584/CB585 independent check: target-terminal exact DP vs greedy policies on the fixed
LCG(seed 584) generator described in the records (masks 1+(r>>16)%254, costs 1+(r>>16)%4, target)."""
from math import log2
from functools import lru_cache
M=2**32
def gen():
    s=584
    def r():
        nonlocal s; s=(s*1664525+1013904223)%M; return s
    for _ in range(1024):
        q=[1+((r()>>16)%254) for _ in range(6)]; c=[1+((r()>>16)%4) for _ in q]; t=1+((r()>>16)%254)
        yield q,c,t
pc=lambda s:bin(s).count("1")
H=lambda p:0 if p<=0 or p>=1 else -p*log2(p)-(1-p)*log2(1-p)
tot=dict(cases=0,excl=0,exact=0,full=0,targ=0,better_full=0,equal_full=0,better_targ=0)
for q,c,t in gen():
    done=lambda s:not(s&t) or not(s&~t&255)
    @lru_cache(None)
    def ex(s):
        if done(s): return 0
        b=float("inf")
        for qi,ci in zip(q,c):
            a,o=s&qi,s&~qi
            if a and o: b=min(b,pc(s)*ci+ex(a)+ex(o))
        return b
    ent=lambda s:H(pc(s&t)/pc(s))
    def pol(score):
        @lru_cache(None)
        def f(s):
            if done(s): return 0
            best=None;rank=-1e300
            for i,(qi,ci) in enumerate(zip(q,c)):
                a,o=s&qi,s&~qi
                if not(a and o): continue
                v=score(s,a,o)/ci
                if v>rank+1e-12: rank=v;best=i
            if best is None: return float("inf")
            return pc(s)*c[best]+f(s&q[best])+f(s&~q[best])
        return f
    full=pol(lambda s,a,o:H(pc(a)/pc(s)))
    targ=pol(lambda s,a,o:max(0,ent(s)-(pc(a)*ent(a)+pc(o)*ent(o))/pc(s)))
    x=ex(255)
    if x==float("inf"): tot["excl"]+=1; continue
    g,h=full(255),targ(255)
    tot["cases"]+=1;tot["exact"]+=x;tot["full"]+=g;tot["targ"]+=h
    tot["better_full"]+=x<g;tot["equal_full"]+=x==g;tot["better_targ"]+=x<h
print(tot)
print("saving vs full %.7f%%  improvement freq %.6f%%"%(100*(tot['full']-tot['exact'])/tot['full'],100*tot['better_full']/tot['cases']))
print("break-even per instance",(tot['full']-tot['exact'])/(8*tot['cases']))
