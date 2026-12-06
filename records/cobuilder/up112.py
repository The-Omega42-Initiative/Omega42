from math import comb
from fractions import Fraction
M=[[Fraction((comb(4-i,j) if j<=4-i else 0)-int(i==j)) for i in range(5)] for j in range(5)]
v=[1,-2,-1,2,1]
assert all(sum(a*b for a,b in zip(r,v))==0 for r in M)
rank=0
for j in range(5):
 k=next((i for i in range(rank,5) if M[i][j]),None)
 if k is None: continue
 M[rank],M[k]=M[k],M[rank]
 for i in range(rank+1,5):
  f=M[i][j]/M[rank][j]
  M[i]=[a-f*b for a,b in zip(M[i],M[rank])]
 rank+=1
assert rank==4
print('rank',rank,'nullity',5-rank,'basis',v)
