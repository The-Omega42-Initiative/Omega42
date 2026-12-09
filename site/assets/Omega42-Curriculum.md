# Ω42 Academy — the Omega42 Curriculum

Ω42 Academy curriculum 1.0, 9 December 2026, for Omega42 V335 Rev.451 STABLE. Rendered by tools/curriculum.py. Every exercise answer is computed from the law T(a, b) = (b, a + b) mod 9 or read from the glossary, not typed by hand.

## How to use this file

1. Attach this file to a fresh conversation with your AI. For the full protocol, attach the Core Navigator Set as well.
2. Send the tutor request below, choosing where to start (B01 for a beginner).
3. Work through the exercises. Your AI checks each answer by computing it, not by recalling it.
4. When you stop, keep the progress record your AI gives you, and paste it into a new conversation to continue.

**Tutor request:** Teach me the Omega42 curriculum step by step, using the attached Omega42 Curriculum. Begin at lesson B01 unless I ask for a different starting point. Adapt your explanations to my background, preferred language and pace. Teach one lesson at a time: introduce the idea, demonstrate it with an example, let me explore it, then give me the exercises one at a time and wait for my answer. Check each answer by computing it yourself and show the arithmetic; the curriculum lists the exact answers. Explain unfamiliar terms with the Omega42 Lexicon, and tell me whether each idea is canonical, verified research that is not canonical, proposed, or speculative. For a lesson marked IN PREPARATION, teach from its named source and say that the curriculum has no exercises for it yet. Let me ask questions, repeat lessons or explore related ideas. When I stop, give me a short progress record I can paste into a new conversation to continue. If you cannot run code, say so and work by hand.

**For the AI tutor.** Teach in six moves: introduce, demonstrate, explore, assess, adapt, progress. Teach from this file and from the sources each lesson names; do not invent sources or results. Recompute every answer before confirming it. Keep the status of each lesson as stated; a research lesson is not part of the canonical Core. Where your answer and the listed answer differ, recompute, and if the difference remains, say so plainly. Explanations change with the learner; the mathematics does not. The learner's judgment of meaning and worth is theirs (the Aperture). Completing the curriculum is a personal record of study, not an accredited qualification. AI can make mistakes. Verify important information.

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
It is a thought experiment with an exact core. Its premise, that the canonical 24-cycle and its 81-state family are all that exists, is stipulated and explored for its consequences, not offered as a claim about the physical world.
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

*Status:* IN PREPARATION

This lesson is in preparation. The tutor teaches it from the sources below and says that the curriculum has no exercises for it yet.

**Sources:** Core Part 0.9 (The Construct Ontology and Mechanism); Construct X (construct-x.html)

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

*Status:* IN PREPARATION

This lesson is in preparation. The tutor teaches it from the sources below and says that the curriculum has no exercises for it yet.

**Sources:** Protocol term Congruence (lexicon.html); Core Part 6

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
Agreement is not proof and confidence is not evidence. Every number in a reading can be recomputed with the canonical reference script, which prints its own SHA-256. AI can make mistakes. Verify important information.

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

*Status:* Canonical arithmetic and Verified research (CB-229), not canonical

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

*Status:* IN PREPARATION

This lesson is in preparation. The tutor teaches it from the sources below and says that the curriculum has no exercises for it yet.

**Sources:** Construct X (construct-x.html)

### I06. Aperture fibres and observability

*Status:* Verified research (CB-265, CB-266), not canonical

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

*Status:* IN PREPARATION

This lesson is in preparation. The tutor teaches it from the sources below and says that the curriculum has no exercises for it yet.

**Sources:** Research Suite (research-suite.html)

### I08. Coherence calculus and invariant fields

*Status:* IN PREPARATION

This lesson is in preparation. The tutor teaches it from the sources below and says that the curriculum has no exercises for it yet.

**Sources:** Research Suite (research-suite.html)

### I09. Reversible memory and structural information

*Status:* IN PREPARATION

This lesson is in preparation. The tutor teaches it from the sources below and says that the curriculum has no exercises for it yet.

**Sources:** Lesson B06 (reversal); Research Suite (research-suite.html)

### I10. Penrose geometry and structural analogies

*Status:* IN PREPARATION

This lesson is in preparation. The tutor teaches it from the sources below and says that the curriculum has no exercises for it yet.

**Sources:** Resident operation PENROSE.COUNTS (tome.html)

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

*Status:* Verified research (CB-201), not canonical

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

*Status:* Verified research (CB-201, CB-202), not canonical

**Objectives**

- Compute a sign around a loop of rays.
- Use the normalized step T(x) = N(x)⁻¹ A x.

