import os as _os, sys as _sys; _sys.path.insert(0, _os.path.dirname(_os.path.abspath(__file__)))  # runs under python -I from any directory (CB-914)
from fractions import Fraction as Q
import random
from network_geometry_test import solve
rng=random.Random(421)
for n in (12,32,64):
 for eps in (Q(1,10**6),Q(1,10**9)):
  tp=fp=fn=tn=covered=total=0
  for trial in range(40):
   truth={i:Q(1,2) for i in rng.sample(range(1,n+1),4)}
   v=solve([1+truth.get(i,0) for i in range(1,n+1)])
   y=[v[0]]+[x+eps*Q(rng.randint(-100,100),100) for x in v[1:-1]]+[v[-1]]
   for i in range(1,n+1):
    r=y[i-1]+y[i+1]-3*y[i]
    bound=eps*(3+(i>1)+(i<n))
    assert abs(r-truth.get(i,0)*v[i])<=bound
    flag=abs(r)>bound
    tp+=flag and i in truth;fp+=flag and i not in truth
    fn+=not flag and i in truth;tn+=not flag and i not in truth
    total+=1
    if y[i]>eps:
     lo,hi=min((r-bound)/(y[i]-eps),(r-bound)/(y[i]+eps),(r+bound)/(y[i]-eps),(r+bound)/(y[i]+eps)),max((r-bound)/(y[i]-eps),(r-bound)/(y[i]+eps),(r+bound)/(y[i]-eps),(r+bound)/(y[i]+eps))
     assert lo<=truth.get(i,0)<=hi
     covered+=1
  print("NOISE",n,str(eps),"TP FP FN TN",tp,fp,fn,tn,"finite intervals",covered,"total",total)
