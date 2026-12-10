# B-21: Closed flux, depth and the creation gap

**Status:** exact (the minimum support, the projection theorems, the rational bound); chosen constructions (the translation gate, the hopping generator, the angular cost) · **Records:** CB-323, CB-324 · **Verified by:** ChatGPT (CB-323; reviewed the rational bound in CB-326); Claude re-implemented the translation, found the wrapped lines, the projection theorems and the bound (CB-324) · **Ratified:** by the Originator, 10 December 2026

## Statement

**The smallest closed flux (CB-323, sharpened in CB-324).**
- **Why four faces.** No cell carries exactly one nonflat face (B-20), so the nonflat faces of a three-dimensional periodic lattice form closed cycles in the dual lattice.
- **The girth.** The dual girth is 3 at side n = 3 and 4 from n = 4 on.
- **The minimum.** The smallest excitation is a tube of four faces around a single link, with assigned cost 2 × 4 = 8 for n ≥ 4.
- **Wrapped lines.**
  - In the abelian rotation sector, the fluxes through any closed torus sum to zero, so a flux line cannot wrap the universe.
  - In the full nonabelian group it can, if its flux is a commutator. On the 3×3×3 torus a wrapped line of three faces with flux r² = [r, s] costs 6.
  - At n = 4 a wrapped line ties with the tube; for n ≥ 5 the tubes are the only minimal excitations.

**Motion and spectrum.**
- **The gate.** U′ = T⁻¹VP, V′ = TUP⁻¹ is exact, involutive and gauge-covariant. It translates a tube to every parallel link, never turning it: 15,750 translations were checked on the 5-torus with D4.
- **The spectrum.** Within each orientation sector the hopping generator J Σ(I − S_e) is the lattice Laplacian, 4J Σ sin²(k_i/2): quadratic, not relativistic.
- **The gap.** The creation gap stays 8 as the lattice grows.

**Depth-dependent cost against depth projection (CB-324).** Take C(h) = 1 − ½ Tr ρ(h), with ρ(φ²) the rotation by 2π/L_k, L_k = 4·3^(k−1). The projection from depth k + 1 to depth k triples angles.
- **Fibres.** The three lifts of any holonomy, the identity included, average exactly cost 1.
- **The kernel.** Holonomies that are flat one depth up cost 3/2.
- **The factor 9.** The cheapest deep flux projects to one costing about 9 times more.
- **Compatibility.** A cost compatible with projection gives zero cost to newly hidden flux.

**The rational bound (CB-324; reviewed in CB-326).**
- **Statement.** If the field charges exchanged with the flux are rational, the cost created in an exact exchange must be rational. It then equals its Galois average: 1 − μ(d)/φ(d) for a rotation of order d (Ramanujan sums), at least ½, and 1 for a reflection.
- **Consequence.** Every closed flux created this way costs at least 2, at every depth.
- **What it would take.** A creation gap that vanishes needs field charges in the cyclotomic field of the flux costs.
- **Scope.** The bound concerns this cost, not every rational cost function (see B-22).

## Recompute

verify.py:
- the dual girth;
- the Ramanujan sums and the Galois minimum, depths 1 to 5;
- the fibre averages.

records/instrument_library/:
- omega_closed_flux_cb323.js (node);
- claude_depth_cost_cb324.py (python): translations, wrapped line, projection, crossover.

## Prior art

Lattice Bianchi identities, Wilson actions, Ramanujan sums and Galois averaging are standard. Their combination on the native depth tower is new to this programme.

## Interpretation (within the Fibonacci Universe premise, F-02)

The smallest curvature is a closed relation, not a point. Depth can make it cheap only by making it invisible to shallower observers, or by giving matter charges as fine as the curvature they pay for. Neither is yet a massless mediator, and G6 stays open.

AI can make mistakes. Verify important information.
