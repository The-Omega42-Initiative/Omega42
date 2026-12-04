"""Provisional dual-route claim audit; not semantic proof or canonical M310."""
VALID={"PASS","FAIL","UNKNOWN","NA"}
def assess(rows):
    if not rows: raise ValueError("empty evidence")
    ids=set(); out=[]
    for row in rows:
        i=row["id"]; a=row["core"]; b=row["tome"]; checks=row["checks"]
        if i in ids or not checks or any(v not in VALID for v in checks.values()): raise ValueError("invalid claim")
        ids.add(i)
        applicable=[v for v in checks.values() if v!="NA"]
        if not applicable: status="UNKNOWN"
        elif "FAIL" in applicable: status="FAIL"
        elif "UNKNOWN" in applicable: status="UNKNOWN"
        else: status="PASS"
        out.append({"id":i,"agreement": "AGREE" if a==b and a is not None else "MISSING" if a is None or b is None else "DIFFER","legitimacy":status})
    return out
def selftest():
    def row(i,a,b,c): return dict(id=i,core=a,tome=b,checks=c)
    a=assess([row("shared error",1,1,{"arithmetic":"FAIL"}),row("gap",1,1,{"map":"UNKNOWN"}),row("missing",None,1,{"arithmetic":"PASS"}),row("exact",2,2,{"arithmetic":"PASS"}),row("difference",1,2,{"arithmetic":"PASS"})])
    assert [(x["agreement"],x["legitimacy"]) for x in a]==[("AGREE","FAIL"),("AGREE","UNKNOWN"),("MISSING","PASS"),("AGREE","PASS"),("DIFFER","PASS")]
    try: assess([row("bad",1,1,{"a":"invented"})])
    except ValueError: pass
    else: raise RuntimeError("invalid status accepted")
    return "PASS"
if __name__=="__main__": print(selftest())
