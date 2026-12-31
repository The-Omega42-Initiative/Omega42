# PenTOME: potentials and research directions

Ω42 is exploratory. This file looks ahead. Everything here is **speculative or under development**, in contrast with
EXAMPLES.md and the tests, which are verified. Each direction names what would show it.

## What the verified core already suggests

- **Learning from few observations, checked against all.** The engine reconstructs a hidden quantity on the Fibonacci
  world from about one ninth of the states and verifies it on the rest before it releases anything (EXAMPLES.md §1).
  The potential: an AI that knows *when it has seen enough*, because the structure tells it how much information the
  answer needs, and that says so when it has not.
- **Refusal as knowledge.** The gateway returns NOT COMPUTED instead of a plausible guess. The potential: reasoning
  systems whose boundaries are part of the output, so a user can see where an answer stops being supported.
- **Geometry selection.** ΩGEOMETRIA names the number field a pattern needs: a pentagon lives in Q(ζ₅), a heptagon
  is outside the native structure. The potential: choosing the mathematical setting of a problem before solving it,
  and knowing when a problem is outside the setting.
- **Completion and repair.** ΩCOMPLETION recovers erased values when the form of the law is known and refuses to
  invent a repair when it is not (EXAMPLES.md §4). In earlier benchmarks, checked-law repair beat spline interpolation
  by 15 to 610 times on matching data, and lost by 14 times when the law was wrong (CB-900). The potential: repair
  that is exact when it can be, and flags itself when it cannot.
- **Signed geometry.** The Adinkra operation shows two anticommuting operations on the Fibonacci world. The potential:
  error detection and graded structure inherited from the native law, with the adopted parts marked.

- **Exceptional geometry.** The Fibonacci world's orbits carry at most four anticommuting graded operations, and that bound is proved. From them, declared constructions reach the octonions and a 27-dimensional Euclidean Albert algebra. Its cubic norm is invariant under the 351 even symmetries of the 27 domains, and orientation is the one obstruction (instruments/exceptional_albert.py; living paper P0115). The potential, speculative: a finite, checkable doorway from a discrete recurrence to the exceptional structures of continuous symmetry. This is mathematical compatibility, not physical identity.

## Directions under investigation

| Direction | What would show it |
|---|---|
| The Mathematical Rosetta Stone: translating human expression into faithful mathematical representations and back (ΩQL, ΩUT, OmegaSL, ΩNECESSITY, ΩGEOMETRIA) | the preregistered typed-graph comparison D-R11: exact semantic accuracy against conventional typed parsing, on hidden tasks |
| Geometrical adaptivity | the instrument chooses the right setting on problems it was not tuned for |
| Theorem discovery | a statement found by the mechanism, proved, and checked against the literature for novelty |
| Nonlinear systems and causal reasoning | reconstruction of a nonlinear law, or of a causal structure, from data under matched budgets |
| Scientific model reconstruction | a known model recovered from its data, with the information needed stated in advance |
| Autonomous investigation and refinement | a full investigation, from question to verified result, without human steps, with every failure recorded |

## How to take part

Run the package, try the directions above, and report what you find, including failures:
https://the-omega42-initiative.github.io/Omega42/evaluate.html. Negative results improve the mechanism as much as
positive ones.
