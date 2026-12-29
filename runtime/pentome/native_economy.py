"""Exact native orbit economy model, conditional on proven invariance."""
from fractions import Fraction
def plan(k, observation_cost, propagation_cost, verification_cost, exhaustive=True):
    if type(k) is not int or not 1<=k<=4: raise ValueError("depth")
    if type(exhaustive) is not bool: raise ValueError("assurance")
    o,p,v=map(Fraction,(observation_cost,propagation_cost,verification_cost))
    if min(o,p,v)<0: raise ValueError("negative cost")
    q=3**k
    seen=set(); lengths=[]
    for a in range(q):
        for b in range(q):
            x=(a,b)
            if x in seen: continue
            n=0
            while x not in seen:
                seen.add(x);n+=1;x=(x[1],sum(x)%q)
            lengths.append(n)
    N=q*q; m=len(lengths)
    raw=N*o
    # Verification cost includes obtaining held-out observations.
    orbit=m*o+(N-m)*p+((N-m)*v if exhaustive else 0)
    return dict(depth=k,states=N,orbits=m,raw=str(raw),orbit=str(orbit),selected="PROPAGATE" if orbit<raw else "RAW",assurance="EXHAUSTIVE" if exhaustive else "CONDITIONAL_ON_PROVEN_INVARIANCE",trace="T(a,b)=(b,a+b) mod 3^k; one representative per orbit")
