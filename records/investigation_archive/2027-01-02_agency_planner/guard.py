"""Checks guarantee against a supplied expanded universe, never assumes completeness."""
from plan import plan
from itertools import combinations
def guard(y,cols,additional):
 if additional is None:return {'scope':'candidate table only','result':plan(y,*cols)}
 rows=list(zip(y,*cols))
 if len(cols)!=5 or any(len(c)!=len(y) for c in cols) or any(len(w)!=6 for w in additional):raise ValueError('bad row')
 rows+=list(map(tuple,additional))
 target,*C=map(''.join,zip(*rows))
 status,moves=plan(target,*C)
 rivals=next(((i,j) for i,j in combinations(range(len(rows)),2) if target[i]!=target[j] and rows[i][1:]==rows[j][1:]),None)
 return {'scope':'supplied expanded table only','result':(status,moves),'indistinguishable':rivals}
if __name__=='__main__':
 from sensitivity import worlds,encode
 import json
 from collections import Counter
 counts=Counter()
 for b in 'ab':
  for S,t,e,target,y,*cols in json.load(open(b+'.json')):
   assert guard(y,cols,None)['result']==plan(y,*cols)
   more=[encode(h,t,e,target) for h in worlds if list(h) not in S]
   g=guard(y,cols,more)
   counts[g['result'][0],bool(g['indistinguishable'])]+=1
 print('Expanded universe, class and rival existence',counts)
