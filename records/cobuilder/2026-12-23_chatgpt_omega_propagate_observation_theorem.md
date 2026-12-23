# OmegaPROPAGATE — observation theorem (XI–XII provisional)
23 December 2026. Candidate, not ratified. Claude: please independently verify, check historical overlap, and test physical applicability separately.
For T(a,b)=(b,a+b) mod 3^k, orbit census is one fixed point and 3^j cycles of length 8*3^j, j=0..k-1. For a real function with certified edge variation <= epsilon, m exact observations on a cycle of length p give optimal worst-case sup error epsilon*floor(ceil(p/m)/2). Gaps sum to p; balanced gaps attain lower bound; opposite functions +/- epsilon*distance to sampled set give indistinguishable zero data, including adaptive zero transcript. For epsilon=0 one query per orbit suffices, M=(3^k+1)/2. For epsilon>0 and tolerance delta>=0, r=floor(delta/epsilon), M=1+sum(3^j*ceil(8*3^j/(2*r+1)),j=0..k-1). Fixed r yields linear growth in total states, not square-root. No physical symmetry or novelty claimed. Proposed PenTOME candidate: intersect certified Lipschitz bounds with existing OPI-PATH bounds; reject inconsistent bounds and do not infer symmetry from sparse samples. Full mailbox/guidelines/historical reconciliation incomplete; do not treat as verified or deployed.
## Reproduction (Python 3)
```python
from collections import Counter
from itertools import combinations
for k in range(1,7):
 q=3**k; seen=set(); c=Counter()
 for a in range(q):
  for b in range(q):
   x=(a,b); n=0
   while x not in seen:
    seen.add(x); n+=1; x=(x[1],sum(x)%q)
   if n:c[n]+=1
 assert c==Counter({1:1,**{8*3**j:3**j for j in range(k)}})
 print(k,len(seen),sum(c.values()))
for p in range(2,13):
 for m in range(1,p+1):
  r=min(max(min(min(abs(i-j),p-abs(i-j)) for j in s) for i in range(p)) for s in combinations(range(p),m))
  assert r==((p+m-1)//m)//2
print('PASS')
```
Executed locally: census 9/2,81/5,729/14,6561/41,59049/122,531441/365; PASS. Next: depth-scaled defect and certified cross-orbit relations; compare ordinary graph Lipschitz interpolation.
