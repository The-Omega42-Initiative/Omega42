# Recomputes the checkable mathematics of Qwen's and ChatGPT's Hubble navigations (CB-377). Writes verify_hubble_reviews.json.
import json, math, numpy as np
from scipy.integrate import quad
c=299792.458; og=2.4728e-5; orad=og*(1+0.22711*3.046); out={}
def E(z,om,h,extra=None):
    H2=orad*(1+z)**4+om*(1+z)**3+(h*h-om-orad)+(extra(z) if extra else 0); return math.sqrt(H2)
def rs(z0,ob,om,h,extra=None):
    R=lambda z: 3*ob/(4*og)/(1+z)
    return quad(lambda z: c/math.sqrt(3*(1+R(z)))/(100*E(z,om,h,extra)),z0,np.inf,limit=500)[0]
def DM(z,om,h): return quad(lambda x: c/(100*E(x,om,h)),0,z,limit=500)[0]
# Qwen: sound horizon, distance, angle (omega_m 0.143, h 0.674, z* 1090)
r=rs(1090,0.02237,0.143,0.674); d=DM(1090,0.143,0.674)
out['qwen']=dict(r_s=r,D_M=d,hundred_theta=100*r/d,hubble_time_67=977.792/67.4,hubble_time_73=977.792/73.0,
  ruler_147_scaled=147*67.4/73.0)
def age(H0,Om=0.315):
    OL=1-Om; return 977.792/H0*2/(3*math.sqrt(OL))*math.asinh(math.sqrt(OL/Om))
out['qwen'].update(age_67=age(67.4),age_73=age(73.0))
# Qwen toy EDE: fraction f at z_c, then a^-6 (w = 1)
def ede(f,zc,w):
    base=orad*(1+zc)**4+0.143*(1+zc)**3; rho_c=f/(1-f)*base
    return lambda z: 2*rho_c/(1+((1+zc)/(1+z))**(3*(1+w)))
for w in (1.0,0.5):
    r2=rs(1090,0.02237,0.143,0.674,ede(0.10,3500,w)); out['qwen']['toy_EDE_w%.1f_rs'%w]=r2; out['qwen']['toy_EDE_w%.1f_reduction_percent'%w]=100*(1-r2/r)
out['qwen']['H0_inverse_scaling_from_1.15pct']=67.4/(1-0.0115)
# ChatGPT: two-ruler numbers, continuous kernel ratio, BAO geometry, LDN significance, Neff
s=67.4/73.0; lam=1/s
out['chatgpt']=dict(s=s,lam=lam,fX=1-s*s,rho_increase=lam*lam-1,rD_change=100*(1/math.sqrt(lam)-1),ratio_change=math.sqrt(lam),
  required_ratio=1+s,drag_target=147.09*s,rec_target=144.43*s,dNeff=(lam*lam*(1+0.22711*3.046)-1)/0.22711-3.046,
  mu=5*math.log10(lam),LDN_vs_CMB=(73.50-67.24)/math.hypot(0.81,0.35),LDN_vs_BAO=(73.50-68.51)/math.hypot(0.81,0.58),
  Om_674=0.143/0.674**2,Om_730=0.143/0.73**2,omega_m_needed=0.143/0.674**2*0.73**2,
  S8_fixed_sigma8_67=0.811*math.sqrt(0.143/0.674**2/0.3),S8_fixed_sigma8_73=0.811*math.sqrt(0.143/0.73**2/0.3),
  rapidity=2*math.log((1+5**0.5)/2),step_67=math.log((1+5**0.5)/2)*977.792/67.4,step_73=math.log((1+5**0.5)/2)*977.792/73.0)
# continuous diffusion/sound kernel ratio in a, fully ionized proxy (ChatGPT's weights), at a* = 1/1090.3
ob=0.02237; om=0.143; h=0.674; astar=1/1090.3
W=lambda a: (orad+om*a+(h*h-om-orad)*a**4)**-0.5
Ra=lambda a: 3*ob*a/(4*og)
ws=lambda a: W(a)/math.sqrt(3*(1+Ra(a)))
wd=lambda a: a*a*W(a)*(Ra(a)**2+16*(1+Ra(a))/15)/(1+Ra(a))**2
Ss=quad(ws,0,astar,limit=500)[0]; Sd=quad(wd,0,astar,limit=500)[0]
out['chatgpt']['continuous_max_ratio']=(wd(astar)/Sd)/(ws(astar)/Ss)
# BAO geometry: H0 73, omega_m fixed, r_d scaled by s
def Hz(z,om,h): return 100*E(z,om,h)
tab={}
for z in (0.10,0.35,0.57,1.00,2.33):
    dm0=DM(z,0.143,0.674)/147.0; dm1=DM(z,0.143,0.73)/(147.0*s)
    hr0=Hz(z,0.143,0.674)*147.0; hr1=Hz(z,0.143,0.73)*147.0*s
    tab[str(z)]=dict(DM_over_rd_change_percent=100*(dm1/dm0-1),H_rd_change_percent=100*(hr1/hr0-1))
out['chatgpt']['bao_geometry']=tab
# F-21 native one-bit observation channel
S=[(a,b) for a in range(9) for b in range(9)]; T=lambda s:(s[1],(s[0]+s[1])%9)
O=lambda s: 1 if s[0] in (0,2,3,4) else 0
rows=[]
for k in range(1,10):
    cls={}
    for s0 in S:
        x=s0; key=[]
        for _ in range(k): key.append(O(x)); x=T(x)
        cls.setdefault(tuple(key),[]).append(s0)
    sizes=[len(v) for v in cls.values()]
    rows.append(dict(k=k,classes=len(cls),largest=max(sizes),H=sum(n/81*math.log2(n) for n in sizes)))
out['chatgpt']['F21']=rows
json.dump(out,open('outputs/verify_hubble_reviews.json','w'),indent=1); print(json.dumps(out,indent=1)[:4000])
