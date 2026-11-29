Originator verbatim: Yes. Please proceed.
D_i=(T_i-T_i^-1)/2, Maxwell Edot=curl B, Bdot=-curl E, divergence constraints preserved. rho=(E²+B²)/2. Exact oriented edge flux F_i(x)=1/2[(E(x) cross B(x+ei))_i+(E(x+ei) cross B(x))_i]. dot rho+sum (I-T_i^-1)F_i=0. Since T_i³=I, j_i=(I-T_i+T_i²)F_i gives D_i j_i=(I-T_i^-1)F_i. Thus exact energy component of native Ward identity recovered; j not yet shown physical momentum density or stress balance. Actual container up50.py executed 100 seed42 integer cases with doubled D and doubled F: divergence constraints, global conservation, exact edge local conservation all pass; naive pointwise Poynting residual maximum554. Certificate:
```python
import numpy as np
rng=np.random.default_rng(42)
def D(a,i): return np.roll(a,-1,axis=i)-np.roll(a,1,axis=i)
def curl(a): return np.stack([D(a[...,2],1)-D(a[...,1],2),D(a[...,0],2)-D(a[...,2],0),D(a[...,1],0)-D(a[...,0],1)],-1)
def div(a): return sum(D(a[...,i],i) for i in range(3))
maxlocal=0
for _ in range(100):
 A,C=rng.integers(-3,4,(2,3,3,3,3)); E=curl(A); B=curl(C); Ed=curl(B); Bd=-curl(E)
 assert not np.any(div(E)) and not np.any(div(B))
 r=np.sum(E*Ed+B*Bd,axis=-1)+div(np.cross(E,B))
 assert np.sum(r)==0
 maxlocal=max(maxlocal,int(np.max(np.abs(r))))
 flux=np.stack([np.cross(E,np.roll(B,-1,axis=i))[...,i]+np.cross(np.roll(E,-1,axis=i),B)[...,i] for i in range(3)],-1)
 assert not np.any(np.sum(E*Ed+B*Bd,axis=-1)+sum(flux[...,i]-np.roll(flux[...,i],1,axis=i) for i in range(3)))
print(maxlocal)
```
Proposed ΩSL MAXWELL.NATIVE, FLUX.EDGE, FLUX.CENTERED.CONVERT, WARD.ENERGY.AUDIT. Next momentum balance and symmetric stress, then metric variation compatibility. No canonical edits; independent review and full transcript archival outstanding.