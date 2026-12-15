import datetime,re,copy
import format_check as F
import output_id as O
import pentome_trace_cb525 as T
import pentome_format_cb529 as A
base=F._fill_for_test(F.skeleton("What is time?",date=datetime.date(2026,10,1)))
# Use the repository's filled fixture and attach a valid final ID.
base=re.sub(r"(?m)^OUTPUT ID:.*\n","",base)
marker="CAS-YY = -1/2"
i=base.index(marker)
base=base[:i]+"OUTPUT ID: "+O.output_id(base)+"\n"+base[i:]
assert O.verify(base)
assert not [v for v in F.check(base) if v[0]=="FAIL"],F.check(base)
notes={"subproblem":"Count triangles","assumptions":["Fixed subdivision"],"alternatives":[],"limitations":["Finite model"]}
record=T.create({"operation":"pentome.population","input":{"depth":3}},notes)
payload={"mode":"EXECUTED","record":record}
out=A.attach(base,payload)
assert A.check(out,True)["format"]=="PASS",A.check(out,True)
x,projected=A.parse(out)
assert x==payload
def without_id(s):return re.sub(r"(?m)^OUTPUT ID:.*$","OUTPUT ID:",s).strip()
assert without_id(projected)==without_id(base)
assert O.verify(out)
for p in [{"mode":"RECONSTRUCTED","method":"Recurrence","witness":"1+2=3","limitations":"Hand calculation"},{"mode":"NOT COMPUTED","reason":"No executable"},{"mode":"NOT INVOKED","reason":"No matching operation"}]:
    assert A.check(A.attach(base,p))["format"]=="PASS"
for text in [out.replace(A.START,A.START+"\n"+A.START),out.replace(A.END,""),out.replace('"depth":3','"depth":4'),out.replace("OUTPUT ID: ","BROKEN ID: "),base,out.replace(A.OBS,A.REASONING),out.replace(A.REASONING,"OTHER"),out.replace(A.START,"WRONG")]:
    assert A.check(text,True)["format"]=="FAIL"
for p in [{"mode":"EXECUTED","record":{}},{"mode":"RECONSTRUCTED","method":"x","witness":"","limitations":"x"},{"mode":"NOT COMPUTED","reason":"x","receipt":"fake"},{"mode":"NOT INVOKED","reason":""}]:
    assert A.check(A.attach(base,p))["format"]=="FAIL"
print("CB529: 20 constitutional adapter assertions passed")
