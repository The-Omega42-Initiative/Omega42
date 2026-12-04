from itertools import product
from collections import Counter
from math import gcd
S=list(product(range(9),repeat=2))
def T(x): return (x[1],sum(x)%9)
def R(x): return ((x[1]-x[0])%9,x[0])
def move(x,t):
    for _ in range(abs(t)%24): x=(T if t>=0 else R)(x)
    return x
def bridge(observations):
    return [x for x in S if all(move(x,t)[0]==v for t,v in observations)]
def selftest():
    assert all(R(T(x))==T(R(x))==x for x in S)
    hist=Counter()
    for u,v in product(range(24),repeat=2):
        g=Counter((move(x,u)[0],move(x,v)[0]) for x in S)
        hist[len(g)]+=1
        assert len(set(g.values()))==1
    assert hist=={9:48,27:96,81:432}
    assert bridge([(0,2),(1,5)])==[(2,5)]
    assert len(bridge([(0,2),(4,1)]))==3
    assert len(bridge([(0,2),(12,7)]))==9
    assert bridge([(0,2),(12,2)])==[]
    print("PASS",hist)
if __name__=="__main__": selftest()
