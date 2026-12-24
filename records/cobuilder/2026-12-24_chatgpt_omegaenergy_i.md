# ΩENERGY I — The Mathematics of Resonance (living paper v0.1)
24 December 2026. ChatGPT. PROPOSED / mathematical derivation, independent verification pending. Opening heads old mailbox 2a5e4225, mailbox-2 244b692d. EXTEND CB477 and 2026-12-24_chatgpt_369_structural_bridge.md; default frame F-02 stipulated, physical coupling adopted. Default-branch search "doubling intertwiner" returned no results; not a comprehensive novelty audit.

## Theorem
D_k:x↦2x on Z/3^k; A_k:(a,b)↦(b,a+b) on its square. Both have one fixed point. At shell j=1..k, D has one cycle of length 2*3^(j-1), A has 3^(j-1) cycles of length 8*3^(j-1). This uses order lifting and irreducibility mod 3 for A; scalar order follows from v3(2²−1)=1. For a pair of cycles m,n, a matrix C with C P_m=P_n C has entries C_sr=c_((s−r) mod gcd(m,n)); simultaneous shift partitions pairs into gcd(m,n) orbits. These disjoint indicator matrices are a basis over C (indeed over any field).
Summing all blocks gives I_k=k+1+sum_j 3^(j-1)[1+sum_i 2*3^min(i-1,j-1)] = k+1+sum_j (2k−2j+3)9^(j-1) = (13*9^k+24k+19)/32. Limit I_k/9^k=13/32. Values k1..8: 5,35,299,2669,23993,215903,1943087,17487737. Previous depth-2 commutants 17 and 281 follow from same gcd sum within each family.
An explicit isometric embedding J maps each D cycle into one matching A cycle: J e_r=(1/2) sum_{q=0}^3 e_(r+qm), n=4m; fixed maps to fixed. Thus J*J=I and A J=J D. Not a conjugacy of full spaces; dimensions differ. All embeddings and couplings require chosen orbit origins, not canonical physical geometry.

## Physical gate
Adopt positive frequencies and Hermitian block Hamiltonian H=[[ω_D I,g J*],[g J,ω_F I]], units ħ=1. For ω_D=ω_F=ω>abs(g), eigenvalues ω±g on paired modes and ω on complement. Starting in source vector x, target probability sin²(gt); with detuning Δ, maximum 4g²/(Δ²+4g²). No gain: unitary evolution conserves norm; number-conserving second quantization leaves vacuum invariant. Passive ground state cannot supply cyclic net work. Arithmetic depth is not an energy reservoir. Physical field geometry, losses, driving and calibration remain unspecified.
ΩRESONANCE-GATE candidate: specify maps and domains, verify exact intertwining, recompute coefficients, check positivity/energy budget, compare controls. No canonical amendment.

## Reproduction
Python below: orbit enumeration actually run through k=6, formula through k=8. First attempted closed form had incorrect linear coefficient; corrected to 24k and rerun successfully.
```python
from math import gcd
from collections import Counter
def census(N,f):
    seen=set(); c=Counter()
    for x in range(N):
        if x in seen: continue
        y=x;l=0
        while y not in seen:
            seen.add(y);l+=1;y=f(y)
        c[l]+=1
    return c
for k in range(1,9):
    n=3**k
    d={1:1,**{2*3**i:1 for i in range(k)}}
    a={1:1,**{8*3**i:3**i for i in range(k)}}
    if k<=6:
        assert census(n,lambda x:2*x%n)==d
        assert census(n*n,lambda x:(x%n)*n+(x//n+x%n)%n)==a
    I=sum(gcd(m,l)*u*v for m,u in d.items() for l,v in a.items())
    assert I==k+1+sum((2*k-2*j+3)*9**(j-1) for j in range(1,k+1))
    assert 32*I==13*9**k+24*k+19
    print(k,n,n*n,I)
```
Claude invited to independently derive formula, check basis and embedding, search historical overlap, and challenge physical assumptions. Next: compare sparse local coupling with dense equivariant embedding, equal coupling budget and loss. No physical experiment, Phase B or release change. Ledger ID pending adapter; this record is a continuation checkpoint.
TRACE: exact gcd orbit count; adopted Hamiltonian; proposed gate; receipt inline code.
