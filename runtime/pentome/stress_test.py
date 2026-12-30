"""Developer stress suite: actual engine, independent direct evaluation, no qualification claim."""
import json,random,time,sys
from pathlib import Path
root=Path(__file__).resolve().parent
sys.path.insert(0,str(root/"records/instrument_library"))
import pentome_candidate_v05 as E   # 0.5: the 0.4 engine with its contract enforced at the source (CB-914)
ledger={x["id"]:x for x in json.loads((root/"records/cobuilder/ledger.json").read_text())["items"]}
rng=random.Random(42029)
results=[]
def run(name,k,P,cls="polynomial",expected="RELEASED",fault=None,**extra):
    q=3**k
    def truth(x):
        a,b=x
        return sum(c*pow(a,i,q)*pow(b,j,q) for i,j,c in P)%q
    def oracle(x): return (truth(x)+(1 if x==fault else 0))%q
    p=dict(depth=k,mode="EXPLOIT",declared_class=cls,observable={"poly":P},verification={"mode":"EXHAUSTIVE"},**extra)
    t=time.perf_counter()
    try:
        r=E.investigate(p,f=oracle,ledger=ledger)
        elapsed=time.perf_counter()-t
        tab=r.get("table",{})
        targets=set((a,b) for a in range(q) for b in range(q))
        if p.get("access")=="TRAJECTORY":
            targets=set(); x=tuple(p["start"])
            while x not in targets:
                targets.add(x);x=(x[1],sum(x)%q)
        errors=sum(tab.get(x)!=oracle(x) for x in targets) if r.get("outcome")=="RELEASED" else None
        ok=r.get("outcome")==expected and (errors==0 if expected=="RELEASED" else True)
        costs=r.get("costs",{})
        row=dict(name=name,ok=ok,outcome=r.get("outcome"),expected=expected,states=len(targets),errors=errors,costs=costs,seconds=round(elapsed,6))
        if expected=="RELEASED":
            t=time.perf_counter()
            raw=E.investigate(dict(p,mode="DISCOVER"),f=oracle,ledger=ledger)
            row["raw_seconds"]=round(time.perf_counter()-t,6)
            row["raw_costs"]=raw.get("costs")
            row["raw_errors"]=sum(raw.get("table",{}).get(x)!=oracle(x) for x in targets)
            row["ok"] &= row["raw_errors"]==0
    except Exception as e: row=dict(name=name,ok=False,error=repr(e))
    results.append(row);print("STRESS "+json.dumps(row),flush=True)
for i in range(5):
    P=[[rng.randrange(33),rng.randrange(33),rng.randrange(-10000,10001)] for _ in range(20)]
    run("depth4_degree64_"+str(i),4,P)
# (a^2+ab-b^2)^2 invariant
N2=[[4,0,1],[3,1,2],[2,2,-1],[1,3,-2],[0,4,1]]
run("invariant_depth4",4,N2,"invariant")
run("trajectory_depth4",4,[[31,17,5],[4,9,7],[0,0,3]],access="TRAJECTORY",start=[2,5])
run("false_invariant",4,[[1,0,1]],"invariant",expected="REFUSED")
run("single_hidden_corruption",4,[[3,0,1],[0,1,2]],fault=(80,80),expected="FALSIFIED")
run("insufficient_precision",3,[[1,0,1]],expected="WITHHELD",precision_trits=1,tolerance_trits=3)
r=E.execute({"op":"investigate","params":{"depth":2,"mode":"TYPO","observable":{"poly":[[1,0,1]]}}})
row=dict(name="invalid_mode",ok=r.get("execution")=="NOT COMPUTED",execution=r.get("execution"),outcome=r.get("outcome"))
results.append(row);print("STRESS "+json.dumps(row),flush=True)
print("STRESS SUMMARY "+json.dumps({"passed":sum(x["ok"] for x in results),"total":len(results)}),flush=True)
# report failures without hiding logs; nonzero marks suite failure
sys.exit(0 if all(x["ok"] for x in results) else 1)
