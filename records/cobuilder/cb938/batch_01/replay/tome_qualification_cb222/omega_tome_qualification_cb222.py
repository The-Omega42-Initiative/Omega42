"""CB-222: new deterministic known-answer fixtures for v0.4/v0.5.
Not a blinded LLM comparison or public TOME qualification.
"""
from fractions import Fraction as F
from pathlib import Path
from importlib.util import spec_from_file_location, module_from_spec
import hashlib
import random


def need(ok, why):
    if not ok: raise RuntimeError(why)


def load(name, expected):
    path = Path(__file__).with_name(name+'.py')
    need(hashlib.sha256(path.read_bytes()).hexdigest()==expected, 'source pin')
    spec=spec_from_file_location(name,path); m=module_from_spec(spec); spec.loader.exec_module(m)
    return m


def main():
    source='557570b9882f6e6a84f725d35ee622e6d42911ff92209116900b53126405f986'
    solver=load('omega_ard_v04',source)
    checker=load('omega_ard_v05','b19895afcdf0332455c574680f91164b78c6da094f567fb87b37b7feccb78d5b')
    rng=random.Random(222); gc=cc=neg=0
    def certify(q,w):
        raw=checker.canonical(dict(version='ARD-CERT-1',request=q,witness=w))
        need(checker.verify(raw,checker.pin(q))['status']=='MATHEMATICAL_PASS','checker')
    def reject(q,w):
        nonlocal neg
        try: certify(q,w)
        except ValueError: neg+=1
        else: raise RuntimeError('invalid witness accepted')
    # Manufacture exact potential witnesses first; derive inputs by conservation.
    for n in range(2,17):
        for j in range(3):
            t=[F(0)]+[F(rng.randint(-9,9),rng.randint(1,7)) for _ in range(n-1)]
            pairs=[(i,rng.randrange(i)) for i in range(1,n)]
            pairs += [(a,b) for a in range(n) for b in range(a) if (a,b) not in pairs][:j*n//2]
            pairs=pairs[:32]; rng.shuffle(pairs)
            edges=[(a,b,F(rng.randint(1,9),rng.randint(1,9))) for a,b in pairs]
            expected=[(t[a]-t[b])/r for a,b,r in edges]; p=[F(0)]*n
            for (a,b,r),f in zip(edges,expected): p[a]+=f;p[b]-=f
            for orientation in (1,-1):
                es=edges if orientation==1 else [(b,a,r) for a,b,r in edges]
                fs=solver.network(n,es,p)
                need(fs==[orientation*f for f in expected],'known answer')
                q=dict(operation='GRID.DC',model='lossless-dc-positive-reactance-v1',source=source,input=dict(n=n,edges=[[a,b,str(r)] for a,b,r in es],p=list(map(str,p)),unit='pu'))
                w=dict(flow=list(map(str,fs)),potential=list(map(str,t)))
                certify(q,w); gc+=1
                bad=dict(w,flow=[str(fs[0]+1),*w['flow'][1:]])
                reject(q,bad)
    # Manufacture rational roots before constructing the inputs. g=c^2 here
    # is an abstract test scale, not a physically realistic laboratory field.
    for z in (F(0),F(1,10**18),F(1,10**40),F(1,1000),F(1,137)):
        x=z+z*z/2
        for d in (20,50,100):
            for unit,h in (('m',x),('cm',100*x)):
                g=F(299792458**2)
                l,u=solver.clock(g,h,unit,d)
                need(l<=z<=u and u-l<=F(1,10**d),'known root')
                q=dict(operation='CLOCK.SHIFT',model='static-sqrt-clock-v1',source=source,input=dict(g=str(g),h=str(h),unit=unit,digits=d))
                w=dict(interval=list(map(str,(l,u))))
                certify(q,w);cc+=1
                reject(q,dict(interval=['1','1']))
    print(f'CB222 KNOWN ANSWER PASS {gc} networks; {cc} clock roots; {neg} corrupted witnesses')


if __name__=='__main__': main()
