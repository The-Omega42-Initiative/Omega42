"""CB-508: provisional common interface over CB400 and PenTOME 0.3.
No arbitrary code execution or automatic natural-language mapping.
Run with JSON stdin, from a directory containing both pinned runtimes.
"""
import hashlib, json, pathlib, subprocess, sys
import pentome_candidate_v03 as P
import pentome_assimilation_cb524 as A
ROOT=pathlib.Path(__file__).resolve().parent
VERSION="0.2-assimilation-candidate"
SHARED={
 "observe.channelCensus":"Finite first-coordinate observation partition",
 "inquire.oneBitOptimum":"Native one-bit inquiry optimum",
 "code.analyse":"Finite modular code distance and corruption census",
 "realize.recurrence":"Minimal recurrence over a supported prime field",
 "realize.traceClasses":"Finite determinant and trace classes"
}
def digest(x):
    return hashlib.sha256(P.canonical(x).encode()).hexdigest()
def execute(req):
    try:
        if not isinstance(req,dict) or set(req)!={"operation","input"}:
            raise ValueError("exactly operation and input required")
        op,p=req["operation"],req["input"]
        if not isinstance(op,str) or not isinstance(p,dict):
            raise ValueError("operation string and input object required")
        if len(P.canonical(req))>100000: raise ValueError("request too large")
        if op=="registry":
            if p: raise ValueError("registry input must be empty")
            data={"pentome."+k:{"purpose":v[0],"required":v[1],"contract":v[2],"engine":"python"} for k,v in P.REGISTRY.items()}
            data.update({k:{"purpose":v,"engine":"node","contract":"CB400 dispatcher; finite computation"} for k,v in SHARED.items()})
            data.update({k:{"purpose":v[0],"required":v[1].split(","),"engine":"python","contract":"bounded explicit finite model; no implicit completeness"} for k,v in A.REGISTRY.items()})
            return {"version":VERSION,"execution":"EXECUTED","result":data}
        if op.startswith("pentome.") and op[8:] in P.REGISTRY:
            native={"op":op[8:],"params":p}
            out=P.execute(native)
            if out.get("execution")=="EXECUTED":
                t=out.get("trace",{})
                bare={k:v for k,v in out.items() if k!="trace"}
                if t.get("request_sha256")!=digest(native) or t.get("response_sha256")!=digest(bare):
                    raise ValueError("native receipt mismatch")
            status=out.get("execution","NOT COMPUTED")
        elif op in A.REGISTRY:
            out=A.execute(op,p)
            status="EXECUTED"
        elif op in SHARED:
            if op=="realize.recurrence" and (type(p.get("p")) is not int or p["p"] not in (2,3,5,7)):
                raise ValueError("recurrence requires a prime field")
            proc=subprocess.run(["node",str(ROOT/"omega_dispatch_cb400.js"),op,P.canonical(p)],capture_output=True,text=True,timeout=20,check=True)
            out=json.loads(proc.stdout)
            if out.get("operation")!=op or out.get("input")!=p:
                if out.get("status")=="COMPUTED": raise ValueError("shared response mismatch")
            status="EXECUTED" if out.get("status")=="COMPUTED" else "NOT COMPUTED"
        else: raise ValueError("unknown operation")
        result={"version":VERSION,"operation":op,"execution":status,"native_response":out}
        result["receipt"]={"request_sha256":digest(req),"response_sha256":digest(result),"scope":"integrity only; not proof or independent verification"}
        return result
    except (ValueError,TypeError,KeyError,OSError,subprocess.SubprocessError,RecursionError) as e:
        return {"version":VERSION,"execution":"NOT COMPUTED","error":str(e)}
if __name__=="__main__":
    try:
        raw=sys.stdin.buffer.read(100001)
        if len(raw)>100000: raise ValueError("input too large")
        print(json.dumps(execute(json.loads(raw)),allow_nan=False))
    except (ValueError,TypeError,RecursionError) as e:
        print(json.dumps({"execution":"NOT COMPUTED","error":str(e)}))
