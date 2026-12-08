"""navigator_downloads.py -- rebuild the four public Navigator downloads from the release they ship with.

Run from the repository root after a release build changes the Core, the AI pack, the compact Companion or a script:
  python3 tools/build/navigator_downloads.py            rebuild in place
  python3 tools/build/navigator_downloads.py --check    exit 1 if any download is out of date
Each download keeps its own leading layer (instructions, welcome, Read me first) unchanged; only the verbatim body,
which is generated from the release, is rebuilt:
  site/assets/omega42-tome-navigator.md       layer + AI pack + Core Part 3 + compact Companion + three embedded sources
  site/assets/Omega42-TOME-Navigator-Set.md   layer + omega42-tome-navigator.md
  site/assets/Omega42-Core-Navigator-Set.md   layer + ai/Omega42_Core_V335_Rev451.md
  site/assets/Omega42-Resident-Edition.md     layer (its two SHA-256 lines refreshed) + Core extracts + the script
Reconstructed by Claude (7 December 2026, CB-183) from the downloads of 6 December 2026 and the CB-108 builder; the
reconstruction reproduces those downloads byte for byte from the inputs of their release (see --selftest-at).
"""
import hashlib
import os
import re
import subprocess
import sys

A = 'site/assets/'
TOME, TOME_SET, CORE_SET, RES = (A + 'omega42-tome-navigator.md', A + 'Omega42-TOME-Navigator-Set.md',
                                 A + 'Omega42-Core-Navigator-Set.md', A + 'Omega42-Resident-Edition.md')
SOURCES = ['scripts/canonical_reference.py', 'tools/quasicrystal2d.py', 'tools/congruence.py']
CORE = 'ai/Omega42_Core_V335_Rev451.md'



# CB-215 proposed source/seed regeneration; hash actual UTF-8 file bytes.
SEED = A + 'omega42-tome-first-light.md'
MANIFEST = [SEED, 'ai/Omega42_Navigator_Pack.md',
            'ai/Omega42_Companion_Compact.md', CORE, *SOURCES]
MANIFEST_START = '## Source manifest\n'
MANIFEST_END = '## Reading order\n'
SEED_HEADING = '# Ω42 TOME First Light'
FIBER_OLD = '''def fiber(p,observations):
    if len(p)!=9 or any(type(v)!=int for v in p): raise ValueError("nine integer channel labels")
    if any(type(t)!=int or type(y)!=int for t,y in observations): raise ValueError("integer phase and channel")
    return [(a,b) for a in range(9) for b in range(9) if all(p[advance((a,b),t)[0]]==y for t,y in observations)]
'''
FIBER_NEW = '''def fiber(p,observations):
    from itertools import islice
    if not isinstance(p,(tuple,list)) or len(p)!=9 or any(type(v)!=int for v in p): raise ValueError("nine integer channel labels")
    try: obs=tuple(islice(iter(observations),257))
    except TypeError as exc: raise ValueError("observations must be iterable") from exc
    if len(obs)>256: raise ValueError("observation limit")
    if any(not isinstance(o,(tuple,list)) or len(o)!=2 or any(type(v)!=int for v in o) for o in obs): raise ValueError("integer phase and channel")
    return [(a,b) for a in range(9) for b in range(9) if all(p[advance((a,b),t)[0]]==y for t,y in obs)]
'''

def git_blob(text):
    data = text.encode('utf-8')
    return hashlib.sha1(b'blob ' + str(len(data)).encode('ascii') + b'\0' + data).hexdigest()


def unique_split(text, marker):
    if text.count(marker) != 1:
        raise ValueError('missing or duplicate marker: ' + marker.strip())
    return text.split(marker, 1)


def refresh_tome_layer(layer, read):
    """Rebuild declared provenance and seed; apply the reviewed resident fix."""
    pre, rest = unique_split(layer, MANIFEST_START)
    old_rows, post = unique_split(rest, MANIFEST_END)
    rows = [re.fullmatch(r'([^|]+) \| Git blob ([0-9a-f]{40})', line)
            for line in old_rows.strip().splitlines()]
    if any(m is None for m in rows) or [m.group(1) for m in rows] != MANIFEST:
        raise ValueError('unexpected manifest schema')
    seed_parts = re.split(r'(?m)^' + re.escape(SEED_HEADING), post)
    if len(seed_parts) != 2 or not seed_parts[1].endswith('\n\n---\n'):
        raise ValueError('unexpected embedded seed boundary')
    seed = read(SEED).rstrip('\n')
    if not seed.startswith(SEED_HEADING):
        raise ValueError('unexpected authoritative seed heading')
    if pre.count(FIBER_OLD) == 1 and FIBER_NEW not in pre:
        pre = pre.replace(FIBER_OLD, FIBER_NEW, 1)
    elif pre.count(FIBER_NEW) != 1 or FIBER_OLD in pre:
        raise ValueError('unknown resident fiber version; review required')
    manifest = ''.join(p + ' | Git blob ' + git_blob(read(p)) + '\n' for p in MANIFEST)
    return pre + MANIFEST_START + manifest + MANIFEST_END + seed_parts[0] + seed + '\n\n---\n'


