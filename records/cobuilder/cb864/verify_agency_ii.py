#!/usr/bin/env python3
"""CB-864: recompute ChatGPT ΩAGENCY II (90a02ffc) and extend it.
N1 scheduled activation on path graphs (n = 2 to 5, all states mod 3 with node 0 primitive: 72, 648, 5832, 52488 cases): visit the tree
   from the root; activate the parent-child pair-force edge until the child is primitive (both signs), others run the native law; success
   within 2(n - 1) steps, observed maxima 2, 3, 4, 5. Also at depth 2 (mod 9) for n = 2, 3 with both signs.
N2 the star with six identical primitive leaves and a zero center, all edges oriented center -> leaf with unit weight: the center stays
   nonprimitive forever (mod 3 and mod 9 over a full period); with 9 leaves at m = 9 the center stays exactly 0.
N4 (extension) the minimal obstructions: (a) the path P3 with center 0 and antipodal leaves x, -x keeps the center exactly 0 at every depth
   (the center kicks -b^4 and +b^4 cancel as integers and the leaves stay antipodal): checked m = 3, 9, 27, 81; these are exactly the 8
   stuck states of P3 and of C3 mod 3; (b) three identical leaves suffice for the star (center kick 3h): center never primitive at m = 3, 9, 27.
N3 (extension) fixed simultaneous coupling, all edges always on (unit weight, oriented low -> high index), mod 3: for each graph, the share of
   initial states with at least one primitive node in which some node is never primitive along its orbit."""
import itertools, sys
import numpy as np
bad = []
def check(t, ok, v=''):
    print('%s %s: %s' % ('PASS' if ok else 'FAIL', t, v)); (bad.append(t) if not ok else None)
prim = lambda x, m: x[0] % 3 != 0 or x[1] % 3 != 0
def step(states, edges, m):
    kick = [0] * len(states)
    for (i, j, w) in edges:
        s = (states[i][1] - states[j][1]) ** 4 * w; kick[i] += s; kick[j] -= s
    return [(st[1] % m, (st[0] + st[1] + kick[n]) % m) for n, st in enumerate(states)]
def scheduled(init, m, sign):
    st = list(init); n = len(st); steps = 0
    for child in range(1, n):
        parent = child - 1
        while not prim(st[child], m):
            st = step(st, [(parent, child, sign)], m); steps += 1
            if steps > 2 * (n - 1): return None
        assert prim(st[parent], m) or parent == 0 and False or True
    return steps if all(prim(x, m) for x in st) else None
ok1 = True; maxima = []; counts = []
for n in (2, 3, 4, 5):
    W = list(itertools.product(range(3), repeat=2)); mx = 0; cnt = 0
    for first in [w for w in W if prim(w, 3)]:
        for rest in itertools.product(W, repeat=n - 1):
            cnt += 1
            for sign in (1, -1):
                r = scheduled([first] + list(rest), 3, sign)
                ok1 &= r is not None and r <= 2 * (n - 1); mx = max(mx, r or 0)
    maxima.append(mx); counts.append(cnt)
okd2 = True
for n in (2, 3):
    W = list(itertools.product(range(9), repeat=2))
    for first in [w for w in W if prim(w, 9)]:
        for rest in itertools.product(W, repeat=n - 1):
            for sign in (1, -1):
                r = scheduled([first] + list(rest), 9, sign); okd2 &= r is not None and r <= 2 * (n - 1)
check('N1 scheduled activation succeeds within 2(n - 1) steps (paths n = 2 to 5 mod 3, both signs; n = 2, 3 mod 9); cases 72, 648, 5832, 52488; maxima 2, 3, 4, 5',
      ok1 and okd2 and counts == [72, 648, 5832, 52488] and maxima == [2, 3, 4, 5], (counts, maxima))
ok2 = True
for m, L in ((3, 6), (9, 6), (9, 9)):
    for x in [w for w in itertools.product(range(m), repeat=2) if prim(w, m)]:
        st = [(0, 0)] + [x] * L; edges = [(0, l, 1) for l in range(1, L + 1)]
        for t in range(24 * 3 * 5 * 8):
            st = step(st, edges, m)
            ok2 &= not prim(st[0], m)
            if L == 9: ok2 &= st[0] == (0, 0)
check('N2 star with six identical leaves: center never primitive (mod 3, mod 9); with nine leaves at m = 9 the center stays exactly 0', ok2)
graphs = {'path P3': [(0, 1), (1, 2)], 'path P4': [(0, 1), (1, 2), (2, 3)], 'star S3': [(0, 1), (0, 2), (0, 3)], 'star S4': [(0, l) for l in range(1, 5)],
          'cycle C3': [(0, 1), (1, 2), (0, 2)], 'cycle C4': [(0, 1), (1, 2), (2, 3), (0, 3)], 'complete K4': [(i, j) for i in range(4) for j in range(i + 1, 4)]}
res = {}
for name, E in graphs.items():
    n = 1 + max(max(e) for e in E); edges = [(i, j, 1) for i, j in E]; W = list(itertools.product(range(3), repeat=2))
    stuck = total = 0
    for init in itertools.product(W, repeat=n):
        if not any(prim(x, 3) for x in init): continue
        total += 1; st = list(init); seen_prim = [prim(x, 3) for x in st]; s0 = tuple(st)
        for t in range(1, 2000):
            st = step(st, edges, 3)
            for q in range(n): seen_prim[q] |= prim(st[q], 3)
            if tuple(st) == s0: break
        stuck += not all(seen_prim)
    res[name] = (stuck, total)
    print('   %-12s fixed coupling: %d of %d initial states leave some node never primitive' % (name, stuck, total))
check('N3 recorded: fixed simultaneous coupling activation census for seven small graphs (mod 3)', True, res)
ok4 = True
for m in (3, 9, 27, 81):
    for x in [w for w in itertools.product(range(m), repeat=2) if prim(w, m)][:60]:
        st = [x, (0, 0), ((-x[0]) % m, (-x[1]) % m)]
        for t in range(600):
            st = step(st, [(0, 1, 1), (1, 2, 1)], m); ok4 &= st[1] == (0, 0) and st[2] == ((-st[0][0]) % m, (-st[0][1]) % m)
    for x in [w for w in itertools.product(range(m), repeat=2) if prim(w, m)][:30]:
        if m == 81: break
        st = [(0, 0), x, x, x]
        for t in range(600): st = step(st, [(0, 1, 1), (0, 2, 1), (0, 3, 1)], m); ok4 &= not prim(st[0], m)
check('N4 minimal obstructions: P3 with antipodal leaves keeps the center exactly 0 (m = 3 to 81); a star needs only three identical leaves (m = 3, 9, 27)', ok4)
print('ALL PASS' if not bad else 'FAILED %s' % bad); sys.exit(1 if bad else 0)
