# ΩRAFT-3/4: exact kinetics on the move graph of the 14-mer HP chain (Metropolis rates, continuous time), reduced exactly by
# the 8 lattice symmetries (rotations, reflection), which commute with the dynamics, E and Q. Committor, strong-lumpability
# test of the native-contact coordinate Q, and exact mean first-passage times -- no sampling anywhere.
import json, numpy as np, scipy.sparse as sp, scipy.sparse.linalg as sla
from scipy.sparse.csgraph import connected_components
codes=np.fromfile('codes.bin',dtype=np.uint32).astype(np.int64); ed=np.fromfile('edges.bin',dtype=np.int32).reshape(-1,2)
E=np.load('E.npy'); Q=np.load('Q.npy'); n=len(codes); S=13
dig=np.zeros((n,S),np.int64); c=codes.copy()
for i in range(S-1,-1,-1): dig[:,i]=c%4; c//=4
pw=4**np.arange(S-1,-1,-1)
imgs=[]
for refl in (False,True):
    for r in range(4):
        d=((-dig)%4 if refl else dig); d=(d+r)%4; imgs.append(np.searchsorted(codes,d@pw))
imgs=np.array(imgs); assert (codes[imgs]==np.stack([((((-dig)%4 if rf else dig)+r)%4)@pw for rf in (False,True) for r in range(4)])).all()
rep=imgs.min(0); reps,cls=np.unique(rep,return_inverse=True); m=len(reps); size=np.bincount(cls)
a,b=ed[:,0],ed[:,1]; del ed
out={"oriented_states":int(n),"symmetry_classes":int(m),"directed_edges":int(len(a))}
A=sp.csr_matrix((np.ones(len(a),np.float32),(a,b)),shape=(n,n))
out["neighbour_relation_symmetric"]=bool((A!=A.T).nnz==0); nc,_=connected_components(A,directed=False); out["connected_components"]=int(nc); del A
Er=E[reps]; Qr=Q[reps]; isrep=np.zeros(n,bool); isrep[reps]=True
sel=isrep[a]; ar=cls[a[sel]]; br=cls[b[sel]]; dE=(E[b[sel]]-E[a[sel]]).astype(float)
NAT=Qr==7; UNF=Qr==0
def gen(T):
    K=sp.csr_matrix((np.minimum(1.0,np.exp(-dE/T)),(ar,br)),shape=(m,m)); K.setdiag(0); K.eliminate_zeros()
    return K, sp.diags(np.asarray(K.sum(1)).ravel())-K
def solve(L,I,f,T):
    # detailed balance: pi_x L_xy = pi_y L_yx, so S = P^1/2 L P^-1/2 is symmetric; conjugate gradients on S restricted to I
    pi=size*np.exp(-(Er-Er.min())/T); s=np.sqrt(pi[I]); A=(sp.diags(s)@L[I][:,I]@sp.diags(1/s)).tocsr()
    A=(A+A.T)*0.5; M=sp.diags(1/A.diagonal())
    y,info=sla.cg(A,s*f,M=M,rtol=1e-11,maxiter=200000); assert info==0,info
    res=np.abs(L[I][:,I]@(y/s)-f).max(); assert res<1e-4,res; return y/s
def committor(T):
    K,L=gen(T); I=np.where(~NAT&~UNF)[0]; Nn=np.where(NAT)[0]
    q=np.zeros(m); q[NAT]=1; q[I]=solve(L,I,-(L[I][:,Nn]@np.ones(len(Nn))),T); return q,K
def mfpt(T):
    K,L=gen(T); I=np.where(~NAT)[0]; t=np.zeros(m); t[I]=solve(L,I,np.ones(len(I)),T)
    w=size*np.exp(-(Er-Er.min())/T)*UNF; return float((t*w).sum()/w.sum())
import sys,time; t0=time.time(); print("setup",round(time.time()-t0),file=sys.stderr)
T0=0.30; q,K=committor(T0); print("committor done",file=sys.stderr,flush=True); w=size*np.exp(-(Er-Er.min())/T0)
cl={}
for k in range(8):
    mk=Qr==k
    if mk.any():
        qs=q[mk]; ww=w[mk]
        cl[str(k)]={"classes":int(mk.sum()),"q_weighted_mean":round(float((qs*ww).sum()/ww.sum()),4),"q_min":round(float(qs.min()),4),"q_max":round(float(qs.max()),4),"q_weighted_sd":round(float(np.sqrt((ww*(qs-(qs*ww).sum()/ww.sum())**2).sum()/ww.sum())),4)}
out["committor_T0.30_by_Q"]=cl
KK=K.tocoo(); R=np.zeros((m,8)); np.add.at(R,(KK.row,Qr[KK.col]),KK.data)
lump={}
for k in range(8):
    mk=Qr==k
    if not mk.any(): continue
    Rk=R[mk].copy(); Rk[:,k]=0; lump[str(k)]={"exactly_lumpable":bool((Rk.max(0)-Rk.min(0)).max()<1e-12),"max_spread_of_exit_rate":round(float((Rk.max(0)-Rk.min(0)).max()),4)}
out["Q_partition_strong_lumpability_T0.30"]=lump
# can one bit more than Q separate the transition-state ensemble? within Q=4 (the free-energy barrier), committor spread
out["mfpt_from_unfolded_equilibrium_Q0"]={str(T):float('%.5g'%mfpt(T)) for T in (0.15,0.20,0.25,0.30,0.35,0.45,0.60,0.80)}
np.save('q_T030.npy',q); np.save('reps.npy',reps); np.save('cls.npy',cls)
print(json.dumps(out,indent=1))
