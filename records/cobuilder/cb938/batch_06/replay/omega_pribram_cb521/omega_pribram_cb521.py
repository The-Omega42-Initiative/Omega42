import numpy as np
W=np.array([(a,b) for a in range(9) for b in range(9)])
F=np.exp(-2j*np.pi*W@W.T/9)/9
e=np.max(abs(F.conj().T@F-np.eye(81)))
assert e<1e-12
print('unitarity',e)
assert np.max(abs(abs(F)-1/9))<1e-12
for n in [1,3,9,27,81]:
 assert np.linalg.matrix_rank(F[:n])==n
 print('fragment rank',n,81-n)
for S,n in [([(0,0)],1),([(i,0) for i in range(9)],9), ([(i,0) for i in range(9)]+[(0,i) for i in range(1,9)],81), ([(1,0),(0,1)],81)]:
 assert len({tuple((p*a+q*b)%9 for p,q in S) for a,b in W})==n
 print('singleton signatures',len(S),n)
A=np.array([[0,1],[1,1]])
idx=lambda x:int(x[0]%9*9+x[1]%9)
x=np.random.default_rng(42).normal(size=81)+1j*np.random.default_rng(43).normal(size=81)
y=np.empty_like(x)
for i,w in enumerate(W):y[idx(A@w)]=x[i]
e=max(abs(F@y-np.array([(F@x)[idx(A@w)] for w in W])))
assert e<1e-12
print('covariance',e)
for k in range(1,5):
 d=3**k;v=(1,0);seen=set();U=set();ranks=[]
 while v not in seen:
  seen.add(v);U.update((i*v[0]%d,i*v[1]%d) for i in range(d));ranks.append(len(U));v=(v[1],sum(v)%d)
 assert len(seen)==8*3**(k-1) and len(U)==d*d
 assert ranks.index(d*d)+1==4*3**(k-1)
 print(k,ranks.index(d*d)+1,len(U),ranks[:12])
