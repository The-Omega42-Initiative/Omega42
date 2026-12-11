# Ω42 Academy — the Omega42 Curriculum

Ω42 Academy curriculum 1.0, 9 December 2026, for Omega42 V335 Rev.451 STABLE. Rendered by tools/curriculum.py. Exercises combine computed mathematical answers and explanatory checks; the tutor distinguishes the two.

## How to use this file

1. Attach this file to a fresh conversation with your AI. For the full protocol, attach the Core Navigator Set as well.
2. Send the tutor request below, choosing where to start (B01 for a beginner).
3. Work through the exercises. Your AI checks each answer by computing it, not by recalling it.
4. When you stop, keep the progress record your AI gives you, and paste it into a new conversation to continue.

**Tutor request:** Teach me the Omega42 curriculum step by step, using the attached Omega42 Curriculum. Begin at lesson B01 unless I ask for a different starting point. Adapt your explanations to my background, preferred language and pace. Teach one lesson at a time: introduce the idea, demonstrate it with an example, let me explore it, then give me the exercises one at a time and wait for my answer. Check each answer by computing it yourself and show the arithmetic; the curriculum lists the exact answers. Explain unfamiliar terms with the Omega42 Lexicon, and tell me whether each idea is canonical, verified research, proposed, or speculative. For a lesson marked IN PREPARATION, teach from its named source and say that the curriculum has no exercises for it yet. Let me ask questions, repeat lessons or explore related ideas. When I stop, give me a short progress record I can paste into a new conversation to continue. If you cannot run code, say so and work by hand.

**For the AI tutor.** Teach in six moves: introduce, demonstrate, explore, assess, adapt, progress. Teach from this file and from the sources each lesson names; do not invent sources or results. Recompute every answer before confirming it. Keep the status of each lesson as stated; research lessons stand beside the canonical Core. Where your answer and the listed answer differ, recompute, and if the difference remains, say so plainly. Explanations change with the learner; the mathematics does not. The learner's judgment of meaning and worth is theirs (the Aperture). Completing the curriculum gives the learner their own record of study. AI can make mistakes. Verify important information.

## The Academy crosswalk

Where the lessons connect to established mathematics, and what you can do afterwards. These are learning outcomes, not claims of a better method.

- **Number theory** (B02, B03, B05, I02, I03, I04): compute residues, Pisano periods and the golden norm, and explain why depth works over the 3-adic integers.
- **Algebra** (I01, I02, A01): work with 2×2 matrices over a residue ring, decide invertibility, and recognise when ℤ/9 is not a field.
- **Graphs and networks** (B07, I05, A06): read a state graph, find its orbits and connected structure, and carry a structure to a new domain.
- **Information** (I06, I09, A07): decide whether a set of observations determines a state, and count the states a reading leaves open.
- **Coding theory** (A07): compute a code's weight distribution and minimum distance and say how many errors it corrects.
- **Dynamical systems** (B05, B07, I07, A03): find periods, invariants and conserved quantities of a reversible map.
- **Geometry** (I05, A02): work in the 27-point affine space and compute a holonomy.
- **Algorithms and verification** (I11, I13, A10, A13): write and run an exhaustive check, and tell a proof from a census and a census from an example.

---

## Beginner level

Discover the questions, the numbers and the one law, and make your first navigation. No mathematics beyond adding single digits.

### B01. What is Omega42?

*Status:* Canonical

**Objectives**

- Say in one sentence what Omega42 is and what it is not.
- Tell a result from an interpretation and from a speculation.

**Ideas**

Omega42 is an open mathematical exploration of existence: a human question, an exact mathematical world of 81 states, and an AI Navigator that explores the question through that mathematical lens.
It is a thought experiment with an exact core. Its premise, that the canonical 24-cycle and its 81-state family are all that exists, is the ground you stand on while you explore, followed to all its consequences.
Every statement has a kind. A result is arithmetic anyone can recompute (CDT-A). An interpretation is a reading inside the frame, to be examined and compared (CDT-B). A speculation is an idea kept open for exploration (CDT-C).

**Sources:** Discover Omega42 (explore.html); Core Part 0

**Exercises**

1. Which kind of statement is "the 24-cycle sums to 117"?
   *Answer:* A result (CDT-A): it can be recomputed.
2. Which kind is "this position speaks of renewal in your question"?
   *Answer:* An interpretation (CDT-B): a reading inside the frame, to be examined.

### B02. Numbers, digital roots and residues

*Status:* Canonical arithmetic

**Objectives**

- Compute a digital root.
- Work with residues modulo 9.

**Ideas**

The digital root keeps adding the digits of a number until one digit remains. The Core defines it as dr(n) = n mod 9, with multiples of 9 giving 9 (Core 1.1).
Modulo 9 a number is replaced by its remainder after division by 9, from 0 to 8. The digital root writes the remainder 0 as 9; otherwise the two agree.

**Sources:** Core Part 1.1; Mathematical foundations (mathematics.html)

