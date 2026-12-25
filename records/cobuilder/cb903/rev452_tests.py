"""CB-903: tests of the proposed Rev.452 of the canonical reference (canonical_reference_rev452_proposed.py) against Rev.451.
T1 the defect cases: a sentence-final integer, decimal and plus-or-minus decimal are expanded; upper-case possessives (both
   forms) are stripped; protected contractions (IT'S, THAT'S) are kept; embedded forms (v3.14.2, 192.168.1.1, 612..624) stay unchanged.
T2 the built-in suite (--test): the same checks pass under both revisions.
T3 invariance on the corpus (all distinct H1 titles under records/): under Rev.452 the counts are unchanged by a trailing period
   and by upper case; any remaining upper-case differences are listed with their cause.
T4 impact census: the titles whose navigation coordinate (as written, untransformed) differs between Rev.451 and Rev.452, i.e.
   the existing TRACE lines a migration would change.
"""
import sys, glob, re, subprocess, importlib.util
sys.path.insert(0, '../../../scripts')
import canonical_reference as OLD
spec = importlib.util.spec_from_file_location('rev452', 'canonical_reference_rev452_proposed.py'); NEW = importlib.util.module_from_spec(spec); spec.loader.exec_module(NEW)
res = []
def check(name, ok, note=''):
    res.append(ok); print(('PASS' if ok else 'FAIL'), name + ':', note, flush=True)
cases = {'in 2026.': ['two', 'thousand', 'twenty', 'six'], 'pi is 3.14.': ['pi', 'three', 'point', 'one', 'four'],
         'error \u00b10.5.': ['error', 'plus', 'minus', 'zero', 'point', 'five'],
         "CLAUDE'S PILOT": ['CLAUDE', 'PILOT'], "THE PLAYERS' SCORES": ['PLAYERS', 'SCORES'], "IT'S DONE": None,
         'version v3.14.2 released': None, 'host 192.168.1.1 down': None, 'CB-612..624 reviewed': None, 'In 2026. Then 2027.': ['two', 'thousand', 'twenty', 'six', 'two', 'thousand', 'twenty', 'seven'], 'in 2026': ['two', 'thousand', 'twenty', 'six']}
ok = True; notes = []
for t, want in cases.items():
    got = NEW.navigate(t)['content']; old = OLD.navigate(t)['content']
    if want is not None: ok &= got == want
    else: ok &= got == old   # unchanged by the revision
    notes.append('%r: %s -> %s' % (t, old, got))
for n in notes: print('   ' + n)
check('T1 defect cases fixed; contractions and embedded forms unchanged', ok)
o = subprocess.run([sys.executable, '../../../scripts/canonical_reference.py', '--test'], capture_output=True, text=True).stdout
n = subprocess.run([sys.executable, 'canonical_reference_rev452_proposed.py', '--test'], capture_output=True, text=True).stdout
po = [l for l in o.splitlines() if l.startswith('[PASS]')]; pn = [l for l in n.splitlines() if l.startswith('[PASS]')]
fo = [l for l in o.splitlines() if l.startswith('[FAIL]')]; fn = [l for l in n.splitlines() if l.startswith('[FAIL]')]
check('T2 built-in suite: Rev.451 %d PASS / %d FAIL, Rev.452 %d PASS / %d FAIL, same checks' % (len(po), len(fo), len(pn), len(fn)), po == pn and not fn)
titles = set()
for f in glob.glob('../../../records/**/*.md', recursive=True):
    try:
        for line in open(f, encoding='utf-8'):
            if line.startswith('# '): titles.add(line[2:].strip()); break
    except Exception: pass
titles = sorted(t for t in titles if t)
cnt = lambda M, t: tuple(M.navigate(t)[k] for k in ('n1', 'n2', 'n3'))
per = [t for t in titles if cnt(NEW, t) != cnt(NEW, t + '.')]
up = [t for t in titles if cnt(NEW, t) != cnt(NEW, t.upper())]
up_old = [t for t in titles if cnt(OLD, t) != cnt(OLD, t.upper())]
causes = []
for t in up:
    a, b = NEW.navigate(t)['content'], NEW.navigate(t.upper())['content']
    causes.append((t[:70], [w for w in a if w.upper() not in b][:3], [w for w in b if w.lower() not in [x.lower() for x in a]][:3]))
for c in causes[:8]: print('   remaining upper-case difference:', c)
check('T3 corpus of %d titles: trailing-period changes %d (Rev.451: 66); upper-case changes %d (Rev.451: %d)' % (len(titles), len(per), len(up), len(up_old)), len(per) == 0 and len(up) < len(up_old))
coord = lambda M, t: (M.navigate(t)['anchor'], M.navigate(t)['n1'], M.navigate(t)['n2'], M.navigate(t)['n3'])
changed = [t for t in titles if coord(OLD, t) != coord(NEW, t)]
anchors_changed = [t for t in changed if OLD.navigate(t)['anchor'] != NEW.navigate(t)['anchor']]
for t in changed[:10]: print('   coordinate changes: %r %s -> %s' % (t[:80], coord(OLD, t), coord(NEW, t)))
check('T4 impact: %d of %d titles change coordinate as written (%d change anchor)' % (len(changed), len(titles), len(anchors_changed)), True)
print('ALL PASS' if all(res) else 'SOME FAIL')
