"""CB-625 Claude. Census of the relation class of every edge in the CB-612 Penrose shared-edge graph and in the
27x27 square-grid control. Runs the preserved CB-612 witness (unedited) on a temporary copy with one counting
statement inserted before its distance computation. Run from repository root:
  python3 -I records/instruments/preservation/claude_cb625_edge_class_census.py
Expected: penroseEdgeClasses [778, ...] (778 of 1037 edges in class H), gridEdgeClasses [1404, 0, 0, 0, 0, 0, 0]."""
import json, pathlib, subprocess, tempfile
src = pathlib.Path('records/instruments/preservation/omega_fusion_cb612.js').read_text()
anchor = "let D=distances(adj),"
assert src.count(anchor) == 1
probe = ("{let h=Array(7).fill(0);for(let i=0;i<n;i++)for(let j of adj[i])if(j>i)h[F.cls[F.idx(F.sub(F.E[j],F.E[i]))]]++;"
         "let g=Array(7).fill(0);for(let i=0;i<n;i++){for(let j of [i%27<26?i+1:-1,i<702?i+27:-1])if(j>=0)"
         "g[F.cls[F.idx(F.sub(F.E[j],F.E[i]))]]++}console.log(JSON.stringify({penroseEdgeClasses:h,gridEdgeClasses:g}))}")
with tempfile.TemporaryDirectory() as d:
    p = pathlib.Path(d, 'x.js'); p.write_text(src.replace(anchor, probe + anchor))
    out = json.loads(subprocess.run(['node', str(p)], capture_output=True, text=True, check=True).stdout.splitlines()[0])
print(json.dumps(out))
assert sum(out['penroseEdgeClasses']) == 1037 and out['penroseEdgeClasses'][0] == 778
assert out['gridEdgeClasses'] == [1404, 0, 0, 0, 0, 0, 0]
print('PASS: class H holds 778/1037 Penrose edges (uniform expectation 104/728) and all 1404 grid edges')
