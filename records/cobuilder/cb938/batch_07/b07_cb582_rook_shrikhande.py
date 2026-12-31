"""CB582 independent check: 4x4 rook graph vs Shrikhande graph on Z4^2."""
from itertools import combinations
from collections import Counter
from fractions import Fraction
V=[(i,j) for i in range(4) for j in range(4)]
def rook(x,y): return x!=y and (x[0]==y[0] or x[1]==y[1])
S={(1,0),(3,0),(0,1),(0,3),(1,1),(3,3)}
def shri(x,y): return ((y[0]-x[0])%4,(y[1]-x[1])%4) in S
for name,adj in (("Rook",rook),("Shrikhande",shri)):
    A=[[1 if adj(x,y) else 0 for y in V] for x in V]
    A2=[[sum(A[i][k]*A[k][j] for k in range(16)) for j in range(16)] for i in range(16)]
    ok=all(A2[i][j]==(4 if i==j else 0)+2 for i in range(16) for j in range(16))
    tri=sum(1 for a,b,c in combinations(range(16),3) if A[a][b] and A[b][c] and A[a][c])
    k4=sum(1 for q in combinations(range(16),4) if all(A[a][b] for a,b in combinations(q,2)))
    dist={r:Counter() for r in range(7)}
    for v in range(16):
        N=[u for u in range(16) if A[v][u]]
        for r in range(7):
            for sub in combinations(N,r): dist[r][sum(A[a][b] for a,b in combinations(sub,2))]+=1
    print(name,"A^2=4I+2J",ok,"triangles",tri,"K4",k4)
    for r in range(7): print("  r",r,dict(sorted((k,v//16) for k,v in dist[r].items())))
    globals()[name]=dist
# one-sample Bayes accuracy for r=3, equal priors
R,Sh=Rook[3],Shrikhande[3]; tot=sum(R.values())
acc=sum(Fraction(max(R[k],Sh[k]),2*tot) for k in set(R)|set(Sh)); print("r=3 optimal accuracy",acc,"TV",sum(Fraction(abs(R[k]-Sh[k]),2*tot) for k in set(R)|set(Sh)))
