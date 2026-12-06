"""Proposed IE.PLAN: cost-sensitive adaptive inquiry, uniform prior."""
from functools import lru_cache
from collections import defaultdict
from math import log2,isclose

def plan(states,questions,cost,depth,penalty):
    if depth<0 or penalty<0 or not states or any(cost[q]<0 for q in questions):
        raise ValueError("invalid input")
    @lru_cache(None)
    def solve(f,d):
        best=(log2(len(f)),None,0.0,log2(len(f)))
        if not d: return best
        for name,q in questions.items():
            g=defaultdict(list)
            for x in f:g[q(x)].append(x)
            if len(g)<2:continue
            sub=[(len(a)/len(f),solve(tuple(a),d-1)) for a in g.values()]
            c=cost[name]+sum(p*r[2] for p,r in sub)
            h=sum(p*r[3] for p,r in sub)
            v=h+penalty*c
            if v<best[0]-1e-12:best=(v,name,c,h)
        return best
    return solve(tuple(states),depth)

def verify():
    w=tuple(range(8)); q={str(i):lambda x,i=i:x<i for i in (1,2,3)}
    for l,name,v in [(0,'2',1.4512050593046015),(.2,'2',1.8512050593046014),(.5,'3',2.388705059304601),(.75,'3',2.732455059304601),(1,None,3)]:
        r=plan(w,q,dict.fromkeys(q,1),2,l)
        if r[1]!=name or not isclose(r[0],v):raise RuntimeError((l,r))
    if plan(w,{'constant':lambda x:0},{'constant':0},4,0)[1] is not None:raise RuntimeError('negative control')
    print('PASS')
if __name__=='__main__':verify()
