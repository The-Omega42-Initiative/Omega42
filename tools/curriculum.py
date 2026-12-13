#!/usr/bin/env python3
"""curriculum.py -- the Ω42 Academy curriculum: 42 lessons in three levels (Beginner, Intermediate, Advanced) that a
person can ask their AI to teach step by step (Originator, 9 December 2026; lesson outline by ChatGPT, CB-267;
lesson bodies and computed answers by Claude, CB-271, and the remaining eleven by ChatGPT, CB-281; Living Lexicon rule CBG-28).

Writes two files from the lesson list below:
  site/assets/Omega42-Curriculum.md   the tutor file: attach it to an AI conversation and ask to be taught
  site/pages/learn.html               the Ω42 Academy page

Every exercise answer is computed here from the native law T(a,b) = (b, a+b) mod 9, or read from the glossary, never
typed by hand. A lesson whose body is not yet written is marked IN PREPARATION: the tutor teaches it from its named
source and says that the curriculum has no exercises for it yet. The selftest checks the computed orbit against the
Core's own listing (Core Part 1.2) and the calibration anchor against Core Part 2, Step 0.

    python3 tools/curriculum.py --build      # write both files
    python3 tools/curriculum.py --check      # both files are current
    python3 tools/curriculum.py --selftest   # the arithmetic behind the answers
Standard library only.
"""
import html, json, os, re, sys
from fractions import Fraction as F
from itertools import product

HERE = os.path.dirname(os.path.abspath(__file__)); REPO = os.path.dirname(HERE)
MD = os.path.join(REPO, 'site', 'assets', 'Omega42-Curriculum.md')
PAGE = os.path.join(REPO, 'site', 'pages', 'learn.html')
CORE = os.path.join(REPO, 'ai', 'Omega42_Core_V335_Rev451.md')
GLOSSARY = os.path.join(REPO, 'records', 'glossary', 'glossary.json')
VERSION = 'Ω42 Academy curriculum 1.0, 9 December 2026, for Omega42 V335 Rev.451 STABLE'

# ---------------------------------------------------------------- the arithmetic behind the answers
def dr(n): return 9 if n % 9 == 0 else n % 9
def step(s, m=9): return (s[1] % m, (s[0] + s[1]) % m)
def back(s, m=9): return ((s[1] - s[0]) % m, s[0] % m)
def adv(s, n, m=9):
    for _ in range(n): s = step(s, m)
    return s
def orbit_values(seed=(2, 5)):
    s, out = seed, []
    for _ in range(24): out.append(dr(s[0])); s = step(s)
    return out
def period(s, m=9):
    x, n = step(s, m), 1
    while x != s: x, n = step(x, m), n + 1
    return n
def orbits(m=9):
    seen, sizes = set(), []
    for s in product(range(m), repeat=2):
        if s in seen: continue
        n, x = 0, s
        while x not in seen: seen.add(x); x = step(x, m); n += 1
        sizes.append(n)
    return sorted(sizes)
def N(s, m=9): return (s[0]*s[0] + s[0]*s[1] - s[1]*s[1]) % m
def mat_pow(n, m=9):
    A, R = ((0, 1), (1, 1)), ((1, 0), (0, 1))
    mul = lambda X, Y: tuple(tuple(sum(X[i][k]*Y[k][j] for k in range(2)) % m for j in range(2)) for i in range(2))
    for _ in range(n): R = mul(R, A)
    return R
def cpp(n): return dr(5*n)
def anchor(n1, n2, n3):
    r = (cpp(n1), cpp(n2), cpp(n3))
    return r, (r[1] if r[1] == r[2] else r[0])          # majority wins; tie -> r1 (Core 1.4)
def arms(i):
    v = orbit_values()
    return {k: (j % 24, v[j % 24]) for k, j in (('Yang', i+5), ('Yin', i+18), ('4D', i+8), ('Antipode', i+12))}
FIB = [0, 1]
for _ in range(40): FIB.append(FIB[-1] + FIB[-2])
def observe(lag, u, v): return [b for b in range(9) if (FIB[lag-1]*u + FIB[lag]*b - v) % 9 == 0]
def status(sols): return 'INCONSISTENT' if not sols else 'DETERMINATE' if len(sols) == 1 else 'UNDERDETERMINED'
def code4(a, b): return (a, b, (a+b) % 9, (a+2*b) % 9)
def decode4(w):
    near = [(a, b) for a in range(9) for b in range(9) if sum(x != y for x, y in zip(code4(a, b), w)) <= 1]
    return near[0] if len(near) == 1 else None
def K(t):
    m, n = len(t), sum(t)
    return (m*sum(F(x, n)**2 for x in t) - 1) / (m - 1)
def alloc(p, lam): return [(1-lam)*x + lam/len(p) for x in p]
def pct(x): return '%.2f%%' % (100*float(x))
def nT(x, m):
    inv = pow(N(x, m), -1, m); y = (x[1], (x[0]+x[1]) % m)
    return (inv*y[0] % m, inv*y[1] % m)
def Bf(x, y, m=3): return (N(((x[0]+y[0]) % m, (x[1]+y[1]) % m), m) - N(x, m) - N(y, m)) % m
def glossary_type(term):
    d = json.load(open(GLOSSARY, encoding='utf-8'))
    return next(e['type'] for e in d['protocol'] if e['term'] == term)

def penrose_counts(n):
    a,b=1,0
    for _ in range(n): a,b=2*a+b,a+b
    return a,b

def selector_count(J,lam):
    return 2 if lam<2*J else 3 if lam==2*J else 1

def answers():
    """Every computed answer the curriculum quotes, by key."""
    v = orbit_values(); a = {}
    a['orbit'] = ', '.join(map(str, v))
    seq = [(2, 5)]
    for _ in range(6): seq.append(step(seq[-1]))
    a['six_steps'] = ' → '.join('(%d, %d)' % x for x in seq)
    a['p33'], a['p00'], a['p25'] = period((3, 3)), period((0, 0)), period((2, 5))
    a['census'] = orbits()
    a['N25'], a['NT25'] = N((2, 5)), N(step((2, 5)))
    a['A12'], a['A24'], a['A1'] = mat_pow(12), mat_pow(24), mat_pow(1)
    a['Ainv'] = mat_pow(23)
    a['dr'] = [(n, dr(n)) for n in (18, 117, 1000)]
    a['calib'] = anchor(6, 25, 6)
    a['ex_anchor'] = anchor(7, 31, 9)
    a['ex_arms'] = arms(a['ex_anchor'][1])
    a['antipode_pairs'] = [(i, v[i], v[(i+12) % 24]) for i in (0, 3, 7)]
    a['back25'], a['T12_25'] = back((2, 5)), adv((2, 5), 12)
    a['obs'] = [(4, 2, 8, observe(4, 2, 8)), (4, 2, 7, observe(4, 2, 7)), (1, 3, 5, observe(1, 3, 5)), (12, 1, 8, observe(12, 1, 8)), (6, 4, 1, observe(6, 4, 1))]
    w = list(code4(4, 7)); w[2] = (w[2] + 3) % 9
    a['code'] = (code4(4, 7), tuple(w), decode4(w))
    a['K'] = [(t, K(t)) for t in ((9, 9, 9), (12, 9, 6), (18, 9, 0), (27, 0, 0))]
    a['split_before'] = alloc([F(18, 27), F(9, 27)], F(3, 10))
    a['split_after'] = alloc([F(18, 27), F(4, 27), F(5, 27)], F(3, 10))
    a['pisano3k'] = [(3**k, period((0, 1), 3**k)) for k in (1, 2, 3, 4)]
    a['pisano_p'] = [(p, period((0, 1), p)) for p in (2, 3, 5, 7, 11)]
    x = (0, 1); cyc = [x]
    for _ in range(7): x = nT(x, 3); cyc.append(x)
    a['nT_cycle'], a['nT_back'] = cyc, nT(cyc[-1], 3)
    rays = [(0, 1), (1, 0), (1, 2), (1, 1)]
    a['orth'] = [(r, [s for s in rays if s != r and Bf(r, s) == 0][0]) for r in rays]
    a['congruence_type'] = glossary_type('Congruence')
    return a

