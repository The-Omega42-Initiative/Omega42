"""Strict polynomial investigation gateway; original CB802 remains pinned."""
import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent/"records/instrument_library"))
import pentome_candidate_v05 as E   # 0.5: the 0.4 engine with its contract enforced at the source (CB-914)
def coverage(response):
    """What the verification checked, in words and counts (0.5.7, ChatGPT 9bb57b9f item 3). Reads the S2, S4-S5 and S6
    stages of the response; computes nothing new. Labels: "direct census" (every state in scope was observed), "no
    held-out states" (no unseen state was eligible for checking), "verified on N unseen states"."""
    st = {s.get("stage", "")[:2]: s for s in response.get("stages", []) if isinstance(s, dict)}
    if "S6" not in st:
        return None
    v, n = st["S6"], st.get("S2", {}).get("states_in_scope")
    obs = st.get("S4", {}).get("observations")
    if "sample" not in v:
        label, checked = "direct census", 0
    elif v["sample"] == 0:
        label, checked = "no held-out states", 0
    else:
        label, checked = "verified on %d unseen states" % v["sample"], v["sample"]
    return {"label": label, "states_in_scope": n, "observations": obs, "verified_unseen": checked,
            "mismatches": v.get("mismatches", 0),
            "scope": "the stated scope only; the reconstructed table is not exported, so a reader replays scope and controls, not every value"}
def with_coverage(response):
    c = coverage(response) if isinstance(response, dict) else None
    if c is not None:
        response["coverage"] = c
    return response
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
        return with_coverage(executor({"op":"investigate","params":dict(p,verification={"mode":"EXHAUSTIVE"})}))
    except (ValueError,TypeError,KeyError) as e:
        return {"execution":"NOT COMPUTED","error":str(e)}
