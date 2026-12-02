from itertools import product, combinations
from fractions import Fraction
P=list(product(range(3),repeat=3)); idx={p:i for i,p in enumerate(P)}
lines={tuple(sorted((i,j,idx[tuple((-a-b)%3 for a,b in zip(P[i],P[j]))]))) for i,j in combinations(range(27),2)}
def score(X):
 return sum(sum(sum(X[i][k] for i in L)**2 for k in range(len(X[0]))) for L in lines)
def verify():
 if len(lines)!=117: raise RuntimeError('lines')
 for i in range(27):
  if sum(i in L for L in lines)!=13: raise RuntimeError('degree')
 X=[tuple(a-1 for a in p) for p in P]
 if score(X)!=12*sum(sum(a*a for a in p) for p in X):raise RuntimeError('identity')
 for i,j in combinations(range(27),2):
  if sum(i in L and j in L for L in lines)!=1:raise RuntimeError('pair')
 k=Fraction(1,7); e=[Fraction(1,r)+k*r for r in range(1,27)]
 if e.index(min(e))+1!=3:raise RuntimeError('rank')
 print('PASS: 117 lines; 351 unique pairs; line-centroid quadratic degeneracy; rank 3 at 1/7')
if __name__=='__main__':verify()
