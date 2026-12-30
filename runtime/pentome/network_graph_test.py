from fractions import Fraction as Q
import random
from collections import deque
rng=random.Random(423)
def distances(adj,s):
 d=[len(adj)]*len(adj);d[s]=0;q=deque([s])
 while q:
  i=q.popleft()
  for j in adj[i]:
   if d[j]>d[i]+1:d[j]=d[i]+1;q.append(j)
 return d
def solve(adj,g,b):
 n=len(g);a=[[Q((len(adj[i])+g[i]) if i==j else -int(j in adj[i])) for j in range(n)]+[b[i]] for i in range(n)]
 for i in range(n):
  for j in range(i+1,n):
   f=a[j][i]/a[i][i]
   if f:
    for k in range(i,n+1):a[j][k]-=f*a[i][k]
 v=[Q(0)]*n
 for i in reversed(range(n)):v[i]=(a[i][-1]-sum(a[i][j]*v[j] for j in range(i+1,n)))/a[i][i]
 assert all((len(adj[i])+g[i])*v[i]-sum(v[j] for j in adj[i])==b[i] for i in range(n))
 return v
for n in (12,24,36):
 totals=[[0,0] for _ in range(3)];sites_total=0
 for t in range(12):
  adj=[set() for _ in range(n)]
  for i in range(1,n):
   j=rng.randrange(i);adj[i].add(j);adj[j].add(i)
  for _ in range(n//3):
   i,j=rng.sample(range(n),2);adj[i].add(j);adj[j].add(i)
  ds=[distances(adj,i) for i in range(n)];D=Q(max(map(len,adj)))+Q(3,2);eps=Q(1,10**6)
  sites=[min(range(n),key=lambda i:max(ds[i]))]
  while True:
   d=[min(ds[s][i] for s in sites) for i in range(n)]
   lower=1/(len(sites)*D**(max(d)+1))
   if lower/2>2*(2*max(map(len,adj))+1)*eps:break
   if len(sites)==n:raise RuntimeError("no certificate")
   sites.append(max(range(n),key=lambda i:d[i]))
  sites_total+=len(sites)
  faults=set(rng.sample(range(n),4));g=[Q(3,2) if i in faults else Q(1) for i in range(n)]
  noise=[eps*Q(rng.randint(-100,100),100) for i in range(n)]
  for arm,ss in enumerate([[0],list(range(n)),sites]):
   b=[Q(1,len(ss)) if i in ss else Q(0) for i in range(n)]
   v=solve(adj,g,b)
   if arm==2:assert min(v)>=lower
   y=[x+e for x,e in zip(v,noise)]
   for i in range(n):
    z=sum(y[j] for j in adj[i])-(len(adj[i])+1)*y[i]+b[i]
    if abs(z)>(2*len(adj[i])+1)*eps:totals[arm][0 if i in faults else 1]+=1
 assert totals[2]==[48,0] and totals[1]==[48,0]
 print("GRAPH",n,totals,"sites",sites_total,"uniform",12*n,flush=True)
