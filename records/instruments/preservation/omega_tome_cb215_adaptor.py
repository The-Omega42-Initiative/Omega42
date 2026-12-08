def residues(x):
    if not isinstance(x,(tuple,list)) or len(x)!=2 or any(type(v)!=int or not 0<=v<9 for v in x):
        raise ValueError("expected two residues")
    return tuple(x)
def step(x):
    a,b=residues(x)
    return b,(a+b)%9
def advance(x,n):
    x=residues(x)
    if type(n)!=int: raise ValueError("integer phase")
    for _ in range(n%24): x=step(x)
    return x
def norm2(x):
    a,b=residues(x)
    return (a*a+a*b-b*b)**2%9
def counts(t,s,n):
    if any(type(v)!=int or v<0 for v in (t,s,n)) or n>10000: raise ValueError("nonnegative counts and bounded depth")
    for _ in range(n): t,s=2*t+s,t+s
    return t,s
def fiber(p,observations):
    from itertools import islice
    if not isinstance(p,(tuple,list)) or len(p)!=9 or any(type(v)!=int for v in p): raise ValueError("nine integer channel labels")
    try: observations=tuple(islice(iter(observations),257))
    except TypeError as exc: raise ValueError("observations must be iterable") from exc
    if len(observations)>256: raise ValueError("observation limit")
    if any(not isinstance(o,(tuple,list)) or len(o)!=2 or any(type(v)!=int for v in o) for o in observations): raise ValueError("integer phase and channel")
    return [(a,b) for a in range(9) for b in range(9) if all(p[advance((a,b),t)[0]]==y for t,y in observations)]
OPS={"STATE.STEP":step,"STATE.ADVANCE":advance,"STATE.NORM2":norm2,"PENROSE.COUNTS":counts,"APERTURE.FIBER":fiber}
def dispatch(name,*args):
    if name not in OPS: raise ValueError("unsupported operation")
    return OPS[name](*args)
def selftest():
    if dispatch("STATE.ADVANCE",(2,5),12)!=(7,4): raise RuntimeError("advance")
    if dispatch("STATE.NORM2",(2,5))!=4: raise RuntimeError("norm")
    if dispatch("PENROSE.COUNTS",1,0,3)!=(13,8): raise RuntimeError("counts")
    if dispatch("APERTURE.FIBER",list(range(9)),[(0,2),(1,5)])!=[(2,5)]: raise RuntimeError("fiber")
    for a in range(9):
        for b in range(9):
            obs=[(0,a),(1,b)]
            if dispatch("APERTURE.FIBER",list(range(9)),iter(obs))!=[(a,b)]: raise RuntimeError("iterator fiber")
    for obs in ([(0,True)],[(0,)],[(0,2)]*257):
        try: dispatch("APERTURE.FIBER",list(range(9)),iter(obs))
        except ValueError: pass
        else: raise RuntimeError("invalid fiber input accepted")
    try: dispatch("UNKNOWN")
    except ValueError: pass
    else: raise RuntimeError("unknown accepted")
    return "PASS"
