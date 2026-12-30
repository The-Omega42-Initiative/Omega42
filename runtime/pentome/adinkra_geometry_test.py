import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent))
from adinkra_geometry import execute
for k in range(1,5):
    r=execute({"op":"adinkra","depth":k})
    if r.get("status")!="VERIFIED_FINITE" or r["clifford_checks"]!=6*(9**k-1): raise RuntimeError(r)
    print(r)
for k in (True,0,5,"2"):
    if execute({"op":"adinkra","depth":k})["execution"]!="NOT COMPUTED": raise RuntimeError("invalid accepted")
print("ADINKRA PASS")
