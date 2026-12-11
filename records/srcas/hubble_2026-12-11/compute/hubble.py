# Hubble-tension mathematics for the Omega42 navigation of 11 December 2026 (Claude). Flat cosmology, numerical
# integration with scipy; standard formulas: Hu & Sugiyama (1996) z*, Eisenstein & Hu (1998) z_drag and transfer
# function, Carroll-Press-Turner growth. Writes hubble.json.
import json, math, numpy as np
from scipy.integrate import quad
from scipy.optimize import brentq
c=299792.458; Tcmb=2.7255; Neff=3.046
og=2.4728e-5*(Tcmb/2.725)**4                       # omega_gamma = Omega_gamma h^2
orad=og*(1+0.22711*Neff)                             # photons + massless neutrinos
P=dict(ob=0.02237, oc=0.1200, h=0.6736, As=2.100e-9, ns=0.9649)   # Planck 2018 TT,TE,EE+lowE+lensing
out={}
def E(z,ob,oc,h,ede=None):
    om=ob+oc; ol=h*h-om-orad
    H2=orad*(1+z)**4+om*(1+z)**3+ol
    if ede: H2+=ede(z,ob,oc,h)
    return math.sqrt(H2)/h                            # H/H0
def Hz(z,ob,oc,h,ede=None): return 100*h*E(z,ob,oc,h,ede)
def zstar(ob,oc):
    om=ob+oc; g1=0.0783*ob**-0.238/(1+39.5*ob**0.763); g2=0.560/(1+21.1*ob**1.81)
    return 1048*(1+0.00124*ob**-0.738)*(1+g1*om**g2)
def zdrag(ob,oc):
    om=ob+oc; b1=0.313*om**-0.419*(1+0.607*om**0.674); b2=0.238*om**0.223
    return 1291*om**0.251/(1+0.659*om**0.828)*(1+b1*ob**b2)
def rs(z0,ob,oc,h,ede=None):
    R=lambda z: 3*ob/(4*og)/(1+z)
    f=lambda z: c/math.sqrt(3*(1+R(z)))/Hz(z,ob,oc,h,ede)
    return quad(f,z0,np.inf,limit=500)[0]
def DM(z,ob,oc,h,ede=None): return quad(lambda x: c/Hz(x,ob,oc,h,ede),0,z,limit=500)[0]
ob,oc,h=P['ob'],P['oc'],P['h']
zs=zstar(ob,oc); zd=zdrag(ob,oc); rstar=rs(zs,ob,oc,h); rd_EH=rs(zd,ob,oc,h)
rd=55.154*math.exp(-72.3*(0.0006+0.0006)**2)/((ob+oc-0.0006)**0.25351*ob**0.12807)  # Aubourg et al. 2015 calibration to CAMB (one massive neutrino, omega_nu = 0.0006)
dm=DM(zs,ob,oc,h); th=rstar/dm
out['lcdm']=dict(z_star=zs,z_drag_EH98=zd,r_drag_EH98_integral_Mpc=rd_EH,r_star_Mpc=rstar,r_drag_Mpc=rd,DM_star_Mpc=dm,hundred_theta_star=100*th,
                 Omega_m=(ob+oc)/h**2,rd_h_Mpc=rd*h,omega_m=ob+oc)
# 1. the tension
out['tension']=dict(dH0=73.0-67.4,sigma=(73.0-67.4)/math.hypot(0.5,1.0),ratio=73.0/67.4,ln_ratio=math.log(73.0/67.4),
                    magnitude_offset_mag=5*math.log10(73.0/67.4),luminosity_factor=10**(0.4*5*math.log10(73.0/67.4)))
# 2. the angular closure: theta* fixed, omega_b and omega_m fixed -> h as a function of a rescaled sound horizon
def h_for(scale):
    target=th
    return brentq(lambda hh: scale*rstar/DM(zs,ob,oc,hh)-target,0.4,2.0)
