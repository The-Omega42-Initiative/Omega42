"""CB-739 check: reference-script identity (PR #80 head vs main) and anchor/translation covariance
of the four arms (+5,+18,+8,+12 mod 24), over all 24 anchors x 24 translations = 576 pairs."""
import importlib.util, subprocess, sys, os
here = os.path.dirname(os.path.abspath(__file__))
blobs = {c: subprocess.run(['git', 'rev-parse', c + ':scripts/canonical_reference.py'], capture_output=True, text=True).stdout.strip()
         for c in ['a7cd6ba3', '2aaa5311']}
print('blobs', blobs, 'identical', len(set(blobs.values())) == 1)
spec = importlib.util.spec_from_file_location('ref', os.path.join(here, 'replay/cb739/canonical_reference.py'))
ref = importlib.util.module_from_spec(spec); spec.loader.exec_module(ref)
OFF = (5, 18, 8, 12)
pairs = ok = distinct = 0
for a in range(24):
    arms = ref.derive_arms(a)
    if arms == tuple((a + o) % 24 for o in OFF): pass
    else: print('formula mismatch', a)
    if len({a, *arms}) == 5: distinct += 1
    for t in range(24):
        pairs += 1
        if ref.derive_arms((a + t) % 24) == tuple((x + t) % 24 for x in arms): ok += 1
print('pairs', pairs, 'covariant', ok, 'anchors with 5 distinct positions', distinct)
