import itertools
from collections import Counter
# Native Adinkra I: phase-block Clifford pair on native orbits, q=3..243
tot=[0,0,0]
for k in range(1,6):
    q=3**k;seen=set();n=comp=checks=0;ok=True
    for a in range(q):
        for b in range(q):
            if (a,b)==(0,0) or (a,b) in seen: continue
            x=(a,b);L=0
            while True:
                seen.add(x);x=(x[1],(x[0]+x[1])%q);L+=1
                if x==(a,b): break
            assert L%4==0;comp+=L//4;n+=L
            def Q1(p): return (p^1,1)
            def Q2(p): u,v=(p>>1)&1,p&1;return (p^3,(-1)**(u+v))
            for p in range(L):  # operator identities on basis vector e_p
                def ap(op,vec):  # vec: (index,sign)
                    i,s=vec;j,t=op(i);return (j,s*t)
                e=(p,1);ok&=ap(Q1,ap(Q1,e))==e and ap(Q2,ap(Q2,e))==e
                u=ap(Q1,ap(Q2,e));w=ap(Q2,ap(Q1,e));ok&= u[0]==w[0] and u[1]==-w[1]
                checks+=3
    print("ADINKRA I q",q,"vertices",n,"blocks",comp,"checks",checks,"identities",ok)
    tot[0]+=n;tot[1]+=comp;tot[2]+=checks
print("ADINKRA I totals vertices, squares, checks",tot)
# Native Adinkra V: F27 = F3[g]/(g^3-g+1)
def fmul(x,y):
    r=[0]*5
    for i in range(3):
        for j in range(3): r[i+j]+=x[i]*y[j]
    for d in (4,3):  # g^3 = g - 1
        c=r[d];r[d]=0;r[d-3]-=c;r[d-2]+=c
    return tuple(v%3 for v in r[:3])
g=(0,1,0);pw=[(1,0,0)]
for _ in range(25): pw.append(fmul(pw[-1],g))
log={x:i for i,x in enumerate(pw)};assert len(log)==26
F=[tuple(t) for t in itertools.product(range(3),repeat=3)]
add=lambda x,y:tuple((a+b)%3 for a,b in zip(x,y));neg=lambda x:tuple((-a)%3 for a in x)
E=[(a,b) for a in F for b in F if a!=b];gr=lambda e:(-1)**log[add(e[1],neg(e[0]))]
rev=sum(gr((b,a))==-gr((a,b)) for a,b in E);aff=0
for u in F:
    if u==(0,0,0): continue
    chi=(-1)**log[u]
    for v in F:
        for a,b in E:
            ua,ub=add(fmul(u,a),v),add(fmul(u,b),v);aff+= gr((ua,ub))==chi*gr((a,b))
print("ADINKRA V edges",len(E),"reversal flips",rev,"affine covariance passes",aff,"of",702*702,"total checks",rev+aff,"grade counts",Counter(gr(e) for e in E),"-1 = g^",log[neg((1,0,0))])
# Completion: normalization consistency with CB-929 Tri values
from fractions import Fraction as Fr
cg=[1,0,-3,6,-6,3,3,0,0,0,0,3];T=[27,0,-27,27,-27,Fr(27,2),Fr(27,2),0,0,0,0,Fr(27,2)];mult=[1,3,3]+[6]*9
print("COMPLETION c_i*27 == multinomial_i*T_i for all 12 orbits:",all(c*27==m*t for c,m,t in zip(cg,mult,T)),"; 4212 = 12*351:",12*351,"; 864 = 32*27:",32*27)
# Q17: AGL(3,3) and GL3(F3) element orders
def mm(X,Y,n): return tuple(tuple(sum(X[i][k]*Y[k][j] for k in range(n))%3 for j in range(n)) for i in range(n))
I3=tuple(tuple(int(i==j) for j in range(3)) for i in range(3))
def det3(M): return (M[0][0]*(M[1][1]*M[2][2]-M[1][2]*M[2][1])-M[0][1]*(M[1][0]*M[2][2]-M[1][2]*M[2][0])+M[0][2]*(M[1][0]*M[2][1]-M[1][1]*M[2][0]))%3
GL=[M for M in (tuple(tuple(r[i*3:i*3+3]) for i in range(3)) for r in itertools.product(range(3),repeat=9)) if det3(M)]
def order(M,n,I):
    X=M;o=1
    while X!=I: X=mm(X,M,n);o+=1
    return o
og=Counter(order(M,3,I3) for M in GL);print("Q17 |GL3(F3)|",len(GL),"|AGL(3,3)|",27*len(GL),"element orders",dict(sorted(og.items())))
I4=tuple(tuple(int(i==j) for j in range(4)) for i in range(4));oa=Counter()
for M in GL:
    for t in itertools.product(range(3),repeat=3):
        A=tuple(tuple(M[i])+(t[i],) for i in range(3))+((0,0,0,1),);oa[order(A,4,I4)]+=1
print("Q17 AGL(3,3) element orders",dict(sorted(oa.items())),"max 3-power order",max(o for o in oa if o in (1,3,9,27,81)))
M13=next(M for M in GL if order(M,3,I3)==13);cent=sum(1 for X in GL if mm(X,M13,3)==mm(M13,X,3))
print("Q17 centralizer of an order-13 element in GL3(F3)",cent,"; -1 in {1,3,9} mod 13:",12 in {1,3,9})
