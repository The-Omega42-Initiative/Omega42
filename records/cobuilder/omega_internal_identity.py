from collections import Counter
from fractions import Fraction
import numpy as np
P=[(a,b) for a in range(9) for b in range(9)]
T=lambda x:(x[1],sum(x)%9)
idx={x:i for i,x in enumerate(P)}
U=np.zeros((81,81))
for x in P: U[idx[T(x)],idx[x]]=1
K=2*np.eye(81)-U-U.T
expected=Counter({0:5})
for n in (8,24,24,24):
 for j in range(1,n):expected[Fraction(j,n)]+=1
vals=sorted(2-2*np.cos(2*np.pi*float(f)) for f,m in expected.items() for _ in range(m))
err=max(abs(np.linalg.eigvalsh(K)-vals))
if err>1e-10:raise RuntimeError(err)
# Internal norm-square operator commutes with recurrence.
q=np.diag([(a*a+a*b-b*b)**2%9 for a,b in P])
if np.max(abs(q@U-U@q))!=0:raise RuntimeError('charge')
# Shear on two internal states: preserves total and commutes with simultaneous T.
for x in P:
 for y in P:
  z=tuple((a+b)%9 for a,b in zip(x,y))
  if T(z)!=tuple((a+b)%9 for a,b in zip(T(x),T(y))):raise RuntimeError('equivariance')
# A nontrivial total-preserving reversible collision: (x,y)->(2x+y,-x).
  v=tuple((2*a+b)%9 for a,b in zip(x,y));w=tuple(-a%9 for a in x)
  if tuple((a+b)%9 for a,b in zip(v,w))!=z:raise RuntimeError('total')
  if tuple(-a%9 for a in w)!=x or tuple((a+2*b)%9 for a,b in zip(v,w))!=y:raise RuntimeError('inverse')
print('spectral error',err,'zero modes',sum(abs(v)<1e-10 for v in vals),'pair checks',81**2)
