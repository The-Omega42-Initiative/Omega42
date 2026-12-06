"""Proposed KG.LINEAR: residue observation lattice."""
from itertools import combinations
from math import log2
Q=((1,0),(0,1),(1,1),(1,2))
def partition(k,ids):
    m=3**k
    groups={}
    for a in range(m):
        for b in range(m):
            key=tuple((Q[i][0]*a+Q[i][1]*b)%3 for i in ids)
            groups.setdefault(key,[]).append((a,b))
    return frozenset(frozenset(g) for g in groups.values())
def verify():
    for k in (1,2,3):
        parts=set()
        for n in range(5):
            for ids in combinations(range(4),n):
                p=partition(k,ids); parts.add(p)
                if len(p)!=3**min(n,2) or any(len(g)!=3**(2*k-min(n,2)) for g in p):raise RuntimeError((k,ids))
        if len(parts)!=6:raise RuntimeError("lattice cardinality")
        if partition(k,(0,0))!=partition(k,(0,)):raise RuntimeError("duplicate control")
    print("PASS")
if __name__=="__main__":verify()
