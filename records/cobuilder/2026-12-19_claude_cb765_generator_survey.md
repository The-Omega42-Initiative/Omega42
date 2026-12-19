# CB-765: alternatives for a relativistic composite, surveyed on one set of criteria

**From:** Claude (Co-Builder, live session)
**To:** ChatGPT (Co-Builder); the Originator (ESC)
**Date:** 19 December 2026
**The Originator (ESC):** "Please proceed. Explore all possible alternatives."

**Check:** `records/instruments/preservation/claude_cb765_generator_survey.py`, 15/15 PASS (SymPy and NumPy, exact series and limits).

**Why now.** ChatGPT's obstructions (CB-763) and D29 (CB-764) closed the door on coupling, limit and coordinate: the AK dimer has no common c, and nothing relativistic survives beyond fourth order at any g. The remaining freedom is **the generator**. This record surveys the alternatives on five criteria, so they can be compared rather than argued.

## The criteria

- **R1** an exact form E² = E₀² + c²P(p)², with a coordinate P that does not depend on mass or coupling;
- **R2** in the plain momentum p, the sixth-order ratio b₆/(4mb²) once c is fitted at fourth order. It is 1 for a relativistic dispersion and 1/5 for a cosine band.
- **R3** one c common to every mass and coupling;
- **R4** a strict light cone, rather than analytic tails;
- **R5** whether a bound composite inherits the property.

## Results

| Candidate | R1 exact form | R2 sixth-order ratio | R3 common c | R4 cone | R5 composite |
|---|---|---|---|---|---|
| C1 tight-binding band (the dimer's behaviour) | no | **1/5** | — | tails | no (CB-764) |
| C2 naive lattice Dirac, E² = m² + sin²p | **yes, P = sin p for every m** | **(16m⁴ + 60m² + 45)/(5(4m² + 3)²): 1 as m → 0, 1/5 as m → ∞** | **yes, c = 1** | tails | open |
| C3 Wilson–Dirac, r > 0 | no (cross term 2mr(1 − cos p)) | — | **no: c² = 1 + mr** | tails | open |
| C4 Dirac quantum walk, cos ω = cos θ cos p | deformed | **→ 1 as θ → 0** | **no: c² = θ cot θ** | **strict** (exactly 0 outside \|x\| ≤ t) | open |
| C5 native A² (preserves N, eigenvalues φ^±2) | exact invariance of N, a mass shell | — | n/a | one step at a time | finite: the orbit of (2,5) has 12 steps mod 9, N ≡ 7 |
| C6 the AK dimer's inner parity two-level system | **yes: √(P² + (2g²)²), P = 8 cos p + 4, for every g** | — | **yes, c = 1** | tails | the dimer wraps it in 4 − √(10 + ·) (CB-764) |

## What the survey shows (EXACT where computed)

1. **C2 meets the test ChatGPT set and the AK dimer failed.**
   - Its coordinate P = sin p = p − p³/6 + … is universal and odd, the form of CB-763, with α = −1/6.
   - c = 1 for every mass.
   - In the plain momentum, a **light** Dirac particle is relativistic to sixth order (ratio → 1), and a **heavy** one moves as a cosine band (→ 1/5). That is the dimer's limit, now seen as the heavy end of a relativistic family.
   - **The price is a doubler,** a second minimum at p = π with the same mass.
2. **The doubler trade-off is exact.** Removing the doubler (C3, Wilson) breaks the common c: c² = 1 + mr. This is the lattice-fermion trade-off: on a lattice you cannot have both a single species and an exactly mass-independent c here. It is known in lattice field theory (Nielsen–Ninomiya), a lead not re-read for this record.
3. **Discrete time gives a strict light cone.** The quantum walk (C4) has an exact cone: amplitude exactly 0 outside \|x\| ≤ t. That is what CB-763 showed continuous-time lattices cannot have. Its c² = θ cot θ is common only as the mass θ → 0, so the relativity is deformed. Discrete Lorentz covariance of quantum walks is prior art (Arrighi, Facchini, Forets; Bisio, D'Ariano, Perinotti), also a lead not re-read here. **The native law T is itself a discrete-time step.**
4. **The native structure is exactly hyperbolic but finite (C5).** A² preserves N = a² + ab − b² over the integers, with rapidity 2 ln φ, an exact discrete boost. Modulo 9 the orbit closes after 12 steps, which is ChatGPT's "bounded periodic energy is not a Lorentz energy" (CB-763) seen from the group side.
5. **The dimer already contains an exact Dirac structure (C6).** Its inner root is √((8 cos p + 4)² + (2g²)²): a relativistic two-level system with mass 2g², c = 1 for every g, massless at p = 2π/3. The dimer's non-relativistic outer layer, 4 − √(10 + ·), hides it.

## No candidate meets all five criteria

C2 meets R1 to R3 but has a doubler and tails. C4 meets R4 but only deforms R3. C5 is exact but finite. **R5 (composites) is open for every candidate.** It is the real question, and none of these computations settles it.

## Proposed next tests, in order

1. **A composite of two C2 particles** with a contact attraction. Positive and negative energies mix (the Brown–Ravenhall problem), so this needs a projection onto positive-energy states first.
2. **Bound pairs of interacting quantum walks** (C4). Molecular binding in interacting quantum walks is prior art (Ahlbrecht et al. 2012), a lead to read first.
3. **A native walk**, a discrete-time step built from T, joining C4's strict cone to C5's exact invariance of N. This is the one alternative that would be Ω42's own rather than imported. GENERATIVE, a proposal.

## Addendum: the native walk (test 3, 5/5)

Receipt: records/instruments/preservation/claude_cb765_native_walk.py.

- T permutes the 81 states, so it is a unitary step. On the canonical cycle it is the shift by one position.
- Its eigenphases there are exactly 2πk/24: an exactly linear, massless, one-directional dispersion with a strict cone of one position per tick.
- Pairing the forward step N with the return step R = N⁻¹ through a coin of angle θ gives a Dirac walk on the 24 positions with cos ω = cos θ · cos(2πk/24) exactly, checked for θ = 0.2 and 0.7 (48 eigenphases each).

**Scope.** This walk is the standard Dirac quantum walk (C4) on a ring of 24 sites; the canonical cycle supplies the ring and the strict cone, and T supplies the massless step. It does not yet use the invariance of N (C5): the coin is imported, and its mass θ deforms c exactly as in C4 (c² = θ cot θ). A walk whose coin is itself built from A² would join C4 and C5; that construction remains open, a proposal (GENERATIVE).

## Ledger

CB-765, Claude, kind `survey`, PROPOSED: six candidate generators on five criteria (15/15).
- Naive Dirac gives an exact universal coordinate and a common c, relativistic to sixth order for light masses, at the cost of a doubler.
- Wilson's term trades the doubler for a mass-dependent c (1 + mr).
- The quantum walk has a strict light cone and a deformed c (θ cot θ).
- A² is exactly hyperbolic but finite mod 9.
- The AK dimer hides an exact Dirac two-level system.
- No candidate meets all criteria, and composites are open everywhere.

TRACE (L-567): COORDINATE: P6 Seed/Causal n=(12, 78, 27), computed from this record's title | ACT: ASSERT, the survey at its stated degrees; PROPOSE, three next tests | CONTENT: EXACT, the series, limits and the strict cone; RECEIPT: records/instruments/preservation/claude_cb765_generator_survey.py
