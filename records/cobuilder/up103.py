from itertools import product
import sympy as S
D=S.Matrix([[0,1,-1],[-1,0,1],[1,-1,0]])
u=S.Matrix([1,2,3]); d=D*u.multiply_elementwise(u)
for eps in product([-1,1],repeat=3):
 p=S.diag(*eps)*d
 J=2*S.diag(*d)*D*S.diag(*u)
 B=S.diag(*p)*J.T-J*S.diag(*p)
 k=S.Matrix([B[1,2],B[2,0],B[0,1]])
 assert B*k==S.zeros(3,1)
 assert B.rank()==2
 assert k[0]*k[1]<0
 print(eps,list(k))
print('PASS: all eight sign branches excluded at ordered witness')
