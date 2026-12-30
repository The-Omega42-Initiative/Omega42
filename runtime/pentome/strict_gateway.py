"""Strict polynomial investigation gateway; original CB802 remains pinned."""
import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent/"records/instrument_library"))
import pentome_candidate_v05 as E   # 0.5: the 0.4 engine with its contract enforced at the source (CB-914)
def execute(request, executor=E.execute):
    def require(ok,msg):
        if not ok: raise ValueError(msg)
    try:
        require(type(request) is dict and set(request)=={"op","params"} and request["op"]=="investigate","investigate request required")
        p=request["params"]
        require(type(p) is dict,"params object required")
        require(set(p)<= {"depth","mode","access","declared_class","observable","verification","start","degree","query","precision_trits","tolerance_trits"},"unknown parameter")
        k=p.get("depth")
        require(type(k) is int and 1<=k<=4,"depth 1..4")
        require(p.get("mode") in ("EXPLOIT","DISCOVER"),"invalid mode")
        access=p.get("access","GRID")
        require(access in ("GRID","TRAJECTORY"),"invalid access")
        require(p.get("declared_class","unknown") in ("unknown","polynomial","invariant","homogeneous"),"invalid class")
        o=p.get("observable")
        require(type(o) is dict and set(o)=={"poly"},"polynomial only")
        P=o["poly"]
        require(type(P) is list and 1<=len(P)<=64,"term count")
        for t in P:
            require(type(t) is list and len(t)==3 and all(type(v) is int for v in t),"integer term")
            require(0<=t[0]<=32 and 0<=t[1]<=32 and abs(t[2])<=10**9,"term bounds")
        require(p.get("verification",{"mode":"EXHAUSTIVE"})=={"mode":"EXHAUSTIVE"},"exhaustive verification required")
        if access=="TRAJECTORY":
            s=p.get("start")
            require(type(s) is list and len(s)==2 and all(type(v) is int and 0<=v<3**k for v in s),"canonical start")
        else: require("start" not in p,"start only for trajectory")
        for key in ("precision_trits","tolerance_trits"):
            if key in p: require(type(p[key]) is int and 1<=p[key]<=k,"invalid precision")
        if "degree" in p: require(type(p["degree"]) is int and 0<=p["degree"]<=64,"invalid degree")
        if "query" in p: require(p["query"]=="sweep","invalid query")
        return executor({"op":"investigate","params":dict(p,verification={"mode":"EXHAUSTIVE"})})
    except (ValueError,TypeError,KeyError) as e:
        return {"execution":"NOT COMPUTED","error":str(e)}
