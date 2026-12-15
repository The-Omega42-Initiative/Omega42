"""Candidate research-record gate layered on CB529; not semantic verification."""
import json
import pentome_format_cb529 as A
START="======= RESEARCH DEVELOPMENT RECORD ======="
END="======= END RESEARCH DEVELOPMENT RECORD ======="
DECISIONS={"NEW","EXTEND","DEFER","NONE"}
def require(ok,msg):
    if not ok: raise ValueError(msg)
def validate(x):
    require(type(x) is dict and set(x)=={"paper_harvest","assess_assimilation"},"both research fields required")
    for k,v in x.items():
        require(type(v) is dict and set(v)=={"decision","reason","evidence","affected_components","verification"},"invalid record fields")
        require(type(v["decision"]) is str and v["decision"] in DECISIONS,"invalid decision")
        require(type(v["reason"]) is str and bool(v["reason"].strip()),"reason required")
        for field in ("evidence","affected_components","verification"):
            require(type(v[field]) is list and all(type(s) is str and s.strip() for s in v[field]),"invalid "+field)
        if v["decision"] in {"NEW","EXTEND"}:
            require(all(v[f] for f in ("evidence","affected_components","verification")),"actionable evidence and verification required")
def parse(text):
    lines=text.splitlines()
    require(lines.count(START)==lines.count(END)==1,"one research record required")
    a,b=lines.index(START),lines.index(END)
    require(lines.count(A.REASONING)==lines.count(A.OBS)==1 and lines.index(A.REASONING)<a<b<lines.index(A.OBS),"wrong technical placement")
    require(b==a+2 and lines[a+1].startswith("RESEARCH JSON: "),"one payload required")
    require(len(lines[a+1])<=100000,"research record too large")
    def unique(pairs):
        d={}
        for k,v in pairs:
            require(k not in d,"duplicate key")
            d[k]=v
        return d
    x=json.loads(lines[a+1][15:],object_pairs_hook=unique)
    validate(x)
    return x,"\n".join(lines[:a]+lines[b+1:])+"\n"
def attach(text,record):
    validate(record)
    require(START not in text and END not in text,"existing research record")
    require(text.splitlines().count(A.OBS)==1,"unique observations heading required")
    marker=A.OBS+"\n"
    require(marker in text,"missing boundary")
    out=text.replace(marker,START+"\nRESEARCH JSON: "+json.dumps(record,ensure_ascii=True,separators=(",",":"))+"\n"+END+"\n"+marker,1)
    if A.O.verify(text):
        out=A.re.sub(r"(?m)^OUTPUT ID: [0-9a-f]{64}$","OUTPUT ID: "+A.O.output_id(out),out,count=1)
    return out
def check(text,replay=False):
    try:
        x,base=parse(text)
        payload,_=A.parse(base)
        if payload["mode"]=="EXECUTED":
            require(A.O.verify(text),"full identifier mismatch")
            base=A.re.sub(r"(?m)^OUTPUT ID: [0-9a-f]{64}$","OUTPUT ID: "+A.O.output_id(base),base,count=1)
        result=A.check(base,replay)
        return {"format":result["format"],"trace":result,"research_record":x,"semantic_validation":"NOT ESTABLISHED"}
    except (ValueError,TypeError,KeyError,RecursionError) as e:
        return {"format":"FAIL","error":str(e)}
