# Orbit census of T(a,b)=(b,a+b) on (Z/3^k)^2, k=1..6 (KAI orbit audit, CB-440, CB-446); KAI path count and F1 arithmetic.
from collections import Counter
import math
for k in range(1,7):
    m=3**k; seen=bytearray(m*m); c=Counter()
    for s0 in range(m*m):
        if seen[s0]: continue
        a,b=divmod(s0,m); n=0
        while not seen[a*m+b]: seen[a*m+b]=1; a,b=b,(a+b)%m; n+=1
        c[n]+=1
    print("k",k,"orbits",sum(c.values()),"max",max(c),dict(sorted(c.items())))
print("KAI paths depths 1-4",sum(9**d for d in range(1,5)),"pairs C(24,2)",24*23//2)
f1=lambda tp,fp,fn:2*tp/(2*tp+fp+fn)
print("KAI F1 orbit",f1(10,51,26),"union",f1(36,51,0),"intersection",f1(10,0,26))
N=lambda a,b,m:(a*a+a*b-b*b)%m
print("CB446 norm sign reversal all 81",all(N(b,(a+b)%9,9)==(-N(a,b,9))%9 for a in range(9) for b in range(9)),"log2 81",math.log2(81),"49/81",49/81*100)
