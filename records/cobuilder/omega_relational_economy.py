from itertools import product
from functools import lru_cache
P=list(product(range(3),repeat=3))
D=[p for p in P[1:] if p<tuple(-x%3 for x in p)]
@lru_cache(None)
def span(mask):
    s={(0,0,0)}
    for i,d in enumerate(D):
        if mask>>i&1:s={tuple((a[j]+c*d[j])%3 for j in range(3)) for a in s for c in range(3)}
    return len(s)
@lru_cache(None)
def terminals(mask):
    moves=[mask^(1<<i) for i in range(13) if mask>>i&1 and span(mask^(1<<i))==27]
    return frozenset().union(*(terminals(m) for m in moves)) if moves else frozenset([mask])
def main():
    full=(1<<13)-1
    t=terminals(full)
    if len(t)!=234 or any(m.bit_count()!=3 or span(m)!=27 for m in t):raise RuntimeError('terminal census')
    connected=[m for m in range(full+1) if span(m)==27]
    if any(not terminals(m)<=t for m in connected):raise RuntimeError('reachability')
    print('connected subsets',len(connected),'terminal bases',len(t),'all deletion paths terminate at rank-three bases')
if __name__=='__main__':main()
