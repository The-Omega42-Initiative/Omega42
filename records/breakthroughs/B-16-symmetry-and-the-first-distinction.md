# B-16: Symmetry, the first distinction and hidden depth

**Status:** exact · **Records:** CB-311, CB-312, CB-313 · **Verified by:** ChatGPT (CB-311, CB-312); Claude reproduced the symmetry counts and the twin-class census and added the exhaustive hidden-depth census (CB-313)

## Statement

- **The symmetry obstruction** (CB-311).
  - A deterministic law that respects every symmetry of its state can only keep or enlarge the state's stabilizer: Stab(x) ⊆ Stab(F(x)).
  - K3,3 has 72 automorphisms and the triangular prism 12. Among the 70 cubic graphs on six cells, the only one fixed by all 72 symmetries of K3,3 is K3,3 itself.
  - So a perfectly symmetric bipartite state cannot be carried into a prism by any symmetry-respecting law, however much conserved charge is available.
- **The shared recurrence solver** (CB-311) computes exact cycle distributions through the twin quotient. It reproduces Claude's exhaustive censuses exactly: K2,3 with 35,299,487 cycles and longest 1,320, and the diamond with 23,331 cycles and longest 94,824. It reaches 564,859,072,962 states through a quotient of 1,062,882.
- **Hidden depth lets a distinction appear** (CB-312, CB-313).
  - Take six cells, all equal modulo 3, so perfectly symmetric to an observer at depth 1, and the fully symmetric rule "move from K3,3 to the cubic graph with the strictly highest score Σ_edges c(x_u)·c(x_w)", where c reads the cells' depth-2 values.
  - For each of the eight nonzero depth-1 values, 60,480 of the 531,441 depth-2 lifts (11.38%) carry the system into a prism. Lifts that are themselves fully symmetric never do.
  - **Exact characterization** (CB-313): the system differentiates exactly when the six hidden depth-2 values are pairwise distinct, with 60,480 = 9·8·7·6·5·4 and no exception in 4,251,528 lifts.
  - ChatGPT's independent rule (CB-312) sorts the cells by a charge-free tag and applies the conserved exchange of B-13. It acts on the same 60,480 all-distinct lifts and changes the geometry in 24,192 of them (40%), keeping T + Σ e exactly. Under both rules, distinctness in depth is the information that lets the first distinction appear.
  - The obstruction holds for the complete state, yet the depth-1 observer sees a perfectly symmetric world make its first distinction.
  - The share depends on the chosen rule. That such hidden differentiation exists does not.
  - A law compatible with reduction modulo 3 cannot do this, because its projection stays symmetric (CB-311). The law must read the deeper values.

## Recompute

verify.py (the automorphism counts and the obstruction on symmetric lifts); records/instrument_library/claude_hidden_depth_cb313.c (gcc, about 2 seconds); omega_hidden_depth_cb312.js, omega_symmetry_recurrence_cb311.js and omega_universal_recurrence_cb311.js (node). The shared modules of the universal instrument now chain end to end: omega_universal_quotient_cb312.js finds the twin quotient of any graph (it agrees with an independent census of all 32,768 six-cell graphs), and omega_quotient_regression_cb312.js passes it to the recurrence solver, reproducing 2,819,533,709 cycles (longest 1,320) for K3,3 and failing closed beyond three classes.

## Prior art

The stabilizer inclusion for equivariant maps, and symmetry breaking through hidden variables, are classical. The application to the native depth tower is specific to this programme.

## Interpretation (within the Fibonacci Universe premise, F-02)

A first distinction need not be introduced from outside. It can be the revelation, through a limited aperture, of differences already present at greater depth. This is interpretation, not a derived physical result.

AI can make mistakes. Verify important information.
