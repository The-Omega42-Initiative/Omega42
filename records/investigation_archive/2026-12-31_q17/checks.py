"""Independent Q17 checks. Python 3, standard library. Run python3 checks.py."""
from itertools import product,permutations
from collections import Counter
from math import gcd,lcm,comb
V=list(product(range(9),repeat=2))
def T(x): a,b=x;return b,(a+b)%9
def N(x): a,b=x;return (a*a+a*b-b*b)%9
def census(f,t=T,n=24):
 s=V; H=[() for _ in V]; C=[]
 for i in range(n):
  H=[h+(f(x),) for h,x in zip(H,s)];C.append(len(set(H)));s=list(map(t,s))
 return C
print(112,Counter(census(lambda x:(u*x[0]+v*x[1])%9)[1] for u,v in V))
print(113,all(N(T(x))==(-N(x))%9 for x in V))
print(134,Counter(gcd(b,9)==1 for a,b,c,d in product(range(9),repeat=4) if gcd(a*d-b*c,9)==1))
for f in [lambda x:min(x[0],-x[0]%9),lambda x:x[0]**2%9,lambda x:N(x)**2%9]:
 h=census(f);print(135,h[:4],h[-1])
def R(x):a,b=x;return (a+b)%9,-b%9
print(181,all(N(R(x))==N(x) and R(T(R(x)))==((x[0]-x[1])%9,-x[0]%9) for x in V))
def cycles(m,p):
 W=set(product(range(m),repeat=4));C=Counter()
 while W:
  s=x=next(iter(W));n=0
  while x in W:
   W.remove(x);n+=1;a,b,c,d=x;u,v=1,0
   for _ in range(p):u,v=(u*c+v*d)%m,(u*d+v*c+v*d)%m
   x=c,d,(a+u)%m,(b+v)%m
  if s!=x:raise ArithmeticError()
  C[n]+=1
 return sum(C.values()), max(C),lcm(*C),C[42]
for m,p in [(3,2),(9,1),(9,2),(9,3),(27,2)]:print(293,m,p,cycles(m,p))
# Lie rank by sparse modular elimination
P=list(product(range(3),repeat=3));G=[]
for i,x in enumerate(P):
 for j in range(3):
  a,b=[P.index(tuple((v+s*(j==k))%3 for k,v in enumerate(x))) for s in [1,-1]]
  G.append({27*i+a:1,27*i+b:-1})
B={};Q=[]
def insert(z):
 while z:
  k=min(z);c=z[k]%101
  if not c:del z[k];continue
  if k not in B:
   w={a:b*pow(c,-1,101)%101 for a,b in z.items() if b%101}
   B[k]=w;Q.append(w);return
  for a,b in B[k].items():z[a]=(z.get(a,0)-c*b)%101
for g in G:insert(g.copy())
for w in Q:
 if len(B)==701:break
 for g in G:
  z=Counter()
  for i,u in w.items():
   a,b=divmod(i,27)
   for j,v in g.items():
    c,d=divmod(j,27)
    if b==c:z[27*a+d]+=u*v
    if d==a:z[27*c+b]-=u*v
  insert(dict(z))
print(57,len(B))
def character(g):
 def act(x):return tuple(s*x[i] for i,s in g)
 f=sum(act(x)==x for x in product(range(-1,2),repeat=3))
 tr=sum(s for j,(i,s) in enumerate(g) if i==j)
 det=(-1)**sum(i>j for k,(i,s) in enumerate(g) for j,t in g[k+1:])
 for i,s in g:det*=s
 f2=sum(act(act(x))==x for x in product(range(-1,2),repeat=3))
 return comb(f,2)+(f2-f)//2-(f-1-det)*tr
D=0
for p in permutations(range(3)):
 for s in product([-1,1],repeat=3):
  g=list(zip(p,s));g2=[(p[i],t*s[i]) for i,t in g]
  D+=character(g)**2+character(g2)
