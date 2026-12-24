"""ground_truth.py -- OmegaFRONTIER IV key. Q2: exhaustive census of H_{beta,c}(a,b) = (b, -a + beta b + c b^2) and of
its linear part, every depth 2..K; first differing depth. Q1: det T_2 and the non-exact product R_3 for A = [[0,1],[-1,beta]],
computed symbolically (monomial-basis determinant for T_2; resultants for R_3). Sanity: census of H conserves p^(2k) states."""
import json, subprocess, sympy as sp
cases = json.load(open('/home/claude/omega42/records/frontier/omega-frontier-IV/cases.json'))
def census(p, k, beta, c):
    out = subprocess.run(['./census_symp', str(p), str(k), str(beta), str(c)], capture_output=True, text=True).stdout.split('\n')
    d = {int(a): int(b) for a, b in (l.split() for l in out[1:] if l.strip())}
    assert sum(L * n for L, n in d.items()) == p ** (2 * k)
    return d
key = {}
for cs in cases:
    p, b, c, K = cs['p'], cs['beta'], cs['c'], cs['K']
    fd = next((k for k in range(2, K + 1) if census(p, k, b, c) != census(p, k, b, 0)), None)
    key[cs['id']] = {'equal': fd is None, 'first_depth': fd}
beta, lam = sp.symbols('beta lam'); x, y = sp.symbols('x y')
A = sp.Matrix([[0, 1], [-1, beta]]); Ax = A * sp.Matrix([x, y])
mons = [x ** 2, x * y, y ** 2]; basis = [(i, m) for i in range(2) for m in mons]; cols = []
for i, m in basis:
    h = sp.Matrix([m if i == 0 else 0, m if i == 1 else 0])
    img = h.subs({x: Ax[0], y: Ax[1]}, simultaneous=True) - A * h
    cols.append([sp.Poly(sp.expand(img[k]), x, y).coeff_monomial(mm) for k, mm in basis])
detT2 = sp.factor(sp.Matrix(cols).T.det())
g = lam ** 2 - beta * lam + 1     # mu = beta - lam = 1/lam
R3 = sp.Integer(1)
for a in range(4):
    b_ = 3 - a
    if a == b_ + 1: continue                       # exact resonance lam^(b+1) mu^b = lam (b >= 1): here (2,1)
    R3 *= sp.resultant(g, sp.expand(lam ** a * (beta - lam) ** b_ - lam), lam)
R3 = sp.factor(R3)
out = {'Q1a': str(detT2), 'Q1b': str(R3), 'Q2': key}
json.dump(out, open('key.json', 'w'), indent=1)
print(json.dumps({'Q1a': out['Q1a'], 'Q1b': out['Q1b']}))
print('differs:', sum(not v['equal'] for v in key.values()), 'of', len(key))
