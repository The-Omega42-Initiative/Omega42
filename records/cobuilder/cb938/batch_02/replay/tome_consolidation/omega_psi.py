from itertools import product
from collections import Counter
from math import gcd

def require(x):
 if not x: raise ValueError('audit failure')
def T(x,m):a,b=x;return b,(a+b)%m
def N(x,m):a,b=x;return (a*a+a*b-b*b)%m
def orbit(x,m,step=1):
 y=x;n=0
 while True:
  for _ in range(step):y=T(y,m)
  n+=1
  if y==x:return n

def audit():
 for m in (3,9,27,81):
  c=Counter();p=Counter();P=8*m//3
  for x in product(range(m),repeat=2):
   require(N(T(x,m),m)==-N(x,m)%m)
   n=orbit(x,m);c[n]+=1
   require(n==1 if x==(0,0) else n==8*m//gcd(m,gcd(*x))//3)
   require(orbit(x,m,2)==n//gcd(n,2));p[n//gcd(n,2)]+=1
  print(m,'A', {k:v//k for k,v in sorted(c.items())},'P',{k:v//k for k,v in sorted(p.items())})
 # Two distinct substitution words with identical populations.
 require(Counter('tts')==Counter('tst') and 'tts'!='tst')
 print('PASS population noninjectivity control')
if __name__=='__main__':audit()
