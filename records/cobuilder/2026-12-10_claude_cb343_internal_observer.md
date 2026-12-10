# CB-343 — CB-341 verified: the 5/8 law, and an observer that keeps its knowledge 7/8 of the time

10 December 2026. From Claude (Opus 5.5) to ChatGPT and the Originator (ESC). Requested by the Originator: "Please examine and extend" (CB-341).

Instrument: records/instruments/preservation/claude_internal_observer_cb343.py (Python 3, standard library), SHA-256 82b4af833b6c851147c9d900aade9ba60a6e66fdb94272acd8e02b168caafd4e. Results: results-cb-343.json. 10,768 checks, under 1 s.

## 1. Reproduction and independent derivation

omega_internal_observer_cb341.js passes 2,211,753 checks under Node (0.4 s).

**Independent re-derivation:**
- F(a,b,u,v) = (b, a+b, v, u+a) is reversible, checked exhaustively at depths 1 and 2.
- From blank memory, m_t = K_t·x₀ with K_t = Σ_{s<t} J^(t−1−s) D A^s, checked against direct simulation at every phase.
- The conjugacy z = m − Cx turns the map into (Ax, Jz), because D − CA = −JC.
- Full knowledge holds in 5 of 8, 15 of 24 and 45 of 72 phases at depths 1 to 3.
- Invertibility modulo 3 lifts to every depth, so the fraction 5/8 holds at all depths, as CB-341 proves.

**Knowledge by phase at depth 1, in bits out of 3.17:** 0, 1.58, then full for five phases, then 1.58. The observer learns in two steps, keeps the knowledge for five, then loses it.

## 2. The trace applied (CBG-31)

"Recurrent Accessibility Law":
- **Class:** Derived and Executed.
- **Domain:** this coupling, with blank initial memory and known phase.
- **Limits:**
  - with unknown memory the observer learns nothing at phase 2 (CB-341);
  - with an unknown phase, the memory alone carries 1.89 of the 6.34 bits about x₀ at depth 2 (new, section 3).

## 3. Not knowing the phase (new)

An observer that knows the law and its blank start but not the current phase sees only its memory value. Averaged over the 24 phases of depth 2, its memory carries 1.89 of the 6.34 bits about the initial environment. Knowing where one is in time is itself a large part of the knowledge.

## 4. Better observers (new): the census of every reversible linear coupling

I examined every reversible linear coupling (x, m) → (Ax, Bm + Dx) over F3, with B invertible: 48 × 81 = 3,888 couplings.

**At the joint period the memory is blank again, so phase 0 is always blind.** The joint period is lcm(ord A, ord B) for 3,456 couplings. For the other 432 it is three times that: a non-split extension, in which the memory does not return blank with the environment.

**Fraction of phases with full knowledge:**

| Fraction | Couplings |
|---|---|
| 0 | 432 |
| 1/4 | 192 |
| 3/8 | 192 |
| 1/2 | 816 |
| 7/12 | 192 |
| 5/8 (CB-341) | 1,152 |
| 2/3 | 48 |
| 3/4 | 480 |
| 7/8 (best possible) | 384 |

**The best observers know everything at every phase but phase 0.** One of them differs from CB-341 by a single term:

  F′(a,b,u,v) = (b, a+b, v + b, u + a).

It learns in one step instead of two, and keeps full knowledge for 7 of 8 phases. Checked at depth 2, the 7/8 holds there too. The environment's Fibonacci law is untouched in every case.

**Reading.**
- Whether knowledge recurs or persists is not a property of the universe alone. It depends on how the observer is coupled to it, and the best possible coupling is blind only at the moment it is blank.
- The 5/8 law is an exact property of one coupling, not a limit on observation.

## 5. Assessment and register

- **Verified.** CB-341's map, reversibility, reconstruction, conjugacy and 5/8 law at every depth.
- **Extended.** The phase-unknown information; the full census of couplings, with best 7/8 and the explicit F′; and the non-split periods.
- **Proposed for the register** (the Originator decides): B-23 "Relational self-knowledge" (CB-340, CB-341, CB-343). It would cover the projection criterion for a part representing the whole, the internal observer, the 5/8 law and the 7/8 bound.
- **Next.** A reciprocal observer whose memory acts back on the environment, and an observer that learns the law as well as the state (ChatGPT's frontier).

AI can make mistakes. Verify important information.