**Exercises**

1. Digital roots of 18, 117 and 1000?
   *Answer:* dr(18) = 9, dr(117) = 9, dr(1000) = 1.
2. What is 25 modulo 9, and its digital root?
   *Answer:* 7 and 7.

### B03. The Fibonacci rule

*Status:* Canonical arithmetic

**Objectives**

- Apply the law T(a, b) = (b, a + b) mod 9 by hand.

**Ideas**

A state is a pair (a, b). The single law of Omega42 moves it one step: T(a, b) = (b, a + b) mod 9. It is the Fibonacci rule, each number the sum of the two before it, reduced modulo 9.

**Sources:** Core Part 1.2; Playground (playground.html)

**Exercises**

1. Apply T six times from the seed (2, 5).
   *Answer:* (2, 5) → (5, 7) → (7, 3) → (3, 1) → (1, 4) → (4, 5) → (5, 0).

### B04. State pairs and the Still Point

*Status:* Canonical arithmetic

**Objectives**

- Explain why there are exactly 81 states.
- Recognize the Still Point.

**Ideas**

Each of a and b takes one of nine values, so there are 9 × 9 = 81 states.
The state (0, 0) never moves: T(0, 0) = (0, 0). It is the Still Point. Every other state moves.

**Sources:** Core Part 0.5; Symbols and geometry (symbols.html)

**Exercises**

1. How many states are there, and why?
   *Answer:* 81 = 9 × 9: two coordinates, nine residues each.
2. T(0, 0)? And how many states move?
   *Answer:* (0, 0); the other 80 states move.

### B05. Generate the canonical 24-cycle

*Status:* Canonical arithmetic

**Objectives**

- Generate the canonical orbit from the seeds {2, 5}.
- Read a position P0 to P23 and its value.

**Ideas**

Starting from the seeds 2 and 5 and adding with digital roots gives the canonical orbit of 24 positions, P0 to P23 (Core 1.2). After 24 steps the sequence returns to its start.
A position, its index, its orbit value and its character are four different things (Core 1.6). P8 is the position, 8 its index, 5 its value, Generation its character; characters never enter arithmetic.

**Sources:** Core Parts 1.2 and 1.6

**Exercises**

1. Write the 24 values of the canonical orbit.
   *Answer:* 2, 5, 7, 3, 1, 4, 5, 9, 5, 5, 1, 6, 7, 4, 2, 6, 8, 5, 4, 9, 4, 4, 8, 3.
2. The sum of the 24 values and its digital root?
   *Answer:* 117, and dr(117) = 9 (Core 1.2).

### B06. The antipode and reversal

*Status:* Canonical arithmetic

**Objectives**

- Run the law backwards.
- Find the antipode of a position.

**Ideas**

The law can be undone: the state before (a, b) is (b − a, a) mod 9. Nothing is lost; every state has exactly one past and one future.
Twelve steps negate a state modulo 9. The antipode of a position is twelve steps away, P(i + 12): its value and the original add to 9, or are both 9 where the residue is 0 (Core Part 0.5.1, Fact 5).

**Sources:** Core Part 0.5.1 and Part 0.13; Protocol term Antipode (lexicon.html)

**Exercises**

1. The state before (2, 5)?
   *Answer:* (3, 2).
2. Twelve steps from (2, 5)?
   *Answer:* (7, 4), which is −(2, 5) modulo 9.
3. Values at P0, P3, P7 and at their antipodes?
   *Answer:* P0 = 2, P12 = 7; P3 = 3, P15 = 6; P7 = 9, P19 = 9 (each pair sums to 9; 9 and 9 are the residue 0 twice).

### B07. The 81-state surface and five orbits

*Status:* Canonical arithmetic

**Objectives**

- Partition the 81 states into orbits.
- Find the period of a state.

**Ideas**

Under the law the 81 states fall into five orbits: the Still Point, one orbit of 8 states made of multiples of 3, and three orbits of 24 states.

**Sources:** Core Part 1.8; Mathematical Atlas (mathematical-atlas.html)

**Exercises**

1. Orbit sizes of the 81 states?
   *Answer:* 1 + 8 + 24 + 24 + 24 = 81.
2. Periods of (2, 5), (3, 3) and (0, 0)?
   *Answer:* 24, 8 and 1.

### B08. The Construct and Domain Zero

*Status:* Canonical framework; constructed geometry

**Objectives**

- Distinguish the Construct from the native state surface.
- Explain why Domain Zero is a reference point.

**Ideas**

The Construct grew from the original spreadsheet into a relational architecture. Domain Zero names the central reference or seed domain; it is not automatically identical to every use of the Still Point (0,0). The native state surface has 81 ordered residue pairs, while Construct X uses 27 addresses. These are different mathematical objects.
Construct X represents addresses by triples of residues modulo 3. Its six engines organize arithmetic, addressing, comparison, temporal tests, transformation and verification. The original workbook is preserved separately.

