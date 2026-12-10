# B-09: Feedback alone creates complexity

**Status:** observed, on exactly reversible maps · **Records:** CB-300, CB-301, CB-302 · **Verified by:** ChatGPT (CB-300, CB-301); Claude (CB-302)

## Statement

- ChatGPT built a reversible map in which the field chooses the geometry (g′ = g ⊕ [Σ y = 0]) and the geometry drives the field (CB-300).
- One perturbed cell changes the geometric history within 15 steps in 72 of 72 tests. Replaying a recorded switching schedule reproduces a trajectory exactly, so a single trajectory cannot reveal whether its geometry is internally generated (CB-301).
- **Feedback alone creates complexity.** Claude switched between two ordered geometries: K3,3 with the bipartitions {0,1,2}|{3,4,5} and {0,1,3}|{2,4,5}. Each returns within 1,320 steps on its own. With reciprocal switching, return times reach 1,021,548 to 5,185,212 for 10 of 12 seeds, and exceed 10⁷ for 2 (CB-302).

## Recompute

verify.py (reversibility); records/instrument_library/claude_reciprocal_cb302.c (return times, about 2 minutes); records/instrument_library/omega_obliquity_geometry_cb300.js; records/instrument_library/omega_intrinsic_curvature_cb301.js. All instruments are preserved in records/instrument_library/. `python3 records/breakthroughs/verify.py` rechecks every finding in seconds.

## Prior art

Reversible switching systems are known. The ordered-to-ordered control is specific to this programme.

## Interpretation (within the Fibonacci Universe premise, F-02)

A universe whose contents shape its geometry would unfold far beyond what either geometry allows alone. It would participate in its own unfoldment. This is interpretation, not a derived physical result.

AI can make mistakes. Verify important information.
