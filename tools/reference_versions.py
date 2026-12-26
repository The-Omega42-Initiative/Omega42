#!/usr/bin/env python3
"""reference_versions.py -- the register of reference-script implementations (scripts/reference_versions.json; L-417, M270).

    python3 tools/reference_versions.py --check      every entry verified; exit 1 on a problem
    python3 tools/reference_versions.py --list       one line per implementation
    python3 tools/reference_versions.py --census     every SCRIPT SHA-256 cited in the repository, with its register status

Checks:
  - the CURRENT entry is scripts/canonical_reference.py, and its SCRIPT SHA-256 and file SHA-256 are the recorded ones;
  - every RECOVERED entry is present at its path with the recorded file SHA-256 and SCRIPT SHA-256 (byte for byte);
  - every UNRECOVERED entry names the records that cite it, and each of them does cite that value;
  - every 64-digit value given as a SCRIPT SHA-256 in a text record of the repository is in the register (none unaccounted for).
Standard library only.
"""
import hashlib, json, os, re, sys
R = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
REG = os.path.join(R, 'scripts', 'reference_versions.json')
CITE = re.compile(r'SCRIPT SHA-256[^\n]{0,200}?\b([0-9a-f]{64})\b')
SKIP_DIRS = {'.git', '__pycache__', 'node_modules'}
TEXT = ('.txt', '.md', '.json', '.html', '.js', '.yml')


def canon_sha(path):
    src = open(path, encoding='utf-8').read()
    lines = [ln.rstrip() for ln in src.replace('\r\n', '\n').replace('\r', '\n').split('\n')]
    while lines and not lines[-1]: lines.pop()
    return hashlib.sha256('\n'.join(lines).encode('utf-8')).hexdigest()


def census():
    out = {}
    for d, dirs, fs in os.walk(R):
        dirs[:] = [x for x in dirs if x not in SKIP_DIRS]
        for f in fs:
            if not f.endswith(TEXT): continue
            p = os.path.join(d, f)
            try: t = open(p, encoding='utf-8').read()
            except Exception: continue
            for m in CITE.finditer(t): out.setdefault(m.group(1), set()).add(os.path.relpath(p, R))
    return out


def check():
    reg = json.load(open(REG, encoding='utf-8')); P = []; known = set()
    for e in reg['implementations']:
        known.add(e['script_sha256'])
        if e['status'] in ('CURRENT', 'RECOVERED'):
            p = os.path.join(R, e['path'])
            if not os.path.exists(p): P.append('%s: %s missing' % (e['label'], e['path'])); continue
            if hashlib.sha256(open(p, 'rb').read()).hexdigest() != e['file_sha256']: P.append('%s: file SHA-256 differs' % e['path'])
            if canon_sha(p) != e['script_sha256']: P.append('%s: SCRIPT SHA-256 differs' % e['path'])
        elif e['status'] == 'UNRECOVERED':
            if not e.get('cited_by') or not e.get('limitation'): P.append('%s: UNRECOVERED without cited_by and limitation' % e['label'])
            for c in e.get('cited_by', []):
                q = os.path.join(R, c)
                if not os.path.exists(q) or e['script_sha256'] not in open(q, encoding='utf-8').read(): P.append('%s: %s does not cite it' % (e['label'], c))
        else: P.append('%s: status %r' % (e['label'], e['status']))
    cur = [e for e in reg['implementations'] if e['status'] == 'CURRENT']
    if len(cur) != 1 or cur[0]['path'] != 'scripts/canonical_reference.py' or cur[0]['script_sha256'] != reg['current']: P.append('the CURRENT entry is not scripts/canonical_reference.py with the register\'s current value')
    cen = census()
    for h, files in sorted(cen.items()):
        if h not in known: P.append('SCRIPT SHA-256 %s... cited in %s is in no register entry' % (h[:12], ', '.join(sorted(files)[:3])))
    n_rec = sum(e['status'] == 'RECOVERED' for e in reg['implementations']); n_un = sum(e['status'] == 'UNRECOVERED' for e in reg['implementations'])
    print('REFERENCE VERSIONS: 1 current, %d recovered, %d unrecovered (declared) | %d cited values, %d citing files | problems %d' % (n_rec, n_un, len(cen), len(set().union(*cen.values())) if cen else 0, len(P)))
    for p in P: print('  ' + p)
    print('RESULT: %s' % ('PASS' if not P else 'FAIL')); return not P


if __name__ == '__main__':
    a = sys.argv[1:]
    if a == ['--check']: sys.exit(0 if check() else 1)
    if a == ['--list']:
        for e in json.load(open(REG, encoding='utf-8'))['implementations']: print('%-11s %s...  %-52s %s' % (e['status'], e['script_sha256'][:12], e.get('path', '-'), e['label']))
        sys.exit(0)
    if a == ['--census']:
        reg = {e['script_sha256']: e['status'] for e in json.load(open(REG, encoding='utf-8'))['implementations']}
        for h, files in sorted(census().items(), key=lambda kv: -len(kv[1])): print('%-11s %s...  %3d files' % (reg.get(h, 'UNKNOWN'), h[:12], len(files)))
        sys.exit(0)
    print(__doc__); sys.exit(2)
