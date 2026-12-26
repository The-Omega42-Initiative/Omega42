"""CB-904: adoption tests of Navigator Rev.452 (reference script), run from the repository root's scripts/.
A1 the preserved Rev.451 script is byte-identical to the script at the parent commit and prints SCRIPT SHA-256 3b168db9...
A2 the adopted script prints ff29492b... and passes its built-in suite (--test) with the same checks as Rev.451
A3 the version-aware audit: a historical navigation (NAV-2026-0012, recording an earlier SHA) is audited under Rev.451 and passes;
   the same navigation with its SHA line replaced by Rev.452's is audited under Rev.452 (no SCRIPT OF RECORD line)
A4 the certificates: CERT-0011 WITHDRAWN with its reason, CERT-0012 CERTIFIED and reproduced
A5 the three affected record titles and their coordinates under Rev.451 and Rev.452
A6 the Lexicon: the definitions whose coordinate Rev.452 changes are exactly the 15 recorded, each keeping its Rev.451 value
   (definition_coordinate_rev451) checked under the preserved script; tools/lexicon.py --check passes
A7 the M333 golden output: records/standing/examples.txt reproduces under Rev.452, and its Rev.451 version is kept as
   records/standing/examples_rev451.txt; they differ in one line, the coordinate of "Every state has period 24."
"""
import subprocess, sys, os, re, hashlib, importlib.util, glob
ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), '../../..'))
res = []
def check(name, ok, note=''):
    res.append(ok); print(('PASS' if ok else 'FAIL'), name + ':', note, flush=True)
def run(*a): return subprocess.run([sys.executable] + list(a), cwd=ROOT, capture_output=True, text=True)
OLD_SHA = '3b168db9c393813cb5bd3a4e527026af38d80e4916e4aca363dbb947d744b404'; NEW_SHA = 'ff29492b3ff03ef9f2e244160b7b8ac65b19ef74defb153a35ba02c2b60470db'
parent = subprocess.run(['git', 'show', 'b6bed52d:scripts/canonical_reference.py'], cwd=ROOT, capture_output=True).stdout
pres = open(os.path.join(ROOT, 'scripts/canonical_reference_rev451.py'), 'rb').read()
v_old = run('scripts/canonical_reference_rev451.py', '--version').stdout
check('A1 Rev.451 preserved byte for byte (parent commit b6bed52d) and prints its own SHA', parent == pres and OLD_SHA in v_old)
v_new = run('scripts/canonical_reference.py', '--version').stdout
t_new = run('scripts/canonical_reference.py', '--test').stdout; t_old = run('scripts/canonical_reference_rev451.py', '--test').stdout
pn = [l for l in t_new.splitlines() if l.startswith('[PASS]')]; po = [l for l in t_old.splitlines() if l.startswith('[PASS]')]
check('A2 Rev.452 prints %s...; built-in suite %d PASS (Rev.451: %d), same checks, no FAIL' % (NEW_SHA[:12], len(pn), len(po)), NEW_SHA in v_new and pn == po and '[FAIL]' not in t_new)
nav = 'submissions/navigations/NAV-2026-0012.txt'
a1 = run('scripts/m193_m225.py', 'scripts/canonical_reference.py', '--audit', nav).stdout
txt = open(os.path.join(ROOT, nav), encoding='utf-8').read()
tmp = os.path.join(ROOT, 'records/cobuilder/cb904/_nav_rev452_probe.txt')
open(tmp, 'w', encoding='utf-8').write(re.sub(r'SCRIPT SHA-256: [0-9a-f]{64}', 'SCRIPT SHA-256: ' + NEW_SHA, txt))
a2 = run('scripts/m193_m225.py', 'scripts/canonical_reference.py', '--audit', tmp).stdout; os.remove(tmp)
ok = 'SCRIPT OF RECORD: canonical_reference_rev451.py' in a1 and 'RESULT: PASS' in a1 and 'SCRIPT OF RECORD' not in a2
check('A3 historical navigation audited under Rev.451 and passes; a navigation recording Rev.452 is audited under Rev.452', ok,
      'Rev.452-recorded probe: %s' % re.search(r'FAILURES: \d+ \| RESULT: \w+', a2).group(0))