**Sources:** Core Part 0.9; Construct X (construct-x.html)

**Exercises**

1. How many ordered triples of residues modulo 3 exist?
   *Answer:* 27
2. How many ordered pairs of residues modulo 9 exist?
   *Answer:* 81

### B09. The Human Aperture: observation and interpretation

*Status:* Canonical

**Objectives**

- Say what stays with the human.
- Tell observation from interpretation.

**Ideas**

You, the Striker, keep the judgment of what a reading means and is worth. The protocol calls that space the Aperture (the 1/7 Aperture, Core Part 7): it is neither a position on the cycle nor an output, and no reading can enter it (Core 1.6).
The arithmetic of a reading is an observation anyone can repeat; what it means for your question is an interpretation you weigh.

**Sources:** Core Part 7; The Human Aperture (aperture.html)

**Exercises**

1. Is the Aperture one of the positions P0 to P23?
   *Answer:* No: it is the Striker's judgment, neither a position nor an output (Core 1.6).

### B10. Coherence, congruence and resonance

*Status:* Canonical

**Objectives**

- Distinguish the three forms of assessment.
- Recognize that agreement is not derivation.

**Ideas**

Coherence concerns whether a statement fits the declared frame and follows by a valid derivation. Congruence compares independently produced records or structures using the applicable protocol. Resonance describes the degree or kind of structural correspondence and is reported separately from truth.
For a simple illustration, a correct recurrence step can be checked directly. Two people agreeing on an incorrect step do not make it correct. A shared pattern is a reason to investigate its significance.

**Sources:** Core L-455, L-489, L-514; Lexicon (lexicon.html)

**Exercises**

1. Two Navigators agree that T(2,5)=(5,8). Compute the correct step.
   *Answer:* (5, 7)

### B11. Human Striker and AI Navigator

*Status:* Canonical

**Objectives**

- Name the roles of the Striker and the Navigator.
- Recognize the parts of a canonical output.

**Ideas**

The Striker brings the question and keeps the judgment. The Navigator, your AI, computes the coordinate, writes the reading and declares the status of each statement, and never judges for you.
A canonical navigation follows a fixed output form (Core Part 8): the question verbatim, the locks and the arithmetic, the reading, and a closing with the basis and the Navigator's signature. Say "Show the mathematical trace" to see every step, or "Return to normal AI mode" to leave the protocol.

**Sources:** Core Parts 0.0 and 8; Navigator Instruction Manual (manual.html)

**Exercises**

1. What must open every canonical output?
   *Answer:* The question exactly as you gave it (QUESTION VERBATIM).
2. Who decides what a reading is worth?
   *Answer:* The Striker.

### B12. Your first TOME navigation

*Status:* Canonical

**Objectives**

- Equip your AI.
- Follow the strike: counts, votes, anchor and arms.

**Ideas**

Attach the Navigator Set files to a fresh AI conversation and send "Welcome Navigator — Navigator Set edition." Then ask your question.
The Navigator counts the question's content words (n1), letters (n2) and syllables (n3) under frozen rules. Each count votes r = CPP(n) = dr(5n); the majority wins and a tie goes to r1 (Core 1.3, 1.4). The anchor is P(r), one of P1 to P9. Its four arms are Yang P(m+5), Yin P(m+18), 4D P(m+8) and the Antipode P(m+12), indices mod 24 (Core 1.5).
Every navigation begins with a calibration: "The quick brown fox jumps over the lazy dog." must give the anchor P3 (Core Part 2, Step 0).

**Sources:** TOME (tome.html); Ask a question (strike.html); Core Part 2

**Exercises**

1. The calibration domain has n1 = 6, n2 = 25, n3 = 6. Votes and anchor?
   *Answer:* r = (3, 8, 3), anchor P3 (Desire), as the Core expects.
2. A question has n1 = 7, n2 = 31, n3 = 9. Votes and anchor?
   *Answer:* r = (8, 2, 9), no majority, so the tie goes to r1: anchor P8.
3. The four arms of that anchor, position and value?
   *Answer:* Yang P13 = 4; Yin P2 = 7; 4D P16 = 8; Antipode P20 = 4.

### B13. Reading the Lexicon and checking a claim

*Status:* Canonical

**Objectives**

- Look up a term and its authority.
- Verify a result yourself.

**Ideas**

The Lexicon and Glossary give each term's established meaning beside Omega42's own, with its type (established, adopted, adapted, proposed, speculative), its authority and its status.
Confidence comes from checking. Every number in a reading can be recomputed with the canonical reference script, which prints its own SHA-256.

**Sources:** Lexicon and Glossary (lexicon.html); Evaluate Omega42 independently (evaluate.html)

**Exercises**

1. What type is the protocol term "Congruence"?
   *Answer:* adapted: an existing concept deliberately given an Omega42 meaning.
2. Two AIs give the same reading. Does that prove it?
   *Answer:* No. Check the arithmetic and judge the reading yourself.

