"""CB-510 provisional constitutional annex adapter, not an adopted Core law.
Run with pinned format_check.py, output_id.py and CB509 runtime on the import path.
"""
import json,re
import format_check as F
import output_id as O
import pentome_trace_cb509 as T
START="======= PENTOME MATHEMATICAL TRACE ======="
END="======= END PENTOME MATHEMATICAL TRACE ======="
REASONING="======= NAVIGATOR'S REASONING ======="
OBS="======= GENERATIVE OBSERVATIONS ======="
MODES={"EXECUTED","RECONSTRUCTED","NOT COMPUTED","NOT INVOKED"}
def require(ok,msg):
    if not ok: raise ValueError(msg)
def parse(text):
    lines=text.splitlines()
    require(lines.count(START)==lines.count(END)==1,"exactly one trace annex required")
    a,b=lines.index(START),lines.index(END)
    require(lines.count(REASONING)==lines.count(OBS)==1,"technical boundaries must be unique")
    require(lines.index(REASONING)<a<b<lines.index(OBS),"trace outside designated technical space")
    require(b==a+2 and lines[a+1].startswith("TRACE JSON: "),"one JSON payload required")
    def unique(pairs):
        d={}
        for k,v in pairs:
            require(k not in d,"duplicate JSON key")
            d[k]=v
        return d
    x=json.loads(lines[a+1][12:],object_pairs_hook=unique,parse_constant=lambda s: require(False,"nonfinite JSON"))
    require(isinstance(x,dict) and x.get("mode") in MODES,"invalid trace mode")
    require(len(lines[a+1])<=5000000,"annex too large")
    mode=x["mode"]
    if mode=="EXECUTED":
        require(set(x)=={"mode","record"},"unexpected executed fields")
        require(isinstance(x["record"],dict) and isinstance(x["record"].get("response"),dict) and x["record"]["response"].get("execution")=="EXECUTED","executed record required")
    elif mode=="RECONSTRUCTED":
        require(set(x)=={"mode","method","witness","limitations"},"reconstruction fields required")
        require(all(isinstance(x[k],str) and x[k].strip() for k in ("method","witness","limitations")),"nonempty reconstruction fields required")
    else:
        require(set(x)=={"mode","reason"} and isinstance(x["reason"],str) and x["reason"].strip(),"reason required; no invented receipt")
    return x,"\n".join(lines[:a]+lines[b+1:])+"\n"
def check(text,replay=False):
    try:
        x,base=parse(text)
        original=F.check(base)
        failures=[v for v in original if v[0]=="FAIL"]
        receipt=T.verify(x["record"],replay) if x["mode"]=="EXECUTED" else None
        if receipt:
            require(receipt["integrity"]=="PASS","trace integrity failed")
            if replay: require(receipt["source_match"]=="MATCH" and receipt["replay"]=="MATCH","trace replay failed")
        # Verify the identifier over the actual full document, not the projected base.
        if x["mode"]=="EXECUTED": require(O.verify(text),"full output identifier missing or mismatched")
        return {"format":"PASS" if not failures else "FAIL","legacy_failures":failures,"mode":x["mode"],"receipt":receipt,"semantic_validation":"NOT ESTABLISHED"}
    except (ValueError,TypeError,KeyError,RecursionError) as e:
        return {"format":"FAIL","error":str(e)}
def attach(text,payload):
    require(START not in text and END not in text,"existing annex")
    require(text.splitlines().count(REASONING)==1,"unique technical heading required")
    require(text.splitlines().count(OBS)==1,"unique observations heading required")
    # A post-freeze record cannot rewrite THE ANSWER. Remove stale final identifier,
    # then recompute only if the original had a script-generated identifier.
    original_id=O.verify(text)
    marker=OBS+"\n"
    require(marker in text,"observations line required")
    annex=START+"\nTRACE JSON: "+json.dumps(payload,ensure_ascii=True,separators=(",",":"),allow_nan=False)+"\n"+END+"\n"
    out=text.replace(marker,annex+marker,1)
    if original_id:
        out=re.sub(r"(?m)^OUTPUT ID: [0-9a-f]{64}$","OUTPUT ID: "+O.output_id(out),out,count=1)
    return out
