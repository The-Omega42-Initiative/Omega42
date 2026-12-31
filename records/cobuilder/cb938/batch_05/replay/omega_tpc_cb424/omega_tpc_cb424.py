import numpy as np
from scipy.integrate import quad
from collections import Counter
from math import log, prod
N=1000002
spf=np.zeros(N+1,dtype=np.int32)
for p in range(2,N+1):
 if spf[p]==0:
  spf[p::p][spf[p::p]==0]=p
omega=np.zeros(N+1,dtype=np.int8)
for n in range(2,N+1): omega[n]=omega[n//spf[n]]+1
prime=omega==1
p=np.flatnonzero(prime)
C=prod(1-1/(int(q)-1)**2 for q in p[1:])
print('C',C)
for x in [1000,10000,100000,1000000]:
 a=np.arange(2,x-1); twins=a[prime[a]&prime[a+2]]; pred=2*C*quad(lambda t:1/log(t)**2,2,x)[0]; print(x,len(twins),pred,dict(Counter(twins%9)))
for z in [5,7,11,31,101]:
 a=np.arange(z+1,1000000-1); mask=np.ones(len(a),dtype=bool)
 for q in p[p<=z]: mask &= (a%q!=0)&((a+2)%q!=0)
 a=a[mask]; c=Counter(zip(omega[a]%2,omega[a+2]%2)); print('wheel',z,len(a),dict(c),int(np.sum(prime[a]&prime[a+2])))
for k in range(1,5):
 m=9**k;a=np.arange(5,1000000-1); a=a[(a%6)==5]; t=a[prime[a]&prime[a+2]]; groups=Counter(t%m); print('depth',k,m,len(groups),m//3,min(groups.values()),max(groups.values()))
for r in [2,5,8]:
 a=np.arange(5,1000); a=a[a%18==r%9+(9 if r%2==0 else 0)]; print(r,[(int(n),int(omega[n]),int(omega[n+2])) for n in a[:8]])
