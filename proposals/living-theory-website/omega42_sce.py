"""Provisional Omega42 structural coherence engine. Finite Boolean reference."""
from itertools import product, combinations
import json

def models(variables, constraints):
    for bits in product((False, True), repeat=len(variables)):
        x = dict(zip(variables, bits))
        if all(any(x[v] == polarity for v, polarity in c["clause"]) for c in constraints):
            yield x

def witness(v,c):
    return next(models(v,c), None)

def analyze(v,c):
    if len(v)>16 or len(c)>18:
        raise ValueError("reference budget exceeded")
    if len(set(v))!=len(v) or len({a["id"] for a in c})!=len(c):
        raise ValueError("duplicate identifiers")
    if any(k not in v or type(p) is not bool for a in c for k,p in a["clause"]):
        raise ValueError("invalid literal")
    if any(type(a.get("weight",1)) is not int or a.get("weight",1)<0 for a in c):
        raise ValueError("invalid weight")
    w=witness(v,c)
    if w is not None:
        return {"status":"SAT","witness":w}
    core=list(c)
    for a in c:
        trial=[b for b in core if b["id"]!=a["id"]]
        if witness(v,trial) is None:
            core=trial
    soft=[a for a in c if not a.get("protected",False)]
    hard=[a for a in c if a.get("protected",False)]
    result={"status":"UNSAT","fracture":[a["id"] for a in core]}
    if witness(v,hard) is None:
        return dict(result,repair_status="PROTECTED_CONFLICT")
    best=None
    repairs=[]
    for n in range(len(soft)+1):
        for removed in combinations(soft,n):
            cost=sum(a.get("weight",1) for a in removed)
            if best is not None and cost>best: continue
            ids={a["id"] for a in removed}
            w=witness(v,[a for a in c if a["id"] not in ids])
            if w is not None:
                if best is None or cost<best:
                    best=cost
                    repairs=[]
                repairs.append({"remove":sorted(ids),"witness":w})
    return dict(result,repair_status="PROPOSED",cost=best,repairs=repairs)

def selftest():
    v=list("RWGS")
    c=[{"id":"rain_wet","clause":[("R",False),("W",True)]},
       {"id":"wet_growth","clause":[("W",False),("G",True)]},
       {"id":"growth_sun","clause":[("G",False),("S",True)]},
       {"id":"no_sun","clause":[("S",False)],"protected":True}]
    a=analyze(v,c)
    assert a["status"]=="SAT" and not any(a["witness"].values())
    d=c+[{"id":"rain","clause":[("R",True)],"protected":True}]
    b=analyze(v,d)
    assert b["status"]=="UNSAT" and len(b["fracture"])==5
    assert b["cost"]==1 and len(b["repairs"])==3
    assert all(witness(v,[x for x in d if x["id"]!=i]) is not None for i in b["fracture"])
    e=analyze(v,[dict(x,protected=True) for x in d])
    assert e["repair_status"]=="PROTECTED_CONFLICT"
    print(json.dumps({"negative_control":a,"positive_control":b,"protected_control":e},indent=2))

if __name__=="__main__":
    selftest()
