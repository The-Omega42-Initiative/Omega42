# Independent check of CB-462 (greedy single-trajectory identification, no reset) and CB-463 (mod-3 candidate simulation + full-depth lifting).
from itertools import product
from collections import Counter, defaultdict
def F(x,P,m,pulse=(0,0)):
    a,b,r,q=x; r=(r+pulse[0])%m; q=(q+pulse[1])%m; l,h,e,f=P; s=(r+a+l*q)%m; t=(q+b+h*s)%m
    return (b,(a+b+e*s+f*t)%m,s,t)
def inv(R1,R2,P,m):
    (s,t),(u,v)=R1,R2; l,h,e,f=P
    b=(u-s-l*t)%m; a=(v-t-h*u-b-e*s-f*t)%m; q=(t-b-h*s)%m; r=(s-a-l*q)%m
    return (a,b,r,q)
ACTS=[("00",(0,0)),("10",(1,0)),("01",(0,1))]
def block(x,P,m,p):
    y=F(x,P,m,p); z=F(y,P,m); return y,z,((y[2],y[3]),(z[2],z[3]))
def identify(P,x0,m,cand_mod=None):
    """returns number of stages, actions, full register history with pulses, candidates (simulated mod cm)"""
    cm=cand_mod or m
    x1=F(x0,P,m); x2=F(x1,P,m); hist=[((x1[2],x1[3]),(0,0)),((x2[2],x2[3]),(0,0))]
    R1=(x1[2]%cm,x1[3]%cm); R2=(x2[2]%cm,x2[3]%cm)
    cands={}
    for Q in product(range(cm),repeat=4):
        y0=inv(R1,R2,Q,cm); cands[Q]=F(F(y0,Q,cm),Q,cm)
    cur=x2; stages=0; acts=[]
    while len(cands)>1:
        best=None
        for oi,(nm,p) in enumerate(ACTS):
            fib=Counter(block(y,Q,cm,p)[2] for Q,y in cands.items())
            key=(max(fib.values()),sum(v*v for v in fib.values()),oi)
            if best is None or key<best[0]: best=(key,nm,p)
        _,nm,p=best; acts.append(nm); stages+=1
        y,z,obs=block(cur,P,m,p); cur=z
        hist[-1]=(hist[-1][0],p); hist.append(((y[2],y[3]),(0,0))); hist.append(((z[2],z[3]),(0,0)))
        obsm=tuple((a%cm,b%cm) for a,b in obs)
        new={}
        for Q,yy in cands.items():
            _,zz,o=block(yy,Q,cm,p)
            if o==obsm: new[Q]=zz
        assert len(new)<len(cands)
        cands=new
    return stages,acts,hist,cands
def constraints_ok(Q,hist,mod):
    l,h,e,f=Q; R=[r for r,_ in hist]; W=[w for _,w in hist]
    A=lambda i:(R[i+1][0]-R[i][0]-W[i][0]-l*(R[i][1]+W[i][1]))
    B=lambda i:(R[i+1][1]-R[i][1]-W[i][1]-h*R[i+1][0])
    for i in range(len(R)-2):
        if (A(i+1)-B(i))%mod or (B(i+1)-A(i)-B(i)-e*R[i+1][0]-f*R[i+1][1])%mod: return False
    return True
def lift(hist,k):
    sols=[Q for Q in product(range(3),repeat=4) if constraints_ok(Q,hist,3)]
    for j in range(1,k):
        sols=[tuple(Q[i]+3**j*y[i] for i in range(4)) for Q in sols for y in product(range(3),repeat=4) if constraints_ok(tuple(Q[i]+3**j*y[i] for i in range(4)),hist,3**(j+1))]
    return sols
def digits(n,m,big=True):
    d=[(n//m**i)%m for i in range(4)]; return tuple(d[::-1]) if big else tuple(d)
# CB-462 mod 3 exhaustive
h3=Counter(); mx=0
for P in product(range(3),repeat=4):
    for x in product(range(3),repeat=4):
        s,a,_,c=identify(P,x,3); assert list(c)==[P]; h3[s]+=1
print("CB462 mod3 stage histogram",dict(sorted(h3.items())))
s,a,_,_=identify((0,2,0,0),(1,1,1,2),3); print("CB462 example stages",s,"actions",a)
for big in (True,False):
    h9=Counter(); bad=0
    for i in range(81):
        P=digits(79*i%6561,9,big); x=digits(137*i%6561,9,big); s,a,_,c=identify(P,x,9); bad+= list(c)!=[P]; h9[s]+=1
    print("CB462 mod9 sample (big-endian digits)" if big else "CB462 mod9 sample (little-endian digits)",dict(sorted(h9.items())),"failures",bad)
s,a,_,_=identify((0,0,0,0),(0,0,0,0),9); print("CB462 zero law/state m=9 actions",a)
# CB-463: mod-3 candidate simulation, full-depth lifting
for k in (2,3,4,5):
    m=3**k
    for big in (True,False):
        hk=Counter(); bad=0
        for i in range(243):
            P=digits(79*i%m**4,m,big); x=digits(137*i%m**4,m,big)
            s,a,hist,c=identify(P,x,m,cand_mod=3); hk[s]+=1
            sols=lift(hist,k)
            ok= sols==[P] and inv(hist[0][0],hist[1][0],P,m)==x
            bad+= not ok
            assert s<=4
        print(f"CB463 m={m} {'big' if big else 'little'}-endian sample 243: blocks {dict(sorted(hk.items()))}, failures(unique law+state at full depth) {bad}")
