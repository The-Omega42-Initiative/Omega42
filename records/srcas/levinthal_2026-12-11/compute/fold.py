import math, numpy as np, itertools, time
kB=0.0019872  # kcal/mol/K
T=300; kT=kB*T
print("== L1 Levinthal arithmetic ==")
Om=3**100; print("3^100 =",f"{Om:.4e}")
ts=Om*1e-13; yr=ts/3.15576e7; print("Omega*tau0 =",f"{ts:.3e} s =",f"{yr:.3e} yr")
print("ratio T_search/tau_fold:",f"{ts/1e-6:.2e}",f"{ts/1e-3:.2e}")
print("kT(300K)=",round(kT,4),"kcal/mol; dG/kT:",round(-5/kT,2),round(-15/kT,2))
print("Boltzmann native population at dG=-5:",1/(1+math.exp(-5/kT)))
S=100*math.log(3); print("S_conf = N ln3 =",round(S,3),"k_B ->",round(S*kT,2),"kcal/mol T*S at 300K")
print("states searched per residue in 1 ms at 1e13/s:",f"{1e10:.1e}","=> log3(1e10)=",round(math.log(1e10,3),2),"residues' worth of blind search")

print("\n== L1b Zwanzig-Szabo-Bagchi biased search (exact birth-death MFPT) ==")
def zsb(N,U,g=2,k0=1e13):
    # nu wrong residues; wrong->right rate per residue k0 ; right->wrong per residue k0*g*exp(-U/kT)
    a=lambda nu: nu*k0           # decrease nu
    b=lambda nu: (N-nu)*g*k0*math.exp(-U/kT)  # increase nu
    # start at equilibrium of random coil: nu=N*g/(g+1) ; MFPT to nu=0 via standard formula
    start=round(N*g/(g+1))
    # MFPT from n to 0 for birth-death: T(n)= sum_{m=1}^{n} sum_{j=m}^{N} pi_j/(a(m) pi_m) ; pi detailed balance
    logpi=[0.0]
    for nu in range(1,N+1): logpi.append(logpi[-1]+math.log(b(nu-1))-math.log(a(nu)))
    tot=0.0
    for m in range(1,start+1):
        s=sum(math.exp(logpi[j]-logpi[m]) for j in range(m,N+1))
        tot+=s/a(m)
    return tot
for U in [0,0.5,1,1.5,2,3]:
    t=zsb(100,U); print(f"U={U} kcal/mol ({U/kT:.2f} kT): MFPT = {t:.3e} s" + (f" = {t/3.15576e7:.2e} yr" if t>1e5 else ""))
# critical bias for 1 ms
lo,hi=0,3
for _ in range(60):
    mid=(lo+hi)/2
    if zsb(100,mid)>1e-3: lo=mid
    else: hi=mid
print("bias needed for 1 ms:",round(hi,3),"kcal/mol =",round(hi/kT,2),"kT per residue; total bias",round(100*hi,1),"kcal/mol")
for target in [1e-6]:
    lo,hi=0,3
    for _ in range(60):
        mid=(lo+hi)/2
        if zsb(100,mid)>target: lo=mid
        else: hi=mid
    print("bias needed for 1 us:",round(hi,3),"kcal/mol =",round(hi/kT,2),"kT")

print("\n== L2 Random Energy Model: glass vs folding ==")
# REM: Tg = dE/sqrt(2 S0) per Bryngelson-Wolynes; choose dE (rms roughness) per contact
for dE_tot in [10,15,20]:
    Tg=dE_tot/math.sqrt(2*S)/kB  # dE in kcal/mol
    print(f"roughness dE={dE_tot} kcal/mol: Tg = {Tg:.1f} K")
# required stability gap dEs so Tf/Tg >= 1.6 at Tf=330
