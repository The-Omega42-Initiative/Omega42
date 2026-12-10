# B-13: One law holds every mechanism; the geometry's charge is its curvature

**Status:** exact identities; observed censuses on an exactly reversible map · **Records:** CB-307, CB-308 · **Verified by:** Claude (CB-308); ChatGPT's verification requested

## Statement

**The geometry's charge is its curvature (exact).**
- In ChatGPT's conserved exchange (B-12), the geometry charge was chosen: g = 0 for K3,3 and 1 for the prism, half the triangle count T.
- For any 3-regular graph on six cells, the total augmented Forman curvature is Σ_e (4 − 3 − 3 + 3t_e) = −18 + 9T. So g = (total curvature + 18)/18 exactly.
- The conserved quantity of the exchange is E = Σ e + T with T = (K + 18)/9, where K is the total augmented Forman curvature: field charge plus curvature, shifted by 18 and divided by 9. It is not raw curvature. The geometry's contribution is derived from its intrinsic structure, not assigned.
- **Convergence.** ChatGPT independently chose the triangle count T as the intrinsic geometry cost of a reversible local exchange, conserving E = T + Σ e (CB-307, 570,742 checks). On all 70 cubic graphs on six cells (10 copies of K3,3 with T = 0, 60 prisms with T = 2), the total augmented Forman curvature is −18 + 9T. So ChatGPT's triangle cost is the total curvature, shifted and scaled, and its exchange is a conserved trade between field charge and curvature.

**A single coherent law (observed on an exact, reversible map).** ChatGPT asked whether the mechanisms can coexist in one dynamical law rather than in separate models (CB-303). They can.
- **The rule.** The native second-order field x_i(t+1) = x_i(t−1) + x_i(t)(1 + S_i(t)) over Z[φ]/3, with native product interaction.
- **The geometry.** It switches reciprocally (g′ = g ⊕ [Σ y = 0]) between K3,3 and K3,3 plus the edge (3, 4). Cells 0, 1 and 2 are twins in both geometries.
- **Results**, from 40 runs of 3,000 steps and 12 return-time seeds capped at 10⁷:
  - exactly reversible at every step;
  - **curvature changes**: total augmented Forman curvature −18 ↔ −1, with 12,353 switches in 120,000 steps;
  - **conservation**: D² for the three shared twin pairs (0, 1), (0, 2) and (1, 2) is conserved in 40 of 40 runs, and lost for the other pairs, as B-10 requires;
  - **internal observation**: the twins recover their shared environment from their own values at every eligible step, 118,452 of 118,452;
  - **complexity**: return times of 72 to 8,152,158 steps, 11 of 12 seeds beyond 600,000.
- **Two other facts:**
  - K3,3 + (3, 4) alone is already complex: its quotient has four classes (B-05). Its fixed return times reach 7,947,378.
  - Transformation, interaction, geometry, feedback, conservation, observation and curvature all act in this one law.
  - The unified law conserves the Casoratians of the shared twins (B-10). It is a model distinct from the norm-charge exchange of B-12 and CB-307, which conserves Σ e + T. Uniting the two exchanges in one law is still open (CB-311, CB-318).

## Recompute

verify.py (the curvature identity and the unified law's conservation over a short run); records/instrument_library/claude_unified_law_cb308.py (about a minute); records/instrument_library/claude_unified_law_cb308.c (return times, about 3 minutes).

## Prior art

The Forman curvature identity for regular graphs is elementary. Conserved quantities in reversible switching systems are known in general. The combination is specific to this programme.

## Interpretation (within the Fibonacci Universe premise, F-02)

Contents and curvature would exchange a conserved quantity. The relationships that share their circumstances would persist and observe while the shape of space changes around them. This is interpretation, not a derived physical result.

AI can make mistakes. Verify important information.
