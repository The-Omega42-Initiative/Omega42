# B-06: The recurrence ceiling and its multiplicity law

**Status:** exact · **Records:** CB-297, CB-299 · **Verified by:** ChatGPT (CB-297, CB-299); Claude exhaustive confirmation (CB-296, CB-302)

## Statement

- For complete bipartite networks with N ≥ 3 cells, the longest recurrence is 1,320, however many cells are added. It arises from two quotient cycles of length 440 whose return matrices are unipotent, I + J with J² = 0, and so have order 3 in characteristic 3: 1,320 = 3 × 440.
- The number of maximal cycles is C_N = 2(81^(N−2) − 9^(N−2))/3 = 2 · 3^(2N−5)(9^(N−2) − 1). Its 3-adic valuation is exactly 2N − 5.
- C_N gives 48, 4,320, 353,808 and 28,693,440 at N = 3, 4, 5, 6. The values at N = 4 and N = 5 are confirmed by exhaustive census.

## Recompute

verify.py; records/instrument_library/omega_digital_roots_observation_cb299.js; records/instrument_library/claude_twin_quotient_cb302.c. All instruments are preserved in records/instrument_library/. `python3 records/breakthroughs/verify.py` rechecks every finding in seconds.

## Prior art

Project-relative. It follows from B-05 and elementary group theory.

## Interpretation (within the Fibonacci Universe premise, F-02)

Geometry can bound the temporal complexity of a system independently of its size. This is interpretation, not a derived physical result.

AI can make mistakes. Verify important information.
