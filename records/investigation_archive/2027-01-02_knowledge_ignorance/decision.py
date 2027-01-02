from functools import lru_cache
from itertools import product
def word(a,b,u,c):
 w=[]
 for j in range(12):
  w.append(a)
  s=u if j<c else -u
  a,b=s*b%9,s*(a+b)%9
 return bytes(w)
W=sorted({word(*h) for h in product(range(9),range(9),(1,2,4,5,7,8),(2,4,6,8,12))})
@lru_cache(None)
def win(S,d):
 if len(S)<2:return 12
 if len(S)>9**d:return -1
 splits=[]
 for j in range(12):
  g={}
  for i in S:g.setdefault(W[i][j],[]).append(i)
  if len(g)<2:continue
  v=sorted(map(tuple,g.values()),key=len,reverse=True)
  if len(v[0])<=9**(d-1):splits.append((len(v[0]),j,v))
 for _,j,v in sorted(splits):
  if all(win(t,d-1)>=0 for t in v):return j
 return -1
def walk(S,d):
 j=win(S,d)
 assert j>=0
 if j==12:return [0]
 return [n+1 for a in set(W[i][j] for i in S) for n in walk(tuple(i for i in S if W[i][j]==a),d-1)]
S=tuple(range(len(W)))
for d in range(4,9):
 print(d,win(S,d),win.cache_info(),flush=True)
 if win(S,d)>=0:
  from collections import Counter
  print(Counter(walk(S,d)));break
