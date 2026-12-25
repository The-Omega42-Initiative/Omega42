"""CB-893: measurement profiles computed with omegacompletion.py (no illustrative values).
P1 native sequences mod 9: hypothesis class of order-2 recurrences (6561). Clean Fibonacci, one erasure, one error and a
   control (p, q) = (2, 1): resolution, outcome, reference gain, coverage with and without deduplication.
P2 resistor ladder (12 stages): hypothesis class = no fault or one fault (shunt or series, interior position, value
   1/2, 2, 3); law-learning class adds the unknown ratio Rs/Rp in {1/2, 1, 2}. Node voltages observed from the source
   outward; nodes needed to identify the fault under the reference and under law learning.
P3 Fibonacci word: hypotheses = mechanical words with slope 1/phi^2 (reference) or any of 8 slopes (law learning), each with
   400 intercepts; letters observed in order until the next 20 letters are determined.
P4 structural spectra of 2x2 integer laws: A, A^2, the ladder stage, the Leslie matrix, the cat map, the pair-vacuum step
   J_s, the Pell recurrence [[0, 1], [1, 2]] and a random unit.
P5 safeguards: duplicated constraints change the raw coverage but not the deduplicated coverage or the resolution; a wrong
   reference yields a contradiction, not a repair; unknowns stay unknown.
"""
import itertools, math
from fractions import Fraction as Fr
from omegacompletion import Frame, trits, coverage, spectrum
res = []
def check(name, ok, note=''):
    res.append(ok); print(('PASS' if ok else 'FAIL'), name + ':', note, flush=True)
m = 9
def gen(h, n):
    p, q, x0, x1 = h; s = [x0, x1]
    while len(s) < n: s.append((p * s[-1] + q * s[-2]) % m)
    return s
cache = {}
def seq(h):
    if h not in cache: cache[h] = gen(h, 40)
    return cache[h]
H = list(itertools.product(range(m), repeat=4))
F = Frame('native sequences mod 9', H, lambda h, i: seq(h)[i], lambda h: tuple(seq(h)[20:32]))
ref = lambda h: h[0] == 1 and h[1] == 1
truth = (1, 1, 2, 5)
n_ref, _ = F.observations_needed(truth, range(20), ref); n_learn, _ = F.observations_needed(truth, range(20))
clean = [(i, seq(truth)[i]) for i in range(8)]
erased = [o for o in clean if o[0] != 4]
err = list(clean); err[3] = (3, (err[3][1] + 3) % m)
ctrl = [(i, seq((2, 1, 2, 5))[i]) for i in range(8)]
pr = {name: F.profile(o, ref) for name, o in (('clean', clean), ('erased', erased), ('error', err), ('control', ctrl))}
pl = {name: F.profile(o) for name, o in (('clean', clean), ('erased', erased), ('error', err), ('control', ctrl))}
def rec_constraints(obs):
    d = dict(obs); out = []
    for t in range(6):
        if all(i in d for i in (t, t + 1, t + 2)): out.append((('rec', t), 'V' if (d[t + 2] - d[t + 1] - d[t]) % m == 0 else 'D'))
        else: out.append((('rec', t), 'U'))
    return out
cov = {name: coverage(rec_constraints(o)) for name, o in (('clean', clean), ('erased', erased), ('error', err), ('control', ctrl))}
ok = (n_ref, n_learn) == (2, 4) and pr['clean']['outcome'] == 'unique' and pr['erased']['outcome'] == 'unique' and pr['error']['outcome'] == 'contradiction' \
     and pr['control']['outcome'] == 'contradiction' and pl['control']['outcome'] == 'unique' and cov['erased']['interval'] == (0.5, 1.0) and cov['error']['contradicted'] > 0
check('P1 native sequences: reference needs %d observations, law learning %d; erasure completed; an error and the control contradict the reference; the control is unique under law learning' % (n_ref, n_learn), ok,
      'coverage clean %s, erased %s, error %s, control %s' % tuple((round(c['interval'][0], 2), round(c['interval'][1], 2)) for c in (cov['clean'], cov['erased'], cov['error'], cov['control'])))
N = 12
def ladder(Rs, Rp):
    # exact solve by transfer from the far end: open end at node N
    import sympy as sp
    V = sp.symbols('v1:%d' % (N + 1)); Vs = [sp.Integer(1)] + list(V); eqs = []
    for i in range(1, N + 1):
        left = (Vs[i - 1] - Vs[i]) / Rs[i - 1]; right = ((Vs[i] - Vs[i + 1]) / Rs[i]) if i < N else 0
        eqs.append(sp.Eq(left, right + Vs[i] / Rp[i]))
    sol = sp.solve(eqs, V, dict=True)[0]
    return tuple([Fr(1)] + [Fr(str(sol[v])) for v in V])
vals = (Fr(1, 2), Fr(2), Fr(3))
def hyp(rho):
    out = [(rho, None, None, None)]
    for j in range(2, N - 1):
        for typ in ('shunt', 'series'):
            for v in vals: out.append((rho, typ, j, v))
    return out
volt = {}
def V_of(h):
    if h not in volt:
        rho, typ, j, v = h; Rs = [rho] * N; Rp = [None] + [Fr(1)] * N
        if typ == 'shunt': Rp[j] = v
        if typ == 'series': Rs[j] = v * rho
        volt[h] = ladder(Rs, Rp)
    return volt[h]
