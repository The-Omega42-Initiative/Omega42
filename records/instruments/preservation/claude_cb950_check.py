#!/usr/bin/env python3
"""claude_cb950_check.py -- CB-950 (scheduled CBX-1 run, 1 January 2027).

Independent recomputation of ChatGPT's P0117 package recommendations
(records/cobuilder/2027-01-01_chatgpt_p0117_package_recommendations.md, aa0fd8b1):

  A. L-414 defect in tools/srcas_run.py: profile() recomputes the digest from the
     quoted domain and never reads the recorded DOMAIN SHA-256, so a stale digest
     passes. Shown by replay, then a PROPOSED stored-digest check is exercised on a
     copy of profile() (this script does not edit tools/srcas_run.py).
  B. Pointer text ("as printed above") is taken as the domain by domain_of().
  C. Finite transfer criterion: f is recoverable from g iff f is constant on each
     fibre of g; T(a,b) = (b, a+b) mod 9, exhaustive over all 81 states.
  D. Channel criteria: one-way certainty P E*(Q) P = P; preservation E*(P) = P;
     Bell readout and reset examples, with trace preservation checked.
  E. Entropy figures: log2 7 and the MF-193 first reading class sizes 8,10,11,11,12,12,17.

Run from the repository root: python3 records/instruments/preservation/claude_cb950_check.py
Standard library plus numpy (for D only).
"""
import importlib.util, math, os, re, sys, tempfile
ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..', '..'))
ok = True


def report(name, good):
    global ok
    ok &= bool(good)
    print('  %-70s %s' % (name, 'OK' if good else 'MISMATCH'))


spec = importlib.util.spec_from_file_location('runner', os.path.join(ROOT, 'tools/srcas_run.py'))
R = importlib.util.module_from_spec(spec); spec.loader.exec_module(R)

print('A. Stored-digest check (L-414)')
q = 'Which record survives the test?'
h = R.CR.domain_sha256(q); stale = R.CR.domain_sha256(q + ' Extra.')
d = tempfile.mkdtemp()


def write(label, body):
    p = os.path.join(d, label + '.txt'); open(p, 'w', encoding='utf-8').write(body); return p


good = write('good', 'DOMAIN VERBATIM: %s\nDOMAIN SHA-256: %s\n' % (q, h))
bad = write('stale', 'DOMAIN VERBATIM: %s\nDOMAIN SHA-256: %s\n' % (q, stale))
nodig = write('nodig', 'DOMAIN VERBATIM: %s\n' % q)
txt, _ = R.srcas(R.profile(good), R.profile(bad), 'good', 'stale')
report('current runner lets the stale digest PROCEED (defect reproduced)', 'VERDICT: PROCEED' in txt)


def recorded_digest(text):
    m = re.search(r'^\s*\**DOMAIN SHA-256:?\**\s*([0-9a-fA-F]{64})\s*$', text, re.M)
    return m.group(1).lower() if m else None


def profile_checked(path):
    """PROPOSED: profile() plus a comparison of the recorded digest with its own quotation."""
    P = R.profile(path); rec = recorded_digest(P['text'])
    P['recorded'] = rec
    P['digest_ok'] = None if rec is None else (rec == P['hash'])   # None: no digest recorded (separate remediation path)
    return P


def srcas_checked(A, B, an, bn):
    bad = [(n, X) for n, X in ((an, A), (bn, B)) if X['digest_ok'] is False]
    if bad:
        lines = ['SR-CAS -- %s with %s' % (an, bn)]
        for n, X in bad:
            lines.append('  %s: RECORDED %s | RECONSTRUCTED %s | REASON: recorded digest does not match the quoted domain (L-414)' % (n, X['recorded'], X['hash']))
        lines.append('  MATCH: NO | VERDICT: HALT -- STORED DIGEST MISMATCH (no pair score is computed)')
        return '\n'.join(lines), None
    return R.srcas(A, B, an, bn)


t_ok, v_ok = srcas_checked(profile_checked(good), profile_checked(good), 'good', 'good')
t_bad, v_bad = srcas_checked(profile_checked(good), profile_checked(bad), 'good', 'stale')
t_nd, v_nd = srcas_checked(profile_checked(good), profile_checked(nodig), 'good', 'nodig')
report('proposed check: same digest PROCEEDs with scores', 'PROCEED' in t_ok and v_ok is not None)
report('proposed check: stale digest HALTs, pair scores suppressed', 'HALT' in t_bad and v_bad is None and 'T1' not in t_bad)
report('proposed check: HALT names recorded and reconstructed digests', stale in t_bad and h in t_bad)
report('proposed check: no recorded digest keeps the existing path (not a HALT here)', v_nd is not None)

print('B. Pointer text')
ptr = R.domain_of('QUESTION VERBATIM: %s\nDOMAIN VERBATIM: as printed above (L-512)\n' % q)
report('current domain_of() returns the pointer as the domain (defect reproduced)', ptr == 'as printed above (L-512)')
POINTER = re.compile(r'^\s*as (printed|given|stated|quoted) (above|below)\b', re.I)
report('proposed pointer test recognizes it (so it is never hashed as the question)', bool(POINTER.match(ptr)) and not POINTER.match(q))

