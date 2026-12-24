"""predict_listed.py -- writes answers.json from the criterion (algebraic invariants only; no orbit data of listed systems).
Criterion (REPORT.md section 4):
 generic (p !| beta^2-4), N = ord(A mod p), w = v_p(A^N - I):
   N = 3      : equal at all depths iff j > w; else differs first at depth j+1            [proved]
   N >= 4     : equal at all depths if 2j > w [proved]; if 2j < w differs first at 2j+1 [proved for beta=1-type, conj. otherwise];
                2j = w: N != 4 differs at 2j+1 (observed), N = 4 depends on p (observed)
 parabolic (beta = 2 mod p), s = v(beta-2): j <= s -> differs at j+1 (extra fixed point (2-beta)/c) [proved]
   j > s: p >= 5 equal (observed); p = 3: N=3 near-resonance, w = v(beta+1): w >= 3 differs at j+1 [deduced], w = 2 differs at j+2 (observed, 5/5)
 ramified (beta = -2 mod p): equal at depth 2 for j = 1 [proved]; extra exact 2-cycle iff v(beta+2) >= 2j and (beta+2)(beta-6)/c^2
   is a nonzero square -> differs (first at 2j+1 when v(beta+2) = 2j); p = 3 exact order 6 (beta = 1): differs at 2j+1 [deduced]."""
import json
from invariants import inv
CASES = json.load(open('cases.json'))
# per-case decision, reason, confidence (see REPORT.md table; the special p = 3 cases are decided by the deductions in REPORT.md s.5)
special = {
 'Q2-01': (False, 3, 0.90, 'p=3 ramified, beta=1 exact order 6: F^6-id = 9 P2 + 27(...), P2 != 0 mod 3 (orbit_sum_algebra.py + unlisted beta=19)'),
 'Q2-02': (False, 5, 0.87, 'as Q2-01 with c=9: F^6-id = 81 P2 + 3^6(...); periods 1,2,3 counted equal; differs at 2j+1=5'),
 'Q2-03': (True, None, 0.80, 'p=3 ramified w=1, v(beta+2)=1: no extra 2-cycle; analogs 13,22,31,40,49,58,67,76,85 all equal'),
 'Q2-04': (False, 3, 0.88, 'p=3 ramified v(beta+2)=2=2j, (beta+2)(beta-6)/9=1 square: exact 2-cycle (-1,-2)<->(-2,-1); period-2 count 27 vs 9 at depth 3'),
 'Q2-06': (False, 4, 0.87, 'p=3 parabolic s=1<j=2, w=v(beta+1)=2: depth 3 equal (orbit-sum deduction), analogs 17,35,44,62,71 all differ first at 4'),
 'Q2-08': (False, 3, 0.88, 'p=3 parabolic s=1<j=2, w=3: A^3=I mod 27 but orbit sum S=g(2b+g,-b) != 0: differs at depth 3'),
 'Q2-12': (True, None, 0.88, 'ramified p=5, v(beta+2)=1<2j: depth 2 proved equal; analogs (p=5,7,11,13) 9/9 equal'),
 'Q2-22': (True, None, 0.88, 'ramified p=7, v(beta+2)=1<2j: depth 2 proved equal; analogs 9/9 equal'),
}
Q2 = {}; why = {}
for cs in CASES:
    i = cs['id']; d = inv(cs['p'], cs['beta']); j = cs['j']; K = cs['K']
    if i in special:
        eq, fd, cf, r = special[i]
    elif d['type'] == 'parabolic' and j <= d['vbm2']:
        eq, fd, cf, r = False, j + 1, 0.97, 'parabolic j<=v(beta-2): extra fixed point (2-beta)/c (proved)'
    elif d['type'] == 'generic' and d['N'] == 3:
        if j <= d['w']: eq, fd, cf, r = False, j + 1, 0.95, 'N=3, j<=w=%s: orbit sum P1_3 != 0 (proved)' % d['w']
        else: eq, fd, cf, r = True, None, 0.95, 'N=3, j>w (proved)'
    elif d['type'] == 'generic':
        if 2 * j > d['w']: eq, fd, cf, r = True, None, 0.95, 'N=%d, 2j>w=%s: direct p-power stability (proved)' % (d['N'], d['w'])
        else: eq, fd, cf, r = False, 2 * j + 1, 0.95, 'N=%d, w=%s >= 2j: twist (beta=1: P2_6 != 0 mod p, proved)' % (d['N'], d['w'])
    else:
        raise SystemExit('undecided ' + i)
    if fd is not None and fd > K: eq, fd = True, None
    Q2[i] = {'equal': eq, 'first_depth': fd, 'confidence': cf}; why[i] = r
Q3 = open('Q3.txt').read().strip()
ans = {'Q1a': '-(beta-2)^3*(beta+1)^2', 'Q1b': '-beta^2*(beta-2)^3*(beta+2)^3', 'Q2': Q2, 'Q3': Q3}
json.dump(ans, open('answers.json', 'w'), indent=1, ensure_ascii=False)
for i in Q2: print(i, Q2[i], '|', why[i])
