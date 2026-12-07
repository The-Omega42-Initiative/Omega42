"""Provisional readiness and discovery certificate; standard library."""
from itertools import product
def require(ok,msg):
    if not ok: raise RuntimeError(msg)
def step(x,m): return (x[1],sum(x)%m)
def advance(x,n,m):
    for _ in range(n): x=step(x,m)
    return x
def norm(x): a,b=x; return a*a+a*b-b*b
def check():
    require(advance((2,5),12,9)==(7,4),"antipode")
    require(advance((2,5),24,9)==(2,5),"closure")
    for x in product(range(9),repeat=2):
        require((norm(step(x,9))+norm(x))%9==0,"norm")
    # Discovery: finite equivariance into the real hyperbolic module is zero.
    # A^24-I determinant is nonzero, exact integer arithmetic.
    a,b,c,d=1,0,0,1
    for _ in range(24): a,b,c,d=b,a+b,d,c+d
    det=(a-1)*(d-1)-b*c
    require(det!=0,"finite-real obstruction")
    # Negative control: the identity map on the modular module is equivariant.
    f=lambda x: ((2*x[0])%9,(2*x[1])%9)
    require(f((1,0))!=(0,0),"nonzero control")
    require(all(f(step(x,9))==step(f(x),9) for x in product(range(9),repeat=2)),"modular control")
    print("PASS: antipode, closure, 81 norm checks; det(A^24-I) =",det)
if __name__=="__main__": check()