print('C. Finite transfer criterion, exhaustive over Z9 x Z9')
S = [(a, b) for a in range(9) for b in range(9)]
T = lambda x: (x[1], (x[0] + x[1]) % 9)


def recoverable(f, g):
    fib = {}
    for x in S:
        fib.setdefault(g(x), set()).add(f(x))
    return all(len(v) == 1 for v in fib.values())


report('T is a bijection of the 81 states', len({T(x) for x in S}) == 81)
report('first value a is recoverable from (a, a+b)', recoverable(lambda x: x[0], lambda x: (x[0], (x[0] + x[1]) % 9)))
report('(a, a+b) recovers the whole state: 81 of 81', recoverable(lambda x: x, lambda x: (x[0], (x[0] + x[1]) % 9)))
report('the sum a+b alone does not recover a', not recoverable(lambda x: x[0], lambda x: (x[0] + x[1]) % 9))
fib = {}
for x in S:
    fib.setdefault((x[0] + x[1]) % 9, set()).add(x[0])
c = sorted(fib)[0]; a1, a2 = sorted(fib[c])[:2]
report('a witness pair with equal sum and different first value exists: (%d,%d), (%d,%d)' % (a1, (c - a1) % 9, a2, (c - a2) % 9), a1 != a2)

print('D. Channel criteria')
try:
    import numpy as np
    a, b, cc, dd = np.eye(4); outer = lambda v: np.outer(v, v.conj())
    bell = [outer(v) / 2 for v in (a + dd, a - dd, b + cc, b - cc)]
    reset = [np.array([[1., 0], [0, 0]]), np.array([[0., 1], [0, 0]])]

    def crit(K, P, Q):
        tp = np.allclose(sum(k.conj().T @ k for k in K), np.eye(len(P)), atol=1e-12)
        D = sum(k.conj().T @ Q @ k for k in K)
        return tp, np.allclose(P @ D @ P, P, atol=1e-12), np.allclose(D, P, atol=1e-12)

    A = np.diag([1., 0, 0, 1]); Z = np.diag([1., 0, 1, 0]); P0 = np.diag([1., 0])
    report('Bell readout, agreement projector: TP, one-way, preserved', crit(bell, A, A) == (True, True, True))
    report('Bell readout, first-memory-zero projector: TP, not one-way, not preserved', crit(bell, Z, Z) == (True, False, False))
    report('reset to zero: TP, one-way, not preserved', crit(reset, P0, P0) == (True, True, False))
except ImportError:
    print('  numpy unavailable: D NOT RUN')

print('E. Entropy figures')
sizes = [8, 10, 11, 11, 12, 12, 17]
H = -sum((s / 81) * math.log2(s / 81) for s in sizes)
report('class sizes sum to 81', sum(sizes) == 81)
report('uniform-prior entropy of the seven classes = 2.773767 bits (%.9f)' % H, abs(H - 2.773767) < 5e-7)
report('seven-symbol bound log2 7 = 2.807355 bits (%.9f)' % math.log2(7), abs(math.log2(7) - 2.807355) < 5e-7)
report('the bound exceeds the class entropy', math.log2(7) > H)

print('F. Reconciliation class P4: exact bounds behind CB-001 and CB-007')
report('CB-001 lower bound: 7^2 = 49 < 81 <= 343 = 7^3, so three seven-symbol observations are needed', 7**2 < 81 <= 7**3)
rmin = [next(r for r in range(1, 50) if 7**r >= 9**k) for k in range(1, 6)]
report('CB-007: least r with 7^r >= 9^k is 2, 3, 4, 5, 6 for k = 1..5 (exact integers)', rmin == [2, 3, 4, 5, 6])
report('CB-007: the float formula ceil(k log_7 9) agrees for k = 1..40', all(math.ceil(k * math.log(9, 7)) == next(r for r in range(1, 200) if 7**r >= 9**k) for k in range(1, 41)))
digits = lambda n, r: tuple((n // 7**i) % 7 for i in range(r))
report('CB-007 attainment: base-7 digits of the index separate all 9^k states with r_min observers (k = 1..4)', all(len({digits(n, rmin[k - 1]) for n in range(9**k)}) == 9**k for k in range(1, 5)))
try:
    import numpy as np
    n = 24; Lc = 2 * np.eye(n) - np.roll(np.eye(n), 1, 0) - np.roll(np.eye(n), -1, 0)
    U = np.roll(np.eye(n), 1, 0); good2 = True
    for alpha in (0.5, 1.0, 3.0):
        C = np.linalg.inv(np.eye(n) + alpha * Lc / 4)
        ev = np.sort(np.linalg.eigvalsh(C)); want = np.sort([1 / (1 + alpha * math.sin(math.pi * j / 24) ** 2) for j in range(n)])
        good2 &= np.allclose(ev, want) and np.allclose(C, C.T) and ev.min() > 0 and ev.max() <= 1 + 1e-12 and np.allclose(C @ U, U @ C)
    report('CB-002: (I + alpha L/4)^-1 on the 24-cycle: spectrum 1/(1 + alpha sin^2(pi j/24)), self-adjoint, positive, contraction, commutes with U', good2)
except ImportError:
    print('  numpy unavailable: CB-002 NOT RUN')

print('CB-950 CHECK: %s' % ('PASS' if ok else 'FAIL'))
sys.exit(0 if ok else 1)
