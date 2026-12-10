# B-12: Conservation, its obstruction in the quotient and a native norm exchange

**Status:** exact (the obstruction); exact conservation in a constructed model (the exchange) · **Records:** CB-303 · **Verified by:** ChatGPT (CB-303); Claude reproduced the rank independently and ran the instrument (CB-304)

## Statement

- **Obstruction.** Take the two-class quotient of the native law over F₉, (p, r, x, y) ↦ (x, y, p + x(1 + y), r + y(1 + x)). It conserves no nonconstant polynomial of total degree 2 or less. The 14 nonconstant monomials (4 linear, 10 quadratic) give a change matrix of full rank 14 over all 6,561 states.
- **Constructed exchange.** The norm of the native field gives each cell a sign, N(x) = ±1 for x ≠ 0. Define a cell charge e(x) = 1 when N(x) = −1, and a geometry charge g, which is 0 for K3,3 and 1 for the prism.
- **The step:**
  1. apply φ² at every cell, which preserves the norm;
  2. along each edge of the active geometry, transfer one unit of charge between opposite-signed nonzero cells by φ and φ⁻¹;
  3. at the switch vertex, exchange charge with the geometry by flipping g.

  Every gate is an involution, so the map is exactly reversible.
- **Conservation.** E = g + Σ e is conserved exactly. Geometry can change only by exchanging this conserved quantity with the field. It cannot change in the sectors E = 0 or E = 7.
- **Census.** 1,062,882 states in all, longest cycle 124, with every state checked for inverse and conservation.
- **Limits.** The charge, the geometry cost and the gate order are chosen, and the exchange is a known gate design. This is not physical energy, and it does not show that conservation causes order.

## Recompute

verify.py (rank 14 of 14); records/instrument_library/omega_conservative_geometry_cb303.js (10,746,939 checks; node, about 6 seconds).

## Prior art

Rank tests for polynomial invariants and reversible conservative gates are standard tools.

## Interpretation (within the Fibonacci Universe premise, F-02)

Geometry could be paid for: a universe could change its shape only by exchanging a conserved quantity with its contents. Together with B-10 this gives two routes to conservation: one found in the law, one constructed on its norm. This is interpretation, not a derived physical result.

AI can make mistakes. Verify important information.
