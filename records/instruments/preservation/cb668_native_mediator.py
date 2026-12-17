"""CB668: projective-cycle propagation, holonomy, and depth visibility.
Run with Python 3 and NumPy. Exact integer phase exponents modulo 12.
"""
import json, math
import numpy as np
M=12

def canonical(a,b,q):
    if a%3: return (1,b*pow(a,-1,q)%q)
    assert b%3
    return (a*pow(b,-1,q)%q,1)

def native(k):
    q=3**k; n=4*3**(k-1)
    v=(1,0); orbit=[]
    for _ in range(n):
        orbit.append(canonical(*v,q))
        v=(v[1],(v[0]+v[1])%q)
    assert canonical(*v,q)==orbit[0]
    assert len(set(orbit))==n
    assert set(orbit)=={(1,b) for b in range(q)}|{(a,1) for a in range(0,q,3)}
    if k>1:
        m=n//3; q0=q//3; v=(1,0); co=[]
        for _ in range(m):
            co.append(canonical(*v,q0))
            v=(v[1],(v[0]+v[1])%q0)
        assert all(canonical(*x,q0)==co[i%m] for i,x in enumerate(orbit))
    return n,len(orbit)

def gnum(n,r):
    r%=n
    return n*n-1-6*r*(n-r)

def static(n):
    for i in range(n):
        assert 2*gnum(n,i)-gnum(n,i-1)-gnum(n,i+1)==12*n*(i==0)-12
    assert sum(gnum(n,i) for i in range(n))==0
    projection=0
    if n>4:
        m=n//3
        for a in range(m):
            assert sum(gnum(n,a+h*m) for h in range(3))==3*gnum(m,a)
            projection+=1
        # Hidden dipole source and its evaluated receiver field.
        for a in range(m):
            assert sum(gnum(n,a+h*m)-gnum(n,a+h*m-m) for h in range(3))==0
            projection+=1
    return dict(nodes=n,checks=n,projection_checks=projection,gap=4*math.sin(math.pi/n)**2,
                frequency=2*math.sin(math.pi/n),antipode_resistance=n/4)

