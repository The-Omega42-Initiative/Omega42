"""registers_consulted.py -- PenTOME S1 (OmegaWEB): consult every Omega42 register about each statement before treating
it as unregistered; tool verdict and reader decision recorded separately (the tool's recall is partial)."""
import os, sys
ROOT = os.environ.get('OMEGA42_ROOT', '/home/claude/omega42')
sys.path.insert(0, os.path.join(ROOT, 'records', 'omegaweb'))
import register_consult as RC
src = RC.load_sources(ROOT)
items = [
    ('affine fibre lifting lemma', 'lifts of a depth-k cycle correspond to orbits of y -> J y + t on F_p^2 with J = D(F^L) mod p',
     'ARCHIVED: OmegaFRONTIER I submissions and CB-809/810/811 (this participant and ChatGPT, OmegaLIFT); prior art desJardins-Zieve (1-D), Fan-Liao'),
    ('Fibonacci tower near the fixed point', 'Sigma restricted to (pZ)^2 is the linear Fibonacci tower with (3^k + 1)/2 orbits and longest period 8 3^(k-1) at p = 3',
     'REGISTERED by reading (p = 3): OMEGA42 paper Theorem 3.1, the tower census; p = 5, 7, 11 extensions UNREGISTERED; Pisano periods are classical (Wall 1960)'),
    ('T_C at inert primes', 'Sigma^12 - id has cubic part 4 Q(w) (I - 2J) w; at primes p = 2 mod 3 v(H(w)) = 3 v(w) and the twelve-family has p^(2(k - m_k)) points',
     'p = 3 version ARCHIVED (OmegaFRONTIER I Theorem T); inert-prime form UNREGISTERED by reading; not novelty evidence'),
    ('T_D at split primes', 'normal form of Sigma^2 at the 2-cycle over Z_7 has unit resonant coefficients z1^2 z2 and z2^5; count min(2a+b, 5b) >= k',
     'UNREGISTERED by reading; not novelty evidence (Birkhoff normal forms over Z_p are classical)'),
    ('c-family collapse', 'F_{beta,c} has the linear census when v(c) > v(beta); unit c is conjugate to c = 1',
     'p = 3, beta = 1 half ARCHIVED (OmegaFRONTIER I c-family dichotomy); general form UNREGISTERED'),
    ('reversal symmetry', 'census(beta) = census(-beta) because F_{beta,c} is conjugate to the inverse of F_{-beta,-c} by the swap',
     'UNREGISTERED by reading; standard reversibility argument'),
]
for name, st, reader in items:
    c = RC.consult(st, src)
    top = '; '.join('%s %s' % (h['source'], h['strength']) for h in c['hits'][:2]) or 'none'
    print('%-38s tool: %-21s (top hits: %s)\n%38s reader: %s' % (name, c['verdict'], top, '', reader))
