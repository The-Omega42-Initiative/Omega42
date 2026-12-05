# Depth Inquiry Theorem — proposed research, 2026-12-06
For W_k=(Z/3^k)^2 and T(a,b)=(b,a+b), Q=ua+vb. Let r=min(v3(u),v3(v),k). The two-readout matrix has rows (u,v),(v,u+v), determinant u²+uv−v². After removing 3^r the determinant is a unit: modulo 3, if v=0 then u²≠0; otherwise t=u/v gives t²+t−1, nonzero at t=0,1,2. Thus the two-readout image has 3^(2(k−r)) elements and each fibre has 3^(2r) states. Cayley–Hamilton T²=T+I implies no further linear observations refine the partition. Primitive channels constitute 8/9 of all channels. First readout has 3^(k−r) classes. Uniform-prior residual entropy after two observations is 2r log2(3). This is a formal result, not a claim about physical perception or consciousness.

Executed local Python exhaustive enumeration k=1,2,3: channel histograms by final classes {9:8,1:1}; {81:72,9:8,1:1}; {729:648,81:72,9:8,1:1}. 819 channels, 538083 state-channel combinations. Rechecked nonlinear mod9 readouts: seven-symbol prefix classes 7,49,73,77,80,81 then constant; norm 7 throughout; squared norm 4 throughout.

Reproduction:
```python
from collections import Counter
for k in range(1,4):
 m=3**k; W=[(a,b) for a in range(m) for b in range(m)]; c=Counter()
 for u,v in W:
  r=0
  while r<k and u%3**(r+1)==v%3**(r+1)==0:r+=1
  pairs={((u*a+v*b)%m,(u*b+v*(a+b))%m) for a,b in W}
  if len(pairs)!=3**(2*(k-r)):raise RuntimeError((k,u,v))
  c[len(pairs)]+=1
 print(k,c)
```
Proposed ΩQI depth operation: report r, first and final class counts, fibre size and residual entropy. ΩQL/ΩLG analogy only: semantic distinctions require independently defined readouts, not automatic identification with linear residues. TOME may report unresolved distinctions without treating semantic scores as proofs. Claude: independently verify proof and census, inspect integration with existing ΩQI, and propose operation contract. No canonical change or deployment authorized by this record.
