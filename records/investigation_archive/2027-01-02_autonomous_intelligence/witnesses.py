"""Four consecutive canonical starts, same unknown transition schedule."""
from collections import Counter
from functools import lru_cache
@lru_cache(None)
def design(m,n):
 if type(m)!=int or m<3 or n<1:raise ValueError
 v=m
 while v%3==0:v//=3
 if v!=1:raise ValueError
 w=[2%m,5%m]
 while len(w)<n+4:w.append(sum(w[-2:])%m)
 return tuple(tuple(w[i+j] for i in range(4)) for j in range(1,n+1))
def recover(rows,m=9):
 if len(rows)!=4 or len(set(map(len,rows)))!=1 or any(type(x)!=int or x<0 or x>=m for row in rows for x in row):raise ValueError('four complete residue records required')
 suspect=set();p=1;law=[]
 for col,c in zip(zip(*rows),design(m,len(rows[0]))):
  votes=[y*pow(a,-1,m)%m for y,a in zip(col,c) if a%3]
  v,n=Counter(votes).most_common(1)[0]
  if n<2 or not v%3:return None
  suspect.update(i for i,(y,a) in enumerate(zip(col,c)) if v*a%m!=y)
  if len(suspect)>1:return None
  law.append(v*pow(p,-1,m)%m);p=v
 return tuple(law),sorted(suspect)
if __name__=='__main__':
 from itertools import product
 from math import ceil
 from random import Random
 r=Random(504)
 for m in (3,9,27,81):
  U=[x for x in range(m) if x%3]
  checks=0
  for c in design(m,36):
   assert sum(bool(z%3) for z in c)==3
   for p in U:
    for bad,y in product(range(4),range(m)):
     votes=[(y if i==bad else a*p)*pow(a,-1,m)%m for i,a in enumerate(c) if a%3]
     assert votes.count(p)>=2;checks+=1
  print(m,checks,'column checks')
  for case in range(250):
   law=tuple(r.choice(U) for _ in range(17))
   rows=[];a,b=2%m,5%m
   for i in range(4):
    x,y=a,b;row=[]
    for u in law:
     x,y=u*y%m,u*(x+y)%m;row.append(x)
    rows.append(row);a,b=b,(a+b)%m
   assert recover(rows,m)==(law,[])
   for i in range(4):
    z=rows.copy();z[i]=[(d+r.randrange(1,m))%m for d in z[i]]
    assert recover(z,m)==(law,[i])
   rows[0][0]=(rows[0][0]+1)%m;rows[1][1]=(rows[1][1]+1)%m
   assert recover(rows,m)==None
  print('1000 damaged rows and 250 two-source conflict controls passed')
