# Exercise pentome_integrated_evaluation.py (geometry path) with a stub for the legacy v0.4 dispatcher
import sys, types, json, os
d=os.path.join(os.path.dirname(os.path.abspath(__file__)),'replay','pentome_geometry_v03')
stub=types.ModuleType('pentome_candidate_v04');stub.execute=lambda r:{"execution":"LEGACY_STUB","op":r.get("op")}
sys.modules['pentome_candidate_v04']=stub;sys.path.insert(0,d)
import pentome_integrated_evaluation as P
r1=P.execute({"op":"joint_orbits","params":{"depth":2,"state":[2,5]}})
r2=P.execute({"op":"geometry_registry"})
r3=P.execute({"op":"native"});r4=P.execute("bad")
print(json.dumps({"joint_orbitSize":r1["result"]["orbitSize"],"version":r1["version"],"registry_has_certify":"certify_table" in r2["result"]["operations"],"legacy_route":r3,"bad_request":r4}))
