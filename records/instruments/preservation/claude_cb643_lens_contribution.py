"""CB-643 — Claude. Lens contribution and combination census for the multi-geometric PenTOME qualification design
(ChatGPT, 17 December 2026): Delta D_g = D_g(S u L) - D_g(S).

Independent of the CB-640 witness (own implementation of the same seven observation channels on (Z/9)^2):
  Fibonacci a, Fibonacci b  - the two coordinates (linear lens)
  projective                - scalar-unit class of a primitive state (projective lens)
  norm                      - N(a,b) = a^2 + ab - b^2 mod 9 (algebraic invariant)
  orientation               - residue mod 3 of the first unit coordinate (one bit)
  square, shifted square    - (a + b phi)^2 and (a + b phi + 1)^2 in Z[phi]/9 (quadratic lens)
For each target g and every subset S of channels (one noiseless reading each), D_g(S) is the minimum number of channels
that separate a cross-target pair. The census reports
  selection   - the minimum subsets that make D_g > 0;
  ablation    - Delta D_g for removing each channel from the full set (the lens's marginal contribution);
  combination - pairs {L1, L2} that resolve a target (D > 0) when neither does alone, on top of every base set S.
Run: python3 -I records/instruments/preservation/claude_cb643_lens_contribution.py
"""
import itertools, json

M = 9
STATES = [(a, b) for a in range(M) for b in range(M)]
PRIM = [x for x in STATES if x[0] % 3 or x[1] % 3]
UNITS = [u for u in range(M) if u % 3]


def direction(x):
    """Scalar-unit class of a primitive state; for 3y (y primitive mod 3) the projective class of y over F3; zero apart."""
    if x in PRIM_SET:
        return min(((u * x[0]) % M, (u * x[1]) % M) for u in UNITS)
    if x == (0, 0):
        return 'zero'
    y = (x[0] // 3, x[1] // 3)
    return ('valuation 1', min(((u * y[0]) % 3, (u * y[1]) % 3) for u in (1, 2)))


def norm(x):
    return (x[0] * x[0] + x[0] * x[1] - x[1] * x[1]) % M


def orientation(x):
    for c in x:
        if c % 3:
            return c % 3
    return 0


def square(x, h=0):
    a, b = (x[0] + h) % M, x[1]
    return ((a * a + b * b) % M, (2 * a * b + b * b) % M)


PRIM_SET = set(PRIM)
CH = {'Fibonacci a': lambda x: x[0], 'Fibonacci b': lambda x: x[1], 'projective': direction, 'norm': norm,
      'orientation': orientation, 'square': square, 'shifted square': lambda x: square(x, 1)}
NAMES = list(CH)
TARGETS = {  # (domain, target function)
    'full state': (STATES, lambda x: x),
    'primitive full state': (PRIM, lambda x: x),
    'primitive antipodal class': (PRIM, lambda x: min(x, ((-x[0]) % M, (-x[1]) % M))),
    'primitive norm': (PRIM, norm),
    'primitive direction': (PRIM, direction),
}


def census(dom, g):
    pairs = [(x, y) for x, y in itertools.combinations(dom, 2) if g(x) != g(y)]
    sep = [frozenset(i for i, n in enumerate(NAMES) if CH[n](x) != CH[n](y)) for x, y in pairs]
    kinds = set(sep)
    D = {}
    for r in range(len(NAMES) + 1):
        for S in itertools.combinations(range(len(NAMES)), r):
            s = set(S)
            D[frozenset(S)] = min(len(s & k) for k in kinds) if kinds else None
    full = frozenset(range(len(NAMES)))
    minimal = [S for S, d in D.items() if d and d > 0 and all(not (D[S - {i}] and D[S - {i}] > 0) for i in S)]
    min_size = min((len(S) for S in minimal), default=None)
    selection = sorted([[NAMES[i] for i in sorted(S)] for S in minimal if len(S) == min_size])
    ablation = {NAMES[i]: D[full] - D[full - {i}] for i in range(len(NAMES))}
    combos = set()
    for S, d in D.items():
        if d != 0:
            continue
        for i, j in itertools.combinations([k for k in range(len(NAMES)) if k not in S], 2):
            if D[S | {i}] == 0 and D[S | {j}] == 0 and D[S | {i, j}] > 0:
                combos.add((NAMES[i], NAMES[j]))
    return {'cross_target_pairs': len(pairs), 'separation_patterns': len(kinds), 'D_full': D[full],
            'minimum_resolving_size': min_size, 'minimum_resolving_sets': selection,
            'ablation_delta_D': ablation, 'combinations_neither_alone': sorted(map(list, combos))}


if __name__ == '__main__':
    out = {t: census(*v) for t, v in TARGETS.items()}
    print(json.dumps(out, indent=1))
    # controls that must hold (assertions are the qualification of this instrument, not of PenTOME)
    assert out['primitive full state']['minimum_resolving_size'] == 2
    assert ['projective', 'norm'] in out['primitive antipodal class']['combinations_neither_alone']
    assert out['full state']['D_full'] == 2   # agrees with the CB-640 witness (full-state task, all seven channels)
