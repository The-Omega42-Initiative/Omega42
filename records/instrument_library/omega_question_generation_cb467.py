from itertools import product, combinations
from collections import Counter
X=list(product(range(9),repeat=2))
rows=[(1,0),(0,1)]
for i in range(2,24): rows.append(tuple((a+b)%9 for a,b in zip(rows[-2],rows[-1])))
Q=[tuple((a*x+b*y)%9 for x,y in X) for a,b in rows]
pairs=[tuple(zip(Q[i],Q[j])) for i,j in combinations(range(24),2)]
for m,expected in [(3,{(6,267):8}),(9,{(2,229):72})]:
 targets={tuple((a*x+b*y)%m for x,y in X) for a,b in product(range(m),repeat=2) if a%3 or b%3}
 hist=Counter()
 for t in targets:
  def det(q): return len(set(zip(q,t)))==len(set(q))
  hist[sum(det(q) for q in Q),sum(det(q) for q in pairs)]+=1
 assert hist==expected,(m,hist)
 print(m,hist)
subsets=[frozenset(i for i in range(1,9) if mask>>(i-1)&1) for mask in range(1,256)]
assert len(subsets)==255
hist=Counter(max(len(s),9-len(s)) for s in subsets)
assert hist[5]==126
print('nontrivial binary splits up to complement',len(subsets),'optimal root splits',hist[5])
def depths(v,d=0):
 if len(v)==1:return [d]
 h=len(v)//2
 return depths(v[:h],d+1)+depths(v[h:],d+1)
for n in range(1,10):
 ds=depths(list(range(n)));assert max(ds)==(n-1).bit_length()
print('coordinate balanced tree worst',max(depths(list(range(9)))))
ds=[a+b for a in depths(list(range(9))) for b in depths(list(range(9)))];assert Counter(ds)=={6:49,7:28,8:4}
print('coordinate-wise',Counter(ds),sum(ds)/81,max(ds))
ds=depths(X);assert Counter(ds)=={6:47,7:34};print('arbitrary state membership',Counter(ds),sum(ds)/81)
