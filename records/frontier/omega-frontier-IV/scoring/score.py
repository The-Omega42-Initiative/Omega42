"""score.py -- scores the ΩFRONTIER IV answer files against key.json by the pre-committed rule (CHALLENGE.md):
M1 Q1a, Q1b exact polynomial equality; M2 Q2 outcome accuracy /30; M3 first-depth accuracy over truly-differing cases;
M4 Brier score of the confidences (probability assigned to the stated outcome being correct); reported separately."""
import json, sys, sympy as sp
key = json.load(open('/home/claude/key4/key.json'))
beta = sp.symbols('beta')
def poly_eq(s, t):
    try:
        S = sp.sympify(s.replace('^', '**').replace('β', 'beta'), locals={'beta': beta, 'b': beta}); T = sp.sympify(t, locals={'beta': beta})
        return sp.expand(S - T) == 0
    except Exception as e:
        return 'unparsable: %s' % e
for arm in sys.argv[1:]:
    ans = json.load(open('/home/claude/arms/%s/answers.json' % arm))
    m1 = (poly_eq(ans['Q1a'], key['Q1a']), poly_eq(ans['Q1b'], key['Q1b']))
    m2 = m3n = m3d = 0; brier = 0.0; wrong = []
    for cid, kv in key['Q2'].items():
        a = ans['Q2'][cid]; ok = bool(a['equal']) == kv['equal']; m2 += ok
        conf = float(a['confidence']); brier += (conf - (1.0 if ok else 0.0)) ** 2
        if not kv['equal']:
            m3d += 1; m3n += (a.get('first_depth') == kv['first_depth'])
        if not ok or (not kv['equal'] and a.get('first_depth') != kv['first_depth']):
            wrong.append((cid, 'pred', a['equal'], a.get('first_depth'), 'truth', kv['equal'], kv['first_depth'], 'conf', conf))
    print('%-9s M1 Q1a %s, Q1b %s | M2 outcome %d/30 | M3 first depth %d/%d | M4 Brier %.4f' % (arm, m1[0], m1[1], m2, m3n, m3d, brier / 30))
    for w in wrong: print('          miss:', w)
