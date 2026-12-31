"""Q-17 CB-721/722. Exact arithmetic, standard library. Run without -O."""
from itertools import product
from math import isqrt
def value(digits):
 a=b=0
 for d in reversed(digits):a,b=b+d,a+b
 return a,b
def validate():
 # Lucas residue cycle
 l=[2,1]
 for _ in range(24):l.append(l[-1]+l[-2])
 assert [z%9 for z in l[-2:]]==[2,1]
 print('Lucas mod 9:',[z%9 for z in l[:24]])
 assert [i for i in range(24) if l[i]%9==0]==[6,18]
 assert all(i%3 for i in range(24) if l[i]%9==1)
 for n in range(1,5):
  m=[d for d in product((-1,0,1),repeat=n) if value(d)!=(0,0) and all(z%3==0 for z in value(d))]
  assert bool(m)==(n==4)
 print('k=1 first nonzero collision',m[0],value(m[0]))
 # F_i and L_i. 2 phi^i = L_i + sqrt(5) F_i
 f=[0,1];l=[2,1];c=1
 for k in range(2,1001):
  M=3**k
  while l[c]+isqrt(5*f[c]**2)<2*M:
   c+=1
   if len(l)<=c:l.append(l[-1]+l[-2]);f.append(f[-1]+f[-2])
  j=c-2
  assert l[c]-2>=M
  d=[0]*(2*j+1);rem=M
  for i in range(j,0,-1):
   if rem>=l[i]:
    d[j+i]=1;d[j-i]=(-1)**i;rem-=l[i]
  assert rem in (0,1)
  d[j]=rem
  assert value(d)==(M*f[j-1],M*f[j])
  if k<=30 or k in (100,1000):print('k, length, central index',k,len(d),j,'digits low to high',''.join('-0+'[v+1] for v in d) if k<=30 else 'regenerate')
 print('All exact witness checks passed for k=2..1000')
if __name__=='__main__':validate()