def phase_tests(n):
    # Gauge link a_i transforms by g_(i+1)-g_i, all mod 12.
    # Test every source and every holonomy, three gauge patterns; path prefixes
    # sum the two directed half-ring paths independently.
    tested=0; pure=0; zero=0
    for h in range(M):
        for mode in range(3):
            g=[(i*(mode+1)+i*i*mode)%M for i in range(n)]
            a=[(g[(i+1)%n]-g[i]+(h if i==n-1 else 0))%M for i in range(n)]
            assert sum(a)%M==h
            b=a+a; ps=[0]
            for x in b: ps.append(ps[-1]+x)
            for s in range(n):
                t=s+n//2; r=t%n
                p=(ps[t]-ps[s])%M
                neg=-(ps[s+n]-ps[t])%M
                assert (p-neg)%M==h
                assert (neg-p)%M==(-h)%M
                p0=(h if t>=n else 0)
                neg0=-(0 if t>=n else h)
                delta=(g[r]-g[s])%M
                assert (p-p0)%M==delta==(neg-neg0)%M
                # The two exact phases coincide iff flat and are opposite iff h=6.
                assert (p==neg)==(h==0)
                assert ((p-neg)%M==M//2)==(h==M//2)
                tested+=1; pure+=h==0; zero+=h==M//2
    return dict(phase_checks=tested,pure_gauge_cases=pure,destructive_cases=zero)

def cover(n):
    if n==4:return dict(cover_checks=0)
    m=n//3; cnt=0
    for h in range(M):
        coarse=[0]*(m-1)+[h]
        fine=coarse*3
        # exact pullback in all links; J sends uniform amplitude on a fibre.
        for i in range(n):
            assert fine[i]==coarse[i%m] and (i+1)%m==((i+1)%n)%m
            cnt+=1
        # h_fine=h_coarse^3; classify all candidate fine holonomies.
        for hf in range(M):
            assert ((hf-3*h)%M==0)==(hf==sum(fine)%M)
            cnt+=1
    # Coarse h=omega3, fine h=1. Fine zero mode has phase exponent
    # 0,4,8 on three lifts; exact cancellation by 1+z+z^2=0.
    a=[0]*(m-1)+[4]; fine=a*3
    v=[0]
    for f in fine: v.append((v[-1]+f)%M)
    assert v[-1]==0
    for i in range(m):
        assert {(v[i+h*m]-v[i])%M for h in range(3)}=={0,4,8}
        cnt+=1
    assert gnum(n,0)-gnum(n,-m)!=0
    return dict(cover_checks=cnt,hidden_zero_mode=True,
                coarse_twist_gap=4*math.sin(math.pi/(3*m))**2)

def actual_walk(n):
    count=0; err=0.
    for h in range(M):
        g=np.exp(2j*np.pi*np.array([(i+2*i*i)%M for i in range(n)])/M)
        a=np.roll(g,-1)*g.conj(); a[-1]*=np.exp(2j*np.pi*h/M)
        for src in sorted({0,n//3,n-1}):
            dst=(src+n//2)%n
            p=np.zeros(n,complex); p[src]=1/np.sqrt(2); b=p.copy()
            for t in range(n//2):
                assert abs(p[dst])+abs(b[dst])<1e-12
                p=np.roll(a*p,1); b=a.conj()*np.roll(b,-1)
                count+=1
            out=abs((p[dst]+b[dst])/np.sqrt(2))**2
            quad=abs((p[dst]+1j*b[dst])/np.sqrt(2))**2
            # p/b = exp(i theta); |p+i b|^2/2 = (1+sin theta)/2.
            err=max(err,abs(out-math.cos(math.pi*h/M)**2),abs(quad-(1+math.sin(2*math.pi*h/M))/2))
            assert abs(np.vdot(p,p)+np.vdot(b,b)-1)<1e-10
            count+=1
            # source-off zero control, exact linear propagation
            zero=np.zeros(n,complex); assert not np.any(np.roll(a*zero,1))
    assert err<1e-10
    return dict(n=n,walk_checks=count,max_intensity_error=err)

def actual_cover(n):
    m=n//3; phase=np.exp(2j*np.pi/3)
    a=np.ones(m,complex); a[-1]=phase; b=np.tile(a,3)
    v=np.arange(1,m+1,dtype=complex)+1j
    J=lambda z:np.tile(z,3)/np.sqrt(3)
    P=lambda z:z.reshape(3,m).sum(axis=0)/np.sqrt(3)
    S=lambda z,links:np.roll(z*links,1)
    zero=np.repeat([1,phase,phase**2],m)/np.sqrt(n)
    errs=[np.max(np.abs(S(J(v),b)-J(S(v,a)))),
          np.max(np.abs(P(zero))),np.max(np.abs(S(zero,b)-zero))]
    assert max(errs)<1e-10
    return dict(n=n,max_cover_error=float(max(errs)))

def cubic_control(n):
    t=2-2*np.cos(2*np.pi*np.arange(n)/n)
    eig=t[:,None,None]+t[None,:,None]+t[None,None,:]
    inv=np.zeros_like(eig); np.divide(1,eig,out=inv,where=eig>1e-12)
    g=np.fft.ifftn(inv).real
    return dict(n=n,gap=float(t[1]),r_values=[dict(r=r,G=float(g[r,0,0]),rG=float(r*g[r,0,0])) for r in (1,2,4,8) if r<n//2])

if __name__=='__main__':
    rows=[]
    for k in range(1,7):
        n,states=native(k)
        rows.append(dict(depth=k,projective_states=states,**static(n),**phase_tests(n),**cover(n)))
    print(json.dumps(dict(rows=rows,cubic_control=[cubic_control(n) for n in (36,108)],walk=[actual_walk(n) for n in (4,12,36,108)],numeric_cover=[actual_cover(n) for n in (12,36,108,324,972)],totals={
        key:sum(r[key] for r in rows) for key in ('projective_states','checks','projection_checks','phase_checks','cover_checks','pure_gauge_cases','destructive_cases')}),indent=2))
