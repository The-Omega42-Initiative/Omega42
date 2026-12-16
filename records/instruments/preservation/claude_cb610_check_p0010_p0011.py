# Independent replay of P0010/P0011 key counts (Claude, 16 Dec 2026).
import itertools, math
from collections import Counter
def mul(X,Y,n): return ((X[0]*Y[0]+X[1]*Y[2])%n,(X[0]*Y[1]+X[1]*Y[3])%n,(X[2]*Y[0]+X[3]*Y[2])%n,(X[2]*Y[1]+X[3]*Y[3])%n)
A=(0,1,1,1); P=(2,1,1,1)
for k in (1,2,3):
    n=3**k; I=(1,0,0,1); seen={I}; q=[I]
    for M in q:
        for g in (A,P):
            N=mul(M,g,n)
            if N not in seen: seen.add(N); q.append(N)
    print('G_k',k,len(seen),16*27**(k-1))
# word census mod 9
d={(1,0,0,1):1}
rows={}
for t in range(1,25):
    e=Counter()
    for M,c in d.items(): e[mul(M,A,9)]+=c; e[mul(M,P,9)]+=c
    d=e
    if t in (8,12,16,24): rows[t]=(len(d),max(d.values()),round(t-math.log2(max(d.values())),4))
print('words',rows)
# K4 ranks
E4=[(0,1),(0,2),(0,3),(1,2),(1,3),(2,3)]
def rank(mask):
    p=list(range(4))
    def f(x):
        while p[x]!=x: x=p[x]
        return x
    r=0
    for i,(u,v) in enumerate(E4):
        if mask>>i&1:
            a,b=f(u),f(v)
            if a!=b: p[a]=b; r+=1
    return r
R=[rank(m) for m in range(64)]
fT=lambda T,O: R[T]+R[O]-R[T|O]
h=Counter()
for a in range(64):
    for b in range(64):
        for T in range(1,64): h[fT(T,a|b)-fT(T,a)-fT(T,b)]+=1
print('synergy',sorted(h.items()),sum(h.values()))
# joint secrecy census classification per depth
z=pa=fu=0; conc=leak=0
for O in range(64):
    for T in range(1,64):
        I=R[T]+R[O]-R[T|O]; H=R[T|O]-R[O]
        if I==0: z+=1
        elif H==0: fu+=1
        else: pa+=1
        if all(fT(1<<i,O)==0 for i in range(6) if T>>i&1) and not (T&O):
            conc+=1; leak+= I>0
print('classes zero/partial/full',z,pa,fu,'individually concealed',conc,'joint leak',leak)
# triples
tri=Counter()
for a in range(64):
    for b in range(64):
        for c in range(64):
            best=None
            for s in range(1,8):
                U=(a if s&1 else 0)|(b if s&2 else 0)|(c if s&4 else 0)
                if R[U|1]==R[U]:
                    n=bin(s).count('1'); best=n if best is None else min(best,n)
            tri[best]+=1
print('triples',dict(tri))
