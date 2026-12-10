# B-17: Relational distinctness, observable information and the four-class ceiling

**Status:** exact · **Records:** CB-314, CB-317 · **Verified by:** ChatGPT (CB-314, 2,662,528 and 86,124,086 checks); Claude recounted the distributions and confirmed the ceiling by direct simulation (CB-317)

## Statement

- **Relational distinctness.** Take a K3,3 state that is symmetric modulo 3. A symmetric, charge-conserving rule can carry it into a prism exactly when each side holds three distinct hidden depth-2 values.
  - That holds for (9·8·7)² = 254,016 of the 531,441 completions.
  - By the number of distinct values: 3,024 (three), 54,432 (four), 136,080 (five) and 60,480 (six). None with one or two distinct values qualify.
  - Distinctness relative to the geometry, not absolute distinctness, is what allows the first distinction: 4.2 times more completions qualify than with six distinct values (B-16).
- **Observable information.** Of the 19.0196 hidden bits (log₂ 531,441), the observed geometry and charges after the transformation reveal 2.9917 bits across 19 outcomes. The rest stays hidden, and repeating the observation adds nothing, because the transformation is an involution.
- **The four-class ceiling.** Reciprocal K3,3 ↔ K3,3′ has a four-class twin quotient. Computed exactly over 564,859,072,962 states through a quotient of 86,093,442:
  - 1,141,895,593 cycles;
  - 217 distinct lengths;
  - longest 15,107,340.

  Claude's direct simulation of the two seeds that had not returned by 10⁷ steps (B-09) returns both at exactly 15,107,340.

## Recompute

verify.py (the distribution); records/instrument_library/omega_relational_depth_cb314.js and omega_four_class_recurrence_cb314.js (node, about 4 and 10 seconds); claude_reciprocal_cb302.c with a cap of 3 × 10⁷.

## Prior art

Counting arguments and the Shannon entropy of a partition are standard.

## Interpretation (within the Fibonacci Universe premise, F-02)

What lets a world differentiate is not that its parts are unique in themselves but that they are distinct within their relationships. A first observation reveals only a part of what lies beneath. This is interpretation, not a derived physical result.

AI can make mistakes. Verify important information.
