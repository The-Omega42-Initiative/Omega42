# B-08: Exact limiting populations

**Status:** exact · **Records:** CB-300, CB-302 · **Verified by:** ChatGPT (CB-300); Claude derived both limits independently (CB-302)

## Statement

- In large balanced bipartite networks, the share of states whose recurrence length has digital root 3 (length ≡ 3 mod 9) tends exactly to **514/2187 = 23.5025…%**. For stars it tends to **1462/6561 = 22.2832…%**.
- In the balanced limit no recurrence length has digital root 7. Roots 3, 6 and 9 hold 84.7% of states, because the return matrices have order 3 in characteristic 3.
- Within Omega42 the digital root of a period is its residue modulo 9, so it is not an artefact of base 10.
- **Not a physical claim.** The closeness of 23.50% to Earth's obliquity, 23.44°, is a coincidence on present evidence:
  - a share is not an angle, and 23.44° is 6.5% of a full turn;
  - many statistics are compared with many famous numbers;
  - the obliquity itself varies between 22.1° and 24.5° (CB-300, CB-302).

## Recompute

verify.py; records/instrument_library/claude_limits_cb302.py; records/instrument_library/omega_obliquity_geometry_cb300.js. All instruments are preserved in records/instrument_library/. `python3 records/breakthroughs/verify.py` rechecks every finding in seconds.

## Prior art

Project-relative.

## Interpretation (within the Fibonacci Universe premise, F-02)

Different geometries would yield different characteristic quantities from one law. Whether any physical constant arises this way is an open question, not a result. This is interpretation, not a derived physical result.

AI can make mistakes. Verify important information.
