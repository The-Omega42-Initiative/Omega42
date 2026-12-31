from collections import Counter
def A(x,q): return (x[1]%q,(x[0]+x[1])%q)
def matpow(M,e,mod=None):
    R=[[1,0],[0,1]]
    while e:
        if e&1: R=[[sum(R[i][k]*M[k][j] for k in range(2)) for j in range(2)] for i in range(2)]
        M=[[sum(M[i][k]*M[k][j] for k in range(2)) for j in range(2)] for i in range(2)];e>>=1
        if mod: R=[[v%mod for v in r] for r in R];M=[[v%mod for v in r] for r in M]
    return R
AM=[[0,1],[1,1]]
# NATURE
tot=0;fail=0
for k in range(1,5):
    q=3**k
    for a in range(q):
        for b in range(q):
            for j in range(1,k+1):
                p=3**j;tot+=1;fail+= A((a%p,b%p),p)!=tuple(v%p for v in A((a,b),q))
print("NATURE projection checks",tot,"failures",fail)
q=9
for d in range(9):
    seen=set();lens=[]
    for a in range(q):
        for b in range(q):
            if (a,b) in seen: continue
            x=(a,b);n=0
            while True:
                seen.add(x);x=(x[1],(x[0]+d*x[1])%q);n+=1
                if x==(a,b): break
            lens.append(n)
    print("NATURE A_d d",d,"orbit lengths",sorted(lens))
