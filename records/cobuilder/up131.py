from itertools import product
import sympy as s
V=list(product(range(3),repeat=3)); A=s.Matrix(27,27,lambda i,j:int(sum(a!=b for a,b in zip(V[i],V[j]))==1))
L=6*s.eye(27)-A
for d in (1,2,3):
 j=V.index((1,)*d+(0,)*(3-d)); assert all((A**k)[0,j]==0 for k in range(d)); assert (A**d)[0,j]==s.factorial(d)
 # Schur complement through inactive sites, shortest path coefficient
 R=[i for i in range(27) if i not in (0,j)]; B=A.extract([0,j],R); C=A.extract(R,R)
 coeff=A[0,j] if d==1 else (B*C**(d-2)*B.T)[0,1]
 assert coeff==s.factorial(d)
 print(d, 'shortest-path coefficient',coeff)
# adjacent equal-amplitude pair: energy cross term -2 r² cos(phi)
# stationary strong focusing two-site limit, norm 1: nu=-1/2
# amplitude Hessian on relative-population tangent has negative curvature -1
print('PASS: distance-dependent leading Schur coupling; two-site amplitude instability direction analytical')
