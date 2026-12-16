"""CB-509: provisional trace record and deterministic replay verifier.
Integrity is not origin authentication, independent verification, or proof.
Only replay trusted installed code; never execute source supplied by a trace.
"""
import hashlib,json,pathlib,sys
import pentome_unified_cb524 as U
ROOT=pathlib.Path(__file__).resolve().parent
SCHEMA="omega42.pentome.trace/0.2"
NAMES=("pentome_candidate.py","pentome_candidate_v02.py","pentome_candidate_v03.py","pentome_cyclotomic.py","pentome_unified_cb524.py","pentome_assimilation_cb524.py","pentome_trace_cb525.py","omega_dispatch_cb400.js","omega_observe_cb400.js","omega_inquire_cb400.js","omega_code_cb400.js","omega_realize_cb400.js")
FIELDS={"schema","sources","request","response","interpretation","trace_sha256"}
def sources():
    return {n:hashlib.sha256((ROOT/n).read_bytes()).hexdigest() for n in NAMES}
def interpretation(x):
    if not isinstance(x,dict) or set(x)!={"subproblem","assumptions","alternatives","limitations"}:
        raise ValueError("interpretation fields required")
    if not isinstance(x["subproblem"],str) or not x["subproblem"].strip():
        raise ValueError("nonempty subproblem required")
    for k in ("assumptions","alternatives","limitations"):
        if not isinstance(x[k],list) or any(not isinstance(v,str) or not v.strip() for v in x[k]):
            raise ValueError(k+" must be a list of nonempty strings")
    if len(U.P.canonical(x))>20000: raise ValueError("interpretation too large")
    return x
def create(req,notes):
    notes=interpretation(notes)
    pins=sources()
    response=U.execute(req)
    if sources()!=pins: raise ValueError("runtime files changed during execution")
    record={"schema":SCHEMA,"sources":pins,"request":req,"response":response,"interpretation":notes}
    record["trace_sha256"]=U.digest(record)
    return json.loads(U.P.canonical(record))
def verify(record,replay=False):
    result={"integrity":"FAIL","source_match":"NOT CHECKED","replay":"NOT REQUESTED","mathematical_proof":"NOT ESTABLISHED","origin_authentication":"NOT ESTABLISHED","interpretation_verified":False}
    try:
        if not isinstance(record,dict) or set(record)!=FIELDS or record["schema"]!=SCHEMA: raise ValueError("trace schema mismatch")
        if len(U.P.canonical(record))>5000000: raise ValueError("trace too large")
        interpretation(record["interpretation"])
        bare={k:v for k,v in record.items() if k!="trace_sha256"}
        if U.digest(bare)!=record["trace_sha256"]: raise ValueError("trace digest mismatch")
        q,r=record["request"],record["response"]
        if not isinstance(r,dict) or r.get("execution") not in ("EXECUTED","NOT COMPUTED"): raise ValueError("invalid execution status")
        if r.get("execution")=="EXECUTED" and isinstance(q,dict) and q.get("operation")!="registry":
            t=r.get("receipt")
            if not isinstance(t,dict) or r.get("operation")!=q.get("operation"): raise ValueError("missing or inconsistent receipt")
            if t.get("request_sha256")!=U.digest(q) or t.get("response_sha256")!=U.digest({k:v for k,v in r.items() if k!="receipt"}): raise ValueError("dispatcher receipt mismatch")
        result["integrity"]="PASS"
        result["source_match"]="MATCH" if record["sources"]==sources() else "MISMATCH"
        if replay:
            result["replay"]="NOT RUN"
            if result["source_match"]!="MATCH": return result
            if r["execution"]!="EXECUTED": return result
            fresh=U.execute(q)
            if record["sources"]!=sources(): raise ValueError("runtime files changed during replay")
            result["replay"]="MATCH" if U.P.canonical(fresh)==U.P.canonical(r) else "MISMATCH"
        return result
    except (ValueError,TypeError,KeyError,OSError,RecursionError) as e:
        result["error"]=str(e)
        return result
if __name__=="__main__":
    try:
        raw=sys.stdin.buffer.read(5000001)
        if len(raw)>5000000: raise ValueError("input too large")
        q=json.loads(raw)
        if not isinstance(q,dict): raise ValueError("object required")
        if q.get("action")=="create": out=create(q["request"],q["interpretation"])
        elif q.get("action")=="verify": out=verify(q["record"],q.get("replay") is True)
        else: raise ValueError("unknown action")
        print(json.dumps(out,allow_nan=False))
    except (ValueError,TypeError,KeyError,OSError,RecursionError) as e:
        print(json.dumps({"error":str(e)}))
