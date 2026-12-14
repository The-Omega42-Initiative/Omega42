"""CB509 positive and adversarial trace checks."""
import copy
import pentome_trace_cb509 as T
import pentome_unified_cb508 as U
notes={"subproblem":"Count terminal triangles","assumptions":["Fixed subdivision"],"alternatives":[],"limitations":["Finite mathematical model"]}
q={"operation":"pentome.population","input":{"depth":3}}
a=T.create(q,notes)
v=T.verify(a,True)
assert v["integrity"]=="PASS" and v["source_match"]=="MATCH" and v["replay"]=="MATCH"
assert v["mathematical_proof"]=="NOT ESTABLISHED" and v["origin_authentication"]=="NOT ESTABLISHED" and not v["interpretation_verified"]
def rehash(x):
    x["trace_sha256"]=U.digest({k:v for k,v in x.items() if k!="trace_sha256"})
def mutated(fn):
    x=copy.deepcopy(a);fn(x);return x
for fn in [lambda x:x["request"]["input"].update(depth=4),lambda x:x["interpretation"]["limitations"].append("changed"),lambda x:x["response"].update(execution="NOT COMPUTED"),lambda x:x["sources"].update(fake="bad"),lambda x:x.update(schema="wrong")]:
    assert T.verify(mutated(fn),True)["integrity"]=="FAIL"
b=mutated(lambda x:x["sources"].update({"pentome_candidate.py":"0"*64}));rehash(b)
v=T.verify(b,True);assert v["integrity"]=="PASS" and v["source_match"]=="MISMATCH" and v["replay"]=="NOT RUN"
b=mutated(lambda x:x["response"]["native_response"].update(result={"fabricated":True}));rehash(b)
assert T.verify(b,True)["integrity"]=="FAIL"
b["response"]["receipt"]["response_sha256"]=U.digest({k:v for k,v in b["response"].items() if k!="receipt"});rehash(b)
v=T.verify(b,True);assert v["integrity"]=="PASS" and v["replay"]=="MISMATCH"
b=mutated(lambda x:x["interpretation"]["assumptions"].append("False interpretation"));rehash(b)
v=T.verify(b,True);assert v["replay"]=="MATCH" and not v["interpretation_verified"]
for q in [{"operation":"registry","input":{}},{"operation":"observe.channelCensus","input":{"m":9,"set":[0,2,3,4]}},{"operation":"pentome.retrieve","input":{"depth":100,"index":0}}]:
    assert T.verify(T.create(q,notes),True)["replay"]=="MATCH"
v=T.verify(T.create({"operation":"unknown","input":{}},notes),True)
assert v["integrity"]=="PASS" and v["replay"]=="NOT RUN"
assert T.verify(None)["integrity"]=="FAIL"
print("CB509: 15 trace scenarios passed")
