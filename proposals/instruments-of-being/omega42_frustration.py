from itertools import product
from collections import Counter
S=list(product(range(9),repeat=2)); I=(1,0,0,1)
def N(x): a,b=x;return (a*a+a*b-b*b)%9
def act(m,x):a,b,c,d=m;u,v=x;return ((a*u+b*v)%9,(c*u+d*v)%9)
def mul(m,n):a,b,c,d=m;e,f,g,h=n;return ((a*e+b*g)%9,(a*f+b*h)%9,(c*e+d*g)%9,(c*f+d*h)%9)
def inv(m):a,b,c,d=m;k=pow((a*d-b*c)%9,-1,9);return (d*k%9,-b*k%9,-c*k%9,a*k%9)
G=[m for m in product(range(9),repeat=4) if (m[0]*m[3]-m[1]*m[2])%3 and all(N(act(m,x))==N(x) for x in S)]
R=[];seen=set()
for x in S:
 if x not in seen:R.append(x);seen.update(act(g,x) for g in G)
idx={g:i for i,g in enumerate(G)}; flat=[[idx[inv(mul(v,u))] for v in G] for u in G]
def census(h):
 C={(x,y):[0 if (z:=act(g,x))==y else 9+h(N(((z[0]-y[0])%9,(z[1]-y[1])%9))) for g in G] for x,y in product(R,repeat=2)}
 hist=Counter()
 for x,y,z in product(R,repeat=3):
  a,b,c=C[x,y],C[y,z],C[z,x]; low=min(a)+min(b)+min(c); f=min(a[i]+b[j]+c[flat[i][j]] for i,j in product(range(24),repeat=2));hist[f-low]+=1
 return hist
if __name__=='__main__':
 assert len(G)==24 and len(R)==9
 for name,h in [('norm',lambda n:n),('blind',lambda n:0),('separating counterexample',lambda n:int(n==1))]:print(name,census(h))
 assert census(lambda n:n)=={0:633,1:66,2:18,3:12}
 assert census(lambda n:0)=={0:729}
