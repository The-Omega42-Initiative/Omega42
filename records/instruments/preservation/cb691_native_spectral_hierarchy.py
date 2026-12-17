"""CB691 native spectral hierarchy."""
from math import sin,pi
for k in range(1,6):
 n=8*3**(k-1)
 ranks=[8]+[16*3**(j-2) for j in range(2,k+1)]
 assert sum(ranks)==n
 if k>1:
  fine=[m for m in range(n) if m%3]
  assert len(fine)==ranks[-1]
  assert abs(min(4*sin(pi*m/n)**2 for m in fine)-4*sin(pi/n)**2)<1e-12
 print(k,n,ranks[-1],4*sin(pi/n)**2)
