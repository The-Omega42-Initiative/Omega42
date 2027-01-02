"""Interface for deterministic, finite inquiries. No inferred permission to run experiments."""
from inquiry_math import investigate, plan, recover
from invention import discover, predict


def need(ok,why):
    if not ok:
        raise ValueError(why)


def digits(x,n,m=9):
    return type(x) is list and len(x)==n and all(type(i) is int and 0<=i<m for i in x)


def schedule(p):
    need(set(p)=={"task","seed","marks","scope","budget","faults","answers"},"schedule fields")
    s,w,k,b,f,A=(p[i] for i in ("seed","marks","scope","budget","faults","answers"))
    need(digits(s,2) and type(w) is list and 1<=len(w)<=9 and digits(w,len(w)),"mod-9 seed and 1..9 marks")
    need(k in ("switch","units") and type(b) is int and 0<=b<=19 and type(f) is int and f in (0,1),"scope, budget or faults")
    need(type(A) is list and len(A)<=b,"answer count")
    for row in A:
        need(type(row) is list and len(row)==3 and type(row[0]) is int and
             digits(row[1],2) and type(row[2]) is int and 0<=row[2]<9,"expected [tick, seed, mark]")
    given=iter(A)
    def ask(seed,tick):
        row=next(given)
        need(row[:2]==[tick,list(seed)],"answer bound to wrong question")
        return row[2]
    out=investigate(s,w,ask if A else None,len(A),k,f)
    need(len(out["queries"])==len(A),"unconsumed answers")
    if "next_tick" in out:
        out["status"]="request reading" if len(A)<b else "budget exhausted"
    out["remaining"]=b-len(A)
    out["assumptions"]="known seed, trusted passive marks, identical schedule on copies, faults apply only to answers"
    return out


def panel(p):
    need(set(p)=={"task","depth","rows"},"panel fields")
    k,R=p["depth"],p["rows"]
    need(type(k) is int and 1<=k<=8 and type(R) is list and len(R)==4 and
         type(R[0]) is list and 1<=len(R[0])<=256 and all(digits(row,len(R[0]),3**k) for row in R),"four equal residue rows, depth 1..8, length 1..256")
    result=recover(R,3**k)
    if result is None:
        return dict(status="inconsistent")
    law,suspect=result
    return dict(status="identified",law=law,disagreeing_rows_zero_based=suspect,
                assumptions="canonical phases 0,1,2,3 in order, common unit schedule, at most one damaged row")


def choose(p):
    need(set(p)=={"task","target","columns","additional"},"plan fields")
    y,C,A=p["target"],p["columns"],p["additional"]
    need(type(y) is str and 1<=len(y)<=4096 and y.isascii() and y.isdigit(),"target digits")
    need(type(C) is list and len(C)==5 and all(type(c) is str and len(c)==len(y) and set(c)<=set("012") for c in C),"five aligned ternary columns")
    need(type(A) is list and len(A)+len(y)<=4096 and all(type(w) is str and len(w)==6 and w[0] in "0123456789" and set(w[1:])<=set("012") for w in A),"additional YABCDE rows")
    prior=plan(y,*C)[0]
    rows=list(zip(y,*C))+list(map(tuple,A))
    y,*C=map("".join,zip(*rows))
    label,policy=plan(y,*C)
    seen={}
    rival=None
    for i,row in enumerate(rows):
        j=seen.setdefault(row[1:],i)
        if y[i]!=y[j]:
            rival=[j,i]
            break
    return dict(status=label,prior=prior,policy=policy,inseparable_zero_based=rival,
                assumptions="only supplied rows, two adaptive readings, prefer A-D before allowing E")


def execute(request):
    try:
        need(type(request) is dict and set(request)=={"op","params"} and request["op"]=="inquiry","inquiry envelope")
        p=request["params"]
        need(type(p) is dict and type(p.get("task")) is str,"task required")
        task=p["task"]
        if task=="apply":
            need(set(p)=={"task","values","seed","steps"} and digits(p["values"],81)
                 and digits(p["seed"],2) and type(p["steps"]) is int and 0<=p["steps"]<=256,
                 "expected 81 outputs, seed and 0..256 steps")
            result=discover(p["values"])
            if result["accepted"]:
                a,b=p["seed"]
                trajectory=[[a,b]]
                for _ in range(p["steps"]):
                    a,b=b,predict(result["terms_ijc"],a,b)
                    trajectory.append([a,b])
                result["trajectory"]=trajectory
        elif task=="invent":
            need(set(p)=={"task","values"} and digits(p["values"],81),"81 mod-9 second outputs in row-major order")
            result=discover(p["values"])
        else:
            need(task in ("plan","panel","schedule"),"unknown inquiry task")
            result={"plan":choose,"panel":panel,"schedule":schedule}[task](p)
        return dict(op="inquiry",execution="EXECUTED",version="0.5.10",task=task,result=result)
    except (ValueError,TypeError,KeyError) as err:
        return dict(execution="NOT COMPUTED",error=str(err))
