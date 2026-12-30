import os as _os, sys as _sys; _sys.path.insert(0, _os.path.dirname(_os.path.abspath(__file__)))  # runs under python -I from any directory (CB-914)
import strict_gateway as G
import copy
p={"depth":3,"mode":"EXPLOIT","declared_class":"polynomial","observable":{"poly":[[3,0,1],[0,1,2]]}}
calls=[]
def counted(r):
    calls.append(r)
    return G.E.execute(r)
bad=[{"mode":"TYPO"},{"depth":True},{"depth":"3"},{"access":"TYPO"},{"declared_class":"TYPO"},{"verification":{"mode":"TYPO"}},{"verification":{"mode":"DEDUCTIVE"}},{"observable":{"poly":[[-1,0,1]]}},{"observable":{"poly":[[1,0,True]]}},{"access":"TRAJECTORY","start":[27,0]},{"skip_gate":True},{"precision_trits":0},{"query":"TYPO"},{"degree":True}]
for change in bad:
    r=G.execute({"op":"investigate","params":dict(p,**change)},counted)
    if r.get("execution")!="NOT COMPUTED" or calls: raise RuntimeError((change,r,calls))
    print("GATE PASS reject",change)
r=G.execute({"op":"investigate","params":p},counted)
if len(calls)!=1 or r.get("outcome")!="RELEASED": raise RuntimeError(r)
print("GATE PASS actual positive; 14 negatives zero engine invocations")
