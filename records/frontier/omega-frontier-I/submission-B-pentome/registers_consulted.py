"""registers_consulted.py -- PenTOME S1 (OmegaWEB): consult every Omega42 register about each statement before treating
it as unregistered; record the tool verdict and the reader's decision separately (recall of the tool is partial)."""
import os, sys
ROOT = os.environ.get('OMEGA42_ROOT', '/home/claude/omega42')
sys.path.insert(0, os.path.join(ROOT, 'records', 'omegaweb'))
import register_consult as RC
src = RC.load_sources(ROOT)
items = [
    ('native tower census', 'at depth k the law has (3^k + 1)/2 orbits and a longest period of 8 3^(k-1); every nonzero orbit lifts to three orbits three times as long',
     'REGISTERED by reading: docs/OMEGA42_MATHEMATICAL_PAPER.md Theorem 3.1 (the tower census); the tool returned only weak or no hits'),
    ('Sigma census 4, 9, 40', 'Sigma(a, b) = (b, a + b + b^2) mod 3^k has 4, 9 and 40 orbits at depths 1, 2 and 3',
     'ARCHIVED: Architecture Sigma (CB-807, author-exposed: written by this participant); no register entry'),
    ('order-6 monodromy of the 2-cycle', 'the 2-cycle (0, -1), (-1, 0) has integer monodromy [[1, -1], [1, 0]] of order 6',
     'UNREGISTERED by reading; not novelty evidence'),
    ('Theorem T', 'Sigma^12 - id vanishes to third order at the 2-cycle with v_pi(H(w)) = 3 v_pi(w) + 1',
     'UNREGISTERED by reading; not novelty evidence'),
    ('c-family dichotomy', 'Sigma_c for c divisible by 3 has the orbit structure of the linear law; unit c is conjugate to Sigma_1',
     'the linear-law half is the registered tower census (paper Theorem 3.1); the conjugacies are UNREGISTERED by reading'),
]
for name, st, reader in items:
    c = RC.consult(st, src)
    top = '; '.join('%s %s' % (h['source'], h['strength']) for h in c['hits'][:2]) or 'none'
    print('%-34s tool: %-21s (top hits: %s)\n%34s reader: %s' % (name, c['verdict'], top, '', reader))
