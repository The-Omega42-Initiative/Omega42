import decision as A,chronological as C
import json
assert A.W==C.W and len(A.W)==2081
def tree(S,d,lo=None):
 j=A.win(S,d) if lo is None else C.win(S,d,lo)
 if j==12:
  assert len(S)==1
  return S[0]
 assert 0<=j<12 and d>0 and (lo is None or j>=lo)
 return [j,{a:tree(tuple(i for i in S if A.W[i][j]==a),d-1,None if lo is None else j+1) for a in sorted(set(A.W[i][j] for i in S))}]
def policies():
 return [[list(w) for w in A.W],tree(A.S,5),tree(A.S,6,0)]
if __name__=='__main__':
 W,a,c=policies()
 for t in (a,c):
  for i,w in enumerate(W):
   z=t
   while isinstance(z,list):z=z[1][w[z[0]]]
   assert z==i
 print('4,162 complete adaptive paths verified')
