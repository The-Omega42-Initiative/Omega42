# B-23: Relational self-knowledge

**Status:** exact (the criterion, the laws and the censuses); chosen constructions (the couplings, the blank start, the history recorder of CB-346) · **Records:** CB-340, CB-341, CB-343, CB-344, CB-346, CB-347 · **Verified by:** ChatGPT (CB-340, CB-341, CB-344, CB-346); Claude re-derived CB-341, ran the coupling census, recounted CB-344 and CB-346 by brute force and found the one-coordinate law (CB-343, CB-347) · **Ratified:** by the Originator, 10 December 2026

## Statement

**When a part can describe the whole (CB-340, CB-342).**
- **The criterion.** A part M represents every reachable whole state exactly when the projection of the reachable set onto M is injective, that is, when the rest is a function of the part.
- **Independent parts.** When the part and the rest vary independently (S = M × E with at least two states for E), this is impossible.
- **Correlated parts.** When the reachable states correlate them, it can hold: on {(0,0), (1,1)}, one bit determines the whole.

**An observer inside the system (CB-341, CB-343).**
- **The law.** F(a,b,u,v) = (b, a+b, v, u+a) carries the Fibonacci environment (a, b) and a memory (u, v) together, reversibly.
- **What the memory holds.** From blank memory, the memory at phase t is K_t·x₀. It determines the initial environment exactly in 5 of every 8 phases at every depth (5/8, 15/24, 45/72 counted; invertibility modulo 3 lifts to all depths).
- **Unknown phase.** An observer that does not know the phase keeps 1.89 of 6.34 bits at depth 2.

**The best observers (CB-343).**
- **The census.** Among all 3,888 reversible linear couplings (x, m) → (Ax, Bm + Dx) over F3, the fraction of phases with full knowledge ranges from 0 to 7/8.
- **The best.** 384 couplings reach 7/8: they are blind only at the phase where the memory is blank. One is F′(a,b,u,v) = (b, a+b, v+b, u+a), which learns in one step.
- **Longer periods.** For 432 couplings the joint period is three times the least common multiple of the parts (a non-split extension).

**Participation (CB-344, CB-347).**
- **The family.** With feedback, x′ = Ax + E·m′, and m′ = J m + D x, the observer acts on its environment.
- **The census.** Of the 81 feedback matrices over F3, five nonzero ones keep 7/8. E = [[0,1],[2,0]] keeps it at depths 2 and 3.
- **Similarity.** Two of the five (including that one) make the joint system similar to the passive one over F3: the same dynamics in other coordinates, so their participation belongs to the chosen split between observer and environment. The other three are new joint dynamics.

**Discovering the law (CB-346, CB-347).**
- **An unknown feedback.** In the reciprocal family, the memory readings fix an unknown feedback matrix E at the third reading or the fourth, or never: 432, 162 and 54 of the 648 nonzero cases over F3; 314,928, 118,098 and 91,854 over Z/9, recounted by brute force.
- **Through one coordinate.** An observer that sees only the first coordinate of an unknown linear law over F3 predicts every later reading after at most four readings, in all 729 cases. What it learns is the law's observable action: 61 distinct observable laws over F3, and 4,813 within 19 readings over Z/9. The matrix itself is not determined, because coordinates are not observable.

## Recompute

verify.py:
- the criterion;
- 5/8 and 7/8 at depths 1 and 2;
- the 384 best couplings;
- the five reciprocal observers;
- the 432/162/54 law-discovery census;
- four readings of one coordinate.

records/instrument_library/:
- omega_self_knowledge_cb340.js, omega_internal_observer_cb341.js, omega_reciprocal_observer_cb344.js and omega_law_discovery_cb346.js (node);
- claude_internal_observer_cb343.py and claude_reciprocal_law_cb347.py (python, numpy).

## Prior art

Observability of linear systems, similarity invariants, linear recurrence identification (Berlekamp–Massey) and the information of a projection are standard. Their native forms and censuses are new to this programme.

## Interpretation (within the Fibonacci Universe premise, F-02)

Whether a system can know itself is not settled by what exists. It depends on how the knower is joined to the known:
- the same environment is fully known 5/8 or 7/8 of the time, according to the coupling;
- knowing where one is in time is a large share of the knowledge;
- an observer can act on its world and keep its knowledge;
- what can be discovered of a law is its action, not its coordinates.

These are mathematical results about constructed observers, not a theory of consciousness.

AI can make mistakes. Verify important information.
