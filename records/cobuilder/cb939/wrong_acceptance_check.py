"""CB-939: independent count for ChatGPT's 0.5.5 defect report (wrong_acceptance radius) and test of the corrected function.
Example: positions x = 0..4, m = 3, declared law constant (basis [1]), alternative s*x with s in {1, 2}."""
from itertools import product, combinations
import sys, importlib.util
m, design = 3, list(range(5))
dist = lambda a, b: sum(x != y for x, y in zip(a, b))
declared = [tuple([c] * 5) for c in range(m)]
def brute(r):
    acc = tot = clean = 0
    for s in (1, 2):
        for v in range(m):
            y = tuple((v + s * x) % m for x in design)
            for w in product(range(m), repeat=5):
                if dist(w, y) <= r:
                    tot += 1; a = any(dist(w, d) <= r for d in declared); acc += a; clean += a and w == y
    return acc, tot, clean
print('independent', {r: brute(r) for r in (0, 1, 2, 3)})
if len(sys.argv) > 1:
    spec = importlib.util.spec_from_file_location('ext', sys.argv[1]); ext = importlib.util.module_from_spec(spec); spec.loader.exec_module(ext)
    for r in (0, 1, 2, 3):
        o = ext.wrong_acceptance([lambda x: 1], design, m, lambda x: x, radius=r)
        print('instrument radius', r, (o['accepted'], o['accepted'] + o['rejected'], o['accepted_clean']), 'AGREES' if (o['accepted'], o['accepted'] + o['rejected'], o['accepted_clean']) == brute(r) else 'DIFFERS')
