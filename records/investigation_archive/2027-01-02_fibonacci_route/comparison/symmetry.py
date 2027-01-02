from itertools import permutations,product
from collections import Counter
from fractions import Fraction
# Reconstruct the ordering by iteration without using the trial generator
x,y=0,1
O=[]
while (x,y) not in O:
 O.append((x,y));x,y=y,(x+y)%3
N=set()
for a,b,c,d in product(range(3),repeat=4):
 if (a*d-b*c)%3:
    p=tuple(O.index(((a*x+b*y)%3,(c*x+d*y)%3)) for x,y in O)
    if len({(j-i)%8 for i,j in enumerate(p)})>1:N.add(p)
def cycles(p):
 A=set(range(8));C=[]
 while A:
    x=min(A);n=0
    while x in A:
        A.remove(x);n+=1;x=p[x]
    C.append(n)
 return tuple(sorted(C))
def central(p):
 return sum(all(p[(j+s)%8]==(p[j]+s)%8 for j in range(8)) for s in range(8))
def half(p):return all(p[j+4]==(p[j]+4)%8 for j in range(4))
assert len(N)==40 and all(half(p) for p in N)
T=Counter(map(cycles,N));D=Counter();H=Counter();Z=Counter()
for p in permutations(range(8)):
 if cycles(p) in T and p not in N and len({(j-i)%8 for i,j in enumerate(p)})>1:
    k=cycles(p);D[k]+=1;H[k]+=half(p);Z[k,central(p)]+=1
F=sum(Fraction(T[k]*H[k],len(N)*D[k]) for k in T)
for k in T: print(k,'native',T[k],'other',D[k],'commute',H[k],'symmetries',[(j,Z[k,j]) for j in (1,2,4) if Z[k,j]])
print('weighted foreign rate',F,float(F),'balanced classification accuracy',float(1-F/2))
print('native stabilizers',Counter((cycles(p),central(p)) for p in N))
