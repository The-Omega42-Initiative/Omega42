# Independent derivation of CB-300's limiting digital-root populations from the twin quotient.
# CB-302 (Claude). python3 claude_limits_cb302.py -> balanced 514/2187, star 1462/6561
# K_{m,n}: quotient state (Xp, X, Yp, Y) in F9^4; X' = Xp + (1+Y) X, Y' = Yp + (1+X) Y.
# Each A-cell's pair (p, x) moves by M(Y) = [[0,1],[1,1+Y]]; B-cells by M(X). For large classes almost every
# state has some internal vector not fixed by the return matrix, so period = L_q * lcm(ord R_A, ord R_B) (balanced),
# or L_q * ord R_B (star K_{1,n}: the single A cell equals its class sum).
from fractions import Fraction
from math import lcm
E=[(a,b) for a in range(3) for b in range(3)]; code={e:i for i,e in enumerate(E)}
def mulc(x,y): a,b=E[x];c,d=E[y]; return code[((a*c+b*d)%3,(a*d+b*c+b*d)%3)]
def addc(x,y): a,b=E[x];c,d=E[y]; return code[((a+c)%3,(b+d)%3)]
ONE=code[(1,0)]; ZERO=code[(0,0)]
def mm(A,B):  # 2x2 over F9
    return [[addc(mulc(A[i][0],B[0][j]),mulc(A[i][1],B[1][j])) for j in range(2)] for i in range(2)]
I=[[ONE,ZERO],[ZERO,ONE]]
def order(R):
    P=R;n=1
    while P!=I: P=mm(P,R);n+=1
    return n
def M(c): return [[ZERO,ONE],[ONE,addc(ONE,c)]]
step=lambda s:(s[1],addc(s[0],mulc(addc(ONE,s[3]),s[1])),s[3],addc(s[2],mulc(addc(ONE,s[1]),s[3])))
states=[(a,b,c,d) for a in range(9) for b in range(9) for c in range(9) for d in range(9)]
bal={}; star={}; seen=set()
for s0 in states:
    if s0 in seen: continue
    orb=[];s=s0
    while True:
        orb.append(s); seen.add(s); s=step(s)
        if s==s0: break
    L=len(orb); RA=I; RB=I
    for s in orb:  # matrices act on column (p,x): new = M * old; accumulate left
        RA=mm(M(s[3]),RA); RB=mm(M(s[1]),RB)
    oa,ob=order(RA),order(RB)
    for s in orb: bal[s]=L*lcm(oa,ob); star[s]=L*ob
dr=lambda n:(n-1)%9+1
fb=Fraction(sum(dr(p)==3 for p in bal.values()),6561); fs=Fraction(sum(dr(p)==3 for p in star.values()),6561)
print('balanced limit', fb, float(fb)*100, '   star limit', fs, float(fs)*100)
print('max periods', max(bal.values()), max(star.values()))
print('all digital roots, balanced:', {d:sum(dr(p)==d for p in bal.values()) for d in range(1,10)})
