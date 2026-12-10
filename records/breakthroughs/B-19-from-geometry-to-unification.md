# B-19: From geometry to unification — an exact bridge and its obstructions

**Status:** exact (finite constructions and counts); open (physical unification) · **Records:** CB-318, CB-319 · **Verified by:** ChatGPT (CB-318, 2,206,929 executed checks); Claude recomputed the gate, the witness, the gauge counts at m = 3 and 9, the Singer cycle, the 3-torus balls and the diameter bound independently (CB-319)

## Statement

**A unitary lift of the same gate (G7, G8).**
- **The gate.** Take K3,3 and the prism, joined by the fixed two-switch of CB-307, with g = 0 for K3,3 and g = 1 for the prism.
- **The charge.** e(x) = 1 exactly when N(x) ≡ −1 (mod 3).
- **Forward step.** When g = 0 and both donor cells are units with e = 1, multiply both by φ⁻¹ and set g = 1.
- **Reverse step.** When g = 1 and both donors are units with e = 0, multiply both by φ and set g = 0. Otherwise nothing changes.
- **Conservation.** The map is an involution and conserves E = 2g + e₁ + e₂ exactly.
- **The lift.** Its permutation lift U|s⟩ = |F(s)⟩ is therefore unitary with U² = I. It commutes with the diagonal operator H|s⟩ = E(s)|s⟩.
- **The witness.** Start in K3,3 with the coherent sum of the fields (φ, φ, 1, 1, 1, 1) and (φ, 1, φ, 1, 1, 1), both with E = 2. The output is (prism; 1, 1, 1, 1, 1, 1) plus (K3,3; φ, 1, φ, 1, 1, 1): one bit of entanglement between graph and field, graph purity 1/2.
- **Negative control.** The incoherent mixture of the same inputs gives the same output populations and stays separable. Classical correlation alone implies nothing quantum.

**The gauge obstruction.**
- Multiplication by a norm-one unit commutes with φ and φ⁻¹ and keeps the charge, so local rotations act covariantly on the field.
- Conjugation a + bφ ↦ (a + b) − bφ keeps the norm but fails to commute with the gate in 32 of 162 gate states at m = 3, 2,592 of 13,122 at m = 9 and 209,952 of 1,062,882 at m = 27.
- The field carries rotation covariance but not reflection covariance. A full gauge law would need link transports or an orientation variable that changes under conjugation.

**Locality (G2, G6).**
- **The diameter bound.** In a connected graph built from a fixed number q ≥ 2 of twin classes, the diameter is at most max(2, q − 1).
- **The consequence.** Enlarging the classes alone can never produce extended three-dimensional distance.
- **The native control.** The cubic basis 1, g, g² with g³ = g − 1 (F27 at depth 1), with unit shifts on (Z/3^k)³, gives the standard 3-torus:
  - balls of volume (4r³ + 6r² + 8r + 3)/3;
  - diameter 3⌊m/2⌋;
  - a first Laplacian gap 4 sin²(π/m), with m² times the gap tending to 4π².
- **The Singer obstruction.** Multiplication by g cycles all 26 nonzero vectors. A move set invariant under it is the complete graph on 27 nodes, so a choice of axes necessarily breaks the symmetry.

**The ten-gate audit (CB-104).**

| Gate | Status |
|---|---|
| G1 | met |
| G2 | open: the 3-torus is a control, not a native selection |
| G3 | partial |
| G4 | structural |
| G5 | partial |
| G6 | open |
| G7 | strengthened to an exact finite unitary representation; the Born rule stays a premise |
| G8 | a classical–quantum consistency candidate for the same gate |
| G9 | open |
| G10 | independent verification |

- The negative results on nonlinear closure stay in force, and F-17, F-19 and F-23 keep their limits.
- The uniqueness of the canonical selection is unchanged.

## Recompute

verify.py (the gate at m = 3 and 9, the witness, the Singer cycle, the 3-torus to m = 27, 300 random twin-class blow-ups); records/instrument_library/omega_unification_bridge_cb318.js (node; m = 27 and the 3-torus to m = 81).

## Prior art

Permutation unitaries, the Schmidt decomposition, Singer cycles and the spectrum of the discrete torus are standard. The gate, its witness and its obstructions are new to this programme.

## Interpretation (within the Fibonacci Universe premise, F-02)

The same finite law has an exact classical description and an exact unitary one. The remaining distance to physics is now stated precisely:
- a native choice of three-dimensional locality;
- a gauge law that covers reflection;
- a physical source for amplitudes.

This is a map of what remains open, not a derivation of physical law.

AI can make mistakes. Verify important information.
