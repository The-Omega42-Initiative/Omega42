"""CB513 conformal action, contour, constraint and stabilization witnesses."""
import math, cmath, json
from fractions import Fraction as F
import pentome_trace_cb509 as T
# Flat 2pi-periodic four-torus, epsilon=1/4.
for L in (-1,0,1):
    for n in (1,2,4,8,16,32):
        s=math.pi**3*(-3*n*n/16+2435*L/1024)
        print("ACTION",L,n,s,-s/math.log(10))
# Numeric quadrature of stable contour Gaussian, including phase Jacobian.
for a in (1,4,16):
    h=.001; N=12000
    z=1j*h*sum(math.exp(-a*(j*h)**2) for j in range(-N,N+1))
    expected=1j*math.sqrt(math.pi/a)
    assert abs(z-expected)<1e-10
    print("CONTOUR",a,z.imag)
# Native A^2 symplectic: determinant and preserved indefinite Q.
for a in range(9):
    for b in range(9):
        x,y=(a+b)%9,(a+2*b)%9
        assert (x*x+x*y-y*y-a*a-a*b+b*b)%9==0
# Finite periodic Laplacian: eigenvalues; negative index zero mode omitted.
for N in (8,16,32):
    e=[4*math.sin(math.pi*j/N)**2 for j in range(N)]
    assert sum(x>1e-12 for x in e)==N-1
    print("INDEX",N,N-1,max(e))
# Constraint example q=(x,y), S=(x^2-y^2)/2, constraint y=c*x.
for c in (F(0),F(1,2),F(1),F(2)):
    print("CONSTRAINT",str(c),str(1-c*c))
# Positive R^2 toy quadratic coefficient -3/(8pi) k^2+36 alpha k^4.
alpha=.01; c=3/(8*math.pi)
print("R2_THRESHOLD",math.sqrt(c/(36*alpha)))
for k in (.25,.5,1,2,4):
    print("R2",k,-c*k*k+36*alpha*k**4)
# PenTOME modular consistency: one corrupted orientation edge.
edges=[[0,1,2],[0,2,5],[0,3,1],[1,2,3],[1,3,8],[2,3,8]]
q={"operation":"pentome.graph","input":{"vertices":4,"modulus":9,"edges":edges,"repair":True}}
t=T.create(q,{"subproblem":"Distinguish consistency conditions from unrestricted assignments","assumptions":["Additive modular graph, at most one changed edge"],"alternatives":["Unconstrained edge data"],"limitations":["Auxiliary finite example, not Einstein constraints"]})
assert T.verify(t,True)["replay"]=="MATCH"
print("PENTOME",json.dumps(t["response"]["native_response"]))
open("CB513_TRACE.json","w").write(json.dumps(t,indent=2)+"\n")
print("CB513 PASS")
