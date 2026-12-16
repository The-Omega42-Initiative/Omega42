# CB624: scalar temporal observation distance; ChatGPT; run python cb624.py
from itertools import product, combinations
from collections import Counter
m=9
matrices={'Fibonacci':(0,1,1,1),'Identity':(1,0,0,1),'Swap':(0,1,1,0),'Shear':(1,1,0,1),'Rotation':(0,1,-1,0),'Alternative':(0,1,1,2)}
def rows(M,L):
 a,b,c,d=M; x,y=1,0; out=[]
 for _ in range(L):
  out.append((x,y)); x,y=(a*x+c*y)%m,(b*x+d*y)%m
 return out
def weights(R):return [sum((a*x+b*y)%m!=0 for a,b in R) for x,y in product(range(m),repeat=2) if (x,y)!=(0,0)]
for name,M in matrices.items():
 R=rows(M,24); print(name,[min(weights(R[:L])) for L in (2,4,8,12,24)],dict(Counter(weights(R))))
R=rows(matrices['Fibonacci'],24)
for L in (2,3,4,5,6):
 counts=Counter(min(weights([R[i] for i in S])) for S in combinations(range(24),L));print('schedule',L,sorted(counts.items()))
C=Counter()
for a,b,c,d in product(range(3),repeat=4):
 if (a*d-b*c)%3:
  C[min(weights(rows((a,b,c,d),24)))]+=1
print('GL2 F3 controls (integer lifts mod9)',dict(C))
