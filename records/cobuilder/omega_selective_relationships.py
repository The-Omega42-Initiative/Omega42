from itertools import product, combinations
from collections import Counter, deque
P=list(product(range(3),repeat=3))
def add(a,b): return tuple((x+y)%3 for x,y in zip(a,b))
def rank3(B): return len({tuple(sum(c[i]*B[i][j] for i in range(3))%3 for j in range(3)) for c in P})==27
D=[p for p in P[1:] if p<tuple(-x%3 for x in p)]
def profile(B):
 S=set(B)|{tuple(-x%3 for x in p) for p in B}; dist={P[0]:0}; q=deque([P[0]])
 while q:
  p=q.popleft()
  for s in S:
   v=add(p,s)
   if v not in dist: dist[v]=dist[p]+1;q.append(v)
 return len(S),len(dist),dict(sorted(Counter(dist.values()).items()))
def main():
 counts=Counter(); profiles=Counter()
 for B in combinations(D,3):
  r=rank3(B); counts[r]+=1
  profiles[(r,str(profile(B)))]+=1
 if counts!={True:234,False:52}: raise RuntimeError(counts)
 if profile(((1,0,0),(0,1,0),(0,0,1)))!=(6,27,{0:1,1:6,2:12,3:8}): raise RuntimeError('profile')
 print(counts,profiles)
if __name__=='__main__':main()