# II
tot=fail=0
for k in (1,2,3):
    q=3**k;Q=9*q
    for X0 in range(Q):
        for X1 in range(Q):
            tot+=1;a,i=X0%q,X0//q;b,j=X1%q,X1//q;c=(a+b)//q
            Y=A((X0,X1),Q);exp=((b, (a+b)%q),(j,(i+j+c)%9))
            got=((Y[0]%q,Y[1]%q),(Y[0]//q,Y[1]//q));fail+=got!=exp
print("II fibre checks",tot,"failures",fail)
def order(M,mod):
    R=[[x%mod for x in r] for r in M];n=1
    while R!=[[1,0],[0,1]]: R=[[sum(R[i][k]*M[k][j] for k in range(2))%mod for j in range(2)] for i in range(2)];n+=1
    return n
print("II A^24 mod 81 identity?",matpow(AM,24,81)==[[1,0],[0,1]],"order mod 81",order(AM,81))
# III
print("III A^8",matpow(AM,8),"B1",[[ (v-(i==j))//3 for j,v in enumerate(r)] for i,r in enumerate(matpow(AM,8))])
tot=fail=0
for k in (1,2,3,4):
    q=3**k;P=8*3**(k-1);M=matpow(AM,P);B=[[(M[i][j]-(i==j))//q for j in range(2)] for i in range(2)]
    if k==2: print("III q=9 M mod 81",[[v%81 for v in r] for r in M])
    print("III k",k,"B_k mod 3",[[v%3 for v in r] for r in B])
    MQ=[[v%(9*q) for v in r] for r in M];hist=Counter()
    for x0 in range(q):
        for x1 in range(q):
            Mx=(M[0][0]*x0+M[0][1]*x1,M[1][0]*x0+M[1][1]*x1);t=((Mx[0]-x0)//q,(Mx[1]-x1)//q);hist[(t[0]%3,t[1]%3)]+=1
            for z0 in range(9):
                for z1 in range(9):
                    tot+=1;X=(x0+q*z0,x1+q*z1);Y=((MQ[0][0]*X[0]+MQ[0][1]*X[1])%(9*q),(MQ[1][0]*X[0]+MQ[1][1]*X[1])%(9*q))
                    zp=((M[0][0]*z0+M[0][1]*z1+t[0])%9,(M[1][0]*z0+M[1][1]*z1+t[1])%9)
                    fail+=Y!=((x0+q*zp[0]),(x1+q*zp[1]))
    print("III k",k,"translation histogram mod 3 values",sorted(set(hist.values())),"q^2/9",q*q/9)
    if k<=2:
        x=(1,0);Mx=(M[0][0],M[1][0]);t=((Mx[0]-1)//q,(Mx[1])//q);seen=set();cyc=[]
        for z in [(a,b) for a in range(9) for b in range(9)]:
            if z in seen: continue
            n=0;w=z
            while True:
                seen.add(w);w=((M[0][0]*w[0]+M[0][1]*w[1]+t[0])%9,(M[1][0]*w[0]+M[1][1]*w[1]+t[1])%9);n+=1
                if w==z: break
            cyc.append(n)
        print("III k",k,"return cycles on fibre of (1,0)",Counter(cyc))
print("III affine return checks",tot,"failures",fail)
# IV histories
def histories(q,ap,L):
    Q=q*q;res=[];hs=[()]*0
    states=[(X0,X1) for X0 in range(Q) for X1 in range(Q)]
    cur={s:() for s in states};traj={s:s for s in states}
    for l in range(L):
        for s in states:
            Y=traj[s];a,i=Y[0]%q,Y[0]//q;b,j=Y[1]%q,Y[1]//q
            o=(i,j) if ap=="fine" else ((a+i)%q,(b+j)%q) if ap=="mixed" else (a,b)
            cur[s]=cur[s]+(o,);traj[s]=A(Y,Q)
        res.append(len(set(cur.values())))
    return res
print("IV q3 fine",histories(3,"fine",5),"mixed",histories(3,"mixed",5),"coarse",histories(3,"coarse",3))
print("IV q9 fine to 11",histories(9,"fine",11))
print("IV q9 mixed to 8",histories(9,"mixed",8))
print("IV q27 fine to 8",histories(27,"fine",8))
# V carry codes
for k in (1,2,3,4):
    q=3**k;P=8*q//3;codes={}
    for a in range(q):
        for b in range(q):
            x=(a,b);c=[]
            for _ in range(P): c.append((x[0]+x[1])//q);x=A(x,q)
            codes[(a,b)]=c
    full=len(set(tuple(c) for c in codes.values()))
    L=next(L for L in range(1,P+1) if len(set(tuple(c[:L]) for c in codes.values()))==q*q)
    print("V q",q,"distinct full codes",full,"first injective prefix",L,"evaluations",q*q*P)
# VI
for q in (3,9,27):
    n=clean=corr=bad=0
    for x0 in range(q):
        for x1 in range(q):
            for d in range(q):
                for e in range(q):
                    n+=1;y=A((x0,x1),q);out=(y,e,d);back=((y[1]-y[0])%q,y[0])
                    bad+=(back,out[2],out[1])!=((x0,x1),d,e)
                    if e==0: clean+=1;corr+= d!=0
    print("VI q",q,"cases",n,"inverse failures",bad,"clean",clean,"corrected nonzero",corr)
# VII
for q in (3,9,27,81):
    cs=ls=qs=0
    for s0 in range(q):
        for s1 in range(q):
            for s2 in range(q):
                s3=(3*s2-3*s1+s0)%q;cs+=s3==s2;ls+=s3==(2*s2-s1)%q;qs+=s3==(3*s2-3*s1+s0)%q
    print("VII q",q,"histories",q**3,"constant",cs,"linear",ls,"quadratic",qs)
# VIII
def val(x,q):
    x%=q;v=0
    if x==0: return round(__import__('math').log(q,3))
    while x%3==0: x//=3;v+=1
    return v
tot=mism=0
for q in (3,9,27):
    for a in range(q):
        for b in range(q):
            c=(a+b)%q;d=(b+c)%q;s=min(val(a,q),val(b,q));cnt=0
            for u in range(q):
                for v in range(q):
                    tot+=1;cnt+= (u*a+v*b-c)%q==0 and (u*b+v*c-d)%q==0
            mism+=cnt!=9**s
print("VIII combinations",tot,"fibre mismatches vs g^2",mism)
q=81;cen=Counter(9**min(val(a,q),val(b,q)) for a in range(q) for b in range(q));print("VIII q81 seed census {fibre: seeds}",dict(sorted(cen.items())))
q=9;u,v=1+q,1;print("VIII rival u=1+q at q: readings equal mod q",(u*1+v*0)%q==1,"; distinguished mod 3q",(u*1)%(3*q)!=1)
# IX
seeds=pairs=coll=0
for k in (1,2,3,4):
    q=3**k
    for a in range(q):
        for b in range(q):
            seeds+=1;ends=set()
            for u in (-1,0,1):
                for v in (-1,0,1):
                    x=A((a,b),q);x=((x[0]+u)%q,x[1]);x=A(x,q);x=((x[0]+v)%q,x[1]);ends.add(x);pairs+=1
            coll+=len(ends)!=9
    reach={(0,0)}
    for j in range(k):
        s=3**(k-1-j);new=set()
        for x in reach:
            for u in (-1,0,1):
                for v in (-1,0,1):
                    y=A(x,q);y=((y[0]+u*s)%q,y[1]);y=A(y,q);y=((y[0]+v*s)%q,y[1]);new.add(y)
        reach=new
    print("IX q",q,"reachable from zero with",2*k,"scaled steps",len(reach))
print("IX seeds",seeds,"action pairs",pairs,"seeds with collisions",coll)
