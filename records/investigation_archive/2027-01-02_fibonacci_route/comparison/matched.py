"""Proposed development sampler for CB-957. Reuses Claude's module next to it."""
import gen3 as g
from itertools import permutations
from collections import defaultdict
def stabilizer(q):
    return sum(g.rot(q,r)==q for r in range(8))
pool=defaultdict(list)
for q in permutations(range(8)):
    if q not in g.POW and q not in g.NATALL and stabilizer(q)==2:
        pool[g.ctype(q)].append(q)
assert all(stabilizer(q)==2 and pool[g.ctype(q)] for q in g.NAT)
def paired(rng):
    a=rng.choice(g.NAT)
    b=rng.choice(pool[g.ctype(a)])
    step=tuple((i+1)%8 for i in range(8))
    return (step,a),(step,b)
def world(rng,ground):
    return paired(rng)[int(ground=='foreign')]
if __name__=='__main__':
    import random
    R=random.Random(1729)
    for i in range(2000):
        (_,a),(_,b)=paired(R)
        assert stabilizer(a)==stabilizer(b)==2
        assert g.ctype(a)==g.ctype(b) and b not in g.NATALL and b not in g.POW
    print('2000 draws with replacement. Compatible foreign pool sizes:',[(k,len(pool[k])) for k in sorted({g.ctype(a) for a in g.NAT})])
