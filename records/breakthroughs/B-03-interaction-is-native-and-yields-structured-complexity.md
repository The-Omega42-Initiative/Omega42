# B-03: Interaction is native and yields structured complexity

**Status:** exact census · **Records:** CB-293, CB-295 · **Verified by:** Claude (CB-293); ChatGPT reproduced (CB-295)

## Statement

Two cells evolve reversibly by (x, y) ↦ (y, x + f(y)) on R² (6,561 states).

| f | Cycles | Longest | Global period |
|---|---|---|---|
| y (the law alone) | 281 | 24 | 24 |
| y · y (the native product) | 291 | 54 | 98,280 |
| y · y · y | 855 | 8 | 8 |
| random tables (controls) | 7–9 | 4,322–5,464 | up to 2.3 × 10¹⁴ |

- Through depth, the native quadratic rule's longest cycle grows from 18 to 54 to 126 at depths 1, 2 and 3.
- **Complexity needs both operations.** Purely additive rules are linear, and their periods are bounded by matrix orders. Purely multiplicative rules on units are homomorphisms of a group of exponent 24, and stay ordered. Long, intricate cycles appear only where addition and multiplication meet.
- Copies alone do not help: independent copies of the law multiply its states, not its dynamics (CB-292).

## Recompute

verify.py; records/instrument_library/claude_interaction_cb293.py; records/instrument_library/omega_geometry_interaction_cb295.js; records/instrument_library/omega_fibonacci_product_cb292.js. All instruments are preserved in records/instrument_library/. `python3 records/breakthroughs/verify.py` rechecks every finding in seconds.

## Prior art

Reversible second-order maps of this form are standard. The comparison of native and random couplings is specific to this programme.

## Interpretation (within the Fibonacci Universe premise, F-02)

Copies give size, and interaction gives dynamics. The variety of a Fibonacci universe would come from the meeting of growth (addition) and interaction (multiplication). This is interpretation, not a derived physical result.

AI can make mistakes. Verify important information.
