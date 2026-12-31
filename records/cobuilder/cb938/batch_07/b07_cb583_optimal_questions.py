"""CB583 independent check: exact total-depth DP over candidate subsets, masks over 8 hypotheses."""
from functools import lru_cache
from math import log2
Q=[65,90,94,48,12]; ALL=frozenset(range(8))
sets=[frozenset(h for h in range(8) if m>>h&1) for m in Q]
memo={}
def D(S):
    if len(S)<=1: return 0
    if S in memo: return memo[S]
    best=float("inf")
    for q in sets:
        y,n=S&q,S-q
        if y and n: best=min(best,len(S)+D(y)+D(n))
    memo[S]=best; return best
roots=[]
for q in sets:
    y,n=ALL&q,ALL-q; roots.append(8+D(y)+D(n))
print("root totals",roots,"nonterminal memo subsets",len(memo))
for i,q in enumerate(sets,1):
    k=len(q); print("Q%d split %d/%d entropy %.6f"%(i,k,8-k,-(k/8)*log2(k/8)-((8-k)/8)*log2((8-k)/8)))
print("means",min(roots)/8,"vs balanced",roots[1]/8,"reduction",(roots[1]-min(roots))/roots[1])
def maxdepth(S):
    if len(S)<=1: return 0
    for q in sets:
        y,n=S&q,S-q
        if y and n and len(S)+D(y)+D(n)==D(S): return 1+max(maxdepth(y),maxdepth(n))
def md_root(i):
    q=sets[i]; return 1+max(maxdepth(ALL&q),maxdepth(ALL-q))
print("max depth root Q3",md_root(2),"root Q2",md_root(1))
