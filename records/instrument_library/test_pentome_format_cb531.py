import copy
import test_pentome_format_cb529 as F
import pentome_format_cb531 as R
v={"decision":"NONE","reason":"No consequential result","evidence":[],"affected_components":[],"verification":[]}
record={"paper_harvest":copy.deepcopy(v),"assess_assimilation":copy.deepcopy(v)}
out=R.attach(F.out,record)
assert R.check(out,True)["format"]=="PASS",R.check(out,True)
assert R.A.O.verify(out)
assert R.check(F.out)["format"]=="FAIL"
assert R.check(out.replace(R.START,R.START+"\n"+R.START))["format"]=="FAIL"
assert R.check(out.replace("No consequential result","Changed"))["format"]=="FAIL"
for key in record:
    for decision in ("NEW","EXTEND","BOGUS"):
        x=copy.deepcopy(record);x[key]["decision"]=decision
        try: R.attach(F.out,x)
        except ValueError: pass
        else: raise AssertionError("accepted invalid record")
print("CB531: research record regression passed")
