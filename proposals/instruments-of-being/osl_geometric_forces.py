import numpy as np
from itertools import product, combinations
P=list(product(range(3),repeat=3)); idx={p:i for i,p in enumerate(P)}
L=sorted({tuple(sorted((i,j,idx[tuple((-a-b)%3 for a,b in zip(P[i],P[j]))]))) for i,j in combinations(range(27),2)})
def evaluate(X):
 E=0.; g=np.zeros_like(X,dtype=float)
 for a,b,c in L:
  u=X[b]-X[a];v=X[c]-X[a];s=u@v
  E+=(u@u)*(v@v)-s*s
  p=2*((v@v)*u-s*v);q=2*((u@u)*v-s*u)
  g[b]+=p;g[c]+=q;g[a]-=p+q
 return E,g
def hessian(X):
 H=np.zeros((X.size,X.size))
 for a,b,c in L:
  u=X[b]-X[a];v=X[c]-X[a];s=u@v;I=np.eye(X.shape[1])
  U=2*((v@v)*I-np.outer(v,v));V=2*((u@u)*I-np.outer(u,u));W=4*np.outer(u,v)-2*np.outer(v,u)-2*s*I
  B=np.zeros((2*X.shape[1],X.size));d=X.shape[1]
  B[:d,b*d:(b+1)*d]=I;B[:d,a*d:(a+1)*d]=-I;B[d:,c*d:(c+1)*d]=I;B[d:,a*d:(a+1)*d]=-I
  H+=B.T@np.block([[U,W],[W.T,V]])@B
 return H
def verify():
 X=np.array(P,dtype=float)-1;E,g=evaluate(X);H=hessian(X);w=np.linalg.eigvalsh(H)
 def check(x):
  if not x:raise RuntimeError('verification failed')
 check(np.allclose(g.sum(0),0));check(np.allclose(np.cross(X,g).sum(0),0));check(np.allclose(H@X.ravel(),3*g.ravel()));check(np.isclose(np.sum(X*g),4*E))
 rng=np.random.default_rng(42);v=rng.normal(size=X.shape);eps=1e-5
 check(np.allclose((evaluate(X+eps*v)[1]-evaluate(X-eps*v)[1]).ravel()/(2*eps),H@v.ravel(),atol=1e-6))
 print('energy',E,'gradient norm',np.linalg.norm(g),'radial residual',np.linalg.norm(g-4*E/np.sum(X*X)*X),'inertia',sum(w>1e-7),sum(w<-1e-7),sum(abs(w)<=1e-7))
 print('PASS')
if __name__=='__main__':verify()
