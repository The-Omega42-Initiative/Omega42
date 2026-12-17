"""Native temporal echo and compatible Weyl apertures. Python 3 + NumPy."""
import json
from itertools import product
import numpy as np

def sigma(v,w):
    return v[1]*w[0]-v[0]*w[1]
def A(v,q):
    return v[1],(v[0]+v[1])%q
def step(v,q,n):
    for _ in range(n): v=A(v,q)
    return v

def exact(k):
    q=3**k; z=4*3**(k-1); V=list(product(range(q),repeat=2))
    # Native half period, and exhaustive two-sided coefficient proportionality
    assert all(step(v,q,z)==((-v[0])%q,(-v[1])%q) for v in V)
    fib=[0,1]
    for _ in range(2*z+1): fib.append((fib[-1]+fib[-2])%q)
    assert [i for i in range(1,2*z+1) if fib[i]==0]==[z,2*z]
    # Compare coefficient-row minors directly over two periods.
    aperture_pairs=0
    shortest=None
    for n in range(z):
        # row for y(-n), in the a,b,c basis
        a,b=1,0
        for _ in range(n): a,b=(b-a)%q,a
        for t in range(1,z+1):
            # y(t) as linear combination of b,c
            h,l=fib[t-2] if t>=2 else 1,fib[t-1]
            possible=(a%3!=0 and l%3!=0 and (b*l-a*(h+l))%q==0)
            assert possible==((n+t)%z==0 and l%3!=0)
            if possible: shortest=n+t if shortest is None else min(shortest,n+t)
            aperture_pairs+=1
    assert shortest==z
    # Impulse phase pairing and hidden shift invariance; exhaustive witnesses
    cases=[]
    for j in range(1,k+1):
        m=3**j; scale=q//m; W=[(scale*a,scale*b) for a,b in product(range(m),repeat=2)]
        # Exact characterization via generators of hidden translation subgroup
        assert set(W)=={w for w in V if sigma((m,0),w)%q==0 and sigma((0,m),w)%q==0}
        # Number of commutator phases across compatible probes from primitive pair
        phase_order=q//np.gcd(q,scale*scale)
        assert phase_order==3**max(2*j-k,0)
        # Central elements commute with both generators, hence with all probes.
        center=[w for w in W if sigma(w,(scale,0))%q==0 and sigma(w,(0,scale))%q==0]
        assert len(center)==3**(2*min(j,k-j))
        checks=0
        for v in V:
            # two phase probes exactly recover v mod m
            assert (sigma(v,(scale,0))%q)//scale==v[1]%m
            assert (sigma(v,(0,scale))%q)//scale==(-v[0])%m
            checks+=2
        # all compatible pairings up to depth 3; sample generators at depth 4
        pair_checks=0
        pairs=product(W,W) if len(W)<=729 else product(W,[(scale,0),(0,scale)])
        phases=set()
        for v,w in pairs:
            phase=sigma(v,w)%q
            assert phase % int(np.gcd(q,scale*scale))==0
            phases.add(phase)
            pair_checks+=1
        assert len(phases)==phase_order
        cases.append(dict(j=j,probes=len(W),center=len(center),phase_order=int(phase_order),
                          recovery_checks=checks,pair_checks=pair_checks))
    return dict(k=k,q=q,half_period=z,half_period_states=len(V),aperture_pairs=aperture_pairs,cases=cases)

def matrices(k):
    q=3**k; z=4*3**(k-1); modinv=pow(2,-1,q); omega=np.exp(2j*np.pi/q)
    x=np.arange(q); F=omega**(x[:,None]*x[None,:])/np.sqrt(q)
    C=np.diag(omega**((modinv*x*x)%q))
    # antiunitary A: (C F) K. Two steps unitary.
    M=C@F; U=M@M.conj()
    parity=np.eye(q,dtype=complex)[(-x)%q,:]
    H=np.linalg.matrix_power(U,z//2)
    phase=np.trace(parity.conj().T@H)/q
    errors=[np.max(np.abs(H-phase*parity)),abs(abs(phase)-1),np.max(np.abs(U@U.conj().T-np.eye(q)))]
    def W(v):
        a,b=v
        return omega**((modinv*a*b)%q)*np.roll(np.diag(omega**((b*x)%q)),a,axis=0)
    checks=0
    for v in product(range(q),repeat=2):
        B=W(v); av=A(v,q); aav=A(av,q)
        errors.extend([np.max(np.abs(M@B.conj()@M.conj().T-W(av))),
                       np.max(np.abs(U@B@U.conj().T-W(aav)))])
        E=B@H@parity
        for w in [(1,0),(0,1)]:
            D=W(w)
            errors.append(np.max(np.abs(E@D@E.conj().T@D.conj().T-omega**(sigma(v,w)%q)*np.eye(q))))
            checks+=1
    maxerr=float(max(errors)); assert maxerr<1e-9
    return dict(k=k,q=q,matrix_covariance_checks=2*q*q,echo_phase_checks=checks,max_absolute_error=maxerr)
if __name__=='__main__':
    rows=[exact(k) for k in range(1,5)]
    mats=[matrices(k) for k in range(1,4)]
    print(json.dumps(dict(exact=rows,matrices=mats),indent=2))
