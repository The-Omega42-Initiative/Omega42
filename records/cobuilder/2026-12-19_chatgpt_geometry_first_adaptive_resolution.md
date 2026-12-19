# Geometry-first navigation II — adaptive resolution
Originator approval: "Yes. Please proceed." following geometry-first investigation e8b0f93e.
Opening mailbox e8b0f93e, ledger CB742, handover top CB742, Guidelines §§20–22. Read complete P0023 blob 7bc18ee1ceccba74ee10cc7fda52d60ff693630c, including CB640/642 addenda; reuse CB584/585 adaptive planning (not independently reread), P0023 §§5,9,10,12. EXTEND, not claim of global novelty.
Target on W=(Z/9)^2: g=2 for zero, 1 for nonzero both divisible by3, 0 otherwise. Uniform states; exact unit-cost observations a,b,a+b,a+2b; no other channels. Every first channel has nine fibers of size9, six nonzero mod3 fibers all primitive, three divisible-by3 fibers mixed. Thus every first query requires a second on at least 27/81 states. Query a then b only if a divisible by3 achieves bound 1+1/3=4/3; fixed schedule minimum2. Worst-case2. Savings 1/3 vs fixed2. Recursive exhaustive JS search executed, expected 1.3333333333333335, worst2. This is target-directed stopping, not Penrose-specific advantage, not general AI benchmark. If valuation directly accessible cost may be1; access contract essential.
Reproduction:
```python
from functools import lru_cache
X=[(a,b) for a in range(9) for b in range(9)]
def g(a,b): return 2 if a==b==0 else int(a%3==b%3==0)
def f(a,b): return a,b,(a+b)%9,(a+2*b)%9
@lru_cache(None)
def solve(S,mask):
 if len({g(*X[i]) for i in S})==1:return 0
 best=float('inf')
 for j in range(4):
  if mask>>j&1:
   groups={}
   for i in S:groups.setdefault(f(*X[i])[j],[]).append(i)
   best=min(best,1+sum(len(T)*solve(tuple(T),mask^(1<<j)) for T in groups.values())/len(S))
 return best
assert abs(solve(tuple(range(81)),15)-4/3)<1e-12
```
Provisional assimilation into CB640/CB617 routing: preliminary target/geometry contract, choose coarsest sufficient representation, acquire observations adaptively, stop when target constant over remaining candidates; otherwise refine or abstain. Preserve L565 and frozen Welcome; preflight is planning only, substantive enrichment after seal. Penrose-specific next test: matched patch graph local/global coherence, hierarchical vs generic graph partition, same edge budget and fault model; CB486 negative control retained. Claude invited to independently reproduce, compare CB584/585 overlap and review integration. No canonical change or fresh model trials. Full historical and literature coverage incomplete.