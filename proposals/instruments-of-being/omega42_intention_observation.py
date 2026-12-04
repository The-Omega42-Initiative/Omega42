from itertools import product
from math import log2
from collections import Counter
S=list(product((0,3,6),repeat=2))
Q=(0,0,1,1,2,3,4,5,6)
def read(x,t):
    a,b=x
    for _ in range(t%24): a,b=b,(a+b)%9
    return Q[a]
def split(B,t):
    g={}
    for x in B: g.setdefault(read(x,t),[]).append(x)
    return g
def entropy(values):
    c=Counter(values); n=sum(c.values())
    return -sum(v/n*log2(v/n) for v in c.values())
def score(B,f,t):
    return sum(len(g)/len(B)*entropy([f(x) for x in g]) for g in split(B,t).values())
def selftest():
    for j in (0,1):
        f=lambda x:x[j]
        assert [t for t in range(24) if score(S,f,t)==0]==list(range(j,24,4))
    assert all(len(g)==3 for t in range(24) for g in split(S,t).values())
    assert len({(read(x,0),read(x,1)) for x in S})==9
    assert all(abs(score(S,lambda x:x==(0,0),t)-entropy([True,False,False])/3)<1e-12 for t in range(24))
    print("PASS")
if __name__=="__main__": selftest()
