# B-04: Geometry decides between order and complexity

**Status:** observed census · **Records:** CB-296, CB-298 · **Verified by:** Claude (CB-296); ChatGPT matched-degree control (CB-298)

## Statement

Four cells on a graph, each obeying x_i(t+1) = x_i(t−1) + x_i(t) + Σ_{j~i} x_i(t) x_j(t) over Z[φ]/3 (43,046,721 states per census).

| Geometry | Cycles | Longest |
|---|---|---|
| no interaction | 5,380,841 | 8 |
| ring C4 | 445,457 | 1,320 |
| star K1,3 | 520,529 | 1,320 |
| diamond K4 − e | 23,331 | 94,824 |
| path P4 | 36,805 | 392,296 |
| complete K4 | 4,033 | 761,190 |
| paw | 24,213 | 7,947,378 |
| random symmetric tables (any geometry) | 33–999 | 0.86–18.5 million |

- With the native product, geometry decides. With random tables, it barely matters.
- At equal degree, the six-cell K3,3 returns within 1,320 steps, while the triangular prism (also 3-regular, nine edges) does not return within 100,000 steps or within 10⁷ (CB-298, CB-302). Connection count alone does not explain the difference; organization does.
- The explanation is B-05.

## Recompute

records/instrument_library/claude_geometry_cb296.c (about a minute); records/instrument_library/omega_persistent_relations_cb298.js. All instruments are preserved in records/instrument_library/. `python3 records/breakthroughs/verify.py` rechecks every finding in seconds.

## Prior art

None beyond the general study of graph-dependent dynamics.

## Interpretation (within the Fibonacci Universe premise, F-02)

One law and one interaction can give crystal-like order or rich unfolding, depending only on how the parts are connected. This is interpretation, not a derived physical result.

AI can make mistakes. Verify important information.
