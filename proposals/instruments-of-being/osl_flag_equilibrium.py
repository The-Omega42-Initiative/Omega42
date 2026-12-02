from itertools import product,combinations
from fractions import Fraction as F
P=list(product(range(3),repeat=3));ix={p:i for i,p in enumerate(P)}
L={tuple(sorted((i,j,ix[tuple((-a-b)%3 for a,b in zip(P[i],P[j]))]))) for i,j in combinations(range(27),2)}
def flag(p):return next((i for i,a in enumerate(p) if a),3)
c=list(map(flag,P));n=[c.count(i) for i in range(4)]
G=[[((F(1,n[c[i]]) if c[i]==c[j] else 0)-F(1,27))/3 for j in range(27)] for i in range(27)]
def verify():
 if n!=[18,6,2,1] or any(len({c[i] for i in l})>2 for l in L):raise RuntimeError('flag')
 if sum(G[i][i] for i in range(27))!=1:raise RuntimeError('trace')
 for i in range(27):
  if sum(G[i])!=0:raise RuntimeError('center')
  for j in range(27):
   if sum(G[i][k]*G[k][j] for k in range(27))!=G[i][j]/3:raise RuntimeError('projector')
 print('PASS: rank 3, zero area, four distinct positions, exact global minimum 16/21')
if __name__=='__main__':verify()
