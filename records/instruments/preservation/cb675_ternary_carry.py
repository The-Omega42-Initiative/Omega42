"""CB675 exact finite checks."""
from collections import Counter
def d(n):return (n%3,n//3%3,n//9%3)
def F(x):
 a,b,c=x
 return ((a+1)%3,(b+(a==2))%3,(c+(a==b==2))%3)
assert all(F(d(n))==d((n+1)%27) for n in range(27))
assert Counter(sum(a!=b for a,b in zip(d(n),F(d(n)))) for n in range(27))=={1:18,2:6,3:3}
aff=[]
for j in range(27):
 z=d(j); cols=[tuple((a-b)%3 for a,b in zip(d((i+j)%27),z)) for i in (1,3,9)]
 if all(d((n+j)%27)==tuple((z[k]+sum(d(n)[i]*cols[i][k] for i in range(3)))%3 for k in range(3)) for n in range(27)):aff.append(j)
assert aff==[0,9,18]
print(aff)
