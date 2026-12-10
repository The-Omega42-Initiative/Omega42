"""CB-204 continuation: exact selector-level variational model, not dynamics."""
from itertools import product
from collections import Counter


def need(ok, msg):
    if not ok:
        raise RuntimeError(msg)


def units(m):
    return tuple(range(1,m,3))


def partner(z,m):
    return pow(256*z,-1,m)


def leading(z,m):
    t=(16*z-1)%m
    if not t: return 1
    while t%3==0: t//=3
    return 1 if t%3==1 else -1


def energy(f,b,m,J,lam):
    return -J*sum(f[z]!=f[partner(z,m)] for z in f)+lam*sum(f[z]!=b[z] for z in f)


def solve(b,m,J,lam):
    need(J>0 and lam>0,'positive coefficients required')
    f=dict(b); count=1; E=0; unsatisfied=0
    for z in units(m):
        p=partner(z,m)
        if z>=p: continue
        if b[z]!=b[p]: E-=2*J; continue
        unsatisfied+=1
        if lam<2*J:
            f[z]=-b[z]; E+=lam-2*J; count*=2
        elif lam==2*J: count*=3
    return E,count,f,unsatisfied


def selftest():
    comparisons=0; enumerated=0
    for m in (9,27):
        low=m//3; U=units(m)
        for bits in product((-1,1),repeat=len(units(low))):
            old=dict(zip(units(low),bits)); b={z:old[z%low] for z in U}
            a=sum(old[z]!=old[partner(z,low)] for z in old)
            for J,lam in ((1,1),(1,2),(1,3),(2,3),(2,4),(2,5)):
                scores=Counter()
                for new in product((-1,1),repeat=len(U)):
                    scores[energy(dict(zip(U,new)),b,m,J,lam)]+=1
                    enumerated+=1
                E,c,f,M=solve(b,m,J,lam)
                need(E==min(scores) and c==scores[E] and energy(f,b,m,J,lam)==E,'brute optimum')
                need(M==(len(U)-1-3*a)//2,'unsatisfied pair formula')
                comparisons+=1
    for k in range(2,9):
        m=3**k; low=m//3; U=units(m); q=len(U)
        b={z:leading(z%low,low) for z in U}; target={z:leading(z,m) for z in U}
        for lam,expected_count in ((1,2),(2,3),(3,1)):
            E,c,f,M=solve(b,m,1,lam)
            need(M==1 and c==expected_count and energy(f,b,m,1,lam)==E,'maximal parent')
            a=sum(f[z]!=f[partner(z,m)] for z in U)
            need(a==(q-1 if lam<2 else q-3),'face optimum')
            need(sum(f[z]!=b[z] for z in U)==(1 if lam<2 else 0),'minimal edit')
            need((energy(target,b,m,1,lam)==E)==(lam<=2),'leading selector optimum')
        print('depth',k,'classes',q,'max negative',q-1,'strict pullback',q-3,'minimizers below/at/above',2,3,1)
    print('SELECTOR ENERGY PASS',comparisons,'brute optima;',enumerated,'assignments; depths 2-8')


if __name__=='__main__':
    selftest()