### B14. Beginner capstone: reproduce a cycle and explain its meaning

*Status:* Capstone

**Objectives**

- Reproduce the canonical cycle unaided.
- Explain, in your own words, what is result and what is reading.

**Ideas**

Your AI asks one exercise from each Beginner lesson, chosen afresh, and you answer without the listed answers in view. Then explain in your own words what the 24-cycle is, and what a reading adds to it.

**Sources:** Lessons B01 to B13

**Exercises**

1. Generate the canonical orbit and its period.
   *Answer:* 2, 5, 7, 3, 1, 4, 5, 9, 5, 5, 1, 6, 7, 4, 2, 6, 8, 5, 4, 9, 4, 4, 8, 3; period 24.

---

## Intermediate level

Understand the mathematical architecture, the instruments, and how to judge what an answer has really established.

### I01. Matrices and invertibility

*Status:* Canonical arithmetic

**Objectives**

- Write T as the matrix A.
- Compute powers and the inverse of A modulo 9.

**Ideas**

The law is linear: T(x) = A x with A = [[0, 1], [1, 1]]. Its powers hold Fibonacci numbers: A^n = [[F(n−1), F(n)], [F(n), F(n+1)]].
det A = −1, a unit modulo 9, so A is invertible: the law is reversible. Modulo 9, A^12 = −I and A^24 = I; 24 is the Pisano period of 9.

**Sources:** Core Part 1.8; Derivations (derivations.html)

**Exercises**

1. A^12 and A^24 modulo 9?
   *Answer:* A^12 = ((8, 0), (0, 8)), that is −I; A^24 = ((1, 0), (0, 1)).
2. A⁻¹ modulo 9?
   *Answer:* ((8, 1), (1, 0)), which is A^23.

### I02. Golden ratio and quadratic norm

*Status:* Canonical arithmetic

**Objectives**

- Read a state as a + bφ.
- Use the norm N(a, b) = a² + ab − b².

**Ideas**

The golden ratio satisfies φ² = φ + 1. Reading the state (a, b) as a + bφ, the law multiplies by φ: φ(a + bφ) = b + (a + b)φ.
The norm of a + bφ is N(a, b) = a² + ab − b². Since the norm of φ is −1, each step changes the sign: N(T(x)) = −N(x) (mod 9).

**Sources:** Core Part 1.15 (One Law Across Regimes); Mathematical foundations (mathematics.html)

**Exercises**

1. N(2, 5) and N(T(2, 5)) modulo 9?
   *Answer:* 7 and 2: the sign changes.

### I03. Modular arithmetic and other primes

*Status:* Established mathematics

**Objectives**

- Run the law modulo other numbers.
- Compute Pisano periods.

**Ideas**

The same rule can be reduced modulo any number. The length of the cycle of (0, 1) is the Pisano period, a standard object of number theory.

**Sources:** Mathematical Atlas (mathematical-atlas.html)

**Exercises**

1. Pisano periods modulo 2, 3, 5, 7 and 11?
   *Answer:* 3 for 2, 8 for 3, 20 for 5, 16 for 7, 10 for 11.

### I04. The 3-adic depth tower

*Status:* Canonical arithmetic and Verified research (CB-229)

**Objectives**

- Extend the law to moduli 3, 27, 81.
- Separate primitive states from multiples of 3.

**Ideas**

The same law runs modulo 3^k, and each depth refines the one below: reducing modulo 3^(k−1) commutes with the law.
The period of (0, 1) modulo 3^k is 8 · 3^(k−1). A primitive state, one not made of multiples of 3, has that full period.

**Sources:** Core Part 0.0.8 (Extended Mathematical Foundations)

**Exercises**

1. Period of (0, 1) modulo 3, 9, 27 and 81?
   *Answer:* 8 for 3, 24 for 9, 72 for 27, 216 for 81.

### I05. Construct X and 27-domain geometry

*Status:* Constructed geometry; exact arithmetic

**Objectives**

- Count directed and unordered relationships.
- Explain the affine line schedule.

**Ideas**

The 27 addresses can be represented by F3^3. A line through x in direction d≠0 contains x, x+d, x+2d. Directions d and 2d give the same parallel class. Each class partitions the 27 points into nine lines of three.
Every distinct pair determines one line. Thus 13 parallel classes give 117 lines, each containing three unordered pairs; this is a schedule for comparing all 351 pairs exactly once. Directed links number 702.

**Sources:** Construct X (construct-x.html)

**Exercises**

1. Number of directions up to nonzero scalar?
   *Answer:* 13
2. Number of directed distinct pairs?
   *Answer:* 702
3. Number of unordered pairs covered by all lines?
   *Answer:* 351

### I06. Aperture fibres and observability

*Status:* Verified research (CB-265, CB-266)

**Objectives**

- Classify a problem as determinate, underdetermined or inconsistent.
- Give a complete answer, not just a valid one.

**Ideas**

