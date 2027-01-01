"""Independent CB-951 check. Python 3, standard library. Run without -O."""
from itertools import product,combinations
from collections import Counter
from math import gcd,log2
from fractions import Fraction as F
assert __debug__
def shared(p,q):
    # independent bipartite support graph, traverse both sides
    edges={}
    for a,b in zip(p,q):
        edges.setdefault((0,a),set()).add((1,b))
        edges.setdefault((1,b),set()).add((0,a))
    count=0
    while edges:
        stack=[next(iter(edges))]; count+=1
        while stack: stack.extend(edges.pop(stack.pop(),()))
    return count
pairs=0
for m in [3,9]:
    W=list(product(range(m),repeat=2))
    readings=[tuple((a*x+b*y)%m for x,y in W) for a,b in W]
    for p,q in combinations(readings,2):
        assert len(set(zip(p,q)))*shared(p,q)==len(set(p))*len(set(q))
        pairs+=1
    if m==9:
        assert Counter(len(set(zip(readings[9],p))) for p in readings)=={9:9,27:18,81:54}
        classes={tuple(i for i,x in enumerate(p) if x==0):p for p in readings if len(set(p))==9}
        assert len(classes)==12
        assert Counter((len(set(zip(p,q))),shared(p,q)) for p,q in combinations(classes.values(),2))=={(81,1):54,(27,3):12}
        for step,expected in [(lambda a,b:(b,(a+b)%9),[81]*5),(lambda a,b:(b,(3*a+b)%9),[81,27,9,9,9]),(lambda a,b:(b,3*a%9),[81,27,9,3,1]),(lambda a,b:(0,0),[81,1,1,1,1])]:
            states=set(W)
            for size in expected:
                assert len(states)==size
                states={step(*x) for x in states}
assert pairs==3276
gaps=0
for m in [3,9,27,81]:
    x,y=zip(*product(range(m),repeat=2))
    a,b=x,y
    for g in range(1,8*m//3):
        a,b=b,tuple((s+t)%m for s,t in zip(a,b))
        c=gcd(3*g,m) if g%4==0 else 1
        assert shared(x,a)==c and len(set(zip(x,a)))==m*m//c
        gaps+=1
assert gaps==316
def odds(d,n):
    return F(4*5**(n-1)+(d-1)*4**n,5**(n-1)+d-1)
for d,peak,exp in [(100,5,[4,51.9,143.48,9.71]),(10,4,[4,19.88,18.48,4.52])]:
    assert [round(float(odds(d,n)),2) for n in (1,3,5,20)]==exp
    assert max(range(1,101),key=lambda n:odds(d,n))==peak
    assert all(odds(d,n+1)<odds(d,n) for n in range(peak,101))
assert round(float(odds(10,4)),2)==20.93
assert shared([0,0,1,1,2],[0,1,1,2,2])==1
assert round(log2(5)-1.6,4)==.7219
print("P0118 PASS",pairs,gaps,"census, viewpoints, dynamics, odds, nonlinear example")
