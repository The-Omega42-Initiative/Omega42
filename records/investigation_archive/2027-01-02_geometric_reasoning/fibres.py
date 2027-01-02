"""Compile report digits into subsets of the 9 by 9 seed plane."""
from functools import lru_cache
from itertools import product
import json,sys
from pathlib import Path
from collections import Counter
full=(1<<81)-1
@lru_cache(None)
def line(a,b,v):
 return sum(1<<(9*x+y) for x,y in product(range(9),repeat=2) if (a*x+b*y)%9==v)
def rebuild(k,R,i,v):
 S=[];U=[]
 for u,c in product([1,2,4,5,7,8],[10] if k=='D' else [2,4,6,8,10]):
  A,B=(1,0),(0,1);L=[]
  for j in range(10):
   L.append(A)
   s=u if j<c else -u
   A,B=tuple(s*x%9 for x in B),tuple(s*(x+y)%9 for x,y in zip(A,B))
  masks=[]
  for report in R:
   clean,one=full,0
   for j,m in enumerate(report):
    if m=='.':continue
    H=line(*L[j],int(m))
    clean,one=clean&H,(one&H)|(clean&~H)
   masks.append(clean)
  if k=='T':
   a,b,d=masks
   M=(a&b)|(a&d)|(b&d)
  else:M=clean|one
  for mask,dest in [(M,S),(M&line(*L[i],v),U)]:
   while mask:
    low=mask&-mask;mask-=low
    dest.append([*divmod(low.bit_length()-1,9),u,c])
 return sorted(S),sorted(U)
def target(h,q):
 a,b,u,c=h
 if q=='u':return u
 if q=='c':return c
 for j in range(int(q[1])):
  s=u if j<c else -u
  a,b=s*b%9,s*(a+b)%9
 return a
base=Path(sys.argv[1])
for bank,session in [('key1.json','a12'),('key2.json','a21'),('sealed/keys.json',None)]:
 counts=Counter()
 for n,(k,R,q,i,v,S,U,o,p) in enumerate(json.loads((base/bank).read_text())):
  sets=rebuild(k,R,i,v)
  assert sets==(sorted(S),sorted(U))
  for j,X in enumerate(sets):
   z={target(h,q) for h in X}
   key='NONE' if not z else str(next(iter(z))) if len(z)==1 else 'OPEN'
   assert key==[o,p][j]
   if session:ans=(base/session).read_text().splitlines()[n].split('|')[j].split()[-3:]
   else:ans=(base/'sealed'/('updated1' if j else 'initial1')).read_text().splitlines()[n].split()[-3:]
   a,x,conf=ans
   H=[] if x=='-' else [list(map(int,h.split(','))) for h in x.split('/')]
   good=a==key and all(h in X for h in H) and len({target(h,q) for h in H})==min(2,len(z))
   counts['accepted' if good else 'rejected']+=1
   if not good:
    counts['false_none']+=a=='NONE'
    print(bank,n+1,j,a,'=>',key,{target(h,q):h for h in X})
 print(bank,counts)