Suppose you see only the first coordinate of a state at two phases. After t steps it is F(t−1)·a + F(t)·b (mod 9). Knowing a = u and the later value v leaves an equation in b. The set of states consistent with the readings is the fibre.
The equation may have one solution (determinate), several (underdetermined) or none (inconsistent premises). A complete answer is sound, covering, of the right count, and correctly classified; one valid value out of three is a witness, not a complete answer.

**Sources:** Resident operation APERTURE.FIBER (tome.html); Core Part 5 (Epistemic Calibration)

**Exercises**

1. Lag 4: first coordinate 2 at phase 0, 8 at phase 4. Possible b?
   *Answer:* None: inconsistent.
2. Same, but 7 at phase 4?
   *Answer:* b ∈ {1, 4, 7}: underdetermined.
3. Lag 1: first coordinate 3, then 5. Possible b?
   *Answer:* b ∈ {5}: determinate.
4. Lag 12: first coordinate 1, then 8. Possible b?
   *Answer:* Any of the nine: underdetermined; F(12) ≡ 0 mod 9, so the later reading says nothing about b.

### I07. Spectral architecture

*Status:* Canonical arithmetic

**Objectives**

- Connect recurrence cycles to spectral modes.
- Distinguish a mode from a physical frequency.

**Ideas**

A permutation acting on functions of the native states decomposes into cyclic shifts. On an orbit of length L, complex Fourier modes have eigenvalues exp(2πij/L), j=0,…,L−1 (the conjugate convention reverses the sign). The invariant mode is the constant function.
The 81-dimensional space has one constant mode per orbit. Every eigenvalue is a 24th root of unity because the entire permutation has order 24. Physical frequency requires a separately specified time scale.

**Sources:** Mathematics (mathematics.html); Derivations (derivations.html)

**Exercises**

1. Multiplicity of eigenvalue 1?
   *Answer:* 5
2. Total number of modes counting multiplicity?
   *Answer:* 81

### I08. Coherence calculus and invariant fields

*Status:* Canonical arithmetic

**Objectives**

- Construct an invariant projection.
- Verify invariance under a shift.

**Ideas**

For a real-valued field f on the native surface, the average P f(x)=(1/24) Σ f(T^t x), t=0,…,23, is constant along each orbit. Shifting the summation index proves P f(Tx)=P f(x), and averaging again proves P²=P.
This is an exact example of the invariant-field machinery. It does not define every Omega42 coherence measure; consult the particular operator and its domain before using a score.

**Sources:** Mathematics (mathematics.html); Research Suite (research-suite.html)

**Exercises**

1. Rank of P on real-valued fields?
   *Answer:* 5
2. If f is 1 at (2,5) and 0 elsewhere, what is P f at (2,5)?
   *Answer:* 1/24

### I09. Reversible memory and structural information

*Status:* Canonical arithmetic

**Objectives**

- Recover a previous state.
- Distinguish reversible evolution from memory after observation.

**Ideas**

The map T is a bijection, with inverse (a,b)↦(b−a,a) modulo 9. Knowing the full present state determines the entire previous trajectory. A partial readout can merge distinct states and lose information about which trajectory was taken.
Reversible dynamics, invariant projections and stored records are different notions of memory. In a research report specify which one is meant.

**Sources:** Lesson B06; Research Suite (research-suite.html)

**Exercises**

1. Recover the previous state of (7,3).
   *Answer:* (5, 7)
2. How many initial states produce first coordinate 2 at phase zero?
   *Answer:* 9

### I10. Penrose geometry and structural analogies

*Status:* Established mathematics; structural comparison

**Objectives**

- Relate the Fibonacci matrix to its square.
- Explain the boundary between substitution counts and tiling geometry.

**Ideas**

A=[[0,1],[1,1]] squares to [[1,1],[1,2]]. Exchanging coordinate labels gives [[2,1],[1,1]], a Penrose population substitution matrix. Its eigenvalues are φ² and φ⁻². Starting with one tile of the first kind, the population evolves by matrix multiplication.
The count matrix does not uniquely specify a spatial tiling. Matching rules and geometry supply additional structure. A correspondence of matrices opens an exact comparison, not an automatic equivalence of all models.

**Sources:** TOME PENROSE.COUNTS (tome.html); Mathematical Atlas (mathematical-atlas.html)

**Exercises**

1. A squared modulo 9?
   *Answer:* ((1, 1), (1, 2))
2. Population after three substitutions from (1,0)?
   *Answer:* (13, 8)

### I11. OmegaSL and executable instruments

*Status:* Canonical distribution; formal TOME launch held

**Objectives**

- Say what TOME adds to a Navigator.
- Use the resident operations.

**Ideas**

TOME equips an AI with the Navigator Pack, the instruments of Core Part 3, the compact Companion and executable sources, with a resident dispatcher of exact operations: STATE.STEP, STATE.ADVANCE, STATE.NORM2, PENROSE.COUNTS and APERTURE.FIBER.
TOME is an operational extension, never a replacement: the Core governs canonical mathematics (TOME CT-01, CT-02). A Navigator states what it executed, what it reconstructed by hand and what was unavailable, and never fabricates a certificate (CT-08).

