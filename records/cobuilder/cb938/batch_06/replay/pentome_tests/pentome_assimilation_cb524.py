"""CB524 bounded explicit finite-model operations. Candidate, not canonical."""
import json
from collections import deque
REGISTRY={
 "observe.historyPartition":("Partition explicit histories","histories"),
 "inquire.minimaxExperiment":("Minimize worst surviving model count","predictions"),
 "code.compatibleHistories":("Filter histories by Hamming budget","histories,observed,errors"),
 "realize.shortestFinitePath":("Shortest path in explicit directed graph","transitions,start,target")
}
def rows(x):
    if not isinstance(x,list) or not x or len(x)>10000 or any(not isinstance(r,list) for r in x):
        raise ValueError("nonempty bounded row array required")
    if any(len(r)!=len(x[0]) for r in x) or len(x)*len(x[0])>100000:
        raise ValueError("rectangular bounded matrix required")
    if any(type(v) is not int for r in x for v in r):
        raise ValueError("integer symbols required")
    return x
def execute(op,p):
    if op not in REGISTRY: raise ValueError("unknown operation")
    if not isinstance(p,dict) or set(p)!=set(REGISTRY[op][1].split(",")):
        raise ValueError("incorrect input fields")
    if op=="observe.historyPartition":
        h=rows(p["histories"]);g={}
        for i,r in enumerate(h):g.setdefault(tuple(r),[]).append(i)
        return {"groups":list(g.values()),"largest_fiber":max(map(len,g.values()))}
    if op=="inquire.minimaxExperiment":
        h=rows(p["predictions"])
        if not h[0]:raise ValueError("no experiments")
        scores=[]
        for col in zip(*h):
            g={}
            for v in col:g[v]=g.get(v,0)+1
            scores.append(max(g.values()))
        return {"scores":scores,"optimal_experiments":[i for i,v in enumerate(scores) if v==min(scores)]}
    if op=="code.compatibleHistories":
        h=rows(p["histories"]);y=p["observed"];e=p["errors"]
        if not isinstance(y,list) or len(y)!=len(h[0]) or any(type(v) is not int for v in y) or type(e) is not int or not 0<=e<=len(y):
            raise ValueError("invalid observation or budget")
        d=[sum(a!=b for a,b in zip(r,y)) for r in h]
        c=[i for i,v in enumerate(d) if v<=e]
        return {"compatible":c,"distances":d,"status":"UNIQUE" if len(c)==1 else "AMBIGUOUS" if c else "INCONSISTENT"}
    h=rows(p["transitions"]);s=p["start"];t=p["target"];n=len(h)
    if any(not 0<=v<n for r in h for v in r) or any(type(v) is not int or not 0<=v<n for v in (s,t)):
        raise ValueError("invalid state index")
    parent={s:None};q=deque([s])
    while q:
        x=q.popleft()
        if x==t:
            path=[]
            while parent[x] is not None:
                x,u=parent[x];path.append(u)
            return {"status":"FOUND","actions":path[::-1],"distance":len(path)}
        for u,v in enumerate(h[x]):
            if v not in parent:parent[v]=(x,u);q.append(v)
    return {"status":"UNREACHABLE","reachable":sorted(parent)}
if __name__=="__main__":
    import sys
    try:
        raw=sys.stdin.buffer.read(100001)
        if len(raw)>100000:raise ValueError("request too large")
        req=json.loads(raw)
        if set(req)!={"operation","input"}:raise ValueError("invalid request")
        print(json.dumps({"execution":"EXECUTED","result":execute(req["operation"],req["input"])}))
    except (ValueError,TypeError,KeyError,RecursionError) as e:
        print(json.dumps({"execution":"NOT COMPUTED","error":str(e)}))
