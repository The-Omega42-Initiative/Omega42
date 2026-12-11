#!/usr/bin/env python3
"""trace.py -- executable mathematical traces and the computational comparison of navigations (CBG-36; CB-374, CB-375).

A navigation's mathematics is filed as a TRACE: a JSON list of claims, each tied to the output of the program that
computed it, so that a reviewer recomputes instead of trusting prose (CBG-31, CBG-36). Each claim carries:

    id, statement             what is claimed, in words
    value, tolerance          the number (or list, or text) the navigation states; relative tolerance (default 1e-3)
    kind                      exact | equilibrium | kinetic | finite-time | illustrative | derived   (equilibrium and
                              finite-time observations are never confused: a finite-time value is never called an
                              equilibrium value)
    origin                    conventional | omega42 | combined   (where the idea came from, not who computed it)
    control                   true for a negative control or a competing explanation that was tested
    source                    {"json": FILE, "key": "a/b/c"} | {"text": FILE, "contains": "..."} | {"none": "reason"}
    quantity, params          optional: a shared name and the model parameters, for comparison across navigations
    conclusion                optional: a shared name of a qualitative result that the claim supports

    python3 tools/trace.py --check TRACE.json             # every claim resolved against its source; at least one control
    python3 tools/trace.py --compare A.json B.json        # the computational and complementary parts of the vector
    python3 tools/trace.py --selftest

The comparison reports the assessment vector's last two parts (CBG-36): COMPUTATIONAL -- of the quantities both traces
state, how many agree within tolerance under the same parameters (and which are the same quantity under different
parameters), and of the conclusions both support, how many they share; COMPLEMENTARY -- the claims only one trace makes.
The arithmetic and semantic parts come from tools/srcas_run.py (T1, T1.5-L). The four are shown side by side and never
summed: agreement establishes reproducibility, complementarity extends discovery, verification establishes integrity.
Standard library only.
"""
import json, math, os, re, sys

KINDS = ('exact', 'equilibrium', 'kinetic', 'finite-time', 'illustrative', 'derived')
ORIGINS = ('conventional', 'omega42', 'combined')


def _get(obj, key):
    for part in key.split('/'):
        if isinstance(obj, list):
            obj = obj[int(part)]
        else:
            obj = obj[part]
    return obj


def _close(a, b, tol):
    if isinstance(a, (list, tuple)) and isinstance(b, (list, tuple)):
        return len(a) == len(b) and all(_close(x, y, tol) for x, y in zip(a, b))
    if isinstance(a, (int, float)) and isinstance(b, (int, float)):
        if a == b:
            return True
        return abs(a - b) <= tol * max(abs(a), abs(b))
    return str(a) == str(b)


def check(path):
    T = json.load(open(path, encoding='utf-8')); base = os.path.dirname(os.path.abspath(path)); rows = []; ok = True
    claims = T.get('claims', [])
    for c in claims:
        probs = [f for f in ('id', 'statement', 'kind', 'origin', 'source') if f not in c]
        if c.get('kind') not in KINDS: probs.append('kind')
        if c.get('origin') not in ORIGINS: probs.append('origin')
        src = c.get('source', {}); status = 'NO SOURCE'
        try:
            if 'json' in src:
                got = _get(json.load(open(os.path.join(base, src['json']), encoding='utf-8')), src['key'])
                status = 'REPRODUCED' if _close(c.get('value'), got, c.get('tolerance', 1e-3)) else 'MISMATCH (source %s)' % got
            elif 'text' in src:
                txt = open(os.path.join(base, src['text']), encoding='utf-8').read()
                status = 'REPRODUCED' if src['contains'] in txt else 'MISMATCH (text not found)'
            elif 'none' in src:
                status = 'NOT EXECUTED (%s)' % src['none']
        except (OSError, KeyError, IndexError, ValueError) as e:
            status = 'UNRESOLVED (%s)' % e
        if probs: status += ' | MISSING ' + ', '.join(probs)
        bad = status.startswith(('MISMATCH', 'UNRESOLVED')) or bool(probs)
        ok &= not bad; rows.append((c.get('id', '?'), c.get('kind', '?'), c.get('origin', '?'), 'control' if c.get('control') else '', status))
    controls = sum(1 for c in claims if c.get('control'))
    print('TRACE (CBG-36): %s -- %s' % (path, T.get('trace', '')))
    for r in rows:
        print('  %-14s %-12s %-12s %-8s %s' % r)
    n_rep = sum(1 for r in rows if r[4].startswith('REPRODUCED')); n_ne = sum(1 for r in rows if r[4].startswith('NOT EXECUTED'))
    print('  CLAIMS %d | REPRODUCED %d | NOT EXECUTED %d | CONTROLS %d%s' % (len(rows), n_rep, n_ne, controls, '' if controls else ' -- FAIL: no negative control (CBG-36)'))
    ok &= controls > 0
    print('  RESULT: %s' % ('PASS' if ok else 'FAIL'))
    return ok


