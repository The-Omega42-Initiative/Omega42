"""CB-874: a native selection of the interaction (P0108 §14 items 1-2, test T1).
Proposed principles (P):
  N1 relational: the kicks obey the third law, (g, -g), and depend only on the separation x = b - d;
  N2 Hamiltonian at both places: g = G'(x) with G a polynomial with 3-integral coefficients;
  N3 covariant under the native doubling D = 2I = A^2 - A + I: f(2x) = lambda f(x) (homogeneity);
  N4 faithful at depth 1: modulo 3 the force is not an affine function (it does not counterfeit a
     change of the native linear law);
  N5 minimal degree.
S1 (D) among monomial forces x^r, r = 1..8: G = x^(r+1)/(r+1) is 3-integral iff 3 does not divide r + 1;
   x^r mod 3 is affine iff r is odd; the least r passing both is 4.
S2 (D) N3 forces a monomial: f(2x) = lambda f(x) as polynomials of degree <= 8 has only monomial solutions.
S3 (X) N3 is needed: adding 3-divisible lower terms 3(beta x^2 + alpha x^3) to eps x^4 changes the cycle
   census of the relative world mod 27 and 81 for most (alpha, beta) (relative world F(u, v) = (v, u + v + 2 f(v))).
S4 (D) eps b d fails N1 and N2 (Jacobian [[eps d, eps b], [eps d, eps b]] not symmetric); a common kick
   g(b + d) fails N1; the pair force eps (b - d)^4 passes N1, N2 (G = eps (b - d)^5 / 5).
S5 (D, X) N1 gives covariance: adding a native solution (p, q) -> (q, p + q) to both worlds maps solutions of
   the pair-force joint map to solutions (all states mod 9, r = 4); eps b d does not.
S6 (X) at r = 4 the coupling classes (cosets of <8>) are eps mod 9 up to sign: {+-1}, {+-2}, {+-4}, at mod 27, 81.
"""
import sys, itertools, subprocess
import sympy as sp
res = []
def check(name, ok, note=''):
    res.append(ok); print(('PASS' if ok else 'FAIL'), name + ':', note, flush=True)
x, b, d, eps = sp.symbols('x b d eps')
rows = []
for r in range(1, 9):
    integral = (r + 1) % 3 != 0
    vals = [pow(t, r, 3) for t in range(3)]
    affine = (vals[2] - vals[1]) % 3 == (vals[1] - vals[0]) % 3
    rows.append((r, integral, affine))
least = min(r for r, i, a in rows if i and not a)
check('S1 least monomial degree with 3-integral potential and non-affine depth-1 force', least == 4,
      '; '.join('r=%d integral=%s affine-mod-3=%s' % t for t in rows))
cs = sp.symbols('c0:9'); lam = sp.symbols('lam')
f = sum(c * x ** j for j, c in enumerate(cs))
eqs = sp.Poly(sp.expand(f.subs(x, 2 * x) - lam * f), x).all_coeffs()
# for each j: c_j (2^j - lam) = 0, so a nonzero c_j forces lam = 2^j; two nonzero c_j would need 2^i = 2^j
ok = all(sp.simplify(e - sp.expand(cs[j] * (2 ** j - lam))) == 0 for j, e in enumerate(reversed(eqs))) and len({2 ** j for j in range(9)}) == 9
check('S2 homogeneity under doubling forces a monomial (c_j (2^j - lambda) = 0, powers 2^j distinct)', ok)
EXE = sys.argv[1]
def ct(m, *c): return subprocess.run([EXE, str(m)] + [str(t) for t in c], capture_output=True, text=True).stdout
ok = True; note = []
for m in (27, 81):
    for e in (1, 2, 4):
        base = ct(m, 0, 0, 0, 0, e); same = sum(ct(m, 0, 0, 3 * be, 3 * al, e) == base for be, al in itertools.product(range(3), repeat=2))
        note.append('m=%d eps=%d: %d of 9 equal' % (m, e, same)); ok &= same < 9
check('S3 3-divisible lower terms change the census (homogeneity is not decorative)', ok, '; '.join(note))
def jac(h1, h2): return sp.Matrix([[sp.diff(h1, b), sp.diff(h1, d)], [sp.diff(h2, b), sp.diff(h2, d)]])
def is_grad(h1, h2): return sp.simplify(sp.diff(h1, d) - sp.diff(h2, b)) == 0
def relational(h1, h2):
    c = sp.symbols('c'); return sp.simplify(h1.subs({b: b + c, d: d + c}, simultaneous=True) - h1) == 0 and sp.simplify(h1 + h2) == 0
g = sp.Function('g')
cand = {'eps b d (common)': (eps * b * d, eps * b * d), 'g(b + d) (common)': (g(b + d), g(b + d)),
        'eps (b - d)^4 (pair)': (eps * (b - d) ** 4, -eps * (b - d) ** 4)}
out = {k: (relational(*v), is_grad(*v)) for k, v in cand.items()}
G = eps * (b - d) ** 5 / 5
ok = out['eps b d (common)'] == (False, False) and out['g(b + d) (common)'] == (False, True) and out['eps (b - d)^4 (pair)'] == (True, True) \
     and sp.simplify(sp.diff(G, b) - cand['eps (b - d)^4 (pair)'][0]) == 0
check('S4 relational and Hamiltonian: eps b d neither; g(b + d) Hamiltonian only; pair force both', ok, str(out))
def joint(s, m, kind, e=1):
    a_, b_, c_, d_ = s
    if kind == 'pair': h1 = e * pow((b_ - d_) % m, 4, m); h2 = -h1
    else: h1 = h2 = e * b_ * d_
    return (b_ % m, (a_ + b_ + h1) % m, d_ % m, (c_ + d_ + h2) % m)
m = 9; cov = {}
for kind in ('pair', 'ebd'):
    good = True
    for s in itertools.product(range(m), repeat=4):
        for p, q in ((1, 0), (0, 1), (2, 5)):
            sh = (s[0] + p, s[1] + q, s[2] + p, s[3] + q)
            lhs = joint(sh, m, kind); rhs = joint(s, m, kind); rhs = (rhs[0] + q, rhs[1] + p + q, rhs[2] + q, rhs[3] + p + q)
            good &= tuple(t % m for t in lhs) == tuple(t % m for t in rhs)
    cov[kind] = good
check('S5 covariance under adding a native solution to both worlds: pair force yes, eps b d no (mod 9, all states)', cov == {'pair': True, 'ebd': False}, str(cov))
ok = True; note = []
for m in (27, 81):
    H = {pow(8, n, m) for n in range(m)}; units = [e for e in range(m) if e % 3]
    cl = []
    for e in units:
        c = frozenset(e * h % m for h in H)
        if c not in cl: cl.append(c)
    mod9 = sorted(sorted({t % 9 for t in c}) for c in cl)
    ok &= mod9 == [[1, 8], [2, 7], [4, 5]]; note.append('m=%d: %s' % (m, mod9))
check('S6 the three degree-4 coupling classes are eps mod 9 up to sign', ok, '; '.join(note))
print('ALL PASS' if all(res) else 'SOME FAIL')
