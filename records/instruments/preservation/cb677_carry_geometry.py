"""CB677 exact census and observation checks."""
from collections import Counter
def d(n):return (n%3,n//3%3,n//9%3)
def h(i,j):return sum(a!=b for a,b in zip(d(i),d(j)))
def v(i,j):
 z=(i-j)%27
 return 0 if z%3 else 1 if z%9 else 2
assert Counter((h(i,j),v(i,j)) for i in range(27) for j in range(27) if i!=j)=={(1,0):54,(1,1):54,(1,2):54,(2,0):216,(2,1):108,(3,0):216}
assert Counter(h(i,(i+1)%27) for i in range(27))=={1:18,2:6,3:3}
for coord,length,count in [(0,27,3),(1,3,9),(2,9,27)]:
 assert len({tuple(d((n+t)%27)[coord] for t in range(length)) for n in range(27)})==count
print("CB677 passed")
