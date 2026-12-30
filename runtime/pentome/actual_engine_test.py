"""Actual CB802 deterministic acceptance controls. Run after verify_and_test.py."""
import sys
from pathlib import Path
root=Path(__file__).resolve().parent
sys.path.insert(0,str(root/"records/instrument_library"))
import pentome_candidate_v05 as E   # 0.5: the 0.4 engine with its contract enforced at the source (CB-914)
def require(ok,label):
    if not ok: raise RuntimeError(label)
    print("PASS",label)
p={"depth":3,"mode":"EXPLOIT","access":"GRID","declared_class":"polynomial","observable":{"poly":[[3,0,1],[1,2,2],[0,1,1],[0,0,5]]},"verification":{"mode":"EXHAUSTIVE"}}
r=E.execute({"op":"investigate","params":p})
require(r.get("execution")=="EXECUTED" and r.get("outcome")=="RELEASED","actual polynomial reconstruction")
require(r.get("verification")=="EXHAUSTIVE","exhaustive verification")
require(r["costs"]["observations"]==81,"81 reconstruction observations")
require(r["costs"]["verification_observations"]==648,"648 held-out observations")
r=E.execute({"op":"investigate","params":dict(p,declared_class="unknown")})
require(r.get("execution")=="EXECUTED" and r.get("outcome")=="REFUSED","unsupported class refused")
r=E.execute({"op":"investigate","params":dict(p,depth=5)})
require(r.get("execution")=="NOT COMPUTED","unsupported depth rejected")
print("Actual engine acceptance controls complete")
