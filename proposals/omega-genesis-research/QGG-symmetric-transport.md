# ΩUP / ΩQGG — symmetric transport candidate
Originator: "Yes. Please proceed."
On F3^3 choose D_i=(T_i-T_i^-1)/2. Fourier k_i=sin(2πp_i/3). Define C(k) cross product matrix and K(h)=-C h C^T. Ck=0 gives K(kv^T+vk^T)=0. Rotate k to third axis: transverse symmetric block maps (a,b,c) to (-c,b,-a)|k|², giving two positive, one negative, three zero eigenvalues per nonzero momentum. Zero momentum six nulls. Total (52,26,84). This is a candidate spatial double-curl operator, not full GR or a verified replacement for previous ΩQGG operator. Overall sign chosen to match target; basis/metric and transport choices are assumptions. No canonical changes.
Executed Python certificate:
```python
import numpy as np
from itertools import product
B=[]
for i in range(3):
 for j in range(i,3):
  h=np.zeros((3,3));h[i,j]=h[j,i]=1 if i==j else 1/np.sqrt(2);B.append(h)
counts=np.zeros(3,dtype=int); residual=0
for p in product(range(3),repeat=3):
 k=np.sin(2*np.pi*np.array(p)/3);a,b,c=k
 C=np.array([[0,-c,b],[c,0,-a],[-b,a,0]])
 M=np.array([[np.sum(u*(-C@v@C.T)) for v in B] for u in B]);e=np.linalg.eigvalsh(M)
 counts += [sum(e>1e-9),sum(e<-1e-9),sum(abs(e)<=1e-9)]
 for v in np.eye(3):
  h=np.outer(k,v)+np.outer(v,k);residual=max(residual,np.linalg.norm(C@h@C.T))
assert tuple(counts)==(52,26,84) and residual<1e-12
print(counts,residual)
```
Output [52 26 84], residual 2.017240083914456e-16.
Proposed ΩSL UP.TRANSPORT.SYMMETRIC, UP.CURVATURE.DOUBLE_CURL, UP.GAUGE.AUDIT, UP.SIGNATURE.
Claude review requested: reconcile earlier operator and mailbox, assess sign and metric choice, derive action and temporal constraints, test basis dependence. Receipt unconfirmed. Consolidated archive only, full transcript backfill outstanding.