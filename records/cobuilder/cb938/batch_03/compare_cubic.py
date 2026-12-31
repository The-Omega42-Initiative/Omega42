# Compare cubic_graphs.out sector tables with the JSON arrays printed in the CB-309 and CB-310 records.
import json, re, os
H = os.path.dirname(os.path.abspath(__file__)); R = os.path.join(H, '..', '..')
mine = json.load(open(os.path.join(H, 'cubic_graphs.out')))
def arr(fname, start):
    t = open(os.path.join(R, fname)).read(); i = t.index(start); j = t.index('[{"e":0', i)
    depth = 0
    for k in range(j, len(t)):
        depth += t[k] == '['; depth -= t[k] == ']'
        if depth == 0: return json.loads(t[j:k+1])
r309 = arr('2026-12-10_chatgpt_cb309_accessible_geometry.md', 'sector breakdown')
r310 = arr('2026-12-10_chatgpt_cb310_covariant_accessibility.md', 'Full sector results')
m309, m310 = mine['cb309']['sectors'], mine['cb310']['sectors']
d = []
for row in r309:
    for k, v in row.items():
        if k == 'e': continue
        mv = m309[str(row['e'])].get(k, 0)
        if mv != v: d.append(('309', row['e'], k, v, mv))
map310 = {"reduced": "reducedStates", "components": "components", "fullComponents": "fullComponents", "fullStates": "fullStates", "mixedStates": "fullBothStates", "largest": "largest", "largestFull": "largestFull"}
for row in r310:
    for k, v in row.items():
        if k == 'e': continue
        mv = m310[str(row['e'])].get(map310[k], 0)
        if mv != v: d.append(('310', row['e'], k, v, mv))
print(json.dumps({"cells_compared": len(r309)*10 + len(r310)*7, "differences": d, "classification": mine['cb310']['classification']}))
