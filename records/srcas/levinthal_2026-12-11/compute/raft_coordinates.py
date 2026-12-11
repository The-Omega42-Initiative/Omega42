# ΩRAFT-5: does relational information beyond the count Q predict the committor better? Exact committor at T = 0.30,
# Boltzmann-weighted over the symmetry classes with 1 <= Q <= 5; R^2 = share of committor variance explained by each coordinate.
import json, pickle, numpy as np
from exact_eq import coords, contacts, SEQ, NATIVE
W=pickle.load(open('W.pkl','rb')); reps=np.load('reps.npy'); q=np.load('q_T030.npy')
E=np.load('E.npy')[reps]; Q=np.load('Q.npy')[reps]; cls=np.load('cls.npy'); size=np.bincount(cls)
nat=sorted(contacts(coords(['RULD'.index(c) for c in NATIVE]))); H=[c=='H' for c in SEQ]
sig=np.zeros(len(reps),int); nonnat=np.zeros(len(reps),int)
for k,r in enumerate(reps):
    cs=contacts(coords(W[r])); sig[k]=sum(1<<i for i,c in enumerate(nat) if c in cs)
    nonnat[k]=sum(1 for i,j in cs if (i,j) not in nat and H[i] and H[j])
m=(Q>=1)&(Q<=5); w=(size*np.exp(-(E-E.min())/0.30))[m]; y=q[m]
def r2(labels):
    labels=labels[m]; tot=(w*(y-(w*y).sum()/w.sum())**2).sum(); within=0
    for L in np.unique(labels):
        k=labels==L; mu=(w[k]*y[k]).sum()/w[k].sum(); within+=(w[k]*(y[k]-mu)**2).sum()
    return round(float(1-within/tot),4), int(len(np.unique(labels)))
out={"transition_region_classes":int(m.sum()),
 "R2_Q_count":r2(Q),"R2_energy":r2(E),"R2_Q_and_energy":r2(Q*100+E+50),
 "R2_native_contact_signature":r2(sig),"R2_signature_and_nonnative_HH":r2(sig*10+nonnat)}
# which single native contact carries the most information (folding-nucleus candidates)
gain={}
for i,c in enumerate(nat):
    gain["%d-%d"%c]=r2(Q*2+((sig>>i)&1))[0]
out["R2_Q_plus_one_named_contact"]=gain
print(json.dumps(out,indent=1))
