"""CB626 check on small graphs: min Hamming distance between edge-difference labelings whose
target difference z_v-z_u differs equals local edge connectivity lambda(u,v)."""
from itertools import product, combinations
import random
def lam(n,E,u,v):
    best=len(E)
    for mask in range(1<<n):
        if (mask>>u&1) and not (mask>>v&1):
            best=min(best,sum(1 for a,b in E if (mask>>a&1)!=(mask>>b&1)))
    return best
def tdist(n,E,u,v,q):
    # potentials with z_u=0 (differences invariant to shift); distance between two = number of edges
    # whose difference changes = edges where the difference potential w=z-z' is nonconstant
    best=None
    for w in product(range(q),repeat=n):
        if w[u]!=0 or w[v]==0: continue
        d=sum(1 for a,b in E if w[a]!=w[b])
        best=d if best is None else min(best,d)
    return best
random.seed(626); ok=0; tests=0
for trial in range(60):
    n=random.randint(3,6); E=[e for e in combinations(range(n),2) if random.random()<0.55]
    for q in (2,3):
        u,v=0,n-1; tests+=1; ok+= lam(n,E,u,v)==tdist(n,E,u,v,q)
print("graphs tested",tests,"agreements",ok)