out['theta_closure']=dict(h_check_scale1=h_for(1.0))
lo,hi=0.90,1.0
for _ in range(50):
    m=(lo+hi)/2; lo,hi=(lo,m) if h_for(m)<0.73 else (m,hi)
out["theta_closure"]["rs_scale_for_h073"]=(lo+hi)/2; out["theta_closure"]["rs_reduction_percent"]=100*(1-(lo+hi)/2); out["theta_closure"]["Omega_m_at_h073"]=(ob+oc)/0.73**2
# 3. the BAO closure: r_d h invariant -> r_d needed for h = 0.73
out['bao_closure']=dict(rd_h=rd*h,rd_for_h073=rd*h/0.73,rd_reduction_percent=100*(1-h/0.73))
# 4. the matter closure: Omega_m = omega_m / h^2
om=ob+oc
out['matter_closure']=dict(Omega_m_planck=om/h**2,Omega_m_if_h073_fixed_omega_m=om/0.73**2,
                           omega_m_needed_if_h073_and_Omega_m_planck=om/h**2*0.73**2,
                           omega_m_increase_percent=100*((0.73/h)**2-1))
# 5. sigma8 from Eisenstein-Hu (1998) no-wiggle transfer and CPT growth, As fixed
def T_EH(k,ob,oc,h):
    om=ob+oc; Om=om/h**2; fb=ob/om; s=44.5*math.log(9.83/om)/math.sqrt(1+10*ob**0.75)
    aG=1-0.328*math.log(431*om)*fb+0.38*math.log(22.3*om)*fb**2
    q=k*(Tcmb/2.7)**2/(om)  # k in 1/Mpc
    G=om*(aG+(1-aG)/(1+(0.43*k*s)**4))
    qe=k*(Tcmb/2.7)**2/G
    L=math.log(2*math.e+1.8*qe); C=14.2+731/(1+62.5*qe); return L/(L+C*qe*qe)
def growth(Om):
    OL=1-Om; return 2.5*Om/(Om**(4/7)-OL+(1+Om/2)*(1+OL/70))
def sigma8(ob,oc,h,As,ns):
    om=ob+oc; Om=om/h**2; R=8/h
    def integrand(lnk):
        k=math.exp(lnk); x=k*R; W=3*(math.sin(x)-x*math.cos(x))/x**3
        Pk=2*math.pi**2*As*(k/0.05)**(ns-1)*(4/25)*(c*k/(100*h))**4/Om**2*T_EH(k,ob,oc,h)**2*growth(Om)**2/k**3
        return k**3*Pk*W*W/(2*math.pi**2)
    return math.sqrt(quad(integrand,math.log(1e-5),math.log(50),limit=400)[0])
s8_base_raw=sigma8(ob,oc,h,P['As'],P['ns']); cal=0.8111/s8_base_raw   # calibrate the approximation to Planck's 0.811
def S8(ob,oc,h,As=P['As'],ns=P['ns']):
    s=cal*sigma8(ob,oc,h,As,ns); Om=(ob+oc)/h**2; return s, s*math.sqrt(Om/0.3)
s_b,S_b=S8(ob,oc,h)
oc_up=om/h**2*0.73**2-ob
s_u,S_u=S8(ob,oc_up,0.73)
s_f,S_f=S8(ob,oc,0.73)
out['S8']=dict(calibration_factor=cal,planck=dict(sigma8=s_b,S8=S_b),
               h073_fixed_omega_m=dict(sigma8=s_f,S8=S_f,Omega_m=om/0.73**2),
               h073_fixed_Omega_m=dict(omega_c=oc_up,sigma8=s_u,S8=S_u,Omega_m=om/h**2))