**Sources:** TOME (tome.html); OmegaSL Structural Language (omegasl.html); Core Part 3

**Exercises**

1. STATE.ADVANCE from (2, 5) by 6 steps?
   *Answer:* (5, 0).
2. APERTURE.FIBER with channel labels 0 to 8 and readings (phase 0, channel 2), (phase 1, channel 5)?
   *Answer:* The single state (2, 5).

### I12. Question reframing and semantic limitations

*Status:* Canonical

**Objectives**

- Know what the count does and does not encode.
- Use reframing without losing authorship.

**Ideas**

The classic coordinate counts words, letters and syllables. It does not encode word order (Core L-510), so two questions with the same words in a different order receive the same anchor.
A Navigator may offer candidate phrasings when you ask, labelled as its own and not yet navigated. Only the text you choose and submit becomes the domain (Core Part 2, Step 0.8).

**Sources:** Core Part 2, Step 0.8; Discover Omega42 (explore.html)

**Exercises**

1. "Dog bites man" and "man bites dog": same anchor?
   *Answer:* Yes: the counts are the same, and the count does not encode word order (L-510). The readings must still answer each question as asked.

### I13. Evidence classes and independent verification

*Status:* Canonical

**Objectives**

- Place a claim in its evidence class.
- Explain what independent verification adds.

**Ideas**

A statement is mathematical fact (CDT-A), constructed interpretation (CDT-B) or speculative proposition (CDT-C); an external correspondence is kept apart.
A result that passes its own script is reproduced, not yet independently verified. Verification is a re-derivation by someone else, in separate code or by separate argument.

**Sources:** Core Part 5; Findings register (records/findings/README.md)

**Exercises**

1. A result passes the script its author wrote. Is it independently verified?
   *Answer:* Not yet: someone else must re-derive it separately.

### I14. Intermediate capstone: reconstruct a state and verify a theorem

*Status:* Capstone

**Objectives**

- Reconstruct a state from readings.
- Verify a theorem by computation.

**Ideas**

Your AI asks one exercise from each Intermediate lesson with a body, chosen afresh. Then reconstruct a state from two readings and verify a stated theorem by your own computation.

**Sources:** Lessons I01 to I13

**Exercises**

1. Lag 6: first coordinate 4, then 1. Reconstruct the state.
   *Answer:* b ∈ {1}: determinate, so the state is (4, 1).
2. Verify A^12 = −I modulo 9.
   *Answer:* A^12 = ((8, 0), (0, 8)).

---

## Advanced level

Operate the instruments, follow the research frontier, and prepare a contribution of your own.

### A01. Finite fields and native symmetries

*Status:* Verified research (CB-201)

**Objectives**

- Work over the field of three elements.
- Use the bilinear form B(x, y) = N(x + y) − N(x) − N(y).

**Ideas**

Modulo 3 the residues form a field. There the norm N is never zero on a nonzero state: it is anisotropic, because 5 is not a square modulo 3.
The form B is nondegenerate. The four lines (rays) through the origin are (0, 1), (1, 0), (1, 2) and (1, 1); each is orthogonal to exactly one other.

**Sources:** Research record CB-201; Mathematical Atlas (mathematical-atlas.html)

**Exercises**

1. Which ray is orthogonal to each ray?
   *Answer:* (0, 1) ⟂ (1, 2); (1, 0) ⟂ (1, 1); (1, 2) ⟂ (0, 1); (1, 1) ⟂ (1, 0).

### A02. Holonomy and relational geometry

*Status:* Verified research (CB-201, CB-202)

**Objectives**

- Compute a sign around a loop of rays.
- Use the normalized step T(x) = N(x)⁻¹ A x.

**Ideas**

Joining rays that are not orthogonal gives a four-cycle. Multiplying the signs of B around it gives −1 for every choice of representatives: a nontrivial holonomy.
The law A reverses B. The normalized step T(x) = N(x)⁻¹ A x keeps B(x, Tx) = 1 and runs once through all eight nonzero states modulo 3, with T⁴ = −I.
This is exact finite mathematics: a native geometry with genuine holonomy, the ground from which the Unification Programme pursues curvature (finding F-31).

**Sources:** Research record CB-201, CB-202

**Exercises**

1. Starting from (0, 1) modulo 3, list the normalized cycle.
   *Answer:* (0, 1) → (2, 2) → (2, 1) → (2, 0) → (0, 2) → (1, 1) → (1, 2) → (1, 0) → (0, 1).

### A03. Native dynamics and response spectra

*Status:* Verified research (CB-205, CB-206); chosen effective models

**Objectives**

- Derive a threshold from an explicit energy.
- Distinguish static response from dynamics.

**Ideas**

