from fractions import Fraction as F
from itertools import combinations
def det(a,b,c):return (b[0]-a[0])*(c[1]-a[1])-(b[1]-a[1])*(c[0]-a[0])
def tri(a,b,c,p):return F(det(a,b,c)**2,det(a,b,p)*det(b,c,p)*det(c,a,p))
def audit():
 for n in (8,24,72):
  v=[(i,i*i) for i in range(n)]
  if not all(det(a,b,c)>0 for a,b,c in combinations(v,3)):raise ValueError('positivity')
  p=(F(n-1,2)+F(1,101),F((n-1)*(2*n-1),6)+F(1,103))
  vals=[sum(tri(v[j],v[(j+i)%n],v[(j+i+1)%n],p) for i in range(1,n-1)) for j in range(n)]
  if len(set(vals))!=1:raise ValueError('fan disagreement')
  print(n,n-2,n,'equal forms')
if __name__=='__main__':audit()