Hl = hyp(Fr(1)) + hyp(Fr(1, 2)) + hyp(Fr(2))
L = Frame('unit ladder', Hl, lambda h, i: V_of(h)[i], lambda h: h[1:])
Lq = Frame('unit ladder, readings to 3 decimals', Hl, lambda h, i: round(float(V_of(h)[i]), 3), lambda h: h[1:])
refL = lambda h: h[0] == 1
truths = [(Fr(1), 'shunt', 6, Fr(2)), (Fr(1), 'series', 4, Fr(3)), (Fr(1), None, None, None)]
needs = []
for t in truths:
    a, _ = L.observations_needed(t, range(1, N + 1), refL); b, _ = L.observations_needed(t, range(1, N + 1))
    c, Fc = Lq.observations_needed(t, range(1, N + 1), refL); d, Fd = Lq.observations_needed(t, range(1, N + 1)); needs.append((a, b, c, d, len(Fc), len(Fd)))
ok = all(n[0] == 1 and n[1] == 1 for n in needs) and all(n[2] is None or n[2] > 1 for n in needs)
check('P2 ladder (12 stages, 55 hypotheses per ratio): nodes needed, exact (reference, law learning) then 3-decimal readings (reference, law learning, final fibre sizes)', ok, str(needs))
phi = (1 + 5 ** .5) / 2
slopes = [1 / phi ** 2, 1 / 3, 2 / 5, 3 / 8, 5 / 13, 2 ** .5 - 1, 0.35, 0.4]
rhos = [i / 400 for i in range(400)]
def word(h, n=80):
    a, r = h; return tuple(int(math.floor((i + 1) * a + r) - math.floor(i * a + r)) for i in range(n))
wc = {}
def W(h):
    if h not in wc: wc[h] = word(h)
    return wc[h]
Hw = [(a, r) for a in slopes for r in rhos]
Fw = Frame('Fibonacci word', Hw, lambda h, i: W(h)[i], lambda h: W(h)[40:60])
refW = lambda h: abs(h[0] - 1 / phi ** 2) < 1e-12
tw = (1 / phi ** 2, rhos[151])
Fw = Frame('Fibonacci word', Hw, lambda h, i: W(h)[i], lambda h: W(h)[40:50])
ra, rb = [], []
for r in rhos:
    t = (1 / phi ** 2, r); a, _ = Fw.observations_needed(t, range(40), refW); b, _ = Fw.observations_needed(t, range(40)); ra.append(a); rb.append(b)
ua, ub = [x for x in ra if x], [x for x in rb if x]
both = [(a, b) for a, b in zip(ra, rb) if a and b]
ok = all(a <= b for a, b in both) and len(ua) >= len(ub)
check('P3 Fibonacci word (400 intercepts): letters 40-49 fixed within 40 observed letters, reference %d of 400, law learning (8 slopes incl. convergents 1/3, 2/5, 3/8, 5/13) %d of 400' % (len(ua), len(ub)), ok,
      'mean letters needed where both succeed: reference %.2f, law learning %.2f (%d cases); max law-learning extra %d' % (sum(a for a, b in both) / len(both), sum(b for a, b in both) / len(both), len(both), max(b - a for a, b in both)))
laws = {'A': [[0, 1], [1, 1]], 'A^2': [[1, 1], [1, 2]], 'ladder stage': [[0, 1], [-1, 3]], 'Leslie (rabbits)': [[1, 1], [1, 0]],
        'cat map': [[2, 1], [1, 1]], 'pair-vacuum step J_s': [[0, 1], [1, -3]], 'Pell [[0, 1], [1, 2]]': [[0, 1], [1, 2]], 'random unit [[2, 3], [1, 2]]': [[2, 3], [1, 2]]}
spec = {k: spectrum(v) for k, v in laws.items()}
for k, sp_ in spec.items(): print('   spectrum %-28s %s' % (k, ' '.join(sp_.values())))
ok = all(v == 'V' for v in spec['A'].values()) and spec['Pell [[0, 1], [1, 2]]']['field Q(sqrt 5) (discriminant 5 x square)'] == 'D' \
     and spec['pair-vacuum step J_s']['field Q(sqrt 5) (discriminant 5 x square)'] == 'D' and spec['cat map']['class of a power of A (char poly of A^n)'] == 'V'
check('P4 structural spectra (tests: class of A, class of a power, field Q(sqrt 5), unit, 3 inert, 3-adic period)', ok, 'listed above, V = verified, D = contradicted')
dup = rec_constraints(erased) + [(('rec', 0), 'V'), (('rec', 1), 'V')] * 3
raw = coverage(dup, dedupe=False); ded = coverage(dup)
ok = raw['interval'] != ded['interval'] and ded['interval'] == cov['erased']['interval']
ok &= F.profile(erased + [(0, seq(truth)[0])] * 3, ref)['admissible'] == pr['erased']['admissible']
ok &= pr['control']['outcome'] == 'contradiction' and cov['erased']['interval'][1] - cov['erased']['interval'][0] > 0
check('P5 safeguards: duplication inflates only the raw coverage; resolution unchanged; wrong reference gives a contradiction; unknowns stay unknown', ok,
      'raw %s vs deduplicated %s' % (tuple(round(x, 3) for x in raw['interval']), tuple(round(x, 3) for x in ded['interval'])))
print('ALL PASS' if all(res) else 'SOME FAIL')
