"""Finite, complete, deterministic tables. Each string is one column."""
import sys
from functools import lru_cache
def plan(y,*cols):
 if len(cols)!=5 or not y or any(len(c)!=len(y) or not set(c)<=set('012') for c in cols):raise ValueError('expected five full ternary columns')
 names='ABCDE'
 def split(S,k):
  return {d:tuple(i for i in S if cols[k][i]==d) for d in sorted({cols[k][i] for i in S})}
 @lru_cache(None)
 def solve(S,K,budget):
  Y={y[i] for i in S}
  if len(Y)==1:return next(iter(Y))
  if budget==0:return None
  ok={}
  for k in K:
   groups=split(S,k)
   if len(groups)<2:continue
   children={d:solve(g,tuple(t for t in K if t!=k),budget-1) for d,g in groups.items()}
   if None not in children.values():ok[names[k]]=children
  return ok or None
 for limit,label in [(4,'P'),(5,'I')]:
  moves=solve(tuple(range(len(y))),tuple(range(limit)),2)
  if isinstance(moves,str):return 'KNOWN',moves
  if moves:return label,moves
 return 'N',{}
if __name__=='__main__':
 for line in open(sys.argv[1]):
  if line[:2].isdigit():
   i,y,*cols=line.split()
   label,moves=plan(y,*cols)
   print(i,label+(next(iter(moves)) if moves else '-'))