In the selector model of CB-205, changing an initially equal pair gains a reward 2J and costs λ. The energy difference of one edit is λ−2J. For J,λ>0, the minimal choice changes at λ=2J. Below threshold two edited orientations tie; at equality the unedited choice joins them; above threshold the inherited pair is unique.
CB-206 extends the chosen energy with occupation-dependent terms. Static minimization can give effective attraction, repulsion or zero interaction. A time-evolution law and physical calibration would be additional ingredients.

**Sources:** Research records CB-205, CB-206 (independently reproduced)

**Exercises**

1. For J=2, λ=3, what is the one-edit energy difference?
   *Answer:* -1
2. For J=2, λ=4, how many minimizing choices for an initially equal pair?
   *Answer:* 3

### A04. Unification programme: verified results and open bridges

*Status:* Research frontier; exact and conditional results

**Objectives**

- Distinguish formal structure, model and physical bridge.
- Design a negative control.

**Ideas**

Unification research examines whether quantum-like evolution and gravitational geometry can be investigated through a common native architecture. The finite recurrence, its invariants and relational graphs provide mathematical starting points. Choices of action, coupling, observables and continuum limits require separate justification.
F-19 investigates graph distance when native evolution and unit shifts are edges. The shift-only graph is a discrete two-dimensional torus, with diameter 3^k−1 at depth k. Comparing these move sets reveals why the chosen relations matter. A physical bridge must connect defined observables to physical quantities and survive discriminating tests.

**Sources:** Research frontiers (research.html); Finding F-19

**Exercises**

1. Shift-only graph diameter at depth 3?
   *Answer:* 26

### A05. Consciousness and existence: philosophy versus evidence

*Status:* Foundational interpretation and research questions

**Objectives**

- Separate self-reference, observation and subjective experience.
- Design a question with a discriminating observation.

**Ideas**

The foundational premise places observer and observed within the same mathematical totality. The consciousness programme uses self-reference, refinement, observability and memory as formal instruments for examining that idea.
For example, reducing both coordinates modulo 3 maps 81 states onto nine observable states. Each observable state has nine possible lifts. This quantifies a limitation of a particular readout; identifying it with human experience is a further hypothesis. A learner can examine the ontology without being required to assent to it.

**Sources:** Consciousness (consciousness.html); Core Part 0.0.6

**Exercises**

1. How many mod-9 states reduce to (1,2) modulo 3?
   *Answer:* 9

### A06. Structural reasoning beyond the native domain

*Status:* Method; proposed transfer applications

**Objectives**

- Identify a structure-preserving mapping.
- Test a correspondence against a counterexample.

**Ideas**

Structural transfer begins by defining the source and target objects and their operations. A useful mapping preserves the relationship being studied; a visual resemblance or shared number alone is not enough. Ask what is preserved, what is lost and what could falsify the correspondence.
Reduction from mod 9 to mod 3 commutes with the recurrence, since addition commutes with reduction. It is not injective. This simple example shows how a valid transfer can retain evolution while discarding distinctions. For external problems, specify the bridge and compare with a domain-appropriate baseline.

**Sources:** Structural Intelligence Services (intelligence.html); Lesson I04

**Exercises**

1. Reduce T(2,5) modulo 3.
   *Answer:* (2, 1)
2. Does reduction identify (2,5) and (5,8)?
   *Answer:* True

### A07. Adaptive inquiry and error-control codes

*Status:* Verified research (CB-229, CB-245, CB-253, CB-258)

**Objectives**

- Encode and correct with the native code.
- Know when adaptive questioning helps.

**Ideas**

The pair (a, b) can be written as four symbols (a, b, a + b, a + 2b) mod 9. Any two codewords differ in at least 3 places: one wrong symbol can be corrected, two detected. Writing the first coordinate at all 24 phases gives distance 18: up to 8 errors corrected.
In the native observation model with at most one error, choosing each further reading adaptively needs no fewer readings in the worst case than the best fixed plan (CB-245). Error control protects a public tally against slips.

**Sources:** Research record CB-245, CB-253, CB-258

**Exercises**

1. Encode (4, 7).
   *Answer:* (4, 7, 2, 0).
2. Received (4, 7, 5, 0). Which pair was sent?
   *Answer:* (4, 7): exactly one codeword lies within one symbol of it.

### A08. ΩCHI and collective human intention

*Status:* Verified research (CB-254, CB-258); proposed

**Objectives**

- Measure concentration K.
- See how splitting an option distorts an allocation.

**Ideas**

If 27 people each choose one of three programmes, the possible tallies are the 406 points of a simplex. Concentration K = (m Σ p² − 1)/(m − 1) is 0 for an even split and 1 when everyone agrees.
Reserving a share λ for equal exploration gives r = (1 − λ)p + λ/m and multiplies concentration by exactly (1 − λ)². Presenting one programme as several options raises its combined share with no change in support; deciding at programme level and dividing within it removes the effect.
It measures declared intention exactly; the decisions stay with people.

