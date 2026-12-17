from math import cos,pi
for n in (24,72,216,648):
 m=n//3
 for i in range(m):
  f=[cos(2*pi*(i+j*m)/n) for j in range(3)]
  assert abs(sum(f)/3)<1e-12
  assert abs(sum(v*v for v in f)/3-.5)<1e-12
 print(n,m)
