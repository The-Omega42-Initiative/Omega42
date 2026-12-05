"""Proposed ΩQI certificate; standard library, mod 9, no canonical changes."""
from collections import Counter
from math import log2
W = tuple((a,b) for a in range(9) for b in range(9))
def step(x):
    a,b=x
    return b,(a+b)%9
def history(q,x,n=24):
    if not 1<=n<=24: raise ValueError("history length must be 1..24")
    h=[]
    for _ in range(n):
        h.append(q(*x))
        x=step(x)
    return tuple(h)
def fibre(q,h):
    return tuple(x for x in W if history(q,x,len(h))==tuple(h))
def profile(q):
    hs=[history(q,x) for x in W]
    counts=[len({h[:n] for h in hs}) for n in range(1,25)]
    return {"counts":counts,"stabilization":counts.index(counts[-1])+1,"final_classes":counts[-1]}
def gain(q,n):
    sizes=Counter(history(q,x,n) for x in W)
    return -sum((s/81)*log2(s/81) for s in sizes.values())
def norm(a,b): return (a*a+a*b-b*b)%9
READOUTS={"coordinate":lambda a,b:a,"sum":lambda a,b:(a+b)%9,"constant":lambda a,b:0,"norm":norm,"squared_norm":lambda a,b:norm(a,b)**2%9,"seven":lambda a,b:a%7}
def check(ok):
    if not ok: raise RuntimeError("certificate failed")
def main():
    expected={"coordinate":(2,81),"sum":(2,81),"constant":(1,1),"norm":(1,7),"squared_norm":(1,4),"seven":(6,81)}
    for name,q in READOUTS.items():
        p=profile(q)
        check((p["stabilization"],p["final_classes"])==expected[name])
        print(name,p)
    check(profile(READOUTS["seven"])["counts"][:6]==[7,49,73,77,80,81])
    census=Counter(profile(lambda a,b:(u*a+v*b)%9)["final_classes"] for u,v in W)
    check(census=={81:72,9:8,1:1})
    print("linear census",census)
if __name__=="__main__": main()