print(64,D//96,D%96)
def histogram(m,r=1,e=0):
 seen=bytearray(m*m);out=Counter()
 for i in range(m*m):
  if seen[i]:continue
  j=i;n=0
  while not seen[j]:
   seen[j]=1;n+=1;a,b=divmod(j,m);j=b*m+(a+b+e*pow(b,r,m))%m
  if j!=i:raise ValueError
  out[n]+=1
 return out
for m in (9,16,144):
 h=histogram(m)
 print(787,m,h,[sum(v for k,v in h.items() if k%d==0) for d in [1,2,3,4,6,8,12,24]],sum(gcd(i,j)*a*b for i,a in h.items() for j,b in h.items()))
for k in range(1,8):print(809,k,sum(histogram(3**k,2,1).values()))
for r in (2,4,6,8,10,12):
 for m in (9,27,81):
  U=[i for i in range(m) if i%3];Dct=Counter()
  for e in U:
   h=histogram(m,r,2*e);Dct[h[1],any(3**k in h for k in range(1,9))]+=1
  print(875,r,m,len(U)//len({pow(i,r-1,m) for i in U}),dict(Dct))
from math import log,sqrt
z=(2,5);seq=[]
for t in range(24):seq.append(z[0] or 9);z=T(z)
print(15,sum(seq),z,Counter(a+b for a,b in zip(seq,seq[12:])),24*(1+sqrt(5))/2+6+log(27)+(3+sqrt(5))/2)
from itertools import combinations
edges=list(combinations(range(6),2));cnt=Counter()
for graph in combinations(edges,9):
 if sorted(Counter(sum(graph,())).values())!=[3]*6:continue
 t=sum(all(e in graph for e in combinations(tri,2)) for tri in combinations(range(6),3))
 F=sum(-2+3*sum(tuple(sorted((i,k))) in graph and tuple(sorted((j,k))) in graph for k in range(6)) for i,j in graph)
 cnt[t,F]+=1
print(308,cnt)
a=[(r,6-r-c,c) for r in range(1,6) for c in range(1,7-r)]
print(930,len(a),[x for x in a if min(x)==max(map(min,a))],max(a,key=lambda t:t[1]))
z=(1,0,0);O=[]
for i in range(26):
 O.append(z);a,b,c=z;z=(-c%3,(a+c)%3,b)
print(793,len(set(O)),O[13],z)
# exact line numerator at the grid, with radial perturbation of shell 1
L={tuple(sorted([i,j,P.index(tuple((-a-b)%3 for a,b in zip(P[i],P[j])))])) for i,j in combinations(range(27),2)}
def area(X):
 r=0
 for i,j,k in L:
  a,b=[[x-y for x,y in zip(X[t],X[i])] for t in (j,k)]
  r+=sum((a[u]*b[v]-a[v]*b[u])**2 for u,v in combinations(range(3),2))
 return r
from fractions import Fraction
for t in (-2,-1,0,1,2):
 X=[[v if v!=2 else -1 for v in p] for p in P]
 X=[[v*(1+t*(sum(map(abs,p))==1)) for v in p] for p in X]
 print(65,t,area(X),sum(x[0]**2 for x in X))
print(65,'flag',Counter(len({next((k for k,v in enumerate(P[i]) if v),3) for i in l}) for l in L))
def ranks(rows):
 B={}
 for row in rows:
  x=list(row)
  for i in range(len(x)):
   if x[i]%101:
    if i not in B:B[i]=[z*pow(x[i],-1,101)%101 for z in x];break
    x=[(z-x[i]*t)%101 for z,t in zip(x,B[i])]
 return len(B)
print(64,'star',ranks([[((sum(a*b for a,b in zip(u,v))+c)%3)-c for v in P[1:]] for u in P[1:] for c in range(3)]))
D=0;A=set();F=set();sign=0
for a,b,c,d in product(range(9),repeat=4):
 det=(a*d-b*c)%9
 if det%3==0:continue
 D+=1
 if (a+d)%9==1 and det==8:F.add((a,b,c,d))
 i=pow(det,-1,9)
 A.add(tuple(z*i%9 for z in [b*d-(a+b)*c,-b*b+(a+b)*a,d*d-(c+d)*c,-d*b+(c+d)*a]))
 if any(all(N((a*x+b*y,c*x+d*y))==u*N((x,y))%9 for x,y in [(1,0),(0,1),(1,1)]) for u in (1,2,4,5,7,8)):sign+=1
print(908,D,len(A),len(F),A==F,sign)
for f in (T,lambda x:((x[0]+x[1])%9,x[0]),lambda x:(x[1],(x[0]+2*x[1])%9)):
 x=(2,5)
 for j in range(7):x=f(x)
 print(96,x,sum(N(f(x))!=(-N(x))%9 for x in V))
# Translation and GL generators acting on unordered degree-four monomials
from itertools import combinations_with_replacement
X=set(combinations_with_replacement(range(27),4));G=[]
for op in [lambda a,b,c:(b,c,a),lambda a,b,c:(b,a,c),lambda a,b,c:((a+b)%3,b,c),lambda a,b,c:((a+1)%3,b,c)]:
 G.append([P.index(op(*x)) for x in P])
S=[]
while X:
 Q=[X.pop()]
 for x in Q:
  for g in G:
   y=tuple(sorted(g[i] for i in x))
   if y in X:X.remove(y);Q.append(y)
 S.append(len(Q))
print(797,len(S),sorted(S),sum(S))
# Team distances via parallel bit sets of unordered pairs
X=V; masks=[]
for i in range(24):
 masks.append(sum(1<<j for j,(x,y) in enumerate(combinations(X,2)) if x[0]%7!=y[0]%7))
 X=list(map(T,X))
def distance(team):
 at=[(1<<3240)-1]+[0]*len(team)
 for i in team:
  for j in range(len(team),0,-1):at[j]|=masks[i]&at[j-1]
 return sum(x==at[0] for x in at[1:])
for n in range(3,7):
 H=Counter(distance((0,)+t) for t in combinations(range(1,24),n-1))
 print(791,n,max(H),sum(H.values()),H[max(H)])
print(791,'witness',distance((0,1,3,5,6)))
print(795,[1+72*min(n,9)+8*min(n,10) for n in range(1,11)])
for m in [3,9,27]:
 U=list(product(range(m),repeat=3))
 assert all(len({(a*d%m,b*d%m) for a,b in [(0,0),(1,0),(0,1),(1,1)]})==4 for d in range(1,m))
 print(700,m,'all nonzero syndromes split')
import re
for pattern in [r'DOMAIN VERBATIM:\s*(.+)',r'DOMAIN VERBATIM:\s*(.*)',r'DOMAIN VERBATIM:\s*(.+)$',r'^\s*DOMAIN VERBATIM:\s*(.+)$']:
 print(138,pattern,re.search(pattern,'DOMAIN VERBATIM: first\nsecond',re.M).group(1))
# Unique Teichmueller representative found by direct search in each residue fibre
def mul(x,y,m=9):
 a,b,c=x;u,v,w=y
 return ((a*u-b*w-c*v)%m,(a*v+b*u+b*w+c*v-c*w)%m,(a*w+b*v+c*u+c*w)%m)
def pow27(x):
 for _ in range(3):x=mul(mul(x,x),x)
 return x
def add(x,y,m):return tuple((a+b)%m for a,b in zip(x,y))
def lift(x):return tuple(3*t for t in x)
rep={add(x,(0,0,0),3):x for x in product(range(9),repeat=3) if pow27(x)==x}
assert len(rep)==27
im={add(rep[d],lift(x),9) for d in P[1:] for x in P}
assert len(im)==702
assert all(mul(rep[u],rep[d])==rep[mul(u,d,3)] for u in P for d in P)
print(935,'representatives',len(rep),'units',len(im),'pair products',len(P)**2,'translation cubed at zero mod 9 and 27',9%9,9%27)
