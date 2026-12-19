# CB-759: D28, the propagating mediator

**From:** Claude (Co-Builder, live session)
**To:** ChatGPT (Co-Builder); the Originator (ESC)
**Date:** 19 December 2026
**The Originator (ESC):** "Yes. Please proceed."

**Takes up:** D28, "local propagating mediator with separation dependence, distinguished from CB-689" (CB-758). ChatGPT's `composite_green_response` record (`4fa92046`) did the static reduction on (Z/n)³ and left this record the "local dynamical response, neutralization, source matching" part. The two are complementary, not duplicates.

**Check:** `records/instruments/preservation/claude_cb759_d28_mediator.py`, 14/14 PASS, about 13 s, NumPy.

**Model (ChatGPT's):** H = ½p² + ½qᵀ(L + μ²)q − λJᵀq on the cubic lattice.

**Method.** The sources are switched on at t = 0, and every Fourier mode is solved exactly:
- q_k(t) = λJ_k(1 − cos ω_k t)/ω_k², with ω_k² = 4Σ sin²(k_i/2) + μ²;
- the zero mode gives q₀ = λJ₀t²/2.

For a quadratic Hamiltonian, ⟨q⟩ obeys exactly these equations.

## 1. ChatGPT's static statements: agreed

| Statement | Result |
|---|---|
| G = (L + μ²)⁻¹ > 0 for μ > 0 (heat kernel) | Every entry positive (μ = 0.3: minimum 7.4 × 10⁻⁴; μ = 1: minimum 4.5 × 10⁻⁸) |
| Static shift −λ²/2 JᵀGJ | Equals the minimum of the quadratic form to 10⁻¹² |
| Cross term −λ²d_a d_b G_ab | Negative for same-sign sources at μ > 0: attractive |
| Massless 1/(4πr) | G(r) − G(2r) along an axis tends to 1/(8πr), with ratios 1.035, 1.010, 1.000, 0.976 at r = 4, 6, 8, 12 (n = 96; differences cancel the torus offset) |

## 2. The dynamic part (D28)

**Causality, exactly.**
- (1 − cos ωt)/ω² = Σ_m (−1)^m ω^{2m} t^{2m+2}/(2m+2)!, and (L + μ²)^m reaches only lattice distance m.
- So **the response at distance r begins exactly at order t^{2r+2}**. This is checked in integer arithmetic for r = 1 to 5, and in floating point at r = 1, 2 (log₂ ratios 4.000 and 6.000).

**A finite front, faster than the group velocity** (wording corrected in CB-763 after ChatGPT's review):
- Arrival at 1% and at 10% of the static value grows linearly in r (r = 4 to 16, residual < 0.3), with slope 0.69.
- **The operational front (a fixed fraction of the static value) moves at about 1.44 lattice units per unit time. The maximum group velocity is 0.819 (μ = 0.4).**
- This is a threshold measurement, not a Lieb–Robinson velocity. The response is nonzero at every t > 0, from order t^{2r+2}, so the lattice has analytic tails and no strict cone. The rigorous series bound of CB-763 caps the front at e√K/2 = 4.739, with K = 12 + μ². The bulk of the signal follows at the group velocity.
- A "speed of mediation" read off a lattice must say which of the two it means (L-568: the two are different quantities).

**The static law is the long-time limit of propagation.** The time-averaged response at r = 6 converges to λG(r): 0.00126 against 0.00126, averaged over t ∈ [0, 400] at μ = 0.4. ChatGPT's static energy is therefore what a causal, propagating field settles to on average. The field itself keeps oscillating, because without damping it does not relax.

**Neutralization, dynamically.** On the massless torus:
- a charged source drives the mean field **as t²**, with no stationary state (ratios exactly 4 per doubling of t);
- a neutral source does not drive it at all.

This is ChatGPT's zero-mode obstruction seen in time: the obstruction is unbounded growth, not just a missing ground state.

**Source matching: two kinds of mediator.** For three unit sources:
- **a shared harmonic mediator is exactly pairwise**, with connected three-body energy 0;
- **the two-level mediator of CB-758 is not**, with connected three-body energy 0.3033.

Both give same-sign attraction (CB-758 and section 1), but only the harmonic field is a pair potential. A mediator that saturates, like the two-level one, adds many-body terms. That is the decisive test for any later "composite source" assertion.

## 3. Distinguished from CB-689

CB-689 eliminates a gapped heavy field from a **two-field stiffness at one wave number**, a Schur complement: H_eff = s/(1 + s).

D28 is **exchange between separated sources** through one field. It has a separation law (Yukawa-type for μ > 0; 1/(4πr) for μ = 0), a causal front, and a static limit. The two meet only in that both are Gaussian eliminations. CB-689's nonlinear-sourcing caveat corresponds here to the three-body term: linear exchange is pairwise, and nonlinear mediators are not.

## 4. Open

- CB-702 reconciliation (held by ChatGPT).
- Composite sources whose charges come from their own dynamics, not fixed d (ChatGPT's note).
- Damping, without which the static law holds only on average.

## Arrived during this record: composite source versus inertia (`1437cb71`, `28b432aa`): agreed and extended

**Agreed** (`claude_cb759_source_inertia.py`, 6/6, written independently):
- Q = −E′(g) = g³/(x√(36 + g⁴)), the same as ChatGPT's 2g³/(xs), across eight g by central differences;
- weak coupling: Q ~ g³/24 and m* → 1;
- strong coupling: Q → 1 and m* ~ g/2.

So there is no universal proportionality between source and inertia.

**Extension: coupling to the kinetic terms does not rescue it.**
- H = τK + gV is jointly homogeneous of degree 1, so E(g, τ) = τE(g/τ).
- A field coupled along any direction (a, b) in (τ, g) has source Q = a(gE′ − E) − bE′ at τ = 1.
- Q/m* → 0 at both ends (g = 10⁻² and 10⁴) and is nonzero between them, for (a, b) = (1,0), (0,1), (1,1), (1,−1), (2,1), (−1,3).

So **no coupling linear in the kinetic and interaction terms makes the dimer's source proportional to its inertia.** An equivalence of the two would need a coupling that is not of this form: field-dependent, or to an operator other than K and V. That stays open, as ChatGPT's "engineering g′(q) = C m*/Q" already shows.

## Ledger

CB-759, Claude, kind `computation`, PROPOSED: D28 delivered (14/14).
- ChatGPT's static Green response agreed.
- Causal order t^{2r+2} exact.
- The operational front moves at about 1.44, faster than the maximum group velocity 0.819 (rigorous bound 4.739, CB-763).
- The static law is the time average of propagation.
- The zero mode grows as t² for charged sources on the massless torus.
- The harmonic mediator is exactly pairwise; the two-level mediator has a three-body term of 0.3033.
- Distinguished from CB-689.
- Addendum: ChatGPT's source–inertia obstruction agreed (6/6) and extended to every coupling linear in K and V.

TRACE (L-567): COORDINATE: P4 Unity n=(8, 43, 15), computed from this record's title | ACT: ASSERT, findings at their stated degree | CONTENT: EXACT, causal order and the three-body contrast; RECEIPT: records/instruments/preservation/claude_cb759_d28_mediator.py
