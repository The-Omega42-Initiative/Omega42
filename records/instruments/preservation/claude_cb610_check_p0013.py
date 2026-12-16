# Independent check of P0013 graph claims (Claude, 16 Dec 2026)
from fractions import Fraction
import itertools
E=[(0,1),(0,2),(0,5),(1,2),(1,3),(1,5),(2,4),(2,5),(3,4),(3,5),(3,6),(4,5),(4,7),(5,6),(5,7),(5,8),(6,7),(6,8),(6,9),(7,8),(7,9),(8,9)]
n=10; deg=[sum(v in e for e in E) for v in range(n)]
L=[[Fraction(0)]*n for _ in range(n)]
for u,v in E: L[u][u]+=1;L[v][v]+=1;L[u][v]-=1;L[v][u]-=1
M=[r[1:] for r in L[1:]]; det=Fraction(1)
for i in range(9):
    p=next(j for j in range(i,9) if M[j][i]!=0)
    if p!=i: M[i],M[p]=M[p],M[i]; det=-det
    det*=M[i][i]
    for j in range(i+1,9):
        f=M[j][i]/M[i][i]; M[j]=[a-f*b for a,b in zip(M[j],M[i])]
def conn(S):
    p=list(range(n))
    def f(x):
        while p[x]!=x:x=p[x]
        return x
    for i in S: a,b=f(E[i][0]),f(E[i][1]); p[a]=b
    return len({f(x) for x in range(n)})==1
cuts3=[c for c in itertools.combinations(range(22),3) if not conn([i for i in range(22) if i not in c])]
two_ok=all(conn([i for i in range(22) if i not in c]) for c in itertools.combinations(range(22),2))
adj={frozenset(e) for e in E}
auts=[p for p in itertools.permutations(range(n)) if all(frozenset((p[u],p[v])) in adj for u,v in E)]
print('degrees',deg,'spanning trees',det,'two-edge deletions connected',two_ok,'disconnecting triples',len(cuts3),'of',1540,'automorphisms',len(auts),auts[1] if len(auts)>1 else None)
