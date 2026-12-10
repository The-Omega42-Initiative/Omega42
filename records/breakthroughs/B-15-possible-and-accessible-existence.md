# B-15: Possible and accessible existence; relative phase

**Status:** exact · **Records:** CB-309, CB-310 · **Verified by:** ChatGPT (CB-309, CB-310); Claude ran both instruments (845,800 and 2,191,392 checks) and proved the phase invariant (CB-313)

## Statement

In the conserved geometry exchange of B-12 and B-13 (six cells, the 70 cubic graphs, E = T + Σ e; 37,200,870 configurations):

- **Possible is not accessible.**
  - Even when every permitted local exchange may be chosen freely, the configurations fall into 709,791 mutually inaccessible components. The largest holds 1,480 configurations.
  - At E = 2 both geometric families are possible, yet only 1,392,000 of the 2,437,500 configurations can reach both.
- **A hidden conserved phase.**
  - Every nonzero element of F₉ is φ^(2u+e), with u in Z/4 and e in {0, 1}. The exponent's parity e is the norm charge, since N(φ^k) = (−1)^k; φ has order 8 in F₉*.
  - The exchange multiplies by φ^(±1) and changes e only. The free step A² multiplies by φ² and advances every u together.
  - So the relative phase u_i − u_j (mod 4) of any two nonzero cells is conserved, while charge is exchanged and geometry changes.
- **Which barriers are fundamental** (CB-310).
  - Letting any eligible pair among the four switched cells donate the charge, instead of a fixed labelled pair, reduces the components to 264,071, and the largest to 5,040.
  - Configurations at E = 2 able to reach both geometries then rise to 99.94%.
  - Within each support of k nonzero cells there are three regimes: E ≤ 1 isolated; 2 ≤ E ≤ k a single connected component of size 10·C(k, E) + 60·C(k, E − 2); E > k fixed in the prism family. This was checked on all 383 nonempty cases.
  - Letting cells advance their phase independently reduces the components to 2,945 (largest 5,160,960) and removes the phase invariant. That invariant belongs to the dynamical law, not to the substrate.

## Recompute

verify.py (the phase decomposition and the component-size count); records/instrument_library/omega_accessible_geometry_cb309.js and omega_covariant_accessibility_cb310.js (node, under a second each); omega_universal_graph_cb309.js is the shared graph module of the universal instrument.

## Prior art

Connected components of reversible rule systems and selection rules are standard. The results are specific to this model.

## Interpretation (within the Fibonacci Universe premise, F-02)

What can exist is far larger than what can become from a given state. Some barriers are set by conservation, others only by the narrowness of the permitted pathways, and widening the pathways frees the system without adding anything to it. This is interpretation, not a derived physical result.

AI can make mistakes. Verify important information.
