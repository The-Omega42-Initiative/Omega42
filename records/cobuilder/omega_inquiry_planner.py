"""Proposed AT.PLAN: exact finite-horizon expected entropy minimization."""
from functools import lru_cache
from collections import defaultdict
from math import log2,isclose
from fractions import Fraction

def plan(states, questions, depth, prior=None):
    states=tuple(states)
    p=prior if prior is not None else {x:Fraction(1,len(states)) for x in states}
    if depth<0 or not states or not questions or any(p[x]<=0 for x in states):
        raise ValueError("positive prior, nonempty states/questions, nonnegative depth required")
    def mass(f): return sum(p[x] for x in f)
    def entropy(f):
        z=mass(f)
        return -sum(float(p[x]/z)*log2(float(p[x]/z)) for x in f)
    @lru_cache(None)
    def solve(f,d):
        if d==0 or len(f)==1: return entropy(f),None,()
        rows=[]
        for name,q in questions.items():
            groups=defaultdict(list)
            for x in f: groups[q(x)].append(x)
            branches=tuple((r,tuple(g),solve(tuple(g),d-1)) for r,g in groups.items())
            v=sum(float(mass(g)/mass(f))*sub[0] for r,g,sub in branches)
            rows.append((v,name,branches))
        return min(rows,key=lambda row:(row[0],row[1]))
    return solve(states,depth)

def verify():
    w=tuple(range(8))
    q={str(i):lambda x,i=i:x<i for i in (1,2,3)}
    a=plan(w,q,1); b=plan(w,q,2)
    if a[1]!='3' or b[1]!='2' or not isclose(b[0],1.4512050593046015): raise RuntimeError("greedy counterexample")
    w=tuple((a,b) for a in range(9) for b in range(9))
    q={str(j):lambda x,j=j:x[j]%3 for j in range(2)}
    q.update({f"{j}:{r}":lambda x,j=j,r=r:x[j] if x[j]%3==r else 9 for j in range(2) for r in range(3)})
    for d in range(5):
        v=plan(w,q,d)[0]
        if not isclose(v,(4-d)*log2(3),abs_tol=1e-10): raise RuntimeError((d,v))
    if not isclose(plan(w,{"constant":lambda x:0},3)[0],log2(81)): raise RuntimeError("negative control")
    print("PASS")
if __name__=="__main__": verify()
