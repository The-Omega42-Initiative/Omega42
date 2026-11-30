from itertools import product
import sympy as S
V=list(product(range(3),repeat=3))
A=S.Matrix(27,27,lambda i,j:int(sum(a!=b for a,b in zip(V[i],V[j]))==1)); L=6*S.eye(27)-A
assert sum(A)==162
x,y=0,1
X=S.zeros(27); X[x,y]=X[y,x]=1
U=S.eye(27); U[x,x]=U[y,y]=0; U[x,y]=U[y,x]=-S.I
assert U.H*U==S.eye(27)
e=S.eye(27)[:,x]; assert U*e==-S.I*S.eye(27)[:,y]
G=S.symbols('G',positive=True)
def H(z): return S.simplify((z.H*L*z)[0]-G/2*sum(S.Abs(v)**4 for v in z))
mid=(e-S.I*S.eye(27)[:,y])/S.sqrt(2)
assert H(e)==6-G/2 and H(mid)==6-G/4 and H(U*e)==H(e)
# typed operation prototype: explicit model and invariant contracts
from dataclasses import dataclass
@dataclass(frozen=True)
class State:
 model:str
 vector:object
def transfer(state,i,j):
 if state.model!='complex-H33' or state.vector.shape!=(27,1): raise ValueError('type mismatch')
 if A[i,j]!=1: raise ValueError('not adjacent')
 z=state.vector.copy(); z[i],z[j]=-S.I*z[j],-S.I*z[i]
 assert S.simplify((z.H*z-state.vector.H*state.vector)[0])==0
 return State(state.model,z)
assert transfer(State('complex-H33',e),x,y).vector==U*e
for state,i,j in [(State('finite-W9',e),0,1),(State('complex-H33',e),0,4)]:
 try: transfer(state,i,j)
 except ValueError: pass
 else: raise AssertionError('invalid input accepted')
print('PASS: graph, exact unitary transport, midpoint energy, endpoint energy, typed dispatch and two rejection tests')
