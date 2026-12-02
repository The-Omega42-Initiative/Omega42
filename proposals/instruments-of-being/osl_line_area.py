from itertools import product, combinations
from fractions import Fraction
from collections import Counter
P=list(product(range(3),repeat=3)); idx={p:i for i,p in enumerate(P)}
L=sorted({tuple(sorted((i,j,idx[tuple((-a-b)%3 for a,b in zip(P[i],P[j]))]))) for i,j in combinations(range(27),2)})
def dot(a,b): return sum(x*y for x,y in zip(a,b))
def area4(X,l):
 a,b,c=(X[i] for i in l);u=[y-x for x,y in zip(a,b)];v=[y-x for x,y in zip(a,c)];return dot(u,u)*dot(v,v)-dot(u,v)**2
def score(X):return sum(area4(X,l) for l in L)
def verify():
 X=[tuple(a-1 for a in p) for p in P]; Y=X.copy();Y[0],Y[13]=Y[13],Y[0]
 hist=Counter(area4(X,l) for l in L)
 if len(L)!=117 or score(X)==score(Y):raise RuntimeError('orientation test')
 for t in P:
  Z=[X[idx[tuple((a+b)%3 for a,b in zip(p,t))]] for p in P]
  if score(Z)!=score(X):raise RuntimeError('translation')
 Z=[X[idx[(b,c,(a+b+c)%3)]] for a,b,c in P]
 if score(Z)!=score(X):raise RuntimeError('tribonacci')
 print('grid',score(X),'swap',score(Y),'histogram',sorted(hist.items()),'normalized',Fraction(score(X),54**2),Fraction(score(Y),54**2))
if __name__=='__main__':verify()