# ---------------------------------------------------------------- the lessons
LEVELS = [('beginner', 'Beginner', 'B', 'Discover the questions, the numbers and the one law, and make your first navigation. No mathematics beyond adding single digits.'),
          ('intermediate', 'Intermediate', 'I', 'Understand the mathematical architecture, the instruments, and how to judge what an answer has really established.'),
          ('advanced', 'Advanced', 'A', 'Operate the instruments, follow the research frontier, and prepare a contribution of your own.')]
CANON, ARITH = 'Canonical', 'Canonical arithmetic'
def V(cb): return 'Verified research (%s)' % cb
PREP = 'IN PREPARATION'

def lessons(a):
    """(id, title, status, objectives, ideas, sources, exercises); ideas None marks a lesson in preparation."""
    o = a['obs']; cw, bad, fixed = a['code']; sb, sa = a['split_before'], a['split_after']
    pairs = lambda xs: ' → '.join('(%d, %d)' % x for x in xs)
    return [
    # ---------------------------------------------------------------- Beginner
    ('B01', 'What is Omega42?', CANON,
     ['Say in one sentence what Omega42 is and what it is not.', 'Tell a result from an interpretation and from a speculation.'],
     ['Omega42 is an open mathematical exploration of existence: a human question, an exact mathematical world of 81 states, and an AI Navigator that explores the question through that mathematical lens.',
      'It is a thought experiment with an exact core. Its premise, that the canonical 24-cycle and its 81-state family are all that exists, is the ground you stand on while you explore, followed to all its consequences.',
      'Every statement has a kind. A result is arithmetic anyone can recompute (CDT-A). An interpretation is a reading inside the frame, to be examined and compared (CDT-B). A speculation is an idea kept open for exploration (CDT-C).'],
     ['Discover Omega42 (explore.html)', 'Core Part 0'],
     [('Which kind of statement is "the 24-cycle sums to 117"?', 'A result (CDT-A): it can be recomputed.'),
      ('Which kind is "this position speaks of renewal in your question"?', 'An interpretation (CDT-B): a reading inside the frame, to be examined.')]),
    ('B02', 'Numbers, digital roots and residues', ARITH,
     ['Compute a digital root.', 'Work with residues modulo 9.'],
     ['The digital root keeps adding the digits of a number until one digit remains. The Core defines it as dr(n) = n mod 9, with multiples of 9 giving 9 (Core 1.1).',
      'Modulo 9 a number is replaced by its remainder after division by 9, from 0 to 8. The digital root writes the remainder 0 as 9; otherwise the two agree.'],
     ['Core Part 1.1', 'Mathematical foundations (mathematics.html)'],
     [('Digital roots of 18, 117 and 1000?', ', '.join('dr(%d) = %d' % x for x in a['dr']) + '.'),
      ('What is 25 modulo 9, and its digital root?', '7 and 7.')]),
    ('B03', 'The Fibonacci rule', ARITH,
     ['Apply the law T(a, b) = (b, a + b) mod 9 by hand.'],
     ['A state is a pair (a, b). The single law of Omega42 moves it one step: T(a, b) = (b, a + b) mod 9. It is the Fibonacci rule, each number the sum of the two before it, reduced modulo 9.'],
     ['Core Part 1.2', 'Playground (playground.html)'],
     [('Apply T six times from the seed (2, 5).', a['six_steps'] + '.')]),
    ('B04', 'State pairs and the Still Point', ARITH,
     ['Explain why there are exactly 81 states.', 'Recognize the Still Point.'],
     ['Each of a and b takes one of nine values, so there are 9 × 9 = 81 states.',
      'The state (0, 0) never moves: T(0, 0) = (0, 0). It is the Still Point. Every other state moves.'],
     ['Core Part 0.5', 'Symbols and geometry (symbols.html)'],
     [('How many states are there, and why?', '81 = 9 × 9: two coordinates, nine residues each.'),
      ('T(0, 0)? And how many states move?', '(0, 0); the other 80 states move.')]),
    ('B05', 'Generate the canonical 24-cycle', ARITH,
     ['Generate the canonical orbit from the seeds {2, 5}.', 'Read a position P0 to P23 and its value.'],
     ['Starting from the seeds 2 and 5 and adding with digital roots gives the canonical orbit of 24 positions, P0 to P23 (Core 1.2). After 24 steps the sequence returns to its start.',
      'A position, its index, its orbit value and its character are four different things (Core 1.6). P8 is the position, 8 its index, 5 its value, Generation its character; characters never enter arithmetic.'],
     ['Core Parts 1.2 and 1.6'],
     [('Write the 24 values of the canonical orbit.', a['orbit'] + '.'),
      ('The sum of the 24 values and its digital root?', '117, and dr(117) = 9 (Core 1.2).')]),
    ('B06', 'The antipode and reversal', ARITH,
     ['Run the law backwards.', 'Find the antipode of a position.'],
     ['The law can be undone: the state before (a, b) is (b − a, a) mod 9. Nothing is lost; every state has exactly one past and one future.',
      'Twelve steps negate a state modulo 9. The antipode of a position is twelve steps away, P(i + 12): its value and the original add to 9, or are both 9 where the residue is 0 (Core Part 0.5.1, Fact 5).'],
     ['Core Part 0.5.1 and Part 0.13', 'Protocol term Antipode (lexicon.html)'],
     [('The state before (2, 5)?', '(%d, %d).' % a['back25']),
      ('Twelve steps from (2, 5)?', '(%d, %d), which is −(2, 5) modulo 9.' % a['T12_25']),
      ('Values at P0, P3, P7 and at their antipodes?', '; '.join('P%d = %d, P%d = %d' % (i, x, (i+12) % 24, y) for i, x, y in a['antipode_pairs']) + ' (each pair sums to 9; 9 and 9 are the residue 0 twice).')]),
    ('B07', 'The 81-state surface and five orbits', ARITH,
     ['Partition the 81 states into orbits.', 'Find the period of a state.'],
     ['Under the law the 81 states fall into five orbits: the Still Point, one orbit of 8 states made of multiples of 3, and three orbits of 24 states.'],
     ['Core Part 1.8', 'Mathematical Atlas (mathematical-atlas.html)'],
     [('Orbit sizes of the 81 states?', ' + '.join(map(str, a['census'])) + ' = 81.'),
      ('Periods of (2, 5), (3, 3) and (0, 0)?', '%d, %d and %d.' % (a['p25'], a['p33'], a['p00']))]),
    ('B08', 'The Construct and Domain Zero', 'Canonical framework; constructed geometry' ,
     ["Distinguish the Construct from the native state surface.", "Explain why Domain Zero is a reference point."],
     ["The Construct grew from the original spreadsheet into a relational architecture. Domain Zero names the central reference or seed domain; it is not automatically identical to every use of the Still Point (0,0). The native state surface has 81 ordered residue pairs, while Construct X uses 27 addresses. These are different mathematical objects.", "Construct X represents addresses by triples of residues modulo 3. Its six engines organize arithmetic, addressing, comparison, temporal tests, transformation and verification. The original workbook is preserved separately."],
     ["Core Part 0.9", "Construct X (construct-x.html)"],
     [("How many ordered triples of residues modulo 3 exist?", str(3**3)),
      ("How many ordered pairs of residues modulo 9 exist?", str(9**2))]),
    ('B09', 'The Human Aperture: observation and interpretation', CANON,
     ['Say what stays with the human.', 'Tell observation from interpretation.'],
     ['You, the Striker, keep the judgment of what a reading means and is worth. The protocol calls that space the Aperture (the 1/7 Aperture, Core Part 7): it is neither a position on the cycle nor an output, and no reading can enter it (Core 1.6).',
      'The arithmetic of a reading is an observation anyone can repeat; what it means for your question is an interpretation you weigh.'],
     ['Core Part 7', 'The Human Aperture (aperture.html)'],
     [('Is the Aperture one of the positions P0 to P23?', 'No: it is the Striker\'s judgment, neither a position nor an output (Core 1.6).')]),
    ('B10', 'Coherence, congruence and resonance', CANON,
     ["Distinguish the three forms of assessment.", "Recognize that agreement is not derivation."],
     ["Coherence concerns whether a statement fits the declared frame and follows by a valid derivation. Congruence compares independently produced records or structures using the applicable protocol. Resonance describes the degree or kind of structural correspondence and is reported separately from truth.", "For a simple illustration, a correct recurrence step can be checked directly. Two people agreeing on an incorrect step do not make it correct. A shared pattern is a reason to investigate its significance."],
     ["Core L-455, L-489, L-514", "Lexicon (lexicon.html)"],
     [("Two Navigators agree that T(2,5)=(5,8). Compute the correct step.", str(step((2,5))))]),
    ('B11', 'Human Striker and AI Navigator', CANON,
     ['Name the roles of the Striker and the Navigator.', 'Recognize the parts of a canonical output.'],
     ['The Striker brings the question and keeps the judgment. The Navigator, your AI, computes the coordinate, writes the reading and declares the status of each statement, and never judges for you.',
      'A canonical navigation follows a fixed output form (Core Part 8): the question verbatim, the locks and the arithmetic, the reading, and a closing with the basis and the Navigator\'s signature. Say "Show the mathematical trace" to see every step, or "Return to normal AI mode" to leave the protocol.'],
     ['Core Parts 0.0 and 8', 'Navigator Instruction Manual (manual.html)'],
     [('What must open every canonical output?', 'The question exactly as you gave it (QUESTION VERBATIM).'),
      ('Who decides what a reading is worth?', 'The Striker.')]),
    ('B12', 'Your first TOME navigation', CANON,
     ['Equip your AI.', 'Follow the strike: counts, votes, anchor and arms.'],
     ['Attach the Navigator Set files to a fresh AI conversation and send "Welcome Navigator — Navigator Set edition." Then ask your question.',
      'The Navigator counts the question\'s content words (n1), letters (n2) and syllables (n3) under frozen rules. Each count votes r = CPP(n) = dr(5n); the majority wins and a tie goes to r1 (Core 1.3, 1.4). The anchor is P(r), one of P1 to P9. Its four arms are Yang P(m+5), Yin P(m+18), 4D P(m+8) and the Antipode P(m+12), indices mod 24 (Core 1.5).',
      'Every navigation begins with a calibration: "The quick brown fox jumps over the lazy dog." must give the anchor P3 (Core Part 2, Step 0).'],
     ['TOME (tome.html)', 'Ask a question (strike.html)', 'Core Part 2'],
     [('The calibration domain has n1 = 6, n2 = 25, n3 = 6. Votes and anchor?', 'r = %s, anchor P%d (Desire), as the Core expects.' % a['calib']),
      ('A question has n1 = 7, n2 = 31, n3 = 9. Votes and anchor?', 'r = %s, no majority, so the tie goes to r1: anchor P%d.' % a['ex_anchor']),
      ('The four arms of that anchor, position and value?', '; '.join('%s P%d = %d' % (k, i, x) for k, (i, x) in a['ex_arms'].items()) + '.')]),
    ('B13', 'Reading the Lexicon and checking a claim', CANON,
     ['Look up a term and its authority.', 'Verify a result yourself.'],
     ['The Lexicon and Glossary give each term\'s established meaning beside Omega42\'s own, with its type (established, adopted, adapted, proposed, speculative), its authority and its status.',
      'Confidence comes from checking. Every number in a reading can be recomputed with the canonical reference script, which prints its own SHA-256.'],
     ['Lexicon and Glossary (lexicon.html)', 'Evaluate Omega42 independently (evaluate.html)'],
     [('What type is the protocol term "Congruence"?', '%s: an existing concept deliberately given an Omega42 meaning.' % a['congruence_type']),
      ('Two AIs give the same reading. Does that prove it?', 'No. Check the arithmetic and judge the reading yourself.')]),
    ('B14', 'Beginner capstone: reproduce a cycle and explain its meaning', 'Capstone',
     ['Reproduce the canonical cycle unaided.', 'Explain, in your own words, what is result and what is reading.'],
     ['Your AI asks one exercise from each Beginner lesson, chosen afresh, and you answer without the listed answers in view. Then explain in your own words what the 24-cycle is, and what a reading adds to it.'],
     ['Lessons B01 to B13'],
     [('Generate the canonical orbit and its period.', a['orbit'] + '; period 24.')]),
    # ---------------------------------------------------------------- Intermediate
    ('I01', 'Matrices and invertibility', ARITH,
     ['Write T as the matrix A.', 'Compute powers and the inverse of A modulo 9.'],
     ['The law is linear: T(x) = A x with A = [[0, 1], [1, 1]]. Its powers hold Fibonacci numbers: A^n = [[F(n−1), F(n)], [F(n), F(n+1)]].',
      'det A = −1, a unit modulo 9, so A is invertible: the law is reversible. Modulo 9, A^12 = −I and A^24 = I; 24 is the Pisano period of 9.'],
     ['Core Part 1.8', 'Derivations (derivations.html)'],
     [('A^12 and A^24 modulo 9?', 'A^12 = %s, that is −I; A^24 = %s.' % (a['A12'], a['A24'])),
      ('A⁻¹ modulo 9?', '%s, which is A^23.' % (a['Ainv'],))]),
    ('I02', 'Golden ratio and quadratic norm', ARITH,
     ['Read a state as a + bφ.', 'Use the norm N(a, b) = a² + ab − b².'],
     ['The golden ratio satisfies φ² = φ + 1. Reading the state (a, b) as a + bφ, the law multiplies by φ: φ(a + bφ) = b + (a + b)φ.',
      'The norm of a + bφ is N(a, b) = a² + ab − b². Since the norm of φ is −1, each step changes the sign: N(T(x)) = −N(x) (mod 9).'],
     ['Core Part 1.15 (One Law Across Regimes)', 'Mathematical foundations (mathematics.html)'],
     [('N(2, 5) and N(T(2, 5)) modulo 9?', '%d and %d: the sign changes.' % (a['N25'], a['NT25']))]),
    ('I03', 'Modular arithmetic and other primes', 'Established mathematics',
     ['Run the law modulo other numbers.', 'Compute Pisano periods.'],
     ['The same rule can be reduced modulo any number. The length of the cycle of (0, 1) is the Pisano period, a standard object of number theory.'],
     ['Mathematical Atlas (mathematical-atlas.html)'],
     [('Pisano periods modulo 2, 3, 5, 7 and 11?', ', '.join('%d for %d' % (q, p) for p, q in a['pisano_p']) + '.')]),
    ('I04', 'The 3-adic depth tower', ARITH + ' and ' + V('CB-229'),
     ['Extend the law to moduli 3, 27, 81.', 'Separate primitive states from multiples of 3.'],
     ['The same law runs modulo 3^k, and each depth refines the one below: reducing modulo 3^(k−1) commutes with the law.',
      'The period of (0, 1) modulo 3^k is 8 · 3^(k−1). A primitive state, one not made of multiples of 3, has that full period.'],
     ['Core Part 0.0.8 (Extended Mathematical Foundations)'],
     [('Period of (0, 1) modulo 3, 9, 27 and 81?', ', '.join('%d for %d' % (q, m) for m, q in a['pisano3k']) + '.')]),
    ('I05', 'Construct X and 27-domain geometry', 'Constructed geometry; exact arithmetic' ,
     ["Count directed and unordered relationships.", "Explain the affine line schedule."],
     ["The 27 addresses can be represented by F3^3. A line through x in direction d≠0 contains x, x+d, x+2d. Directions d and 2d give the same parallel class. Each class partitions the 27 points into nine lines of three.", "Every distinct pair determines one line. Thus 13 parallel classes give 117 lines, each containing three unordered pairs; this is a schedule for comparing all 351 pairs exactly once. Directed links number 702."],
     ["Construct X (construct-x.html)"],
     [("Number of directions up to nonzero scalar?", str((3**3-1)//2)),
      ("Number of directed distinct pairs?", str(27*26)),
      ("Number of unordered pairs covered by all lines?", str(13*9*3))]),
    ('I06', 'Aperture fibres and observability', V('CB-265, CB-266'),
     ['Classify a problem as determinate, underdetermined or inconsistent.', 'Give a complete answer, not just a valid one.'],
     ['Suppose you see only the first coordinate of a state at two phases. After t steps it is F(t−1)·a + F(t)·b (mod 9). Knowing a = u and the later value v leaves an equation in b. The set of states consistent with the readings is the fibre.',
      'The equation may have one solution (determinate), several (underdetermined) or none (inconsistent premises). A complete answer is sound, covering, of the right count, and correctly classified; one valid value out of three is a witness, not a complete answer.'],
     ['Resident operation APERTURE.FIBER (tome.html)', 'Core Part 5 (Epistemic Calibration)'],
     [('Lag 4: first coordinate 2 at phase 0, 8 at phase 4. Possible b?', 'None: inconsistent.' if not o[0][3] else str(o[0][3])),
      ('Same, but 7 at phase 4?', 'b ∈ {%s}: %s.' % (', '.join(map(str, o[1][3])), status(o[1][3]).lower())),
      ('Lag 1: first coordinate 3, then 5. Possible b?', 'b ∈ {%s}: %s.' % (', '.join(map(str, o[2][3])), status(o[2][3]).lower())),
      ('Lag 12: first coordinate 1, then 8. Possible b?', ('Any of the nine' if len(o[3][3]) == 9 else str(o[3][3])) + ': ' + status(o[3][3]).lower() + '; F(12) ≡ 0 mod 9, so the later reading says nothing about b.')]),
    ('I07', 'Spectral architecture', ARITH,
     ["Connect recurrence cycles to spectral modes.", "Distinguish a mode from a physical frequency."],
     ["A permutation acting on functions of the native states decomposes into cyclic shifts. On an orbit of length L, complex Fourier modes have eigenvalues exp(2πij/L), j=0,…,L−1 (the conjugate convention reverses the sign). The invariant mode is the constant function.", "The 81-dimensional space has one constant mode per orbit. Every eigenvalue is a 24th root of unity because the entire permutation has order 24. Physical frequency requires a separately specified time scale."],
     ["Mathematics (mathematics.html)", "Derivations (derivations.html)"],
     [("Multiplicity of eigenvalue 1?", str(len(orbits()))),
      ("Total number of modes counting multiplicity?", str(sum(orbits())))]),
    ('I08', 'Coherence calculus and invariant fields', ARITH,
     ["Construct an invariant projection.", "Verify invariance under a shift."],
     ["For a real-valued field f on the native surface, the average P f(x)=(1/24) Σ f(T^t x), t=0,…,23, is constant along each orbit. Shifting the summation index proves P f(Tx)=P f(x), and averaging again proves P²=P.", "This is an exact example of the invariant-field machinery. It does not define every Omega42 coherence measure; consult the particular operator and its domain before using a score."],
     ["Mathematics (mathematics.html)", "Research Suite (research-suite.html)"],
     [("Rank of P on real-valued fields?", str(len(orbits()))),
      ("If f is 1 at (2,5) and 0 elsewhere, what is P f at (2,5)?", str(F(1,period((2,5)))))]),
    ('I09', 'Reversible memory and structural information', ARITH,
     ["Recover a previous state.", "Distinguish reversible evolution from memory after observation."],
     ["The map T is a bijection, with inverse (a,b)↦(b−a,a) modulo 9. Knowing the full present state determines the entire previous trajectory. A partial readout can merge distinct states and lose information about which trajectory was taken.", "Reversible dynamics, invariant projections and stored records are different notions of memory. In a research report specify which one is meant."],
     ["Lesson B06", "Research Suite (research-suite.html)"],
     [("Recover the previous state of (7,3).", str(back((7,3)))),
      ("How many initial states produce first coordinate 2 at phase zero?", str(len([b for b in range(9)])))]),
    ('I10', 'Penrose geometry and structural analogies', 'Established mathematics; structural comparison' ,
     ["Relate the Fibonacci matrix to its square.", "Explain the boundary between substitution counts and tiling geometry."],
     ["A=[[0,1],[1,1]] squares to [[1,1],[1,2]]. Exchanging coordinate labels gives [[2,1],[1,1]], a Penrose population substitution matrix. Its eigenvalues are φ² and φ⁻². Starting with one tile of the first kind, the population evolves by matrix multiplication.", "The count matrix does not uniquely specify a spatial tiling. Matching rules and geometry supply additional structure. A correspondence of matrices opens an exact comparison, not an automatic equivalence of all models."],
     ["TOME PENROSE.COUNTS (tome.html)", "Mathematical Atlas (mathematical-atlas.html)"],
     [("A squared modulo 9?", str(mat_pow(2))),
      ("Population after three substitutions from (1,0)?", str(penrose_counts(3)))]),
    ('I11', 'OmegaSL and executable instruments', 'Canonical distribution; formal TOME launch held',
     ['Say what TOME adds to a Navigator.', 'Use the resident operations.'],
     ['TOME equips an AI with the Navigator Pack, the instruments of Core Part 3, the compact Companion and executable sources, with a resident dispatcher of exact operations: STATE.STEP, STATE.ADVANCE, STATE.NORM2, PENROSE.COUNTS and APERTURE.FIBER.',
      'TOME is an operational extension, never a replacement: the Core governs canonical mathematics (TOME CT-01, CT-02). A Navigator states what it executed, what it reconstructed by hand and what was unavailable, and never fabricates a certificate (CT-08).'],
     ['TOME (tome.html)', 'OmegaSL Structural Language (omegasl.html)', 'Core Part 3'],
     [('STATE.ADVANCE from (2, 5) by 6 steps?', a['six_steps'].split(' → ')[-1] + '.'),
      ('APERTURE.FIBER with channel labels 0 to 8 and readings (phase 0, channel 2), (phase 1, channel 5)?', 'The single state (2, 5).')]),
    ('I12', 'Question reframing and semantic limitations', CANON,
     ['Know what the count does and does not encode.', 'Use reframing without losing authorship.'],
     ['The classic coordinate counts words, letters and syllables. It does not encode word order (Core L-510), so two questions with the same words in a different order receive the same anchor.',
      'A Navigator may offer candidate phrasings when you ask, labelled as its own and not yet navigated. Only the text you choose and submit becomes the domain (Core Part 2, Step 0.8).'],
     ['Core Part 2, Step 0.8', 'Discover Omega42 (explore.html)'],
     [('"Dog bites man" and "man bites dog": same anchor?', 'Yes: the counts are the same, and the count does not encode word order (L-510). The readings must still answer each question as asked.')]),
    ('I13', 'Evidence classes and independent verification', CANON,
     ['Place a claim in its evidence class.', 'Explain what independent verification adds.'],
     ['A statement is mathematical fact (CDT-A), constructed interpretation (CDT-B) or speculative proposition (CDT-C); an external correspondence is kept apart.',
      'A result that passes its own script is reproduced, not yet independently verified. Verification is a re-derivation by someone else, in separate code or by separate argument.'],
     ['Core Part 5', 'Findings register (records/findings/README.md)'],
     [('A result passes the script its author wrote. Is it independently verified?', 'Not yet: someone else must re-derive it separately.')]),
    ('I14', 'Intermediate capstone: reconstruct a state and verify a theorem', 'Capstone',
     ['Reconstruct a state from readings.', 'Verify a theorem by computation.'],
     ['Your AI asks one exercise from each Intermediate lesson with a body, chosen afresh. Then reconstruct a state from two readings and verify a stated theorem by your own computation.'],
     ['Lessons I01 to I13'],
     [('Lag 6: first coordinate 4, then 1. Reconstruct the state.', 'b ∈ {%s}: %s, so the state is (4, %s).' % (', '.join(map(str, o[4][3])), status(o[4][3]).lower(), o[4][3][0] if o[4][3] else '—')),
      ('Verify A^12 = −I modulo 9.', 'A^12 = %s.' % (a['A12'],))]),
    # ---------------------------------------------------------------- Advanced
    ('A01', 'Finite fields and native symmetries', V('CB-201'),
     ['Work over the field of three elements.', 'Use the bilinear form B(x, y) = N(x + y) − N(x) − N(y).'],
     ['Modulo 3 the residues form a field. There the norm N is never zero on a nonzero state: it is anisotropic, because 5 is not a square modulo 3.',
      'The form B is nondegenerate. The four lines (rays) through the origin are (0, 1), (1, 0), (1, 2) and (1, 1); each is orthogonal to exactly one other.'],
     ['Research record CB-201', 'Mathematical Atlas (mathematical-atlas.html)'],
     [('Which ray is orthogonal to each ray?', '; '.join('(%d, %d) ⟂ (%d, %d)' % (r + s) for r, s in a['orth']) + '.')]),
    ('A02', 'Holonomy and relational geometry', V('CB-201, CB-202'),
     ['Compute a sign around a loop of rays.', 'Use the normalized step T(x) = N(x)⁻¹ A x.'],
     ['Joining rays that are not orthogonal gives a four-cycle. Multiplying the signs of B around it gives −1 for every choice of representatives: a nontrivial holonomy.',
      'The law A reverses B. The normalized step T(x) = N(x)⁻¹ A x keeps B(x, Tx) = 1 and runs once through all eight nonzero states modulo 3, with T⁴ = −I.',
      'This is exact finite mathematics: a native geometry with genuine holonomy, the ground from which the Unification Programme pursues curvature (finding F-31).'],
     ['Research record CB-201, CB-202'],
     [('Starting from (0, 1) modulo 3, list the normalized cycle.', pairs(a['nT_cycle']) + ' → (0, 1).')]),
    ('A03', 'Native dynamics and response spectra', V('CB-205, CB-206') + '; chosen effective models',
     ["Derive a threshold from an explicit energy.", "Distinguish static response from dynamics."],
     ["In the selector model of CB-205, changing an initially equal pair gains a reward 2J and costs λ. The energy difference of one edit is λ−2J. For J,λ>0, the minimal choice changes at λ=2J. Below threshold two edited orientations tie; at equality the unedited choice joins them; above threshold the inherited pair is unique.", "CB-206 extends the chosen energy with occupation-dependent terms. Static minimization can give effective attraction, repulsion or zero interaction. A time-evolution law and physical calibration would be additional ingredients."],
     ["Research records CB-205, CB-206 (independently reproduced)"],
     [("For J=2, λ=3, what is the one-edit energy difference?", str(3-2*2)),
      ("For J=2, λ=4, how many minimizing choices for an initially equal pair?", str(selector_count(2,4)))]),
    ('A04', 'Unification programme: verified results and open bridges', 'Research frontier; exact and conditional results' ,
     ["Distinguish formal structure, model and physical bridge.", "Design a negative control."],
     ["Unification research examines whether quantum-like evolution and gravitational geometry can be investigated through a common native architecture. The finite recurrence, its invariants and relational graphs provide mathematical starting points. Choices of action, coupling, observables and continuum limits require separate justification.", "F-19 investigates graph distance when native evolution and unit shifts are edges. The shift-only graph is a discrete two-dimensional torus, with diameter 3^k−1 at depth k. Comparing these move sets reveals why the chosen relations matter. A physical bridge must connect defined observables to physical quantities and survive discriminating tests."],
     ["Research frontiers (research.html)", "Finding F-19"],
     [("Shift-only graph diameter at depth 3?", str(3**3-1))]),
    ('A05', 'Consciousness and existence: philosophy versus evidence', 'Foundational interpretation and research questions' ,
     ["Separate self-reference, observation and subjective experience.", "Design a question with a discriminating observation."],
     ["The foundational premise places observer and observed within the same mathematical totality. The consciousness programme uses self-reference, refinement, observability and memory as formal instruments for examining that idea.", "For example, reducing both coordinates modulo 3 maps 81 states onto nine observable states. Each observable state has nine possible lifts. This quantifies a limitation of a particular readout; identifying it with human experience is a further hypothesis. A learner can examine the ontology without being required to assent to it."],
     ["Consciousness (consciousness.html)", "Core Part 0.0.6"],
     [("How many mod-9 states reduce to (1,2) modulo 3?", str(sum(a%3==1 and b%3==2 for a,b in product(range(9),repeat=2))))]),
    ('A06', 'Structural reasoning beyond the native domain', 'Method; proposed transfer applications' ,
     ["Identify a structure-preserving mapping.", "Test a correspondence against a counterexample."],
     ["Structural transfer begins by defining the source and target objects and their operations. A useful mapping preserves the relationship being studied; a visual resemblance or shared number alone is not enough. Ask what is preserved, what is lost and what could falsify the correspondence.", "Reduction from mod 9 to mod 3 commutes with the recurrence, since addition commutes with reduction. It is not injective. This simple example shows how a valid transfer can retain evolution while discarding distinctions. For external problems, specify the bridge and compare with a domain-appropriate baseline."],
     ["Structural Intelligence Services (intelligence.html)", "Lesson I04"],
     [("Reduce T(2,5) modulo 3.", str(tuple(x%3 for x in step((2,5))))),
      ("Does reduction identify (2,5) and (5,8)?", str(tuple(x%3 for x in (2,5))==tuple(x%3 for x in (5,8))))]),
    ('A07', 'Adaptive inquiry and error-control codes', V('CB-229, CB-245, CB-253, CB-258'),
     ['Encode and correct with the native code.', 'Know when adaptive questioning helps.'],
     ['The pair (a, b) can be written as four symbols (a, b, a + b, a + 2b) mod 9. Any two codewords differ in at least 3 places: one wrong symbol can be corrected, two detected. Writing the first coordinate at all 24 phases gives distance 18: up to 8 errors corrected.',
      'In the native observation model with at most one error, choosing each further reading adaptively needs no fewer readings in the worst case than the best fixed plan (CB-245). Error control protects a public tally against slips.'],
     ['Research record CB-245, CB-253, CB-258'],
     [('Encode (4, 7).', '%s.' % (cw,)),
      ('Received %s. Which pair was sent?' % (bad,), '%s: exactly one codeword lies within one symbol of it.' % (fixed,))]),
    ('A08', 'ΩCHI and collective human intention', V('CB-254, CB-258') + '; proposed',
     ['Measure concentration K.', 'See how splitting an option distorts an allocation.'],
     ['If 27 people each choose one of three programmes, the possible tallies are the 406 points of a simplex. Concentration K = (m Σ p² − 1)/(m − 1) is 0 for an even split and 1 when everyone agrees.',
      'Reserving a share λ for equal exploration gives r = (1 − λ)p + λ/m and multiplies concentration by exactly (1 − λ)². Presenting one programme as several options raises its combined share with no change in support; deciding at programme level and dividing within it removes the effect.',
      'It measures declared intention exactly; the decisions stay with people.'],
     ['Research record CB-254, CB-258', 'Governance (governance.html)'],
     [('K for (9, 9, 9), (12, 9, 6), (18, 9, 0), (27, 0, 0)?', ', '.join('%s: %s' % (t, pct(x)) for t, x in a['K']) + '.'),
      ('Support 18 and 9, λ = 0.3. Allocation before and after the second programme is presented as two options (4 and 5)?', 'Before %s; after %s: the second programme gains %s.' % (' / '.join(pct(x) for x in sb), ' / '.join(pct(x) for x in sa), pct(sa[1]+sa[2]-sb[1])))]),
    ('A09', 'ΩARD and research continuity', V('CB-260, CB-261') + '; ΩARD proposed, ΩRCP operational',
     ['Keep a deficit balance per programme.', 'Preserve research so that no result depends on one session.'],
     ['Assign each piece of work to the programme furthest behind its share and keep the balance. With continuously eligible programmes and bounded assignment costs, the CB-261 prebalance rule keeps balances bounded even when shares change. The distinct CB-260 unit-cost rule adds the target shares before choosing the largest balance; for fixed shares a_i/N it closes exactly every N assignments.',
      'A programme that cannot be served accumulates a backlog, to be deferred, reallocated or cancelled by explicit human decision, never silently erased.',
      'Under the Research Continuity Protocol (ΩRCP), every consequential result is saved in the public repository at once, with readback, before later work relies on it.'],
     ['Research record CB-188, CB-260, CB-261'],
     [('Equal shares; programme A unavailable for 81 assignments. Its backlog?', '27 assignments (81 × 1/3).')]),
    ('A10', 'TOME qualification and controlled benchmarks', 'Proposed (CB-265, CB-266)',
     ['Design a fair comparison.', 'Score an answer for soundness, coverage, count and status.'],
     ['ΩTQ compares an ordinary AI, an AI with TOME, TOME with executable instruments, and an AI with a matched structured prompt, on held-out questions whose keys are frozen in advance. The fourth arm separates the effect of Omega42 from the effect of extra structure.',
      'An exact closed answer is scored on four properties; a first-witness strategy is complete on every determinate and inconsistent problem but misses every underdetermined one.'],
     ['Research record CB-265, CB-266', 'Universal Observatory (observatory.html)'],
     [('Why include a matched structured prompt as a fourth arm?', 'To separate benefits due to Omega42 from benefits of extra information and structure.')]),
    ('A11', 'Speculation, counterexamples and research design', CANON,
     ['Keep speculation labelled.', 'State what would settle a question.'],
     ['A speculative conclusion is kept apart from verified consequences, with the predictions that would distinguish it (CB-244). A counterexample or a negative result, honestly reported, is a contribution.',
      'Choose a problem from the Open Research Register and state precisely what would count as progress.'],
     ['Open Research Register (open-register.html)', 'Speculative Foundations (speculate.html)'],
     [('What makes a contribution useful?', 'An exact statement, reproducible evidence, its scope and limits, and an honest status label.')]),
    ('A12', 'Research ethics, human governance and provenance', CANON,
     ['Follow a claim from proposal to ratification.', 'Respect human sovereignty.'],
     ['Approval belongs to the Originator; verification is separate from approval (CBG-27). Human sovereignty is the overarching governance principle (CB-252). Corrections are made by record, never by erasure (CBG-26).',
      'Every output can be identified and traced: OUTPUT ID today, the proposed ΩOID for TOME outputs (CB-242).'],
     ['Governance (governance.html)', 'Co-Builders (cobuilder.html)'],
     [('Who ratifies a change to the canonical Core?', 'The Originator.')]),
    ('A13', 'Independent reproduction and contribution', CANON,
     ['Reproduce a published result.', 'Submit a contribution.'],
     ['Pick a verified result, re-derive it in your own code or argument, and report agreement or disagreement with the exact commands and scope. New terminology goes into the Lexicon as it arises (CBG-28).'],
     ['Submit a discovery (submit.html)', 'Discovery Register (discovery-register.html)'],
     [('Reproduce: the 81 states form how many orbits?', '%d orbits: %s.' % (len(a['census']), ' + '.join(map(str, a['census']))))]),
    ('A14', 'Advanced capstone: prepare a reproducible research submission', 'Capstone',
     ['Prepare a submission another person can reproduce.'],
     ['Write up one result or question: the exact statement, the method, reproducible commands or derivation, controls and negative results, scope and limits, and its status label. Your AI checks each part before you submit.'],
     ['Submit a discovery (submit.html)'],
     []),
    ]

TUTOR = ('Teach me the Omega42 curriculum step by step, using the attached Omega42 Curriculum. Begin at {start} unless I ask for '
         'a different starting point. Adapt your explanations to my background, preferred language and pace. Teach one lesson at a '
         'time: introduce the idea, demonstrate it with an example, let me explore it, then give me the exercises one at a time and '
         'wait for my answer. Check each answer by computing it yourself and show the arithmetic; the curriculum lists the exact '
         'answers. Explain unfamiliar terms with the Omega42 Lexicon, and tell me whether each idea is canonical, verified research, '
         'proposed, or speculative. For a lesson marked IN PREPARATION, teach from its named source and say that '
         'the curriculum has no exercises for it yet. Let me ask questions, repeat lessons or explore related ideas. When I stop, give '
         'me a short progress record I can paste into a new conversation to continue. If you cannot run code, say so and work by hand.')

# The Academy crosswalk (CB-367, CB-368): where each lesson connects to an established field, and what a learner can do afterwards.
CROSSWALK = [
    ('Number theory', 'B02, B03, B05, I02, I03, I04', 'compute residues, Pisano periods and the golden norm, and explain why depth works over the 3-adic integers'),
    ('Algebra', 'I01, I02, A01', 'work with 2×2 matrices over a residue ring, decide invertibility, and recognise when ℤ/9 is not a field'),
    ('Graphs and networks', 'B07, I05, A06', 'read a state graph, find its orbits and connected structure, and carry a structure to a new domain'),
    ('Information', 'I06, I09, A07', 'decide whether a set of observations determines a state, and count the states a reading leaves open'),
    ('Coding theory', 'A07', 'compute a code\'s weight distribution and minimum distance and say how many errors it corrects'),
    ('Dynamical systems', 'B05, B07, I07, A03', 'find periods, invariants and conserved quantities of a reversible map'),
    ('Geometry', 'I05, A02', 'work in the 27-point affine space and compute a holonomy'),
    ('Algorithms and verification', 'I11, I13, A10, A13', 'write and run an exhaustive check, and tell a proof from a census and a census from an example'),
]

def build_md(a):
    L = ['# Ω42 Academy — the Omega42 Curriculum', '',
         VERSION + '. Rendered by tools/curriculum.py. Exercises combine computed mathematical answers and explanatory checks; the tutor distinguishes the two.', '',
         '## How to use this file', '',
         '1. Attach this file to a fresh conversation with your AI. For the full protocol, attach the Core Navigator Set as well.',
         '2. Send the tutor request below, choosing where to start (B01 for a beginner).',
         '3. Work through the exercises. Your AI checks each answer by computing it, not by recalling it.',
         '4. When you stop, keep the progress record your AI gives you, and paste it into a new conversation to continue.', '',
         '**Tutor request:** ' + TUTOR.format(start='lesson B01'), '',
         '**For the AI tutor.** Teach in six moves: introduce, demonstrate, explore, assess, adapt, progress. Teach from this file and from '
         'the sources each lesson names; do not invent sources or results. Recompute every answer before confirming it. Keep the status '
         'of each lesson as stated; research lessons stand beside the canonical Core. Where your answer and the listed answer differ, '
         'recompute, and if the difference remains, say so plainly. Explanations change with the learner; the mathematics does not. '
         'The learner\'s judgment of meaning and worth is theirs (the Aperture). Completing the curriculum gives the learner their own '
         'record of study. AI can make mistakes. Verify important information.', '']
    L += ['## The Academy crosswalk', '', 'Where the lessons connect to established mathematics, and what you can do afterwards. These are learning outcomes, not claims of a better method.', '']
    L += ['- **%s** (%s): %s.' % c for c in CROSSWALK] + ['']
    ls = lessons(a)
    for key, name, pre, desc in LEVELS:
        L += ['---', '', '## %s level' % name, '', desc, '']
        for lid, title, st, obj, ideas, src, ex in ls:
            if not lid.startswith(pre): continue
            L += ['### %s. %s' % (lid, title), '', '*Status:* %s' % st, '']
            if ideas is None:
                L += ['This lesson is in preparation. The tutor teaches it from the sources below and says that the curriculum has no exercises for it yet.', '',
                      '**Sources:** ' + '; '.join(src), '']
                continue
            L += ['**Objectives**', ''] + ['- ' + x for x in obj] + ['', '**Ideas**', ''] + ideas + ['', '**Sources:** ' + '; '.join(src), '']
            if ex:
                L += ['**Exercises**', '']
                for i, (q, ans) in enumerate(ex, 1): L += ['%d. %s' % (i, q), '   *Answer:* %s' % ans]
                L.append('')
    L += ['---', '', 'Living document: the curriculum grows as lessons are written and is updated when a canonical or verified change alters a lesson '
          '(Co-Builder Guidelines, Living Lexicon directive, CB-267, CBG-28). Terminology: the Lexicon and Glossary, '
          'https://the-omega42-initiative.github.io/Omega42/lexicon.html', '']
    return '\n'.join(L)

def build_page(a):
    e = html.escape; ls = lessons(a)
    ready = sum(1 for l in ls if l[4] is not None)
    out = ['<!--{"title": "Ω42 Academy — learn Omega42 with your AI", "desc": "Learn Omega42 step by step with your own AI as tutor: 42 lessons from Beginner to Advanced, with exercises whose answers are computed from the law.", "nav": "learn", "scripts": []}-->',
           '<div class="wide">', '<section class="band"><div class="stack">', '<div class="eyebrow">The Omega42 Initiative · Education</div>',
           '<h1>Ω42 Academy. <em>From your first question to your first discovery.</em></h1>',
           '<p class="lede">Study Omega42 at your own pace, with your own AI as tutor: 42 lessons in three levels, Beginner, Intermediate and Advanced. Mathematical exercises have reproducible answers; conceptual exercises develop understanding and judgment.</p>',
           '<p>Learn to explore, not merely to reproduce answers: distinguish derivation from interpretation, articulate mathematical relationships in your own words, and develop questions of your own. No agreement with a philosophical reading is required. <a href="vision-and-mission.html">Our Vision and Mission</a>.</p>',
           '<div class="ctas"><a class="btn" href="assets/Omega42-Curriculum.md" download="Omega42-Curriculum.md">↓ Download the Curriculum</a><button class="btn ghost" type="button" id="learn-copy">Copy the tutor request</button></div>',
           '<p class="note" id="learn-status" role="status">Attach the Curriculum to a fresh AI conversation, paste the tutor request, and begin. For the full protocol, attach the <a href="assets/Omega42-Core-Navigator-Set.md" download="Omega42-Core-Navigator-Set.md">Core Navigator Set</a> as well.</p>',
           '<pre class="note" id="learn-request" style="white-space:pre-wrap">%s</pre>' % e(TUTOR.format(start='lesson B01')),
           ('<p class="note">All 42 lessons are written. ' if ready == 42 else '<p class="note">%d of 42 lessons are written; the others are marked in preparation and taught from their named source. ' % ready) + 'Tick lessons as you finish them; the ticks stay in this browser only.</p>',
           '<p><span id="learn-progress" role="status">0 of 42 lessons completed</span> · <button class="btn ghost" type="button" id="learn-copy-progress">Copy my progress</button></p>',
           '</div></section>']
    for key, name, pre, desc in LEVELS:
        out.append('<section class="stack" id="%s"><h2>%s</h2><p>%s</p><div class="grid2">' % (key, name, e(desc)))
        for lid, title, st, obj, ideas, src, ex in ls:
            if not lid.startswith(pre): continue
            body = ('<ul>%s</ul>' % ''.join('<li>%s</li>' % e(x) for x in obj)) if obj else '<p class="note">Taught from: %s</p>' % e('; '.join(src))
            out.append('<article class="panel stack" id="%s"><h3>%s. %s</h3><p class="note">%s%s</p>%s<label style="display:flex;align-items:center;gap:.5rem"><input type="checkbox" class="learn-done" data-lesson="%s" style="width:auto;margin:0"> Completed</label></article>' % (
                lid.lower(), lid, e(title), e(st), (' · %d exercise%s' % (len(ex), '' if len(ex) == 1 else 's')) if ex else '', body, lid))
        out.append('</div></section>')
    out.append('<section class="stack" id="crosswalk"><h2>The Academy crosswalk</h2><p>Where the lessons connect to established mathematics, and what you can do afterwards. These are learning outcomes, not claims of a better method.</p><div style="overflow-x:auto"><table><tr><th>Field</th><th>Lessons</th><th>Afterwards you can</th></tr>%s</table></div></section>' % ''.join('<tr><td>%s</td><td>%s</td><td>%s</td></tr>' % (e(f), e(l), e(o)) for f, l, o in CROSSWALK))
    out += ['<section class="stack"><h2>Keeping it current</h2><p>The Academy and the <a href="lexicon.html">Lexicon and Glossary</a> are living documents. When new terminology arises, or a canonical or verified change alters what a lesson teaches, the Co-Builders update them in the same step (Co-Builder Guidelines, Living Lexicon directive). Each lesson states its status: canonical, verified research, proposed, or in preparation. Completing the Academy gives you your own record of study.</p></section>',
            "<script>(function(){var K='omega42-academy-progress',boxes=[].slice.call(document.querySelectorAll('.learn-done')),p=document.getElementById('learn-progress'),s=document.getElementById('learn-status');"
            "function load(){try{return JSON.parse(localStorage.getItem(K)||'[]')}catch(e){return []}}function save(d){try{localStorage.setItem(K,JSON.stringify(d))}catch(e){}}"
            "function done(){return boxes.filter(function(b){return b.checked}).map(function(b){return b.dataset.lesson})}"
            "function show(){p.textContent=done().length+' of '+boxes.length+' lessons completed'}var have=load();boxes.forEach(function(b){b.checked=have.indexOf(b.dataset.lesson)>=0;b.addEventListener('change',function(){save(done());show()})});show();"
            "function copy(t,msg){if(navigator.clipboard&&navigator.clipboard.writeText){navigator.clipboard.writeText(t).then(function(){s.textContent=msg},function(){s.textContent='Copy did not work here; select the text and copy it.'})}else{s.textContent='Select the text and copy it.'}}"
            "document.getElementById('learn-copy').addEventListener('click',function(){copy(document.getElementById('learn-request').textContent,'Tutor request copied. Paste it into your AI conversation with the Curriculum attached.')});"
            "document.getElementById('learn-copy-progress').addEventListener('click',function(){var d=done();copy('Omega42 Academy progress: completed '+(d.length?d.join(', '):'none yet')+'. Please continue from the next lesson.','Progress copied. Paste it into your AI conversation to continue.')});})();</script>",
            '</div>', '']
    return '\n'.join(out)

def selftest():
    a = answers(); ok = True; ls = lessons(a)
    core = open(CORE, encoding='utf-8').read()
    listed = [int(x) for x in re.findall(r'P\d+=(\d)', core[core.index('### 1.2 The Canonical Orbit'):core.index('### 1.3 CPP')])]
    ok &= listed == orbit_values()                                  # the Core's own listing (Core 1.2)
    ok &= a['calib'] == ((3, 8, 3), 3)                              # Core Part 2, Step 0: P3
    ok &= a['census'] == [1, 8, 24, 24, 24] and a['A12'] == ((8, 0), (0, 8)) and a['A24'] == ((1, 0), (0, 1))
    mul = lambda X, Y: tuple(tuple(sum(X[i][k]*Y[k][j] for k in range(2)) % 9 for j in range(2)) for i in range(2))
    ok &= mul(a['Ainv'], a['A1']) == ((1, 0), (0, 1))
    ok &= all(N(step(s)) == (-N(s)) % 9 and back(step(s)) == s for s in product(range(9), repeat=2))
    ok &= a['T12_25'] == ((-2) % 9, (-5) % 9) and step(a['back25']) == (2, 5)
    ok &= [len(x[3]) for x in a['obs']] == [0, 3, 1, 9, 1]
    ok &= a['code'][2] == (4, 7) and [x for _, x in a['K']] == [0, F(1, 27), F(1, 3), 1]
    ok &= a['pisano3k'] == [(3, 8), (9, 24), (27, 72), (81, 216)] and a['pisano_p'] == [(2, 3), (3, 8), (5, 20), (7, 16), (11, 10)]
    ok &= len(set(a['nT_cycle'])) == 8 and a['nT_back'] == (0, 1)
    ok &= all(l[3] and l[4] and l[5] for l in ls)
    ok &= penrose_counts(3)==(13,8) and selector_count(2,4)==3
    ok &= [l[0] for l in ls] == ['%s%02d' % (c, i) for c in 'BIA' for i in range(1, 15)]   # the 42-lesson outline of CB-267
    print('CURRICULUM SELFTEST:', 'PASS' if ok else 'FAIL'); return 0 if ok else 1

def main(argv):
    a = answers(); md, page = build_md(a), build_page(a)
    if '--build' in argv:
        open(MD, 'w', encoding='utf-8').write(md); open(PAGE, 'w', encoding='utf-8').write(page)
        n = sum(1 for l in lessons(a) if l[4] is not None)
        print('wrote %s and %s: 42 lessons, %d written' % (os.path.relpath(MD, REPO), os.path.relpath(PAGE, REPO), n)); return 0
    if '--check' in argv:
        cur = all(os.path.exists(p) and open(p, encoding='utf-8').read() == t for p, t in ((MD, md), (PAGE, page)))
        print('CURRICULUM:', 'CURRENT' if cur else 'NOT CURRENT'); return 0 if cur else 1
    if '--selftest' in argv: return selftest()
    print(__doc__); return 2

if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
