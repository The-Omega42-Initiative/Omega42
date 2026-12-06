"""Proposed adaptive information law; uniform prior."""
from itertools import combinations
from collections import Counter
from math import log2,isclose
def census(k):
    s=3**(k-1); m=3*s
    q=[lambda x:x%3]+[lambda x,r=r:x if x%3==r else m for r in range(3)]
    h=[]
    for n in range(5):
        h.append(max(-sum(v/m*log2(v/m) for v in Counter(tuple(q[i](x) for i in ids) for x in range(m)).values()) for ids in combinations(range(4),n)))
    return 2*log2(m)-max(h[i]+h[4-i] for i in range(5))
if __name__=="__main__":
    for k in range(1,7):
        r=census(k)
        if not isclose(r,2*(k-1)*log2(3)/3,abs_tol=1e-10): raise RuntimeError((k,r))
        print(k,r)
    if not isclose(census(1),0,abs_tol=1e-10): raise RuntimeError("negative control")