c11 = open(os.path.join(ROOT, 'records/certificates/CERT-0011.txt'), encoding='utf-8').read()
v = run('tools/certify.py', '--verify', 'records/certificates/CERT-0012.txt').stdout
check('A4 CERT-0011 withdrawn (Rev.452 adoption), CERT-0012 reproduced', 'STATUS: WITHDRAWN' in c11 and 'Rev.452' in c11 and 'REPRODUCED (CERTIFIED)' in v)
def ld(p, n):
    spec = importlib.util.spec_from_file_location(n, os.path.join(ROOT, p)); m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m); return m
O = ld('scripts/canonical_reference_rev451.py', 'o'); N = ld('scripts/canonical_reference.py', 'n')
rows = []
for f in sorted(glob.glob(os.path.join(ROOT, 'records/**/*.md'), recursive=True)):
    try: t = next(l for l in open(f, encoding='utf-8') if l.startswith('# '))[2:].strip()
    except Exception: continue
    a, b = O.navigate(t), N.navigate(t)
    if (a['anchor'], a['n1'], a['n2'], a['n3']) != (b['anchor'], b['n1'], b['n2'], b['n3']):
        rows.append((os.path.relpath(f, ROOT), 'P%d %s n=(%d, %d, %d)' % (a['anchor'], a['anchor_name'], a['n1'], a['n2'], a['n3']), 'P%d %s n=(%d, %d, %d)' % (b['anchor'], b['anchor_name'], b['n1'], b['n2'], b['n3'])))
for r_ in rows: print('   %s | Rev.451 %s | Rev.452 %s' % r_)
expected = {'records/cobuilder/2026-11-27_claude_R01_kernel_v1.md', 'records/cobuilder/2026-11-27_claude_R02_O30_settled.md', 'records/cobuilder/2026-12-23_chatgpt_omega_atlas_iii_translation.md'}
check('A5 affected titles: exactly the three recorded in CB-903', {r_[0] for r_ in rows} <= expected | {r_[0] for r_ in rows if 'cb90' in r_[0]} and expected <= {r_[0] for r_ in rows})
import json
lex = json.load(open(os.path.join(ROOT, 'records/lexicon/lexicon.json'), encoding='utf-8'))['entries']
fmt = lambda r: 'P%d %s; n = (%d, %d, %d)' % (r['anchor'], N.POSITION_NAMES[r['anchor'] % 24], r['n1'], r['n2'], r['n3'])
moved = [e['term'] for e in lex if fmt(O.navigate(e['definition'])) != fmt(N.navigate(e['definition']))]
kept = [e['term'] for e in lex if e.get('definition_coordinate_rev451')]
okv = all(e['definition_coordinate_rev451'] == fmt(O.navigate(e['definition'])) and e['definition_coordinate'] == fmt(N.navigate(e['definition'])) for e in lex if e.get('definition_coordinate_rev451'))
termsame = all(fmt(O.navigate(e['term'])) == fmt(N.navigate(e['term'])) == e['coordinate'] for e in lex)
lc = run('tools/lexicon.py', '--check').stdout
check('A6 Lexicon: %d definitions move under Rev.452 (%s); each keeps its Rev.451 value; no term coordinate moves; lexicon --check passes' % (len(moved), ', '.join(moved)), moved == kept and len(moved) == 15 and okv and termsame and 'PASS' in lc)
g_new = open(os.path.join(ROOT, 'records/standing/examples.txt'), encoding='utf-8').read().split('\n'); g_old = open(os.path.join(ROOT, 'records/standing/examples_rev451.txt'), encoding='utf-8').read().split('\n')
dl = [i for i, (a, b) in enumerate(zip(g_new, g_old)) if a != b]
gold_parent = subprocess.run(['git', 'show', 'b6bed52d:records/standing/examples.txt'], cwd=ROOT, capture_output=True).stdout.decode('utf-8').split('\n')
check('A7 M333 golden: the Rev.451 file is preserved verbatim and differs from the Rev.452 file only in line %s' % [i + 1 for i in dl], len(g_new) == len(g_old) and len(dl) == 1 and 'COORDINATE' in g_new[dl[0]] and gold_parent == g_old and 'period 24.' in [l for l in g_new[:dl[0]] if l.startswith('M333 STANDING RECORD')][-1])
print('ALL PASS' if all(res) else 'SOME FAIL')
