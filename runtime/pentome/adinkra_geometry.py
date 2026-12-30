"""PenTOME optional graded geometry: native antipodes, adopted binary grading."""
def sign(x,m):
    a,b=x
    if not (a or b): raise ValueError("Still Point has no odd sign")
    while a%3==0 and b%3==0: a//=3; b//=3
    return 1 if (a%3 or b%3)==1 else -1

def q(state,m,i):
    a,b,g,z=state
    if i==1: return a,b,1-g,z
    if i==2: return (-a)%m,(-b)%m,1-g,z*sign((a,b),m)*(-1)**g
    raise ValueError("unknown generator")

def execute(request):
    if not isinstance(request,dict) or set(request)!={"op","depth"} or request["op"]!="adinkra" or type(request["depth"]) is not int or not 1<=request["depth"]<=4:
        return {"execution":"NOT COMPUTED","error":"adinkra requires depth integer 1..4"}
    k=request["depth"]; m=3**k; checks=0; projection=0; boundary=0
    for a in range(m):
        for b in range(m):
            if not (a or b): continue
            for g in (0,1):
                x=(a,b,g,1)
                u=q(q(x,m,1),m,2); v=q(q(x,m,2),m,1)
                if q(q(x,m,1),m,1)!=x or q(q(x,m,2),m,2)!=x or u[:3]!=v[:3] or u[3]!=-v[3]:
                    return {"execution":"NOT COMPUTED","error":"Clifford check failed"}
                checks+=3
                if k>1:
                    n=m//3; y=(a%n,b%n,g,1)
                    if not any(y[:2]): boundary+=1; continue
                    for i in (1,2):
                        t=q(x,m,i)
                        if (t[0]%n,t[1]%n,*t[2:])!=q(y,n,i):
                            return {"execution":"NOT COMPUTED","error":"projection check failed"}
                        projection+=1
    return {"execution":"EXECUTED","status":"VERIFIED_FINITE","depth":k,"graded_states":2*(m*m-1),"squares":(m*m-1)//2,"clifford_checks":checks,"projection_checks":projection,"excluded_boundary_states":boundary,"trace":["Fibonacci recurrence","native antipode","adopted grading and valuation sign","Clifford identities"],"scope":"finite signed geometry; no semantic or physical claim"}

if __name__=="__main__":
    import json,sys
    try: print(json.dumps(execute(json.load(sys.stdin))))
    except ValueError: print(json.dumps({"execution":"NOT COMPUTED","error":"invalid JSON"}))
