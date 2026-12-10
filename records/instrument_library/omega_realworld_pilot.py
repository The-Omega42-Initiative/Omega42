"""TOME-assisted application pilot; typed encoding is manual, no AI certification."""
from pathlib import Path
from importlib.util import spec_from_file_location, module_from_spec
from fractions import Fraction
import argparse


def need(ok, msg):
    if not ok: raise RuntimeError(msg)


def load(path):
    spec=spec_from_file_location('qualification',path)
    module=module_from_spec(spec);spec.loader.exec_module(module)
    return module.Engine


def shift(q,d): return tuple((x+d)%q for x in range(q))


def connect(value, source, target, adapters=None):
    """Minimal exact unit contract: explicit named conversion only, not a unit library."""
    if type(value) not in (int,Fraction): raise ValueError('exact value required')
    units={'N*s':'impulse','lbf*s':'impulse','N':'force','s':'time'}
    if source not in units or target not in units: raise ValueError('unknown unit')
    if units[source]!=units[target]: raise ValueError('dimension mismatch')
    if source==target:return Fraction(value)
    if adapters is None or (source,target) not in adapters: raise ValueError('explicit conversion required')
    factor=adapters[source,target]
    if type(factor) is not Fraction or factor<=0:raise ValueError('invalid conversion factor')
    return value*factor


def reject(fn):
    try:fn()
    except ValueError:return
    raise RuntimeError('expected rejection')


def main(engine):
    E=engine()
    # 30-minute bins, date fixed; Cape Town, New Delhi, Tokyo (UTC+2,+5.5,+9).
    edges=[(0,1,shift(48,7)),(1,2,shift(48,7)),(2,0,shift(48,-14))]
    r=E.run(3,48,edges,(0,1,2))
    need(r['status']=='EXACT' and r['count']==48,'clock closure')
    rows=r['boundary'][0][1]
    feasible=[x for x in rows if all(18<=v<=32 for v in x)]
    direct=[(c,c+7,c+14) for c in range(18,33) if c+14<=32]
    need(feasible==direct and len(feasible)==1,'one hour meeting')
    # 09:00 Cape Town -> 12:30 Delhi -> 16:00 Tokyo, ending at 17:00.
    need(feasible==[(18,25,32)],'meeting')
    bad=edges[:2]+[(2,0,shift(48,-13))]
    need(E.run(3,48,bad)['count']==0,'clock mismatch')
    print('CLOCK PASS',r['count'],'assignments; feasible 1-hour starts',feasible,'bad loop 0')
    # GS1 Kenya documented example payload; checksum validation is not product authentication.
    gtin='6291041500213'
    def checksum(s):
        edges=[(i,(i+1)%len(s),shift(10,int(d)*(1 if i%2==0 else 3))) for i,d in enumerate(s)]
        a=E.run(len(s),10,edges)
        need(a['status']=='EXACT','checksum budget')
        return a['count']!=0
    def direct_gtin(s):return sum(int(d)*(1 if i%2==0 else 3) for i,d in enumerate(s))%10==0
    need(checksum(gtin) and direct_gtin(gtin),'valid example')
    mutations=0
    for i,d in enumerate(gtin):
        for c in '0123456789':
            if c==d:continue
            v=gtin[:i]+c+gtin[i+1:]
            need(not checksum(v) and not direct_gtin(v),'single substitution');mutations+=1
    missed=[]
    for i in range(12):
        if gtin[i]==gtin[i+1]:continue
        v=gtin[:i]+gtin[i+1]+gtin[i]+gtin[i+2:]
        need(checksum(v)==direct_gtin(v),'swap comparison')
        if checksum(v):missed.append(i)
    need(missed==[7],'known transposition blind spot')
    print('GTIN PASS',mutations,'single-digit errors rejected; undetected adjacent swap indices',missed)
    # NASA interface failure class: values illustrative, not mission telemetry.
    reject(lambda:connect(1,'lbf*s','N*s'))
    reject(lambda:connect(1,None,'N*s'))
    reject(lambda:connect(1,'N','N*s'))
    reject(lambda:connect(1,'lbf*s','N*s',{('lbf*s','N*s'):Fraction(-1)}))
    need(connect(1,'N*s','N*s')==1,'unit identity')
    # Demonstrate explicit conversion using an illustrative rational approximation (not flight-grade).
    need(connect(1,'lbf*s','N*s',{('lbf*s','N*s'):Fraction(445,100)})==Fraction(89,20),'adapter')
    print('UNIT PASS 4 rejection controls; identity and explicit approximate adapter')
    # Native unification constraint: source closure vs antipodal blind quotient.
    A=tuple(b*9+(a+b)%9 for a in range(9) for b in range(9))
    def closure(p,n):return E.run(n,len(p),[(i,(i+1)%n,p) for i in range(n)])['count']
    reps=sorted({min((a,b),((-a)%9,(-b)%9)) for a in range(9) for b in range(9)})
    index={x:i for i,x in enumerate(reps)}
    Q=tuple(index[min((b,(a+b)%9),((-b)%9,(-a-b)%9))] for a,b in reps)
    need((closure(A,12),closure(Q,12),closure(A,24))==(1,41,81),'orientation obstruction')
    print('UNIFICATION PASS source12=1 quotient12=41 source24=81; no physical identification')
    need(engine(1).run(3,48,edges)['status']=='UNRESOLVED_BUDGET','budget fail closed')
    print('REALWORLD PILOT PASS 4 cases; budget control')


if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('--engine',type=Path,default=Path(__file__).resolve().parents[2]/'cobuilder'/'omega_tome_qualification.py');a=p.parse_args()
    main(load(a.engine))
