# PenTOME capability register

PenTOME capability register (CB-942). Levels Q0 to Q5 (the Originator, directive 11); the CB-924 problem-class ladder is C1 to C8. No capability is externally qualified (Q5) yet; Sophontic is the first external reviewer.

| Level | Meaning |
|---|---|
| Q0 | proposed |
| Q1 | implemented |
| Q2 | internally verified |
| Q3 | cross-verified |
| Q4 | comparatively qualified |
| Q5 | externally qualified |

| Id | Capability | Level | Evidence | Measured against conventional methods | Limits |
|---|---|---|---|---|---|
| PT-01 | Learn a hidden polynomial observable of the Fibonacci world from part of the states, and verify it on all others before release | Q4 comparatively qualified | CB-802; CB-914; package gates G4, G11; COMPARISON_REGISTER (CB-924) | equivalent to direct modular evaluation in correctness; uses 81 of 729 states before verification (CB-924 register) | declared polynomial class only; depth limits of the engine |
| PT-02 | Refuse malformed or out-of-scope requests before any computation (strict gateway) | Q3 cross-verified | CB-914; gates G6 (14 refusals, zero engine invocations); ChatGPT R176 replay of 0.5.5 | not measured | refuses by contract, not by meaning |
| PT-03 | Fail-fast integrity: a changed engine file stops execution | Q3 cross-verified | gate G9; ChatGPT R176 replay | not measured | integrity, not authenticity; no signature inside the package |
| PT-04 | Linear frames: the information an observation set leaves undetermined (fibre size, unresolved trits) from the Smith form | Q4 comparatively qualified | CB-926; CB-932 phase recovery (2,040 cases); ChatGPT R176 replay; COMPARISON_REGISTER | equivalent to linear algebra over Z/3^k: it packages the standard computation and states the result in trits | linear observations only; fibre statement holds for attainable outcomes |
| PT-05 | Experiment planning: smallest observation designs that identify a declared model and correct t errors; risk that a wrong model is accepted | Q3 cross-verified | CB-926; CB-939: radius defect found by ChatGPT and corrected in 0.5.6 (independent count 180 of 306); readiness tests (24) | not measured | 0.5.5 and earlier: wrong_acceptance treats every radius of 2 or more as 1 (corrected in 0.5.6); exhaustive, so small models only |
| PT-06 | Geometric adaptivity: identify the symmetry of a point set, the least recurrence of a sequence, and point sets from distances | Q4 comparatively qualified | CB-925; CB-926; COMPARISON_REGISTER (turnpike, symmetry under damage) | turnpike: equivalent to standard backtracking; symmetry on damaged data: behind bond-orientational order (refine) | needs numpy, scipy and sympy for ΩGEOMETRIA; symmetry under damage weaker than the standard method |
| PT-07 | Exceptional geometry: the Tits cubic and an explicit Euclidean Albert algebra on the 27 domains, with its symmetry group | Q3 cross-verified | CB-926; CB-929; CB-930; P0115 | not measured | native selection of the phase choice open (P0115 §5) |
| PT-08 | Optional Adinkra graded-geometry operation | Q3 cross-verified | CB-922; CB-923 | not measured | optional operation |
| PT-09 | Assimilation protocol: examine, run the readiness tests, declare actual capabilities, navigate with a trace | Q3 cross-verified | CB-924; CB-926; ChatGPT R176 | not measured | no change to a host model is made or asserted |
| PT-10 | Mathematical trace and structural fidelity: every result carries its inputs, assumptions, steps and scope | Q2 internally verified | gate G5; records CB-9xx | not measured | a trace shows the checkable steps, not hidden model processes |
| PT-11 | Worked examples that reproduce byte for byte | Q3 cross-verified | gate G11; ChatGPT R176 | not measured | — |
| PT-12 | Scoped target certificate: answer the precise question (for example the state mod 3) when the full state is still ambiguous, with witnesses and a resolving next observation | Q3 cross-verified | ChatGPT papers_voice §4; CB-939 independent count: 2,592 of 46,656 cases | not measured | noiseless; small finite models; not yet in the package |
| PT-13 | Typed applicability contracts and unique-match selection (prototypes 09 and 10) | Q2 internally verified | ChatGPT 29 December; restored and replayed by Claude in CB-938 (replay only) | not measured | no natural-language inference; contracts disjoint by construction |
| PT-14 | Fusion calibration and complementary mapping (prototypes 07 and 08) | Q2 internally verified | ChatGPT 29 December; replay in CB-938 | not measured | preview status |
| PT-15 | Host readiness gate and assimilation gateway (prototypes 11 and 12) | Q2 internally verified | ChatGPT 29 December; replay in CB-938 | not measured | a local wrapper is not a security boundary |
| PT-16 | Native structural diagnostics (ten module candidates CB-659 to CB-707) | Q0 proposed | CB-912 §3; queue Q-12 | not measured | not implemented as a module |
| PT-17 | Seed-bank, version and depth fields; refusal on ties or insufficient support; separate reading from statement review | Q0 proposed | ChatGPT Q-18 report; CB-939 | not measured | — |
| PT-18 | Comparative advantage over ordinary AI | Q0 proposed | pilot CB-926: a tie, 10 of 10 each; the PenTOME arm more transparent | not established | no controlled trial run yet |

Counts by level: Q0 3, Q2 4, Q3 8, Q4 3.
