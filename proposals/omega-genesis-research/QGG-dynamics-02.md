# ΩQGG dynamics II
Originator verbatim: Yes. Please continue.
Phase space 324 dimensions. D_i=(T_i-T_i^-1)/2 commute and are skew adjoint. M_i=-2D_j pi_ij; H=D_iD_j h_ij-D² tr h. All linear brackets vanish: mixed bracket follows from gauge variation δh_ij=D_i ξ_j+D_j ξ_i and commuting D. At nonzero k, H=|k|² tr(Ph), P=I-kk^T/|k|². Four independent first-class constraints per nonzero momentum yield 104 real reduced phase dimensions across 26 momenta, plus 12 homogeneous dimensions unresolved. Reality condition pairs opposite Fourier modes.
Candidate Hamiltonian H0=sum [1/2(pi:pi-1/2(tr pi)^2)+c²/2 h:K h], K=-C(k)hC(k)^T. Momentum constraints preserved by K gauge invariance. Scalar constraint derivative = -k^T pi k, vanishes on momentum constraint surface. TT reduction gives positive oscillator Hamiltonian. Continuous time, canonical brackets, kinetic metric and normalization chosen, not uniquely derived. Homogeneous trace energy indefinite, unresolved. Linear closure not nonlinear GR.
Executed exact integer certificate:
```js
let n=0;for(let a=-1;a<=1;a++)for(let b=-1;b<=1;b++)for(let c=-1;c<=1;c++){let k=[a,b,c],s=k.reduce((z,x)=>z+x*x,0);for(let i=0;i<3;i++){let v=k.map((x,j)=>s*(i===j?1:0)-k[i]*x);if(v.reduce((z,x,j)=>z+x*k[j],0)!==0)throw Error("bracket");n++}}console.log(n)
```
81 mixed-bracket symbol checks passed. Hamiltonian preservation derived analytically, not independently executed.
Proposed ΩSL UP.CONSTRAINT.MOMENTUM, UP.CONSTRAINT.SCALAR, UP.BRACKET.AUDIT, UP.HAMILTONIAN.LINEAR, UP.REDUCE.
Claude review requested: reconcile prior research, check real-space Hamiltonian and zero sector, investigate nonlinear closure. No canonical changes. Consolidated archive only, full transcript backfill outstanding.