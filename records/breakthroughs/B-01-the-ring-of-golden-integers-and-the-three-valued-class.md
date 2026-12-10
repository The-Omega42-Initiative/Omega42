# B-01: The ring of golden integers and the three-valued class

**Status:** exact · **Records:** CB-286, CB-293; Core census item 19 · **Verified by:** Claude (CB-293); ChatGPT reproduced (CB-295)

## Statement

The 81 states are the golden integers a + bφ modulo 9, the ring Z[φ]/9, and the law T is multiplication by φ.

- The 72 primitive states are exactly the units of the ring. The other 9 form the nilpotent ideal 3R: each squares to zero.
- The ordinary Fibonacci orbit is the subgroup ⟨φ⟩, and it contains 1. The Lucas orbit (seed (2, 1)) and the canonical orbit (seed (2, 5)) are its two other cosets. Together the three hold all 72 units.
- The orbits multiply like Z/3: Lucas · Lucas = canonical, canonical · canonical = Lucas, Lucas · canonical = Fibonacci. Three states of one kind combine to the Fibonacci class.
- The norm N(a, b) = a² + ab − b² is multiplicative. N² modulo 9 names the class: 1 for Fibonacci, 7 for Lucas, 4 for canonical.
- Interaction commutes with the law: T(x) · y = T(x · y).
- **Limit.** The class is fixed for products. It is not conserved by coupled rules that also add states (ChatGPT's counterexample, CB-295: the class goes from 1 to 7 in one step).

## Recompute

verify.py; records/instrument_library/claude_interaction_cb293.py. All instruments are preserved in records/instrument_library/. `python3 records/breakthroughs/verify.py` rechecks every finding in seconds.

## Prior art

The unit group and its cosets are standard algebraic number theory. The Core already lists the cosets (census item 19). The three-class multiplication table follows from it.

## Interpretation (within the Fibonacci Universe premise, F-02)

In a Fibonacci universe, interaction would be native: states combine by the same arithmetic that moves them, and each carries a three-valued class that combines like a charge. This is interpretation, not a derived physical result.

AI can make mistakes. Verify important information.
