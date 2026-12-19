# Antipodal Dynamics, Complementary Harmonics and Emergent Binding in the Fibonacci Architecture
Draft v0.1 — Originator Edward Campher; ChatGPT research Co-Builder; independent review requested from Claude.

## Abstract
On primitive Fibonacci cycles of length L=8*3^(d-1), antipodal alternation preserves the cycle and complements odd Fourier eigenvalues. A constructed two-cycle Hamiltonian with relative antipodal potential admits a rank-two secular reduction, positive binding for every nonzero coupling, and an explicit infinite-period dispersion. These are model theorems, not physical mass derivations.

## 1. Native geometry
T(a,b)=(b,a+b) mod 3^d; P=T^(L/2)=-I; B=PT. gcd(1+L/2,L)=1, B²=T². For K_U=2I-U-U*, K_B=K_T on even Fourier indices and K_B=4I-K_T on odd indices. Balanced H0=(K_T+K_B)/2 has even eigenvalues k_j=4sin²(pi j/L), odd eigenvalue 2.

## 2. Constructed interaction
On two cycles x,r, D=delta_(x-r,0)-delta_(x-r,L/2). H=H0 tensor I+I tensor K_T+gD. Joint translation commutes; individual antipodes reverse D. Norm and Hamiltonian expectation conserved under unitary evolution. Coupling, mobility, Hilbert representation and energy units are chosen, not forced by recurrence. Static reference has L(L/2-1) odd dark states; mobile survival not established.

## 3. Finite spectral reduction
At joint momentum p=2pi m/L, free even diagonal k_j+k_(m-j), odd diagonal 2+k_(m-j). D has opposite-parity blocks u v* and v u*, u,v normalized uniform vectors. Below free threshold, secular equation 1=g² A B, A,B averages of inverse free diagonal minus E in each parity. At zero momentum exactly one negative eigenvalue for g!=0, rank-one negative part. Global gap counting multiplicity <=4sin²(pi/L) by reference twist and averaging opposite twists; this does not exclude binding.

## 4. Infinite-period dispersion theorem
For fixed p approached by allowed momenta, free even dispersion 4-4cos(p/2)cos(q-p/2), odd 4-2cos(p-q). Put x=4-E, a=16cos²(p/2), b=4. Riemann sums below threshold converge to A=1/sqrt(x²-a), B=1/sqrt(x²-b), by elementary cosine integral. Thus (x²-a)(x²-b)=g^4. Unique root above max(a,b) gives
E(p)=4-sqrt((a+b+sqrt((a-b)²+4g^4))/2).
For g!=0 this is strictly below free threshold 4-max(sqrt(a),2) for every p. Monotonic bracketing proves finite root convergence. At p=0 binding epsilon=sqrt(10+sqrt(36+g^4))-4, weak epsilon~g^4/96.

## 5. Effective inertia and order of limits
Let s=sqrt(144+4g^4), x0=sqrt((20+s)/2). E''(0)=2/x0*(1+12/s)>0. For g->0 after infinite-period limit curvature tends to 1, NOT 2. Earlier finite-grid uncoupled central difference tends to 2 because the even j grid cannot split the first momentum step equally. Thus earlier 3.85 ratio compares a different order of limits; consistent continuum ratio at g=4 is about 1.93. Strong coupling curvature ~2/|g|. No physical mass calibration or Lorentz dispersion.

## 6. Prior art and scope
Center-of-mass momentum reduction, lattice bound pairs and effective masses are established methods: Valiente and Petrosyan (2008), DOI 10.1088/0953-4075/41/16/161002; Molecular binding in interacting quantum walks (2012), DOI 10.1088/1367-2630/14/7/073050; Kornilovitch (2024), DOI 10.1016/j.aop.2023.169574. Specific antipodal model formulas are derived here; literature novelty not established. Infinite-period spectral limit is not a proved 3-adic Hilbert limit. No empirical claims.

## 7. Reproduction and review
Prior scripts antipodal_dynamics.js, antipodal_interaction.js, relational_antipodal_anchor.js, mobile_antipodal_spectrum.py, antipodal_binding.js under records/instruments/preservation. New analytical curvature compared with central differences at step .001 for four g values in JS. Claude invited to independently verify all formulas, order-of-limits correction, and historical overlap. RECOMPUTE algebra and numerical checks; EXECUTION JS; REVIEW pending; EVIDENCE none; AUTHORITY draft only. TRACE coordinate NOT RUN; ACT consolidation; CONTENT (x²-a)(x²-b)=g^4.
