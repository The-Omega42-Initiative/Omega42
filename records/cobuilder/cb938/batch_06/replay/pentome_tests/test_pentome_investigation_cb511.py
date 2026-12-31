"""CB511 open engineering challenge, not a blind comparative AI trial."""
import json, pathlib
import pentome_trace_cb509 as T
import pentome_unified_cb508 as U
OUT=pathlib.Path("CB511_TRACES.json")
traces=[]
def run(op,p,sub,assumptions,alternatives,limits):
    q={"operation":op,"input":p}
    a=T.create(q,{"subproblem":sub,"assumptions":assumptions,"alternatives":alternatives,"limitations":limits})
    v=T.verify(a,True)
    assert v["integrity"]=="PASS" and v["source_match"]=="MATCH" and v["replay"]=="MATCH",(op,v)
    traces.append(a)
    return a["response"]["native_response"]
def fib(n):
    a,b=0,1
    for _ in range(n): a,b=b,a+b
    return a
N=fib(201)
p=run("pentome.population",{"depth":100},"Determine exact search space",["Type-zero golden root"],[],["Population recurrence, not physical space"])
assert p["result"]["counts"]==[N,fib(202)]
# Four sparse faults, arbitrary signed values, exact interval-energy oracle.
faults=[[0,7],[N//7,-11],[N//2+12345,13],[N-1,-17]]
a=run("pentome.residual",{"depth":100,"values":faults},"Locate four sparse anomalies",["Known baseline","Exact squared interval-sum and signed leaf oracle"],["Balanced binary partition"],["Synthetic oracle; no real sensor; generator receives truth internally"])
b=a["result"]
expected={str(i):v for i,v in faults}
assert all(b[m]["found"]==expected for m in ("hierarchy","binary"))
print("POPULATION",N)
print("SPARSE",json.dumps({"faults":faults,"hierarchy":b["hierarchy"]["reads"],"binary":b["binary"]["reads"]}))
# Independent address reconstruction and exact centroid witness at an extreme index.
p=run("pentome.retrieve",{"depth":100,"index":N//2+12345},"Find exact geometric address",["Known golden subdivision"],[],["Affine geometry only"])
# Independent cross-representation identity: a+b sqrt5 -> (a-b)+2b phi; y basis -z^3.
c=run("pentome.cyclotomic_retrieve",{"depth":100,"index":N//2+12345},"Cross-representation check",["Same ordered subdivision"],["Affine representation"],["Same underlying topology"])
# Cross-representation comparison, exact rational arithmetic.
from fractions import Fraction as F
# y*(-z^3) = -(d-e)z^3 +2e(z^5+z^6) = 2e+2e*z+(-d+e)z^3
def embed(point):
    (a,b),(d,e)=[tuple(map(F,v)) for v in point]
    return [a-b+2*e,2*e,-2*b,-2*b-d+e]
assert [embed(v) for v in p["result"]["vertices"]]==c["result"]["vertices"]
assert embed(p["result"]["centroid"])==[F(v,c["result"]["centroid_denominator"]) for v in c["result"]["centroid_numerator"]]
print("CROSS_REPRESENTATION: all 12 vertex coefficients and 4 centroid coefficients match exactly")
print("AFFINE",json.dumps(p["result"]))
print("CYCLOTOMIC",json.dumps(c["result"]))
# A redundant modular sensor network: exactly one corrupted edge.
z=[0,2,5,1,7,4];m=9
edges=[[i,j,(z[j]-z[i])%m] for i in range(6) for j in range(i+1,6)]
truth=8;old=edges[truth][2];edges[truth][2]=(old+3)%m
g=run("pentome.graph",{"vertices":6,"modulus":m,"edges":edges,"repair":True},"Identify one inconsistent edge",["Connected complete graph","At most one changed observed edge"],["Other compatible repairs"],["Only additive modular model"])
assert g["result"]["single_edge_repairs"]==[{"edge":truth,"replacement":old}],g
print("GRAPH",json.dumps({"observed":edges,"repairs":g["result"]["single_edge_repairs"],"violations":g["result"]["violations"]}))
# Negative control: sparse triangle cannot identify a unique faulty edge.
g2=run("pentome.graph",{"vertices":3,"modulus":9,"edges":[[0,1,2],[1,2,3],[0,2,8]],"repair":True},"Challenge uniqueness under reduced evidence",["At most one changed observed edge"],["All three edges"],["No independent anchor"])
assert len(g2["result"]["single_edge_repairs"])==3
print("NEGATIVE_CONTROL",json.dumps(g2["result"]["single_edge_repairs"]))
# Independent arithmetic checks of graph repairs: enumerate every possible replacement and potentials.
import itertools
for E,n,G in [(edges,6,g),( [[0,1,2],[1,2,3],[0,2,8]],3,g2)]:
    candidates=set()
    for rest in itertools.product(range(9),repeat=n-1):
        w=(0,)+rest
        bad=[(i,(w[v]-w[u])%9) for i,(u,v,d) in enumerate(E) if (w[v]-w[u])%9!=d]
        if len(bad)==1:candidates.add(bad[0])
    assert candidates=={(x["edge"],x["replacement"]) for x in G["result"]["single_edge_repairs"]}
OUT.write_text(json.dumps(traces,indent=2)+"\n")
print("CB511 PASS: six executed and replayed traces; independent Fibonacci and graph witnesses")
