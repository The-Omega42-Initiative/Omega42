from collections import Counter, defaultdict
from itertools import product
import argparse
P=(0,1,2,0,3,4,0,5,6)
def audit(k):
    if not 2<=k<=4: raise ValueError("prototype exhaustive budget: depths 2–4")
    m=3**k
    g=defaultdict(list)
    for a,b in product(range(m),repeat=2):
        x,y=a,b
        trace=[]
        for _ in range(24):
            trace.append(P[x%9]); x,y=y,(x+y)%m
        g[tuple(trace)].append((a,b))
    return len(g),Counter(map(len,g.values())),Counter(len({(a*a+a*b-b*b)%m for a,b in v}) for v in g.values())
def lift(a,b,d,k):
    if not 1<=d<=k: raise ValueError("invalid depth")
    r=3**d
    return ((a%r+r*i,b%r+r*j) for i,j in product(range(3**(k-d)),repeat=2))
def selftest():
    assert audit(2)==(73,{1:72,9:1},{1:73})
    assert audit(3)==(73,{9:72,81:1},{3:73})
    assert audit(4)==(73,{81:72,729:1},{9:72,7:1})
    assert len(set(lift(2,5,2,4)))==81
    print("PASS")
if __name__=="__main__":
    p=argparse.ArgumentParser()
    p.add_argument("--selftest",action="store_true")
    p.add_argument("--depth",type=int,choices=(2,3,4))
    a=p.parse_args()
    if a.selftest: selftest()
    elif a.depth: print(audit(a.depth))
    else: p.error("choose --selftest or --depth")
