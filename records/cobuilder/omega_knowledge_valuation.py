"""Proposed KV.RELEVANCE; finite uniform prior."""
from collections import Counter
from math import log2,isclose
def entropy(values):
    c=Counter(values); n=sum(c.values())
    if not n: raise ValueError("empty population")
    return -sum(v/n*log2(v/n) for v in c.values())
def relevance(states,target,question):
    t=[target(x) for x in states]; q=[question(x) for x in states]
    h=entropy(q); i=max(0.0,min(h,entropy(t),entropy(t)+h-entropy(zip(t,q))))
    return h,i,i/h if h else None
def verify():
    w=[(a,b) for a in range(9) for b in range(9)]
    t=lambda x:x[0]%3
    for q,e in [(lambda x:x[1],0),(t,1),(lambda x:x[0],.5),(lambda x:sum(x)%3,0)]:
        if not isclose(relevance(w,t,q)[2],e,abs_tol=1e-12):raise RuntimeError("relevance")
    if relevance(w,t,lambda x:0)[2] is not None:raise RuntimeError("constant control")
    # Joint synergy: each coordinate residue alone tells nothing about their sum.
    s=lambda x:sum(x)%3
    for q in [lambda x:x[0]%3,lambda x:x[1]%3]:
        if relevance(w,s,q)[1]>1e-12:raise RuntimeError("synergy marginal")
    if not isclose(relevance(w,s,lambda x:(x[0]%3,x[1]%3))[1],log2(3)):raise RuntimeError("synergy joint")
    print("PASS")
if __name__=="__main__":verify()
