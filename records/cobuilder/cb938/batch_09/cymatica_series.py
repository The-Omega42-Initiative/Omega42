# Independent recompute for OmegaCYMATICA II, III, IV, V, VI (scalar Duffing) and X. Standard library only.
import math,json,cmath
from collections import Counter
n=9; S=[(a,b) for a in range(9) for b in range(9)]
A=lambda v:(v[1],(v[0]+v[1])%9)
dot=lambda h,x:(h[0]*x[0]+h[1]*x[1])%9
out={}
# II: character kernels
ker={h:frozenset(x for x in S if dot(h,x)==0) for h in S}
prim=[h for h in S if h[0]%3 or h[1]%3]; red=[h for h in S if h!=(0,0) and h not in prim]
cp=Counter(ker[h] for h in prim); cr=Counter(ker[h] for h in red)
out['II_masks']=dict(distinct=len(set(ker.values())),primitive=len(cp),prim_share=sorted(set(cp.values())),reduced=len(cr),red_share=sorted(set(cr.values())))
out['II_pair_intersections']=dict(sorted(Counter(len(ker[h]&ker[g]) for h in prim for g in prim).items()))
det_ok=all(len(ker[h]&ker[g])==math.gcd((h[0]*g[1]-h[1]*g[0])%9,9) for h in prim for g in prim)
out['II_gcd_det_criterion']=det_ok
lines=set(frozenset(x for x in S if dot(h,x)==c) for h in prim for c in range(9))
through=Counter(x for L in lines for x in L)
pairs=Counter()
for i in range(81):
    for j in range(i+1,81):
        pairs[sum(1 for L in lines if S[i] in L and S[j] in L)]+=1
out['II_lines']=dict(lines=len(lines),through_each=sorted(set(through.values())),pair_hist=dict(pairs))
# III: A-orbits on nonzero vectors as difference sets
seen=set(); orbits=[]
for v in S:
    if v==(0,0) or v in seen: continue
    o=[];y=v
    while y not in o: o.append(y); y=A(y)
    seen|=set(o); orbits.append(o)
def comp(D):
    dist={(0,0):0}; q=[(0,0)]
    for u in q:
        for d in D:
            w=((u[0]+d[0])%9,(u[1]+d[1])%9)
            if w not in dist: dist[w]=dist[u]+1; q.append(w)
    return len(dist),max(dist.values())
out['III_orbits']=[(len(o),)+comp(o) for o in orbits]
spec=[]
for o in orbits:
    ev=[1-sum(math.cos(2*math.pi*dot(h,d)/9) for d in o)/len(o) for h in S]
    spec.append(dict(sorted(Counter(round(e,8)+0.0 for e in ev).items())))
out['III_spectra']=spec
# IV: moving frames D_t={+-A^t x, +-A^(t+1) x}
x=(1,0); frames=[]; xs=x
for t in range(12):
    y=A(xs); frames.append([xs,y,((-xs[0])%9,(-xs[1])%9),((-y[0])%9,(-y[1])%9)]); xs=y
out['IV_period']=next(t for t in range(1,30) if (lambda z:[z:=A(z) for _ in range(t)][-1])((1,0)) in ((1,0),(8,0)) )
cov=Counter(tuple(d) for D in frames for d in D)
out['IV_union_incidence']=[len(cov),sorted(set(cov.values()))]
lam=lambda h,t:1-sum(math.cos(2*math.pi*dot(h,d)/9) for d in frames[t])/4
avg=[sum(lam(h,t) for t in range(12))/12 for h in S]
out['IV_avg_hist']=dict(sorted(Counter(round(v,8)+0.0 for v in avg).items()))
out['IV_example_h=(1,0)']=[lam((1,0),t) for t in range(12)]
# V: Floquet traces, frames applied in order t=0..11
def mono(h,tau):
    M=[[1,0],[0,1]]
    for t in range(12):
        l=lam(h,t); w=math.sqrt(max(l,0))
        c=math.cos(w*tau); s=math.sin(w*tau)/w if w>0 else tau
        T=[[c,s],[-l*s if w>0 else 0.0,c]]
        M=[[T[0][0]*M[0][0]+T[0][1]*M[1][0],T[0][0]*M[0][1]+T[0][1]*M[1][1]],[T[1][0]*M[0][0]+T[1][1]*M[1][0],T[1][0]*M[0][1]+T[1][1]*M[1][1]]]
    return M[0][0]+M[1][1]
rows=[]
for tau in (.1,.2,.3,.4,.5,.6,.75,1,1.25,1.5,2):
    tr=[mono(h,tau) for h in S]
    rows.append(dict(t=tau,unstable=sum(abs(z)>2+1e-9 for z in tr),examples=[round(mono(h,tau),6) for h in ((1,0),(2,0),(3,0),(4,0),(0,3))],max=max(abs(z) for z in tr)))
out['V_rows']=rows
# VI: scalar Duffing q''+2g q'+lam_t q+b q^3=0, h=(1,0), tau=.3, RK4 aligned with frames, 240 cycles
def duff(gam,beta,dt=.005,tau=.3,cycles=240):
    q,v=1e-3,0.0; steps=round(tau/dt); peak=0; tail=[]
    for c in range(cycles):
        for t in range(12):
            l=lam((1,0),t)
            f=lambda q,v:(v,-2*gam*v-l*q-beta*q**3)
            for _ in range(steps):
                k1=f(q,v);k2=f(q+dt/2*k1[0],v+dt/2*k1[1]);k3=f(q+dt/2*k2[0],v+dt/2*k2[1]);k4=f(q+dt*k3[0],v+dt*k3[1])
                q+=dt/6*(k1[0]+2*k2[0]+2*k3[0]+k4[0]); v+=dt/6*(k1[1]+2*k2[1]+2*k3[1]+k4[1])
                if c>=cycles-20: peak=max(peak,abs(q))
        if c>=cycles-4: tail.append(q)
    return dict(gamma=gam,beta=beta,peak=peak,tail=tail)
out['VI']=[duff(g,b) for g in (.02,.1,.25) for b in (0,1,4)]
# X: triangular chart
R=lambda v:((-v[1])%9,(v[0]+v[1])%9)
seen=set(); osz=Counter()
for v in S:
    if v in seen: continue
    o=[];y=v
    while y not in o: o.append(y); y=R(y)
    seen|=set(o); osz[len(o)]+=1
Dset={(1,0),(8,0),(0,1),(0,8),(8,1),(1,8)}
R3=lambda v:R(R(R(v)))
out['X']=dict(orbits=dict(osz),R3_is_minus=all(R3(v)==((-v[0])%9,(-v[1])%9) for v in S),R6_id=all(R3(R3(v))==v for v in S),
  rot_pres={R(d) for d in Dset}==Dset, fib_pres={A(d) for d in Dset}==Dset)
fr=[]; D=Dset
for t in range(30):
    if D in fr: break
    fr.append(D); D=frozenset(A(d) for d in D)
c=Counter(d for F in fr for d in F)
out['X'].update(distinct_frames=len(fr),coverage=dict(Counter(c.get(v,0) for v in S)))
print(json.dumps(out,default=str))
