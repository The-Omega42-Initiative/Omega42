# ΩRAFT-1/2: exact equilibrium and exact free-energy profile F(Q,T) of the 14-mer HP chain (sequence HHHPPPHPPHPPPH),
# over every self-avoiding conformation with monomer 0 at the origin (no symmetry reduction), so no multiplicity weights are needed.
import json, math, sys, numpy as np
N=14; SEQ="HHHPPPHPPHPPPH"; NATIVE="RURDDLDLULUUR"
D={'R':(1,0),'U':(0,1),'L':(-1,0),'D':(0,-1)}; DIRS=[(1,0),(0,1),(-1,0),(0,-1)]
def walks():
    out=[]; path=[(0,0)]; occ={(0,0)}; steps=[]
    def rec():
        if len(path)==N: out.append(tuple(steps)); return
        x,y=path[-1]
        for k,(dx,dy) in enumerate(DIRS):
            p=(x+dx,y+dy)
            if p in occ: continue
            path.append(p); occ.add(p); steps.append(k); rec(); steps.pop(); occ.discard(p); path.pop()
    rec(); return out
def coords(st):
    x=y=0; c=[(0,0)]
    for k in st: x+=DIRS[k][0]; y+=DIRS[k][1]; c.append((x,y))
    return c
def contacts(c):
    pos={p:i for i,p in enumerate(c)}; s=set()
    for i,(x,y) in enumerate(c):
        for dx,dy in DIRS:
            j=pos.get((x+dx,y+dy))
            if j is not None and j>i+2: s.add((i,j))
    return frozenset(s)
if __name__=='__main__':
    W=walks(); H=[ch=='H' for ch in SEQ]
    nat=contacts(coords([ 'RULD'.index(ch) for ch in NATIVE]))
    E=np.zeros(len(W),int); Q=np.zeros(len(W),int)
    for n,st in enumerate(W):
        cs=contacts(coords(st)); E[n]=-sum(1 for i,j in cs if H[i] and H[j]); Q[n]=len(cs & nat)
    res={"conformations_oriented":len(W),"reduced_check":(len(W)+4)//8 if False else None,"native_contacts":len(nat),
         "E_min":int(E.min()),"n_at_E_min":int((E==E.min()).sum()),"n_Q7":int((Q==len(nat)).sum())}
    # symmetry check: oriented count = 8*(reduced) - 4*(straight walks counted once)
    res["reduced_from_oriented"]=(len(W)-4)//8+1
    Ts=[0.15,0.20,0.25,0.30,0.35,0.45,0.60,0.80]; PN={}; FQ={}
    for T in Ts:
        w=np.exp(-(E-E.min())/T); Z=w.sum(); PN[T]=float(w[Q==len(nat)].sum()/Z)
        FQ[T]={int(q): float(-T*math.log(w[Q==q].sum()/Z)) for q in range(len(nat)+1) if (Q==q).any()}
    # folding temperature: P_N = 1/2
    lo,hi=0.2,0.5
    for _ in range(60):
        m=(lo+hi)/2; w=np.exp(-(E-E.min())/m); p=w[Q==len(nat)].sum()/w.sum()
        lo,hi=(m,hi) if p>0.5 else (lo,m)
    res["T_f_exact"]=round(hi,5); res["P_native"]={str(T):round(PN[T],6) for T in Ts}
    res["F_Q"]={str(T):{str(q):round(v,4) for q,v in FQ[T].items()} for T in (0.25,0.30,0.35)}
    res["count_by_Q"]={str(q):int((Q==q).sum()) for q in range(len(nat)+1)}
    print(json.dumps(res,indent=1))
    np.save('E.npy',E); np.save('Q.npy',Q); import pickle; pickle.dump(W,open('W.pkl','wb'))
