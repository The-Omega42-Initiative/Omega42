"""Exact native oracle / relational forward-chain crosscheck; no AI/QSD run."""
from itertools import product
from collections import Counter
import hashlib, json

M=9
W=list(product(range(M), repeat=2))
def matmul(A,B):
    return tuple(tuple(sum(A[i][k]*B[k][j] for k in range(2))%M for j in range(2)) for i in range(2))
def act(A,x):
    return tuple(sum(A[i][j]*x[j] for j in range(2))%M for i in range(2))
I=((1,0),(0,1))
A=((0,1),(1,1))
B=((8,1),(1,0))
P=[I]; R=[I]
for k in range(24):
    P.append(matmul(A,P[-1])); R.append(matmul(B,R[-1]))
assert P[24]==I and all(matmul(p,r)==I for p,r in zip(P,R))
# Encoded ground Horn clauses: At(k,u) -> At(k+1,v).
# Use elementary recurrence, not matrices, to construct relational edges.
edges={(k,(a,b)): (k+1,(b,(a+b)%M)) for k in range(24) for a,b in W}
def closure(seeds,stop,removed=None):
    seen=set(seeds); queue=list(seeds)
    while queue:
        z=queue.pop()
        if z in edges and z!=removed and z[0]<stop:
            y=edges[z]
            if y not in seen:
                seen.add(y);queue.append(y)
    return {x for k,x in seen if k==stop}
def read(states,t):
    if not states:return "UNKNOWN"
    if len(states)!=1:return "CONFLICT"
    return int(next(iter(states))[0]==t)
def q(x,k):return act(P[k],x)[0]
def add(x,d): return tuple((a+b)%M for a,b in zip(x,d))
C=Counter(); states={}
for k,x in product(range(25),W):
    s=closure([(0,x)],k)
    assert s=={act(P[k],x)}
    states[k,x]=s; C["state_agreement"]+=1
D=hashlib.sha256()
for k,x,u in product(range(24),W,range(1,9)):
    a=q(x,k)
    for typ,z,targets in [
        ("hold",add(x,act(R[k],(0,u))),(a,(a+u)%M)),
        ("flip",add(x,act(R[k],(u,0))),(a,(a+u)%M))]:
        for t in targets:
            labels=(int(q(x,k)==t),int(q(z,k)==t))
            assert labels==(read(states[k,x],t),read(states[k,z],t))
            assert (labels[0]==labels[1])==(typ=="hold")
            C[typ]+=1
            C[typ+"_"+str(labels[0])+str(labels[1])]+=1
            # Four irrelevant decoy label combinations per pair.
            # Each represents a decoy component not connected to the query.
            # This is a metadata cue-control census, not a language model test.
            for decoy in product(range(2),repeat=2):
                C["decoy_pairs"]+=1
                C["decoy_copy_strict"]+=int(decoy==labels)
                C["decoy_copy_endpoints"]+=sum(a==b for a,b in zip(decoy,labels))
                D.update((json.dumps([k,x,z,t,typ,labels,decoy],separators=(",",":"))+"\n").encode())
for k,x in product(range(1,25),W):
    assert read(closure([(0,x)],k,removed=(0,x)),q(x,k))=="UNKNOWN"
    C["deleted_edge_unknown"]+=1
    z=add(x,act(R[k],(1,0)))
    assert read(closure([(0,x),(0,z)],k),q(x,k))=="CONFLICT"
    C["competing_seed_conflict"]+=1
    assert q(act(A,x),k-1)==q(x,k)
    C["transfer"]+=1
assert C["hold"]==C["flip"]==31104
assert all(C[k]==15552 for k in ("hold_00","hold_11","flip_01","flip_10"))
assert C["decoy_copy_strict"]*4==C["decoy_pairs"]
assert C["decoy_copy_endpoints"]==C["decoy_pairs"]
print(json.dumps({"counts":dict(sorted(C.items())),"ordered_record_sha256":D.hexdigest()},indent=2,sort_keys=True))
