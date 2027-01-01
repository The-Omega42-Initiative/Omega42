"""CB-947: independent exact check of ChatGPT's Wigner's Friend study (4e7105a4): the Frauchiger-Renner / Hardy witness
1/12, its dephasing law and threshold, the optimal Hardy middle weight phi^-3 with success phi^-5, and the KCBS excess.
SymPy, exact arithmetic; written without reading physics.py's numerical method."""
import sympy as sp
from itertools import product
s, t, y, r = sp.symbols('s t y r', real=True)
# basis hd, hu, td, tu = |h,d>,|h,u>,|t,d>,|t,u>; state (1,0,1,1)/sqrt3
v = sp.Matrix([1, 0, 1, 1]) / sp.sqrt(3)
z, o = sp.Matrix([1, 0]), sp.Matrix([0, 1])
p, m = (z + o) / sp.sqrt(2), (z - o) / sp.sqrt(2)
kr = lambda a, b: sp.Matrix(sp.kronecker_product(a, b))
def E(rho, a, b):
    w = kr(a, b); return sp.simplify((w.T * rho * w)[0])
rho = v * v.T
H0 = E(rho, m, m) - E(rho, m, z) - E(rho, z, o) - E(rho, o, m)
print('witness H on the FR state:', H0)
# local dephasing factor s on the first lab's record basis, t on the second
D = lambda c: sp.Matrix([[1, c], [c, 1]])
rhod = rho.multiply_elementwise(kr(D(s), D(t)))
Hd = sp.factor(E(rhod, m, m) - E(rhod, m, z) - E(rhod, z, o) - E(rhod, o, m))
print('dephased witness:', Hd, '| equals (-5+2s+2t+2st)/12:', sp.simplify(Hd - (-5 + 2*s + 2*t + 2*s*t) / 12) == 0)
thr = [x for x in sp.solve(Hd.subs(t, s), s) if x.is_positive]
print('equal-dephasing threshold:', thr, '=', [sp.nsimplify(x) for x in thr], '| sqrt(14)/2 - 1:', sp.simplify(thr[0] - (sp.sqrt(14) / 2 - 1)) == 0)
# classical bound: every deterministic assignment of the four events gives H <= 0 (indicator form of the chained argument)
ok = all(A*W - A*Dd - (1-T)*(1-Dd) - T*W <= 0 for A, T, Dd, W in product((0, 1), repeat=4))
print('16 deterministic assignments satisfy H <= 0:', ok)
# white noise
rn = (1 - r) * rho + r * sp.eye(4) / 4
Hn = sp.simplify(E(rn, m, m) - E(rn, m, z) - E(rn, z, o) - E(rn, o, m))
print('white-noise witness:', sp.factor(Hn), '| zero at r =', sp.solve(Hn, r))
# Hardy family: success f(y) = y((1-y)/(1+y))^2; maximize over 0<y<1
f = y * ((1 - y) / (1 + y))**2
crit = [c for c in sp.solve(sp.diff(f, y), y) if c.is_real and 0 < c < 1]
phi = (1 + sp.sqrt(5)) / 2
print('critical points in (0,1):', crit, '| = phi^-3:', [sp.simplify(c - phi**-3) == 0 for c in crit])
fmax = sp.simplify(f.subs(y, crit[0]))
print('maximum success:', sp.nsimplify(fmax), '| = phi^-5:', sp.simplify(fmax - phi**-5) == 0, '| at y = 1/3:', f.subs(y, sp.Rational(1, 3)))
print('second derivative negative at y*:', sp.simplify(sp.diff(f, y, 2).subs(y, crit[0])) < 0)
print('relative gain over 1/12, percent:', sp.N(100 * (12 * phi**-5 - 1), 12))
# KCBS pentagon: q = 1/sqrt5, five vectors, successive orthogonal; sum of projections on (1,0,0) = 5q
q = 1 / sp.sqrt(5)
V = [sp.Matrix([sp.sqrt(q), sp.sqrt(1 - q) * sp.cos(4 * sp.pi * j / 5), sp.sqrt(1 - q) * sp.sin(4 * sp.pi * j / 5)]) for j in range(5)]
orth = all(sp.simplify((V[j].T * V[(j + 1) % 5])[0]) == 0 for j in range(5))
K = sp.simplify(sum(Vj[0]**2 for Vj in V))
cl = max(sum(w) for w in product((0, 1), repeat=5) if all(w[j] * w[j - 1] == 0 for j in range(5)))
print('KCBS: successive orthogonal', orth, '| quantum sum', K, '| classical', cl, '| excess = phi^-3:', sp.simplify(K - cl - phi**-3) == 0)
# the modified experiment: amplitudes a, b, c on hd, td, tu with a = c = sqrt((1-y)/2), b = sqrt(y), and both ok directions
# changed to A = (b z - a o)/|.|, W = (c z - b o)/|.|: the three chained probabilities vanish and the joint ok event has f(y)
Y = sp.symbols('Y', positive=True)
a_ = c_ = sp.sqrt((1 - Y) / 2); b_ = sp.sqrt(Y)
vv = sp.Matrix([a_, 0, b_, c_]); rr = vv * vv.T
A = (b_ * z - a_ * o) / sp.sqrt(a_**2 + b_**2); W = (c_ * z - b_ * o) / sp.sqrt(c_**2 + b_**2)
zeros = [sp.simplify(E(rr, A, z)), sp.simplify(E(rr, z, o)), sp.simplify(E(rr, o, W))]
succ = sp.simplify(E(rr, A, W))
print('modified experiment: three chained probabilities', zeros, '| success equals f(y):', sp.simplify(succ - f.subs(y, Y)) == 0)
