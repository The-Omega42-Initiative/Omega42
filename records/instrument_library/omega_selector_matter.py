"""Exact selector-matter coupling; static effective model, not physical gravity."""
from itertools import product, combinations
from collections import Counter
from random import Random


def need(ok, msg):
    if not ok: raise RuntimeError(msg)


def pair_energy(f,b,n,J,lam,g,h):
    return -(2*J+g*sum(n))*(f[0]!=f[1])+sum((lam-h*ni)*(fi!=bi) for fi,bi,ni in zip(f,b,n))


def pair_min(b,n,J,lam,g,h):
    if not (J>0 and lam>0 and g>=0 and 0<=h<lam): raise ValueError('parameters')
    if b[0]!=b[1]: return -(2*J+g*sum(n)),1,b
    c=[lam-h*ni for ni in n]; R=2*J+g*sum(n)
    candidates=[(0,b),(c[0]-R,(-b[0],b[1])),(c[1]-R,(b[0],-b[1]))]
    E=min(v for v,_ in candidates); winners=[f for v,f in candidates if v==E]
    return E,len(winners),winners[0]


def interaction(J,lam,g,h):
    d=lam-2*J
    pos=lambda x:max(0,x)
    return -pos(2*g+h-d)+2*pos(g+h-d)-pos(-d)


def solve(m,b,n,J,lam,g,h):
    f=dict(b); total=0; count=1
    for z in b:
        p=pow(256*z,-1,m)
        if z>=p: continue
        E,c,w=pair_min((b[z],b[p]),(n[z],n[p]),J,lam,g,h)
        total+=E;count*=c;f[z],f[p]=w
    return total,count,f


def energy(m,f,b,n,J,lam,g,h):
    return sum(pair_energy((f[z],f[p]),(b[z],b[p]),(n[z],n[p]),J,lam,g,h)
               for z in b for p in [pow(256*z,-1,m)] if z<p)+sum((lam-h*n[z])*(f[z]!=b[z]) for z in b if pow(256*z,-1,m)==z)


def main():
    cases=0; signs=Counter()
    for J in range(1,4):
        for lam in range(1,11):
            for g in range(5):
                for h in range(lam):
                    for b,n in product(product((-1,1),repeat=2),product((0,1),repeat=2)):
                        vals=[pair_energy(f,b,n,J,lam,g,h) for f in product((-1,1),repeat=2)]
                        E,c,w=pair_min(b,n,J,lam,g,h)
                        need((E,c)==(min(vals),vals.count(min(vals))) and pair_energy(w,b,n,J,lam,g,h)==E,'pair optimum')
                        cases+=1
                    es=[pair_min((1,1),n,J,lam,g,h)[0] for n in product((0,1),repeat=2)]
                    v=es[3]-es[1]-es[2]+es[0]
                    need(v==interaction(J,lam,g,h),'interaction formula')
                    signs[(v>0)-(v<0)]+=1
    print('pair cases',cases,'parameter interaction signs',dict(sorted(signs.items())))
    rng=Random(42); assignments=0
    for m in (9,27):
        U=tuple(range(1,m,3))
        for _ in range(24):
            b={z:rng.choice((-1,1)) for z in U};n={z:rng.randrange(2) for z in U}
            J=rng.randrange(1,4);lam=rng.randrange(1,8);g=rng.randrange(4);h=rng.randrange(lam)
            vals=[energy(m,dict(zip(U,f)),b,n,J,lam,g,h) for f in product((-1,1),repeat=len(U))]
            E,c,f=solve(m,b,n,J,lam,g,h)
            need((E,c)==(min(vals),vals.count(min(vals))) and energy(m,f,b,n,J,lam,g,h)==E,'global optimum')
            assignments+=len(vals)
    print('full selector cases',48,'assignments',assignments)
    m=27;U=tuple(range(1,m,3));fixed=pow(16,-1,m);b=dict.fromkeys(U,1)
    for name,pars,expected in [('face only',(1,5,2,0),-1),('edit only',(1,4,0,3),1),('mixed',(1,4,2,1),-1),('uncoupled',(1,4,0,0),0)]:
        es=[pair_min((1,1),n,*pars)[0] for n in product((0,1),repeat=2)]
        v=interaction(*pars);need(v==expected,'example')
        loc={True:[],False:[]}
        for a,c in combinations((z for z in U if z!=fixed),2):
            n={z:int(z in (a,c)) for z in U}
            loc[c==pow(256*a,-1,m)].append(solve(m,b,n,*pars)[0])
        need(len(loc[True])==4 and len(loc[False])==24 and set(loc[True])=={es[3]+3*es[0]} and set(loc[False])=={es[1]+es[2]+2*es[0]},'placement')
        print(name,'E00 E01 E10 E11',es,'interaction',v,'paired/separated',min(loc[True]),min(loc[False]))
    # Face-only reward cannot distinguish the two single-edit orientations.
    need(pair_min((1,1),(1,1),1,5,2,0)[1]==2,'face-only degeneracy')
    need(pair_min((1,1),(1,0),1,4,0,3)==(-1,1,(-1,1)),'asymmetric edit selection')
    need(pair_min((1,1),(1,1),1,4,0,3)[1]==2,'symmetric matter degeneracy')
    print('SELECTOR MATTER PASS')


if __name__=='__main__':
    main()
