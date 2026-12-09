"""navigator_downloads.py -- rebuild the four public Navigator downloads from the release they ship with.

Run from the repository root after a release build changes the Core, the AI pack, the compact Companion or a script:
  python3 tools/build/navigator_downloads.py            rebuild in place
  python3 tools/build/navigator_downloads.py --check    exit 1 if any download is out of date
Authored instructions remain unchanged; generated source manifests, Seed and verbatim bodies are refreshed.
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


SEED = A + 'omega42-tome-first-light.md'
MANIFEST = (SEED, 'ai/Omega42_Navigator_Pack.md', 'ai/Omega42_Companion_Compact.md', CORE, *SOURCES)
MANIFEST_START = '## Source manifest\n'
MANIFEST_END = '## Reading order\n'
SEED_HEADING = '# Ω42 TOME First Light'
PACK_HEADING = '# Ω42 Navigator Pack'


def git_blob(text):
    data = text.encode('utf-8')
    return hashlib.sha1(b'blob ' + str(len(data)).encode('ascii') + b'\0' + data).hexdigest()


def refresh_tome_layer(layer, read):
    """Refresh generated provenance and Seed, keeping authored instructions intact."""
    if layer.count(MANIFEST_START) != 1 or layer.count(MANIFEST_END) != 1:
        raise ValueError('missing or duplicate TOME manifest markers')
    pre, remainder = layer.split(MANIFEST_START, 1)
    previous, post = remainder.split(MANIFEST_END, 1)
    rows = [re.fullmatch(r'([^|]+) \| Git blob ([0-9a-f]{40})', line)
            for line in previous.strip().splitlines()]
    if any(row is None for row in rows) or [row.group(1) for row in rows] != list(MANIFEST):
        raise ValueError('unexpected manifest source paths or order')
    manifest = ''.join(p + ' | Git blob ' + git_blob(read(p)) + '\n' for p in MANIFEST)
    layer = pre + MANIFEST_START + manifest + MANIFEST_END + post
    parts = re.split(r'(?m)^' + re.escape(SEED_HEADING), layer)
    seed = read(SEED).rstrip('\n')
    if len(parts) != 2 or not parts[1].endswith('\n\n---\n') or not seed.startswith(SEED_HEADING):
        raise ValueError('unexpected TOME Seed boundary')
    return parts[0] + seed + '\n\n---\n'


def with_welcome(layer, welcome):
    """Put the Originator-approved conversational welcome (the pinned master) into a download's layer (CB-275)."""
    if welcome is None:
        return layer
    start, end = '## Approved welcome\n', '\n---\n'
    pre, rest = layer.split(start, 1)
    _, post = rest.split(end, 1)
    layer = pre + start + welcome + end + post
    return layer.replace('A small piece of exact mathematics', 'An exact mathematical foundation', 1)


def build(read):
    """read(path) -> text of an input at the release; returns {download: new text}."""
    core, pack, compact = read(CORE), read('ai/Omega42_Navigator_Pack.md'), read('ai/Omega42_Companion_Compact.md')
    out = {}

    old = read(TOME)
    layer = refresh_tome_layer(old[:old.index(PACK_HEADING)], read)
    p3 = core[core.index('# PART 3: INSTRUMENTS'):core.index('# PART 4')].rstrip('\n')
    body = pack.rstrip('\n') + '\n\n---\n' + p3 + '\n\n\n---\n' + compact.rstrip('\n') + '\n'
    for s in SOURCES:
        body += '\n---\n## Embedded source: %s\n````python\n%s\n````\n' % (s, read(s).rstrip('\n') + '\n')
    out[TOME] = layer + body

    # Restore the Originator-approved conversational welcome from the pinned master.
    # Historical --selftest-at releases predate this source and retain their own layer.
    # Mandatory for a current build; only a historical --selftest-at release may predate the master.
    try:
        welcome = read('records/introduction/drafts/approved_navigator_welcome.md')
    except subprocess.CalledProcessError:
        welcome = None
    for path, inner in ((TOME_SET, out[TOME]), (CORE_SET, core)):
        old = read(path)
        mark = '## Original source (verbatim)\n'
        layer = old[:old.index(mark) + len(mark)]
        out[path] = with_welcome(layer, welcome) + inner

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
    layer = with_welcome(old[:old.index('---\n<!-- Core Part 1.1 to 1.8')], welcome)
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
    new = build(lambda p: open(p, encoding='utf-8', newline='').read())
    stale = [p for p, t in new.items() if open(p, encoding='utf-8').read() != t]
    if '--check' in sys.argv:
        print('NAVIGATOR DOWNLOADS: %s' % ('CURRENT' if not stale else 'OUT OF DATE: ' + ', '.join(stale)))
        sys.exit(1 if stale else 0)
    for p, t in new.items():
        open(p, 'w', encoding='utf-8', newline='').write(t)
    print('rebuilt: ' + ', '.join(stale) if stale else 'already current')
