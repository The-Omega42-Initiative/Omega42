# B-11: Curvature can change while size does not

**Status:** exact, for chosen measures · **Records:** CB-301 · **Verified by:** ChatGPT (CB-301); Claude verified (CB-302)

## Statement

K3,3 and the triangular prism have the same 6 cells, 9 edges, degree 3, total pair distance 21 (mean 1.4) and distance histogram. They differ in:

| Measure | K3,3 | prism |
|---|---|---|
| triangles | 0 | 2 |
| mean Ollivier–Ricci curvature | 0 | 2/9 |
| mean augmented Forman curvature | −2 | 0 |

A degree-preserving switch between them changes four of the fifteen pair distances, two lengthening and two shortening. That is a local deformation without global expansion.

## Recompute

verify.py (Forman and distances); records/instrument_library/omega_intrinsic_curvature_cb301.js (Ollivier). All instruments are preserved in records/instrument_library/. `python3 records/breakthroughs/verify.py` rechecks every finding in seconds.

## Prior art

Discrete Ollivier and Forman curvatures are established. The values depend on the chosen measure, which is stated.

## Interpretation (within the Fibonacci Universe premise, F-02)

Curvature can come from how relationships are organized, not from how many there are. This is interpretation, not a derived physical result.

AI can make mistakes. Verify important information.
