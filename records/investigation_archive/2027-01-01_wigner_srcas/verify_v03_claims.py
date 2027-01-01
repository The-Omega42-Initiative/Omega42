"""CB-949: exact check of the results new in P0117 v0.3 (SymPy). Run: python3 verify_v03_claims.py"""
import sympy as sp, itertools
r,s,p=sp.symbols('r s p',nonnegative=True);K=sp.kronecker_product;R=sp.Rational
v=sp.Matrix([1,0,1,1])/sp.sqrt(3);o=v*v.T
D=sp.Matrix(4,4,lambda i,j:o[i,j]*(r if i//2!=j//2 else 1)*(s if i%2!=j%2 else 1));W=(1-p)*D+p*sp.eye(4)/4
Z=sp.diag(1,-1);X=sp.Matrix([[0,1],[1,0]]);e=lambda A,B:sp.expand((W*K(A,B)).trace());E=[e(Z,Z),e(Z,X),e(X,Z),e(X,X)];q=(1-p)/3
assert all(sp.expand(a-b)==0 for a,b in zip(E,[q,-2*s*q,2*r*q,2*r*s*q]))
assert sp.expand(E[0]-E[1]+E[2]+E[3]-q*(1+2*r+2*s+2*r*s))==0   # the allowed sign pattern reaches the absolute sum
m=sp.Matrix([1,-1])/sp.sqrt(2);a,b=sp.Matrix([1,0]),sp.Matrix([0,1]);P=lambda x,y:sp.expand((K(x,y).T*D*K(x,y))[0])
H=P(m,m)-P(m,a)-P(a,b)-P(b,m);assert sp.expand(H-(2*r*s+2*r+2*s-5)/12)==0
t=R(99,100);sg=[H.subs({r:t**i,s:t**j})>0 for i,j in((13,13),(14,14),(28,0),(29,0))];assert sg==[True,False,True,False]
Q=sp.diag(1,0);ks=[sp.Matrix([[1,0],[0,0]]),sp.Matrix([[0,1],[0,0]])];F=sum((k.T*Q*k for k in ks),sp.zeros(2));assert Q*F*Q==Q and F!=Q
S=list(itertools.product(range(9),repeat=2));assert len({(x,(x+y)%9) for x,y in S})==81
print("CB-949: all P0117 v0.3 claims checked here hold")
