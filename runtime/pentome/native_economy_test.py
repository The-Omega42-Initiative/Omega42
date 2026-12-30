import os as _os, sys as _sys; _sys.path.insert(0, _os.path.dirname(_os.path.abspath(__file__)))  # runs under python -I from any directory (CB-914)
from native_economy import plan
for k,m in enumerate([2,5,14,41],1):
    for o,p,v,e,expected in [(10,1,10,True,"RAW"),(10,1,0,False,"PROPAGATE"),(1,2,0,False,"RAW"),(10,1,2,True,"PROPAGATE")]:
        r=plan(k,o,p,v,e)
        if r["orbits"]!=m or r["selected"]!=expected: raise RuntimeError(r)
        print("ECONOMY PASS",r)
print("ECONOMY 16/16")
