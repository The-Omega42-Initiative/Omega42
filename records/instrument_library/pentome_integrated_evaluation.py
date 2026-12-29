"""Integrated evaluation adapter; Python 3 and Node.js required.
Preserves the existing v0.4 dispatcher. No release qualification implied."""
import json
import subprocess
from pathlib import Path
import pentome_candidate_v04 as legacy

GEOMETRY = Path(__file__).with_name("pentome_geometry_v03.js")
OPS = {"vortex_classes", "joint_orbits", "coherence", "penrose_trace",
       "penrose_reconstruct", "authenticate", "select", "certify_table"}
JS = "const fs=require('fs');const m=require(process.argv[1]);console.log(JSON.stringify(m.execute(JSON.parse(fs.readFileSync(0,'utf8')))));"

def execute(request):
    if not isinstance(request, dict):
        return {"execution": "NOT COMPUTED", "error": "request must be an object"}
    if request.get("op") == "geometry_registry":
        request = {"op": "registry"}
    elif request.get("op") not in OPS:
        return legacy.execute(request)
    try:
        result = subprocess.run(["node", "-e", JS, str(GEOMETRY.resolve())],
                                input=json.dumps(request), text=True,
                                capture_output=True, timeout=60, check=True)
        return json.loads(result.stdout)
    except (OSError, subprocess.SubprocessError, ValueError) as exc:
        return {"execution": "NOT COMPUTED", "error": str(exc)}

if __name__ == "__main__":
    import sys
    print(json.dumps(execute(json.load(sys.stdin))))