# 6. a toy early dark energy: rho_EDE(a) = 2 rho_c / (1 + (a/a_c)^(3(1+w))), w = 1/2 (n = 3), peak fraction f at z_c
def make_ede(f,zc,w=0.5):
    def ede(z,ob,oc,h):
        ac=1/(1+zc); a=1/(1+z)
        om=ob+oc; base_c=orad*(1+zc)**4+om*(1+zc)**3
        rho_c=f/(1-f)*base_c      # rho_EDE(a_c) = rho_c, a fraction f of the total at z_c
        return 2*rho_c/(1+(a/ac)**(3*(1+w)))
    return ede
eds={}
for f in (0.05,0.10,0.15):
    ede=make_ede(f,3500)
    r2=rs(zs,ob,oc,h,ede); sc=r2/rstar
    hh=brentq(lambda x: r2/DM(zs,ob,oc,x,ede)-th,0.4,2.0)
    frac=ede(3500,ob,oc,h)/(Hz(3500,ob,oc,h,ede)/100)**2
    eds[str(f)]=dict(fraction_at_zc=frac,r_star_Mpc=r2,rs_reduction_percent=100*(1-sc),H0_at_fixed_theta_and_omega_m=100*hh,
                     Omega_m=om/hh**2)
Om_p=om/h**2
for f in (0.05,0.10,0.15):
    ede=make_ede(f,3500)
    def g(x):
        occ=Om_p*x*x-ob; return rs(zstar(ob,occ),ob,occ,x,ede)/DM(zstar(ob,occ),ob,occ,x,ede)-th
    hh=brentq(g,0.55,0.95); occ=Om_p*hh*hh-ob
    s_,S_=S8(ob,occ,hh)
    eds[str(f)]['Omega_m_held']=dict(H0=100*hh,omega_c=occ,r_star_Mpc=rs(zstar(ob,occ),ob,occ,hh,ede),sigma8_no_EDE_growth_correction=s_,S8=S_)
out['toy_EDE_zc3500_w0.5']=eds
# 7. inverse distance ladder: H0 = (r_d h)_BAO / r_d ; SH0ES and CCHP comparisons in magnitudes
out['inverse_ladder']=dict(H0_if_rd_planck=100*rd*h/rd,H0_for_rd_135=100*rd*h/135.0,
                           mag_offset_70_4=5*math.log10(70.4/67.4),mag_offset_73_0=5*math.log10(73.0/67.4))
# 8. combined tension sigma when a third value sits between (illustrative 70.4 +- 1.9)
out['three_way']=dict(chi2_two=((73.0-67.4)**2/(0.5**2+1.0**2)),
    weighted_mean=sum(v/s**2 for v,s in ((67.4,0.5),(73.0,1.0),(70.4,1.9)))/sum(1/s**2 for s in (0.5,1.0,1.9)))
# 9. the observer: a local underdensity delta raises the local expansion rate by dH/H = -f delta / 3, f = Omega_m^0.55
fgrow=(om/h**2)**0.55; need=math.log(73.0/67.4)
def sigma_R(Rmpc_h):
    R=Rmpc_h/h
    def integrand(lnk):
        k=math.exp(lnk); x=k*R; W=3*(math.sin(x)-x*math.cos(x))/x**3; Om=om/h**2
        Pk=2*math.pi**2*P['As']*(k/0.05)**(P['ns']-1)*(4/25)*(c*k/(100*h))**4/Om**2*T_EH(k,ob,oc,h)**2*growth(Om)**2/k**3
        return k**3*Pk*W*W/(2*math.pi**2)
    return cal*math.sqrt(quad(integrand,math.log(1e-5),math.log(50),limit=400)[0])
out['observer']=dict(growth_rate_f=fgrow,delta_needed=-3*(73.0/67.4-1)/fgrow,
    sigma_R={str(R):sigma_R(R) for R in (50,100,150,200,300)},
    significance_of_needed_delta={str(R):3*(73.0/67.4-1)/fgrow/sigma_R(R) for R in (100,200,300)})
json.dump(out,open('outputs/hubble.json','w'),indent=1); print(json.dumps(out,indent=1))
