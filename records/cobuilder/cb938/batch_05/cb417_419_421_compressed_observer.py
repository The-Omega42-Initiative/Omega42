# Independent check of CB-417/419/421: binary observer bit_t(s) = [first coordinate of A^t s is a power of 3 below 3^k].
import sys
def v3(x,k):
    if x==0: return k
    v=0
    while x%3==0: x//=3; v+=1
    return v
def census(k, start_frac=None, start=None):
    q=3**k; N=q*q; P=8*3**(k-1)
    targets=[3**j for j in range(k)]
    label=[0]*N; members={0:set(range(N))}; nxt=1
    # Ainv^t as matrix (a b; c d); A^{-1}=[[-1,1],[1,0]]
    a,b,c,d=1,0,0,1
    if start is None: start=P//2
    vmax={}; last=-1
    for t in range(P):
        # preimages of (v,w): s = Ainv^t (v,w)
        touched={}
        for v in targets:
            x=a*v%q; y=c*v%q
            for w in range(q):
                sid=x*q+y; g=label[sid]
                if len(members[g])>1: touched.setdefault(g,[]).append(sid)
                x=(x+b)%q; y=(y+d)%q
        for g,h in touched.items():
            if len(h)<len(members[g]):
                hs=set(h)
                if t>=start:
                    rest=members[g]-hs
                    for s1 in hs:
                        x1,y1=divmod(s1,q)
                        for s2 in rest:
                            x2,y2=divmod(s2,q)
                            vv=min(v3((x1-x2)%q,k),v3((y1-y2)%q,k))
                            if vmax.get(vv,(-1,))[0]<t: vmax[vv]=(t,((x1,y1),(x2,y2)))
                members[g]-=hs; members[nxt]=hs
                for s in hs: label[s]=nxt
                nxt+=1; last=t
        # Ainv^(t+1) = Ainv * Ainv^t ; Ainv=[[-1,1],[1,0]]
        a,b,c,d=(-a+c)%q,(-b+d)%q,a,b
    return nxt, last, vmax
def bits(s,k,T):
    q=3**k; tg=set(3**j for j in range(k)); x,y=s; out=[]
    for t in range(T):
        out.append(x in tg); x,y=y,(x+y)%q
    return out
def gapinfo(s1,s2,k):
    P=8*3**(k-1); b1=bits(s1,k,P); b2=bits(s2,k,P)
    D=[t for t in range(P) if b1[t]!=b2[t]]
    gaps=[(D[(i+1)%len(D)]-D[i])%P or P for i in range(len(D))]
    return len(D), max(gaps)
ks=[int(x) for x in sys.argv[1:]] or [3,4,5]
for k in ks:
    P=8*3**(k-1); start=900 if k==6 else P//2
    groups,last,vmax=census(k,start=start)
    print(f"k={k} groups={groups} N={9**k} last_first_diff={last} L={last+1} 2P/3-6={2*P//3-6}")
    print("  vmax first-diff by valuation:",{v:vmax[v][0] for v in sorted(vmax)})
    if k==6:
        for v in sorted(vmax):
            s1,s2=vmax[v][1]; print("  v",v,"witness",s1,s2,"|D|,maxgap",gapinfo(s1,s2,k))
        for pr in [((641,401),(560,563)),((0,1),(0,28))]: print("  example",pr,gapinfo(*pr,k))
# witness family CB-417
for k in range(3,13):
    h=3**(k-1); q=3*h; P=8*h; a=(h+3)//2; s=(a,a+1); s2=(a,a+1+h)
    b1=bits(s,k,P); b2=bits(s2,k,P)
    first=next(t for t in range(P) if b1[t]!=b2[t])
    ones1=[t for t in range(P) if b1[t] and bits.__name__ and True]
    print(f"witness k={k} first_diff={first} 2P/3-7={2*P//3-7} hits_s_of_1={[t for t in range(P) if b1[t]][:4] if k<4 else 'see'}")
