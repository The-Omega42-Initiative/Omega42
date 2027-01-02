from itertools import product,combinations
from collections import defaultdict,Counter
import json
from pathlib import Path
rows=json.loads(Path('cases.json').read_text())
def path(h,mode):
 a,b,u,c=h
 f=[a,b]
 for j in range(60):f.append((f[-1]+f[-2])%9)
 return tuple(((pow(u,j,9)*(-1)**(max(0,j-c) if c!=10 or mode=='switch' else 0)*f[t])%9) for j in range(59) for t in (j,j+1))
def group(seq,key):
 d=defaultdict(list)
 for h in seq:d[key(h)].append(h)
 return d
for mode in ['hold','switch']:
 H=list(product(range(9),range(9),(1,2,4,5,7,8),(2,4,6,8,10)))
 Z={h:path(h,mode) for h in H}
 assert all(z[20:70]==z[68:118] for z in Z.values())
 for channel in ('marks','pairs'):
  step=2 if channel=='marks' else 1
  def count(n):return group(H,lambda h:Z[h][:2*n:step])
  d=count(35)
  print(mode,channel,len(d),Counter(map(len,d.values())), 'first complete prefix',next(n for n in range(1,36) if len(count(n))==len(d)))
  for index in (2,3):
   print('uc'[index-2],sum(len(S) for S in d.values() if len({h[index] for h in S})==1))
  if channel=='pairs':
   for h in H:
    a,b,u,c=h
    assert len(d[Z[h][:70]])==(30 if a==b==0 else 3 if a%3==b%3==0 else 1)
 for r in rows:
  q=r['q'];S=list(map(tuple,r['S']))
  def y(h):return h[2] if q=='u' else h[3] if q=='c' else Z[h][2*int(q[1])]
  def separates(J):
   d=group(S,lambda h:tuple(Z[h][j] for j in J))
   return all(len(set(map(y,g)))==1 for g in d.values())
  for name,start,end in [('old',0,10),('extended',0,35),('future',10,35)]:
   J=[2*j for j in range(start,end) if 'x'+str(j)!=q]
   assert separates(J)==bool(r[mode][name])
   if not separates(J):continue
   # Remove repeated partitions before enumerating schedules
   cuts={}
   for j in J:cuts[tuple(Z[h][j]==Z[g][j] for h,g in combinations(S,2))]=j
   best=next(k for k in range(1,len(cuts)+1) if any(separates(t) for t in combinations(cuts.values(),k)))
   assert best==r[mode][name][0]
  for key,step in [('both',1),('finish',2)]:
   assert next((n for n in range(35) if separates([j for j in range(0,2*n+2,step) if j%2 or 'x'+str(j//2)!=q])),None)==r[mode][key]
print('Independent schedule, horizon and channel checks passed.')
