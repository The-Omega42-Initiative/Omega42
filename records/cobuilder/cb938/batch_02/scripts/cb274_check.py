# Independent: CB-274 orbit marginals and mutual information I = 2H(a) - log2(L) mod 9.
import math
from collections import Counter
def H(c,n): return -sum(v/n*math.log2(v/n) for v in c.values() if v)
for seed in [(0,0),(0,1),(0,2),(0,3),(0,4)]:
    x=seed; orb=[]
    while True:
        orb.append(x); x=(x[1],(x[0]+x[1])%9)
        if x==seed: break
    L=len(orb); ca=Counter(a for a,b in orb); cb=Counter(b for a,b in orb)
    I=H(ca,L)+H(cb,L)-math.log2(L)
    print('seed',seed,'length',L,'counts',[ca[i] for i in range(9)],'I',I,'H(a)=H(b)',abs(H(ca,L)-H(cb,L))<1e-12)
c=Counter(a for a in range(9) for b in range(9)); print('uniform 81 surface I',2*H(c,81)-math.log2(81))