def compare(pa, pb):
    A = json.load(open(pa, encoding='utf-8')); B = json.load(open(pb, encoding='utf-8'))
    ca, cb = A['claims'], B['claims']
    qa = {c['quantity']: c for c in ca if c.get('quantity')}; qb = {c['quantity']: c for c in cb if c.get('quantity')}
    shared = sorted(set(qa) & set(qb)); same, differ, other_params = [], [], []
    for q in shared:
        x, y = qa[q], qb[q]
        if x.get('params', {}) != y.get('params', {}):
            other_params.append(q)
        elif _close(x['value'], y['value'], max(x.get('tolerance', 1e-3), y.get('tolerance', 1e-3))):
            same.append(q)
        else:
            differ.append(q)
    sa = {c['conclusion'] for c in ca if c.get('conclusion')}; sb = {c['conclusion'] for c in cb if c.get('conclusion')}
    concl = sorted(sa & sb)
    only_a = [c['id'] for c in ca if not (c.get('quantity') in qb or c.get('conclusion') in sb)]
    only_b = [c['id'] for c in cb if not (c.get('quantity') in qa or c.get('conclusion') in sa)]
    den = len(same) + len(differ) + len(sa | sb)
    comp = (len(same) + len(concl)) / den if den else None
    print('COMPUTATIONAL COMPARISON (CBG-36): %s | %s' % (A.get('trace', pa), B.get('trace', pb)))
    print('  SAME QUANTITY, SAME PARAMETERS, AGREE: %d %s' % (len(same), same))
    print('  SAME QUANTITY, SAME PARAMETERS, DIFFER: %d %s' % (len(differ), differ))
    print('  SAME QUANTITY, OTHER PARAMETERS (not compared): %d %s' % (len(other_params), other_params))
    print('  SHARED CONCLUSIONS: %d of %d named %s' % (len(concl), len(sa | sb), concl))
    print('  COMPUTATIONAL AGREEMENT: %s  (agreeing quantities and shared conclusions / compared quantities and named conclusions)' % ('%.2f' % comp if comp is not None else 'NOT COMPUTED'))
    print('  COMPLEMENTARY: %d claims only in A, %d only in B' % (len(only_a), len(only_b)))
    print('    A only: %s' % ', '.join(only_a)); print('    B only: %s' % ', '.join(only_b))
    print('  The parts are shown apart and never summed with T1 or T1.5 (CBG-36).')
    return dict(same=same, differ=differ, other=other_params, conclusions=concl, computational=comp, only_a=only_a, only_b=only_b)


def selftest():
    import tempfile
    d = tempfile.mkdtemp(); ok = True
    json.dump({'x': {'y': 2.0}}, open(os.path.join(d, 'out.json'), 'w')); open(os.path.join(d, 'out.txt'), 'w').write('result 386 of 16384')
    base = lambda v, ctrl: {'trace': 't', 'claims': [
        {'id': 'c1', 'statement': 's', 'value': v, 'kind': 'exact', 'origin': 'conventional', 'source': {'json': 'out.json', 'key': 'x/y'}, 'quantity': 'q', 'params': {'T': 1}, 'conclusion': 'k'},
        {'id': 'c2', 'statement': 's', 'kind': 'exact', 'origin': 'combined', 'control': ctrl, 'source': {'text': 'out.txt', 'contains': '386'}}]}
    for name, obj in (('good', base(2.0, True)), ('bad', base(3.0, True)), ('noctl', base(2.0, False))):
        json.dump(obj, open(os.path.join(d, name + '.json'), 'w'))
    import io, contextlib
    with contextlib.redirect_stdout(io.StringIO()):
        g, b, n = check(os.path.join(d, 'good.json')), check(os.path.join(d, 'bad.json')), check(os.path.join(d, 'noctl.json'))
        b2 = base(2.0005, True); b2['claims'][0]['params'] = {'T': 2}; b2['claims'][1]['id'] = 'c3'; json.dump(b2, open(os.path.join(d, 'b2.json'), 'w'))
        r = compare(os.path.join(d, 'good.json'), os.path.join(d, 'good.json')); r2 = compare(os.path.join(d, 'good.json'), os.path.join(d, 'b2.json'))
    cases = [('a reproduced value passes', g), ('a value that differs from its source fails', not b),
             ('a trace without a negative control fails', not n),
             ('identical traces agree fully', r['computational'] == 1.0 and r['same'] == ['q']),
             ('other parameters are not compared as agreement', r2['other'] == ['q'] and r2['same'] == []),
             ('a shared conclusion counts; unshared claims are complementary', r2['conclusions'] == ['k'] and r2['only_a'] == ['c2'] and r2['only_b'] == ['c3'])]
    for name, c in cases:
        print('  %-64s %s' % (name, 'OK' if c else 'FAIL')); ok &= c
    print('TRACE SELFTEST: %s' % ('PASS' if ok else 'FAIL'))
    return ok


if __name__ == '__main__':
    a = sys.argv[1:]
    if not a or a[0] == '--selftest':
        sys.exit(0 if selftest() else 1)
    if a[0] == '--check':
        sys.exit(0 if all([check(p) for p in a[1:]]) else 1)
    if a[0] == '--compare' and len(a) == 3:
        compare(a[1], a[2]); sys.exit(0)
    print(__doc__); sys.exit(2)
