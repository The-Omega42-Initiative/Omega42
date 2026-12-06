from itertools import product
import sympy as s
V=list(product(range(3),repeat=3)); n=len(V)
A=s.Matrix(n,n,lambda i,j:int(sum(a!=b for a,b in zip(V[i],V[j]))==1))
assert A==A.T and sum(A)==162 and all(sum(A.row(i))==6 for i in range(n))
I=s.Matrix(s.symbols('I:27')); w,g,e=s.symbols('w g e', real=True)
H=w*sum(I)+g*(I.T*A*I)[0]/2
freq=s.Matrix([s.diff(H,x) for x in I]); assert (freq-s.ones(n,1)*w-g*A*I).applyfunc(s.expand)==s.zeros(n,1)
B=e*freq.jacobian(I); assert B==B.T
J=s.zeros(n).row_join(s.eye(n)).col_join((-s.eye(n)).row_join(s.zeros(n)))
M=s.eye(n).row_join(B).col_join(s.zeros(n).row_join(s.eye(n)))
assert M.T*J*M==J
# Phase-dependent kick: g_k=1 at k=0, zero otherwise; omega=pi/12, epsilon=1.
# All actions one: neighbor sum six. Return angle 2*pi+6, irrational relative to 2*pi.
a=s.ones(n,1); assert A*a==6*a
# A unit action change at origin shifts only six neighboring frequencies.
d=s.zeros(n,1);d[0]=1; v=A*d
assert list(v).count(1)==6 and list(v).count(0)==21
print('PASS: 81 edges; Hamiltonian gradient; exact 54-dimensional action-angle symplecticity; six-neighbor frequency response')
