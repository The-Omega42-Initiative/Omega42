"""Omega42 PBC v0.1: exact weighted boundary summaries of binary parity graphs.
Scope metadata is retained to detect invalid gluing. No quotient search is implied.
"""
from dataclasses import dataclass
from itertools import product
from random import Random
from collections import Counter

@dataclass(frozen=True)
class Summary:
    scope: frozenset
    boundary: tuple
    edges: tuple
    free: int
    consistent: bool


def require(ok, msg):
    if not ok:
        raise ValueError(msg)


def summarize(vertices, edges, boundary, free=0):
    V = frozenset(vertices); B = tuple(sorted(set(boundary)))
    require(set(B) <= V, 'boundary outside scope')
    adj = {v: [] for v in V}
    for u,v,b in edges:
        require(u in V and v in V and type(b) is int and b in (0,1), 'bad edge')
        adj[u].append((v,b)); adj[v].append((u,b))
    signs = {}; out = []; Bset = set(B)
    for root in sorted(V):
        if root in signs: continue
        signs[root] = 0; stack = [root]; touch = []
        while stack:
            u = stack.pop()
            if u in Bset: touch.append(u)
            for v,b in adj[u]:
                t = signs[u]^b
                if v in signs:
                    if signs[v] != t: return Summary(V,B,(),0,False)
                else: signs[v] = t; stack.append(v)
        if not touch: free += 1
        else:
            r = min(touch)
            out.extend((r,v,signs[r]^signs[v]) for v in sorted(touch) if v != r)
    return Summary(V,B,tuple(sorted(out)),free,True)


def compose(a,b,boundary):
    shared = a.scope & b.scope
    require(shared <= (set(a.boundary)&set(b.boundary)), 'hidden shared vertex')
    B = tuple(sorted(set(boundary)))
    require(set(B) <= set(a.boundary)|set(b.boundary), 'cannot recover discarded boundary')
    scope = a.scope|b.scope
    if not a.consistent or not b.consistent: return Summary(scope,B,(),0,False)
    s = summarize(set(a.boundary)|set(b.boundary),a.edges+b.edges,B,a.free+b.free)
    return Summary(scope,s.boundary,s.edges,s.free,s.consistent)


def weight(s, bits):
    require(len(bits)==len(s.boundary) and all(type(b) is int and b in (0,1) for b in bits), 'bad boundary assignment')
    x = dict(zip(s.boundary,bits))
    return 2**s.free if s.consistent and all(x[u]^x[v]==b for u,v,b in s.edges) else 0


def check(s, vertices, edges):
    V = sorted(vertices); counts = Counter()
    for bits in product((0,1),repeat=len(V)):
        x = dict(zip(V,bits))
        if all(x[u]^x[v]==b for u,v,b in edges): counts[tuple(x[v] for v in s.boundary)] += 1
    for bits in product((0,1),repeat=len(s.boundary)):
        require(weight(s,bits)==counts[bits], 'boundary fiber mismatch')
    return 2**len(V),2**len(s.boundary)


def native_cycle(length):
    m=9; x=(2,5); reps=[]
    neg=lambda z:tuple(-a%m for a in z)
    rep=lambda z:min(z,neg(z))
    step=lambda z:(z[1],sum(z)%m)
    for _ in range(length): reps.append(rep(x));x=step(x)
    require(rep(x)==reps[0], 'not a quotient loop')
    edges=[(i,(i+1)%length,int(step(r)!=reps[(i+1)%length])) for i,r in enumerate(reps)]
    require(all(rep(step(r))==reps[(i+1)%length] for i,r in enumerate(reps)), 'incompatible quotient')
    mid=length//2
    a=summarize(range(mid+1),edges[:mid],(0,mid))
    b=summarize([0]+list(range(mid,length)),edges[mid:],(0,mid))
    return weight(compose(a,b,()),())


def selftest():
    rng=Random(42); ntests=0; source=0; boundary=0
    # Three regions, shared vertices 1,3,5; disjoint interiors; any external boundary subset.
    V=[{0,1,5},{1,2,3,6},{3,4,5,7}]; allv=set.union(*V)
    for k in range(400):
        E=[]
        for j,v in enumerate(V):
            vs=sorted(v)
            E.append([(rng.choice(vs),rng.choice(vs),rng.randrange(2)) for _ in range(rng.randrange(7))])
        B=set(rng.sample(sorted(allv),rng.randrange(9)))
        keep=[(v & B) | (v & set.union(*(V[t] for t in range(3) if t!=j))) for j,v in enumerate(V)]
        a,b,c=[summarize(v,e,t) for v,e,t in zip(V,E,keep)]
        ab=compose(a,b,(B|V[2]) & (V[0]|V[1])); abc=compose(ab,c,B)
        bc=compose(b,c,(B|V[0]) & (V[1]|V[2])); abc2=compose(a,bc,B)
        p,q=check(abc,allv,E[0]+E[1]+E[2]);source+=p;boundary+=q
        require(all(weight(abc,x)==weight(abc2,x) for x in product((0,1),repeat=len(B))),'composition order')
        ntests+=1
    # Each region consistent, global cycle inconsistent.
    a=summarize([0,1],[(0,1,0)],[0,1]);b=summarize([1,2],[(1,2,0)],[1,2]);c=summarize([0,2],[(0,2,1)],[0,2])
    require(not compose(compose(a,b,[0,2]),c,[]).consistent,'hidden frustration')
    # Disconnected components omitted at boundary must retain multiplicity.
    a=summarize([0,1,2],[(0,1,0)],[0]);b=summarize([0,3],[(0,3,1)],[0]);s=compose(a,b,[])
    require(weight(s,())==4,'lost hidden multiplicity')
    try: compose(summarize([0,1],[],[0]),summarize([1,2],[],[2]),[0,2])
    except ValueError: pass
    else: raise RuntimeError('hidden overlap accepted')
    require(native_cycle(12)==0 and native_cycle(24)==2,'native seed cycle')
    print('PBC PASS',ntests,'graphs',source,'source assignments',boundary,'boundary assignments')
    print('Controls: inconsistent join; hidden multiplicity; invalid overlap; native seed loops 12 -> 0, 24 -> 2')

if __name__=='__main__': selftest()