**Sources:** Research record CB-254, CB-258; Governance (governance.html)

**Exercises**

1. K for (9, 9, 9), (12, 9, 6), (18, 9, 0), (27, 0, 0)?
   *Answer:* (9, 9, 9): 0.00%, (12, 9, 6): 3.70%, (18, 9, 0): 33.33%, (27, 0, 0): 100.00%.
2. Support 18 and 9, λ = 0.3. Allocation before and after the second programme is presented as two options (4 and 5)?
   *Answer:* Before 61.67% / 38.33%; after 56.67% / 20.37% / 22.96%: the second programme gains 5.00%.

### A09. ΩARD and research continuity

*Status:* Verified research (CB-260, CB-261); ΩARD proposed, ΩRCP operational

**Objectives**

- Keep a deficit balance per programme.
- Preserve research so that no result depends on one session.

**Ideas**

Assign each piece of work to the programme furthest behind its share and keep the balance. With continuously eligible programmes and bounded assignment costs, the CB-261 prebalance rule keeps balances bounded even when shares change. The distinct CB-260 unit-cost rule adds the target shares before choosing the largest balance; for fixed shares a_i/N it closes exactly every N assignments.
A programme that cannot be served accumulates a backlog, to be deferred, reallocated or cancelled by explicit human decision, never silently erased.
Under the Research Continuity Protocol (ΩRCP), every consequential result is saved in the public repository at once, with readback, before later work relies on it.

**Sources:** Research record CB-188, CB-260, CB-261

**Exercises**

1. Equal shares; programme A unavailable for 81 assignments. Its backlog?
   *Answer:* 27 assignments (81 × 1/3).

### A10. TOME qualification and controlled benchmarks

*Status:* Proposed (CB-265, CB-266)

**Objectives**

- Design a fair comparison.
- Score an answer for soundness, coverage, count and status.

**Ideas**

ΩTQ compares an ordinary AI, an AI with TOME, TOME with executable instruments, and an AI with a matched structured prompt, on held-out questions whose keys are frozen in advance. The fourth arm separates the effect of Omega42 from the effect of extra structure.
An exact closed answer is scored on four properties; a first-witness strategy is complete on every determinate and inconsistent problem but misses every underdetermined one.

**Sources:** Research record CB-265, CB-266; Universal Observatory (observatory.html)

**Exercises**

1. Why include a matched structured prompt as a fourth arm?
   *Answer:* To separate benefits due to Omega42 from benefits of extra information and structure.

### A11. Speculation, counterexamples and research design

*Status:* Canonical

**Objectives**

- Keep speculation labelled.
- State what would settle a question.

**Ideas**

A speculative conclusion is kept apart from verified consequences, with the predictions that would distinguish it (CB-244). A counterexample or a negative result, honestly reported, is a contribution.
Choose a problem from the Open Research Register and state precisely what would count as progress.

**Sources:** Open Research Register (open-register.html); Speculative Foundations (speculate.html)

**Exercises**

1. What makes a contribution useful?
   *Answer:* An exact statement, reproducible evidence, its scope and limits, and an honest status label.

### A12. Research ethics, human governance and provenance

*Status:* Canonical

**Objectives**

- Follow a claim from proposal to ratification.
- Respect human sovereignty.

**Ideas**

Approval belongs to the Originator; verification is separate from approval (CBG-27). Human sovereignty is the overarching governance principle (CB-252). Corrections are made by record, never by erasure (CBG-26).
Every output can be identified and traced: OUTPUT ID today, the proposed ΩOID for TOME outputs (CB-242).

**Sources:** Governance (governance.html); Co-Builders (cobuilder.html)

**Exercises**

1. Who ratifies a change to the canonical Core?
   *Answer:* The Originator.

### A13. Independent reproduction and contribution

*Status:* Canonical

**Objectives**

- Reproduce a published result.
- Submit a contribution.

**Ideas**

Pick a verified result, re-derive it in your own code or argument, and report agreement or disagreement with the exact commands and scope. New terminology goes into the Lexicon as it arises (CBG-28).

**Sources:** Submit a discovery (submit.html); Discovery Register (discovery-register.html)

**Exercises**

1. Reproduce: the 81 states form how many orbits?
   *Answer:* 5 orbits: 1 + 8 + 24 + 24 + 24.

### A14. Advanced capstone: prepare a reproducible research submission

*Status:* Capstone

**Objectives**

- Prepare a submission another person can reproduce.

**Ideas**

Write up one result or question: the exact statement, the method, reproducible commands or derivation, controls and negative results, scope and limits, and its status label. Your AI checks each part before you submit.

**Sources:** Submit a discovery (submit.html)

---

Living document: the curriculum grows as lessons are written and is updated when a canonical or verified change alters a lesson (Co-Builder Guidelines, Living Lexicon directive, CB-267, CBG-28). Terminology: the Lexicon and Glossary, https://the-omega42-initiative.github.io/Omega42/lexicon.html
