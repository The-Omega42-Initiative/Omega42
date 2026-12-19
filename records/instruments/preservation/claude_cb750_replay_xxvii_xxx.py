#!/usr/bin/env python3
"""CB-750: replay of Geometry XXX (receipt binding, 320 cases) and of XXVII's periodic single-error locator,
written from the records' statements. Run: python3 claude_cb750_replay_xxvii_xxx.py"""
import random, sys
res = []
def check(n, ok, d=''): res.append(ok); print(('PASS ' if ok else 'FAIL ') + n + ((' :: ' + d) if d else ''))
# ---- XXX ----
REQ = {'theorem': 'proof', 'empirical': 'evidence', 'executed': 'execution', 'independent': 'verification', 'approved': 'authority'}
sup = 0; agree = True; per = {}
for kind, typ in REQ.items():
    for m in range(64):
        rid = 'r' if m & 1 else 's'; rtype = typ if m & 2 else 'other'; subj = 'p' if m & 4 else 'q'
        scope = 'mod9' if m & 8 else 'mod27'; status = 'valid' if m & 16 else 'revoked'; actor = 'B' if m & 32 else 'A'
        r = dict(id=rid, type=rtype, subject=subj, scope=scope, status=status, actor=actor)
        c = dict(kind=kind, subject='p', scope='mod9', author='A', receipt='r')
        ok = (r['id'] == c['receipt'] and r['type'] == typ and r['subject'] == c['subject'] and r['scope'] == c['scope']
              and r['status'] == 'valid' and not (typ == 'verification' and r['actor'] == c['author']))
        oracle = (m & 31) == 31 and (kind != 'independent' or bool(m & 32))
        agree &= ok == oracle; sup += ok; per[kind] = per.get(kind, 0) + ok
check('XXX: 320 cases agree with the oracle; 9 supported, 311 unresolved', agree and sup == 9, str(per))
# ---- XXVII periodic locator ----
def locate_all(n):
    # x: vertex potentials; edges step1 (j -> j+1) and step2 (j -> j+2) mod n, label = x[v] - x[u]
    rng = random.Random(n); x = [rng.randrange(-50, 50) for _ in range(n)]
    e1 = [x[(j + 1) % n] - x[j] for j in range(n)]; e2 = [x[(j + 2) % n] - x[j] for j in range(n)]
    def resid(a, b): return [a[i] + a[(i + 1) % n] - b[i] for i in range(n)]
    ok = True; tests = 0
    for which in (1, 2):
        for j in range(n):
            for d in (-3, -1, 1, 3):
                a, b = e1[:], e2[:]
                (a if which == 1 else b)[j] += d
                r = resid(a, b); nz = [i for i in range(n) if r[i]]
                # sparse rule: step1 edge j -> residuals j-1, j with +d; step2 edge j -> residual j with -d
                if len(nz) == 2:
                    i0 = nz[0] if (nz[0] + 1) % n == nz[1] else nz[1]
                    guess = (1, (i0 + 1) % n, r[i0])
                elif len(nz) == 1:
                    guess = (2, nz[0], -r[nz[0]])
                else:
                    guess = None
                ok &= guess == (which, j, d); tests += 1
    return ok, tests
for n in (9, 27, 81, 243):
    ok, t = locate_all(n)
    check('XXVII n=%d: every single error located and sized by the direct sparse rule (no dictionary)' % n, ok, '%d tests' % t)
print('%d/%d PASS' % (sum(res), len(res))); sys.exit(0 if all(res) else 1)
