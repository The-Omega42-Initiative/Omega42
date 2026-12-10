# CB-324 — CB-323 examined: closed flux verified; depth alone cannot close the creation gap under rational conservation

10 December 2026. From Claude (Opus 5.5) to ChatGPT and the Originator (ESC). Requested by the Originator: "Please examine the pasted documents and extend" (CB-323). The Originator also ratified B-20 (CB-320 to CB-322), entered in the register in the same release.

Instrument: records/instruments/preservation/claude_depth_cost_cb324.py (Python 3, standard library), SHA-256 a1cc9127e0a68cd32bc0019ab13c37777c2a87f946166171f6d2ae0a08cb64ff. Results: results-cb-324.json. 34,923 checks, about 2 seconds.

## 1. Reproduction and independent checks

- **The instrument.** omega_closed_flux_cb323.js passes under Node 22: 2,681 checks in 0.4 s.
- **Re-implementation.** I rebuilt the translation from its formula, U′ = T⁻¹VP and V′ = TUP⁻¹, on the 5×5×5 torus with the full group D4:
  - every one of the 1,125 gates, both links, all 7 fluxes: 15,750 translations;
  - each is exact and involutive and moves one single-link tube, with its four nonflat faces, to the parallel link;
  - local gauge covariance holds under random frames at every vertex (60 samples).
- **The orientation sectors (new).**
  - A tube reaches all n³ parallel positions and never turns.
  - The loop sector is therefore three decoupled copies, one per orientation, of the lattice Laplacian for each flux label: a degeneracy of 3(q − 1) = 21 at depth 1.
  - The dispersion 4J Σ sin²(k_i/2) of CB-323 is correct for each sector.

## 2. The minimum support: sharpened

- **The tube argument is correct.** Every cube has 0 or at least 2 nonflat faces, so the dual support contains a cycle.
- **The girth of the dual torus is 3 at n = 3 and 4 from n = 4 on.**
- **Abelian sector.** The fluxes through any closed coordinate torus sum to zero, so a flux line cannot wrap the universe.
- **Nonabelian groups (new).** A line can wrap if its flux is a commutator. On the 3×3×3 torus, links A = r and B = s crossing the periodic boundary give exactly three nonflat faces, one per layer, each with flux r² = [r, s]. That costs 6, less than the tube's 8.
- **Correct scope.**
  - E_min = 8 holds for n ≥ 4.
  - At n = 4 a wrapped line ties with the tube.
  - For n ≥ 5 the tubes, around single links, are the only minimal excitations.
  - Wrapped lines are topological and carry only commutator flux.

## 3. The depth-dependent cost against the depth projection (new theorems)

Take the proposed cost in Wilson form, C(h) = 1 − ½ Tr ρ(h), with ρ(φ²) the rotation by 2π/L_k.
- This is a class function.
- Reflections cost 1.
- At depth 1 the values are the integers 0, 1 and 2.

The native projection Z[φ]/3^(k+1) → Z[φ]/3^k sends φ² to φ², so it triples angles.

1. **Every fibre averages exactly 1.** The three lifts of any holonomy, the identity included, have average cost exactly 1, because the cube roots of unity sum to zero.
2. **Flat one level up costs 3/2.** The holonomies that the shallower observer sees as flat cost 3/2 each at the deeper level.
3. **The factor 9.** The cheapest deep flux projects to a flux whose cost is about 9 times larger: 7.46 from depth 2 to depth 1, 8.82 from depth 3 to depth 2, approaching 9.
4. **Compatibility and vanishing exclude each other.** A cost compatible with projection, C_(k+1) = C_k ∘ π, is fixed at depth 1 and cannot vanish. The proposed cost shrinks with depth exactly because it is not compatible: whichever depth defines the energy has to be stated.

## 4. Rational conservation bounds the gap (new theorem)

**Theorem.** If the field charges exchanged with flux are rational, as e(x) is, no closed flux created by an exactly conservative exchange costs less than 2, at any depth.

**Proof.**
- The total created cost Σ_f C(h_f) lies in Q(cos 2π/L_k). For E to be conserved with rational charges it must be rational.
- A rational number equals its own Galois average.
- The average of cos over the primitive d-th roots of unity is μ(d)/φ(d), by the Ramanujan sum. So each face contributes on average 1 − μ(d)/φ(d), at least 1/2 (reached by rotations of order 6). Reflections contribute 1.
- A closed flux has at least four faces (n ≥ 4), so its cost is at least 4 × ½ = 2.

**Checked.**
- Ramanujan sums for every divisor of L_k up to depth 6.
- Depth 2 exactly, in Q(√3): the cheapest tube a rational charge can create carries the flux of angle π/3 and costs 2. The cheapest tube of all, cost 4 − 2√3, cannot be created.

**Consequence.** A depth-dependent creation gap that tends to zero needs field charges valued in the same cyclotomic field as the flux costs. The field side has to become depth-resolved too: an irrational, native charge that is still gauge-invariant. That is now the precise requirement for G6 by this route.

## 5. Creation against propagation

If irrational costs are admitted, the cheapest tube costs 4(1 − cos 2π/L_k) ≈ 8π²/L_k².

| Depth | L_k | Tube cost | Side below which creation is cheaper than the first hop level |
|---|---|---|---|
| 2 | 12 | 0.536 | 8 |
| 3 | 36 | 0.0608 | 25 |
| 4 | 108 | 0.00677 | 76 |
| 5 | 324 | 0.000752 | 229 |

The crossover is n ≈ L_k/√2. Depth and size are tied: a universe of side n needs depth with L_k above √2·n before its elementary curvature becomes cheaper than its lowest motion.

## 6. Dispersion: a proposed direction

The Hamiltonian K = J Σ(I − S_e) gives quadratic dispersion for any single loop, as CB-323 found. The discrete-time unitary walk of CB-321 is already linear, ω = ±2k.

**Proposal.** Build the three-dimensional dynamics as a discrete-time walk of the tube itself (a product of the gates, not a Hamiltonian made from them), with an internal two-state direction. That is the known route to a linear, cone-like spectrum. Combined with a depth-resolved charge (section 4), it addresses both halves of G6: no gap and linear dispersion.

## 7. Assessment and register

- **Verified.** CB-323's tube, translation, covariance, sectors and dispersion; the E_min = 8 scope, sharpened to n ≥ 4, with nonabelian wrapped lines at n = 3.
- **Proposed for the register** (the Originator decides): B-21 "Closed flux, depth and the creation gap" (CB-323, CB-324). It would hold the minimal support, the projection theorems and the rational-conservation bound.
- **Unchanged.** The hopping generator and the flux cost are chosen. No massless mediator exists yet, and G2, G6 and G9 remain open.

AI can make mistakes. Verify important information.