def build(read):
    """read(path) -> text of an input at the release; returns {download: new text}."""
    core, pack, compact = read(CORE), read('ai/Omega42_Navigator_Pack.md'), read('ai/Omega42_Companion_Compact.md')
    out = {}

    old = read(TOME)
    layer, _ = unique_split(old, '# Ω42 Navigator Pack')
    layer = refresh_tome_layer(layer, read)
    p3 = core[core.index('# PART 3: INSTRUMENTS'):core.index('# PART 4')].rstrip('\n')
    body = pack.rstrip('\n') + '\n\n---\n' + p3 + '\n\n\n---\n' + compact.rstrip('\n') + '\n'
    for s in SOURCES:
        body += '\n---\n## Embedded source: %s\n````python\n%s\n````\n' % (s, read(s).rstrip('\n') + '\n')
    out[TOME] = layer + body

    for path, inner in ((TOME_SET, out[TOME]), (CORE_SET, core)):
        old = read(path)
        mark = '## Original source (verbatim)\n'
        out[path] = old[:old.index(mark) + len(mark)] + inner

    old = read(RES)
    L = core.split('\n')

    def at(prefix, start=0):
        return next(i for i in range(start, len(L)) if L[i].startswith(prefix))

    def block(a, b):
        i = at(a)
        return '\n'.join(L[i:at(b, i + 1)]).rstrip('\n')
    parts = [('Core Part 1.1 to 1.8 (core arithmetic)', block('# PART 1:', '### 1.8.6')),
             ('Core Part 1.9 to 1.13 (the frozen counting rules)', block('### 1.9 ', '### 1.14 ')),
             ('Core Part 2 (navigation mechanism, complete)', block('# PART 2:', '# PART 3:')),
             ('Core Part 3.1 (core instruments)', block('### 3.1 ', '### 3.2 ')),
             ('Core Part 3.7 (instrument selection)', block('### 3.7 ', '### 3.8 ')),
             ('Core Part 3.43 (the M317 adaptor rules)', block('### 3.43 ', '### 3.44 ')),
             ('Core Part 7 (the 1/7 Aperture)', block('# PART 7:', '# PART 8:')),
             ('Core Part 8 (navigator output format, complete)', block('# PART 8:', '# PART 9')),
             ('Core Part 10 (abbreviations)', block('# PART 10:', '## PART 10.5'))]
    script = read('scripts/canonical_reference.py')
    layer = old[:old.index('---\n<!-- Core Part 1.1 to 1.8')]
    layer = re.sub(r'\(SHA-256 [0-9a-f]{64}\); nothing in the extracted',
                   '(SHA-256 %s); nothing in the extracted' % hashlib.sha256(core.encode()).hexdigest(), layer)
    layer = re.sub(r'`scripts/canonical_reference.py` \(SHA-256 [0-9a-f]{64}\)',
                   '`scripts/canonical_reference.py` (SHA-256 %s)' % hashlib.sha256(script.encode()).hexdigest(), layer)
    res = [layer.rstrip('\n') + '\n']
    for title, text in parts:
        res += ['---', '<!-- %s -->' % title, text, '']
    res += ['---', '## The reference script (scripts/canonical_reference.py, verbatim)',
            'Run with: python3 canonical_reference.py --navigate "your exact question"', '', '```python',
            script.rstrip('\n'), '```', '']
    out[RES] = '\n'.join(res)
    return out


def at_commit(rev):
    return lambda p: subprocess.run(['git', 'show', '%s:%s' % (rev, p)], capture_output=True, check=True).stdout.decode('utf-8')


if __name__ == '__main__':
    if '--selftest-at' in sys.argv:
        rev = sys.argv[sys.argv.index('--selftest-at') + 1]
        new, bad = build(at_commit(rev)), 0
        for p, t in new.items():
            same = t == at_commit(rev)(p)
            bad += not same
            print(('REPRODUCED ' if same else 'DIFFERS    ') + p)
        sys.exit(1 if bad else 0)
    new = build(lambda p: open(p, 'rb').read().decode('utf-8'))
    stale = [p for p, t in new.items() if open(p, 'rb').read() != t.encode('utf-8')]
    if '--check' in sys.argv:
        print('NAVIGATOR DOWNLOADS: %s' % ('CURRENT' if not stale else 'OUT OF DATE: ' + ', '.join(stale)))
        sys.exit(1 if stale else 0)
    for p, t in new.items():
        open(p, 'wb').write(t.encode('utf-8'))
    print('rebuilt: ' + ', '.join(stale) if stale else 'already current')
