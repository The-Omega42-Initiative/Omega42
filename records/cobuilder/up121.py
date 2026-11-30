from itertools import product
# Twice the real and imaginary parts of exp(i*m*pi/12),
# in basis 1,sqrt(2),sqrt(3),sqrt(6), scaled by 2 again.
a=(0,1,0,1); b=(0,-1,0,1); c=(0,2,0,0)
neg=lambda v:tuple(-x for x in v)
points=[(a,b),(c,c),(b,a),(neg(b),a),(neg(c),c),(neg(a),b),(neg(a),neg(b)),(neg(c),neg(c)),(neg(b),neg(a)),(b,neg(a)),(c,neg(c)),(a,neg(b))]
# Actual coordinates are vectors divided by 4.
# For a polynomial in L, range <=r iff degree <=r on four distinct eigenvalues.
def degree(seq):
 for d in range(4):
  if len(set(seq))==1:return d
  seq=[tuple(y-x for x,y in zip(a,b)) for a,b in zip(seq,seq[1:])]
 raise AssertionError
counts=[0]*4; examples={}; faithful=[0]*4
for ids in product(range(12),repeat=4):
 r=max(degree([points[i][j] for i in ids]) for j in (0,1))
 counts[r]+=1; examples.setdefault(r,tuple(2*i+1 for i in ids))
 if any((2*i+1)%3 for i in ids):faithful[r]+=1
print('range counts',counts,'faithful',faithful,'examples',examples)
assert sum(counts)==20736 and counts[0]==12 and counts[1]==0