**Ideas**

Joining rays that are not orthogonal gives a four-cycle. Multiplying the signs of B around it gives −1 for every choice of representatives: a nontrivial holonomy.
The law A reverses B. The normalized step T(x) = N(x)⁻¹ A x keeps B(x, Tx) = 1 and runs once through all eight nonzero states modulo 3, with T⁴ = −I.
This is exact finite mathematics. It is not a derivation of physical curvature or gravity (finding F-31, corrected scope).

**Sources:** Research record CB-201, CB-202

**Exercises**

1. Starting from (0, 1) modulo 3, list the normalized cycle.
   *Answer:* (0, 1) → (2, 2) → (2, 1) → (2, 0) → (0, 2) → (1, 1) → (1, 2) → (1, 0) → (0, 1).

### A03. Native dynamics and response spectra

*Status:* IN PREPARATION

This lesson is in preparation. The tutor teaches it from the sources below and says that the curriculum has no exercises for it yet.

**Sources:** Research record CB-205, CB-206 (verified, chosen models)

### A04. Unification programme: verified results and open bridges

*Status:* IN PREPARATION

This lesson is in preparation. The tutor teaches it from the sources below and says that the curriculum has no exercises for it yet.

**Sources:** Research frontiers (research.html); Finding F-31

### A05. Consciousness and existence: philosophy versus evidence

*Status:* IN PREPARATION

This lesson is in preparation. The tutor teaches it from the sources below and says that the curriculum has no exercises for it yet.

**Sources:** Consciousness (consciousness.html); Core Part 0.0.6

### A06. Structural reasoning beyond the native domain

*Status:* IN PREPARATION

This lesson is in preparation. The tutor teaches it from the sources below and says that the curriculum has no exercises for it yet.

**Sources:** Structural Intelligence Services (intelligence.html)

### A07. Adaptive inquiry and error-control codes

*Status:* Verified research (CB-229, CB-245, CB-253, CB-258), not canonical

**Objectives**

- Encode and correct with the native code.
- Know when adaptive questioning helps.

**Ideas**

The pair (a, b) can be written as four symbols (a, b, a + b, a + 2b) mod 9. Any two codewords differ in at least 3 places: one wrong symbol can be corrected, two detected. Writing the first coordinate at all 24 phases gives distance 18: up to 8 errors corrected.
In the native observation model with at most one error, choosing each further reading adaptively needs no fewer readings in the worst case than the best fixed plan (CB-245). Error control protects a public tally against slips; it is not secrecy or authentication.

**Sources:** Research record CB-245, CB-253, CB-258

**Exercises**

1. Encode (4, 7).
   *Answer:* (4, 7, 2, 0).
2. Received (4, 7, 5, 0). Which pair was sent?
   *Answer:* (4, 7): exactly one codeword lies within one symbol of it.

### A08. ΩCHI and collective human intention

*Status:* Verified research (CB-254, CB-258), not canonical; proposed

**Objectives**

- Measure concentration K.
- See how splitting an option distorts an allocation.

**Ideas**

If 27 people each choose one of three programmes, the possible tallies are the 406 points of a simplex. Concentration K = (m Σ p² − 1)/(m − 1) is 0 for an even split and 1 when everyone agrees.
Reserving a share λ for equal exploration gives r = (1 − λ)p + λ/m and multiplies concentration by exactly (1 − λ)². Presenting one programme as several options raises its combined share with no change in support; deciding at programme level and dividing within it removes the effect.
This describes declared intention. It is not truth, and it is not a decision rule.

**Sources:** Research record CB-254, CB-258; Governance (governance.html)

**Exercises**

1. K for (9, 9, 9), (12, 9, 6), (18, 9, 0), (27, 0, 0)?
   *Answer:* (9, 9, 9): 0.00%, (12, 9, 6): 3.70%, (18, 9, 0): 33.33%, (27, 0, 0): 100.00%.
2. Support 18 and 9, λ = 0.3. Allocation before and after the second programme is presented as two options (4 and 5)?
   *Answer:* Before 61.67% / 38.33%; after 56.67% / 20.37% / 22.96%: the second programme gains 5.00%.

### A09. ΩARD and research continuity

*Status:* Verified research (CB-260, CB-261), not canonical; ΩARD proposed, ΩRCP operational

**Objectives**

- Keep a deficit balance per programme.
- Preserve research so that no result depends on one session.

**Ideas**

Assign each piece of work to the programme furthest behind its share and keep the balance. Balances sum to zero and stay bounded even when shares change; with unit assignments and shares a_i/N they return exactly to zero after every N assignments.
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
