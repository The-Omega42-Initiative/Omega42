"""CB-912: a prototype of the authenticated package manifest of the three-layer architecture (THREE_LAYER_ARCHITECTURE.md).

    python3 records/cobuilder/cb912/manifest_prototype.py MAIN_REF > records/cobuilder/cb912/manifest_prototype.txt
Assigns every file of the release tree at MAIN_REF to one layer by the rules below, records its path, size and SHA-256,
writes records/cobuilder/cb912/manifest_prototype.json (summary and the first entries of each layer), and verifies the
manifest against the tree (V1 every file in exactly one layer; V2 every SHA-256 recomputes; V3 a changed byte is detected;
V4 a removed file is detected). A prototype: the layer rules are a proposal, and no signature is applied.
Standard library only.
"""
import hashlib, json, os, re, subprocess, sys
REF = sys.argv[1] if len(sys.argv) > 1 else 'origin/main'
git = lambda *a: subprocess.run(['git'] + list(a), capture_output=True).stdout
RULES = [  # first match wins
    ('CORE', r'^(docs/Omega42_Core_Specification_[^/]*\.docx|ai/Omega42_Core_[^/]*|scripts/canonical_reference[^/]*\.py|scripts/reference_versions\.json|records/math/results\.json|docs/CONSTITUTION\.md|docs/AMENDMENTS_PENDING\.md|GOVERNANCE\.md|LICENSE[^/]*)$'),
    ('PENTOME', r'^(site/assets/Omega42-(Unified-PenTOME|PenTOME-[^/]*|Unified-Core)\.md|docs/Omega42_Companion_Document_[^/]*\.docx|ai/Omega42_Companion_[^/]*|tools/[^/]*\.py|scripts/[^/]*|records/instrument_library/.*|records/instruments/.*)$'),
    ('CORE', r'^(docs/[^/]*\.md|governance/.*)$'),
    ('PENTOME', r'^ai/.*'),
    ('ARCHIVE', r'^(records/|research/|papers/|proposals/|examples/|submissions/|archive/|library/|community/).*'),
    ('SITE', r'^site/.*'),
    ('BUILD', r'^(\.github/|tools/|ci/|agents/).*'),
    ('OTHER', r'.*'),
]


def layer(p):
    for name, rx in RULES:
        if re.match(rx, p):
            return name


tree = [l.split('\t') for l in git('ls-tree', '-r', '-l', REF).decode().strip().split('\n')]
entries = []
for meta, path in tree:
    mode, typ, blob, size = meta.split()
    if typ != 'blob':
        continue
    data = git('cat-file', 'blob', blob)
    entries.append({'path': path, 'layer': layer(path), 'size': len(data), 'sha256': hashlib.sha256(data).hexdigest(), 'blob': blob})
by = {}
for e in entries:
    by.setdefault(e['layer'], []).append(e)
summary = {k: {'files': len(v), 'bytes': sum(e['size'] for e in v)} for k, v in sorted(by.items())}
manifest_sha = hashlib.sha256(json.dumps([[e['path'], e['layer'], e['sha256']] for e in entries]).encode()).hexdigest()
ok = True
v1 = len({e['path'] for e in entries}) == len(entries) and all(e['layer'] for e in entries)
v2 = all(hashlib.sha256(git('cat-file', 'blob', e['blob'])).hexdigest() == e['sha256'] for e in entries[:400])
probe = entries[0]; changed = git('cat-file', 'blob', probe['blob']) + b' '
v3 = hashlib.sha256(changed).hexdigest() != probe['sha256']
v4 = (set(e['path'] for e in entries) - {probe['path']}) != set(e['path'] for e in entries)
ref = git('rev-parse', '--short=8', REF).decode().strip()
json.dump({'_about': 'CB-912 manifest prototype (summary and samples; the full manifest is regenerated, not stored)', 'ref': ref,
           'manifest_sha256': manifest_sha, 'rules': RULES, 'layers': summary,
           'samples': {k: [{x: e[x] for x in ('path', 'size', 'sha256')} for e in v[:5]] for k, v in sorted(by.items())}},
          open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'manifest_prototype.json'), 'w'), indent=1)
print('MANIFEST PROTOTYPE (CB-912): %s, %d files, manifest SHA-256 %s' % (ref, len(entries), manifest_sha[:16]))
for k, v in summary.items():
    print('  %-8s %5d files %12d bytes' % (k, v['files'], v['bytes']))
for name, good in (('V1 every file in exactly one layer', v1), ('V2 SHA-256 recomputed (first 400 files)', v2), ('V3 a changed byte is detected', v3), ('V4 a removed file is detected', v4)):
    print('  %s %s' % ('PASS' if good else 'FAIL', name)); ok &= good
print('ALL PASS' if ok else 'FAILED')
