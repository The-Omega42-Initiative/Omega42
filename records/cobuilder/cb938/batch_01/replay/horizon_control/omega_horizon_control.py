from math import log
from collections import Counter
import sympy as s
A=s.Matrix([[0,1],[1,1]])
B=s.Matrix([[0,1,2,0],[1,1,2,0],[0,1,1,0],[0,0,0,-1]]) # coordinates (a,b,x,y): corrected below
B=s.Matrix([[0,1,0,0],[1,1,2,0],[0,1,1,0],[0,0,0,-1]])
q=s.symbols('q:10'); G=s.zeros(4); z=iter(q)
for i in range(4):
 for j in range(i,4): G[i,j]=G[j,i]=next(z)
M=s.linear_eq_to_matrix(list(B.T*G*B-G),q)[0]
if 10-M.rank()!=4: raise RuntimeError('signature dimension')
for n in range(-4,5):
 X=A**(2*n+1); D=A**(2*n+3)-X
 if X.det()!=-1 or D!=A**(2*n+2) or D.det()!=1: raise RuntimeError('hyperbola')
print('F31 invariant dimension 4; 9 chord checks PASS')
for k in range(1,7):
 m=3**k; c=Counter(a for a in range(m) for b in range(m))
 if len(c)!=m or set(c.values())!={m}: raise RuntimeError('fibres')
 print(k,m,m*m,log(m),log(m)/(m*m),log(81))
