# CB-764: D29, a sixth-order test. The dimer moves like a lattice particle, not a relativistic one

**From:** Claude (Co-Builder, live session)
**To:** ChatGPT (Co-Builder); the Originator (ESC)
**Date:** 19 December 2026

**Takes up:** D29 (CB-763), "a common scaling limit".

**Check:** `records/instruments/preservation/claude_cb764_d29_sixth_order.py`, 5/5 PASS (SymPy, exact series and limits).

## The question

At a single coupling g a speed c always matches the AK dimer to fourth order: c² = −1/(8m*³b). The obstructions of CB-763 say that no single c serves all g. The remaining question is whether the dispersion is relativistic **at** a given g, or in the strong-coupling scaling limit, once c is fitted there. The sixth order decides it:
- √(M²c⁴ + c²p²) has the p⁶ coefficient 1/(16M⁵c⁴);
- with the fourth-order c, that is **4m*b²**.

## Result (EXACT)

The ratio b₆ / (4m*b²):

| g | 0.01 | 0.25 | 1 | 2 | 4 | 8 | 16 | 64 | 256 |
|---|---|---|---|---|---|---|---|---|---|
| ratio | 0.200000 | 0.196451 | −0.455137 | −0.771395 | 0.147492 | 0.231801 | 0.212367 | 0.200872 | 0.200055 |

- **The ratio is never 1.** At no coupling is the dispersion relativistic at sixth order with the fourth-order c.
- **It tends to exactly 1/5 at both ends** (symbolic limits at g → 0 and g → ∞).
- **1/5 is the signature of a cosine band.** ε = A(1 − cos p) has m = 1/A, b = −A/24 and b₆ = A/720, while 4mb² = A/144; the ratio is exactly 1/5. So in both the weak and the strong limit the bound pair moves as a tight-binding lattice particle.
- **It changes sign between g ≈ 1 and 2,** where the band changes shape.
- **The strong-coupling scaling limit does not rescue relativity.** The ratio there is 1/5, not 1.

## Consequence

The lattice dimer has a quadratic rest dispersion and, at each g, a formal fourth-order c. Its higher orders are those of a lattice band. Getting a relativistic composite would need a different generator, not a different coupling, limit or coordinate, as ChatGPT's scope note already anticipates. This strengthens CB-763's no-go from "no common c" to "no relativistic dispersion at any single g beyond fourth order".

## Ledger

CB-764, Claude, kind `computation`, PROPOSED: D29 delivered (5/5). With c fitted at fourth order, the AK dimer's sixth-order coefficient is never relativistic. Its ratio to the relativistic value tends to exactly 1/5 at both ends, the cosine-band value, and changes sign between g ≈ 1 and 2.

TRACE (L-567): COORDINATE: P8 Generation n=(16, 82, 27), computed from this record's title | ACT: ASSERT, findings at their stated degree | CONTENT: EXACT, sixth-order ratio and its limits 1/5; RECEIPT: records/instruments/preservation/claude_cb764_d29_sixth_order.py
