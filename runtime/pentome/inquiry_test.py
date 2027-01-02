"""Positive, rejection, replay and bounded synthesis checks."""
import json,sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent))
import evaluate,receipt
if not __debug__: raise SystemExit("tests require assertions")
assert evaluate.pins_ok()
def execute(p,valid=True):
    req=dict(op="inquiry",params=p)
    ans=evaluate.dispatch(req)
    assert (ans["execution"]=="EXECUTED")==valid,ans
    raw=json.loads(json.dumps(ans))
    seal=receipt.outer_receipt(req,ans)
    assert receipt.check(req,raw,seal,rerun=evaluate.dispatch)["verdict"]=="MATCH"
    raw["task"]="altered"
    assert receipt.check(req,raw,seal,rerun=evaluate.dispatch)["verdict"]=="MISMATCH"
    return ans.get("result")
s=dict(task="schedule",seed=[1,6],marks=[6,7,4,2,6,8,5,4,0],scope="units",faults=0,budget=3,answers=[])
r=execute(s)
assert r["unit_fits"]==54 and r["switch_fits"]==2 and len(r["rivals"])==2
for i,seed,y in [(1,[3,1],1),(5,[4,5],1),(9,[5,7],8)]:
    assert r["next_tick"]==i and tuple(r["next_seed"])==tuple(seed)
    s["answers"].append([i,seed,y])
    r=execute(s)
assert list(r["law"])==[1]*8+[8] and r["layers"]==["constant","switch"]
assert execute(dict(s,answers=[],budget=0))["status"]=="budget exhausted"
assert execute(dict(s,seed=[0,0],answers=[]))["status"]=="inconsistent"
assert execute(dict(s,scope="switch",answers=[]))["next_tick"]==9
for change in [dict(budget=True),dict(faults=2),dict(seed=[1,False]),dict(marks=[]),dict(extra=0),dict(answers=[[1,[1,1],0]]),dict(answers=[[9,[3,1],1]]),dict(marks=[1]*10)]:
    execute(dict(s,**change),False)
forged=dict(s,marks=[0],seed=[0,0],answers=[[1,[3,1],v] for v in [2,1,1]],faults=1)
assert execute(forged)["law"][0]==1
assert execute(dict(forged,answers=[[1,[3,1],v] for v in [1,2,4]]))["status"]=="inconsistent"
p=dict(task="plan",target="1541241488",columns="2010120120 0011122002 1001021222 0022121001 1211211122".split(),additional=[])
assert execute(p)["status"]=="I"
q=execute(dict(p,additional=["420101"]))
assert q["status"]=="N" and q["inseparable_zero_based"]==[0,10]
execute(dict(p,additional=[1]),False)
assert execute(dict(p,target="1111111111"))["status"]=="KNOWN"
w=dict(task="panel",rows=[[8],[7],[3],[1]],depth=2)
assert execute(w)["law"]==(1,) and execute(w)["disagreeing_rows_zero_based"]==[0]
assert execute(dict(w,rows=[[8],[8],[3],[1]]))["status"]=="inconsistent"
for change in [dict(rows=[[1]]),dict(depth=True),dict(rows=[[1],[2],[3],[False]])]:
    execute(dict(w,**change),False)
x=dict(task="invent",values=[(a+b+3*a*a*b+2*b**3)%9 for a in range(9) for b in range(9)])
ans=execute(x)
assert ans["accepted"] and ans["observed_reversible"] and ans["held_out"]==60
trajectory=execute(dict(x,task="apply",seed=[2,5],steps=24))["trajectory"]
assert all(y==[b,x["values"][9*a+b]] for (a,b),y in zip(trajectory,trajectory[1:]))
x["values"][-1]=(x["values"][-1]+1)%9
ans=execute(x)
assert not ans["accepted"] and ans["errors"][0][:2]==[8,8]
assert "trajectory" not in execute(dict(x,task="apply",seed=[2,5],steps=24))
execute(dict(x,task="apply",seed=[2,5],steps=True),False)
execute(dict(x,values=[0]*80),False)
execute({"task":"other"},False)
print("Inquiry PASS: schedule, panel, plan, invention, negative controls and receipts")
