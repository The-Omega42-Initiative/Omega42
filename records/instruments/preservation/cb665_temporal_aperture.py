"""Exact finite-ring impulse recovery; no physical or biological claim.
Run: python3 cb665_temporal_aperture.py
"""
from itertools import combinations, product
from collections import Counter, defaultdict
import json

def recurrence(k):
    q, p = 3**k, 8*3**(k-1)
    def T(x): return x[1], (x[0]+x[1]) % q
    def inv(x): return (x[1]-x[0]) % q, x[0]
    n=0
    for a,b in product(range(q), repeat=2):
        x=(a,b)
        for _ in range(p):
            x=T(x)
        assert x==(a,b)
        x=(a,b)
        for _ in range(p-2):
            x=inv(x)
        u=x[0]
        assert u==T(T((a,b)))[0]
        for s in range(q):
            x1=(b,(a+b+s)%q)
            c=T(x1)[0]
            assert (c-u)%q==s
            n+=1
    return dict(depth=k, modulus=q, period=p, recovery_checks=n)

def mixed(k):
    q=3**k
    checks=0
    for j,l in product(range(1,k+1), repeat=2):
        m,n=3**j,3**l
        g=min(m,n)
        hist=defaultdict(Counter)
        onepre=defaultdict(Counter)
        onepost=defaultdict(Counter)
        for u,s in product(range(q),repeat=2):
            a,b=u%m,(u+s)%n
            hist[a,b][s]+=1
            onepre[a][s]+=1
            onepost[b][s]+=1
            checks+=1
        assert len(hist)==m*n
        for (a,b), c in hist.items():
            assert c==Counter({s:q//max(m,n) for s in range(q) if s%g==(b-a)%g})
        for h,mod in ((onepre,m),(onepost,n)):
            assert len(h)==mod
            assert all(c==Counter({s:q//mod for s in range(q)}) for c in h.values())
    return dict(depth=k, resolution_pairs=k*k, configuration_checks=checks)

def robust(q,e,r):
    d=2*e+r+1
    length=2*d
    checks=0
    for u,c in product(range(q),repeat=2):
        word=[u]*d+[c]*d
        for nr in range(r+1):
            for erased in combinations(range(length),nr):
                available=[i for i in range(length) if i not in erased]
                for ne in range(e+1):
                    for bad in combinations(available,ne):
                        choices=[[v for v in range(q) if v!=word[i]] for i in bad]
                        for replacements in product(*choices):
                            w=word.copy()
                            for i in erased: w[i]=None
                            for i,v in zip(bad,replacements): w[i]=v
                            recovered=[]
                            for block in (w[:d],w[d:]):
                                counts=Counter(v for v in block if v is not None)
                                value,count=counts.most_common(1)[0]
                                assert count>sum(counts.values())//2
                                recovered.append(value)
                            assert (recovered[1]-recovered[0])%q==(c-u)%q
                            checks+=1
    return dict(modulus=q,errors=e,erasures=r,readings=length,checks=checks)

def main():
    rec=[recurrence(k) for k in range(1,5)]
    mix=[mixed(k) for k in range(1,5)]
    fault=[robust(q,e,r) for q in (3,9) for e,r in ((0,0),(1,0),(0,1),(1,1),(2,0))]
    print(json.dumps(dict(recurrence=rec,mixed=mix,faults=fault,totals=dict(
        recurrence=sum(x['recovery_checks'] for x in rec),
        mixed=sum(x['configuration_checks'] for x in mix),
        faults=sum(x['checks'] for x in fault))),indent=2))
if __name__=='__main__': main()
