Originator verbatim: Yes. Please proceed.
Connected weighted graph harmonic extension m_U=-L_UU^-1 L_US m_S uniquely minimizes Dirichlet energy. Executed /mnt/data/up58.py: F3^3 coordinate edges weight .25, seed42, 500 trials each, 9 observed 18 withheld. Gaussian smooth prior covariance (.1I+L)^-1: harmonic RMSE .8543434 vs mean .87737415. Independent Gaussian: harmonic 1.08190721 vs mean 1.05475771. Spectral family constant plus first shell dimension7: 500 random 9-address masks, 436 full rank, max full-rank reconstruction error 1.5265566588595902e-14. Rank-deficient masks must abstain from unique recall. Shared gravity inverse and memory Dirichlet inverse differ boundary conditions. No corruption correction or general cognition demonstrated. Proposed ΩSL MEMORY.HARMONIC, MEMORY.SPECTRAL, OBSERVATION.RANK, RECALL.ABSTAIN. No canonical edits; independent review and full transcript archival outstanding.
Certificate source:
import numpy as np
from itertools import product
from scipy.linalg import eigh
V=list(product(range(3),repeat=3)); n=len(V)
W=np.array([[.25 if sum(a!=b for a,b in zip(x,y))==1 else 0 for y in V] for x in V]); L=np.diag(W.sum(1))-W
rng=np.random.default_rng(42)
lam,Q=eigh(L); A=Q@np.diag(1/np.sqrt(.1+lam))
for kind in ['smooth','independent']:
 errors=[]
 for _ in range(500):
  m=(A@rng.normal(size=n) if kind=='smooth' else rng.normal(size=n)); S=np.sort(rng.choice(n,9,replace=False)); U=np.setdiff1d(np.arange(n),S)
  pred=-np.linalg.solve(L[np.ix_(U,U)],L[np.ix_(U,S)]@m[S]); errors.append([np.mean((pred-m[U])**2),np.mean((m[S].mean()-m[U])**2)])
 print(kind,np.sqrt(np.mean(errors,axis=0)))
B=Q[:,:7]; ranks=[]; errs=[]
for _ in range(500):
 m=B@rng.normal(size=7); S=rng.choice(n,9,replace=False); rank=np.linalg.matrix_rank(B[S]); ranks.append(rank); errs.append(np.max(abs(B@np.linalg.lstsq(B[S],m[S],rcond=None)[0]-m)))
print('spectral full rank',sum(r==7 for r in ranks),'max full rank error',max(e for e,r in zip(errs,ranks) if r==7))