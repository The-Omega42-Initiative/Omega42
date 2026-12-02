from itertools import product
from collections import Counter
S=list(product(range(3),repeat=2))
def T(d): return d[1],sum(d)%3
def add(a,b): return tuple((x+y)%3 for x,y in zip(a,b))
def neg(a): return tuple(-x%3 for x in a)
def J(d): return int(d!=(0,0))
def F(a,b):
    s=add(a,b)
    return add(a,s),add(b,neg(s))
def check():
    P=list(product(S,repeat=2))
    assert len({F(a,b) for a,b in P})==81
    assert all(F(T(a),T(b))==tuple(map(T,F(a,b))) for a,b in P)
    assert all(add(*F(a,b))==add(a,b) for a,b in P)
    assert all(F(*F(*F(a,b)))==(a,b) for a,b in P)
    counts=Counter((J(a)+J(b),sum(map(J,F(a,b)))) for a,b in P)
    assert counts=={(2,2):56,(1,1):8,(1,2):8,(2,1):8,(0,0):1}
    print(sorted(counts.items()))
if __name__=='__main__': check()
