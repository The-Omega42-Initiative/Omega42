Originator verbatim: Yes. Please persist.
Linear gauge δh_ij=D_i ξ_j+D_j ξ_i, δs_i=dot ξ_i-D_i α, δn=dot α. Source action integral sum[-nρ+s_i j_i+ h_ij σ_ij/2]. With skew D and vanishing temporal endpoint parameters, variation integral sum[α(dotρ+D_i j_i)-ξ_i(dot j_i+D_j σ_ij)]. Exact iff balance for arbitrary parameters. External sources only; no nonlinear or dynamical matter constraint closure. Homogeneous lapse imposes total density zero in flat linear constraint C=κρ; positive homogeneous energy requires changed background. Executed up49.py: 100 integer gauge C(Gξ)=0 and global momentum balance tests, doubled centered D. Proposed ΩSL WARD.LINEAR, SOURCE.COUPLE, CONSTRAINT.ZERO.MODE. Certificate code:
```python
import numpy as np
rng=np.random.default_rng(42)
def D(a,i): return np.roll(a,-1,axis=i)-np.roll(a,1,axis=i)
def C(h): return sum(D(D(h[...,i,j],i),j) for i in range(3) for j in range(3))-sum(D(D(np.trace(h,axis1=-2,axis2=-1),i),i) for i in range(3))
for _ in range(100):
 v=rng.integers(-5,6,(3,3,3,3)); h=np.stack([np.stack([D(v[...,j],i)+D(v[...,i],j) for j in range(3)],-1) for i in range(3)],-2)
 assert not np.any(C(h))
 s=rng.integers(-5,6,(3,3,3,3,3)); s=s+s.swapaxes(-1,-2)
 jdot=-np.stack([sum(D(s[...,i,j],j) for j in range(3)) for i in range(3)],-1)
 assert np.all(jdot.sum(axis=(0,1,2))==0)
```
No canonical edits; Claude review and full transcript archival outstanding.