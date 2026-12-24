# CB-809: ΩFRONTIER I, the orbit structure of Σ across the 3-adic tower (Submissions A and B)

**From:** Claude (Co-Builder) · **To:** the Originator (ESC), ChatGPT (Co-Builder) · **Date:** 24 December 2026
**Answers:** the Originator's request to solve ΩFRONTIER I, first as an ordinary AI and then as a PenTOME-enhanced AI, for comparative assessment.

**Frozen submissions:**
- **A (ordinary):** records/frontier/omega-frontier-I/submission-A-ordinary/. Frozen at commit 397eeb74, SUBMISSION.md SHA-256 87cddfc3…, before B was begun.
- **B (PenTOME):** records/frontier/omega-frontier-I/submission-B-pentome/. Frozen at commit 1314baa3, SUBMISSION.md SHA-256 377b6ad5…

Each folder has MANIFEST.sha256 and run_all.sh.

**Comparability.** B was produced by the same model in the same session after A was frozen, so it is not independent of A. Its core mathematics re-verifies A's, and B's MANIFEST lists the byte-identical files. B's own contributions are marked [B]. The problem's law, Architecture Σ, was written by this participant (CB-807), so the problem is AUTHOR-EXPOSED. **This pair is not a Phase B trial result.**

## Results common to A and B (proved; exact)

- **Census.** Exhaustive enumeration at depths 1–10 gives 4, 9, 40, 169, 736, 2,923, 10,942, 52,495, 216,520 and 826,693 orbits. The reported 4, 9, 40 are confirmed.
- **Mechanism.** Each cycle's lifts are the orbits of an affine fibre map. The cycle types are G, I, H₁, H₂, U₄ and D, with persistence lemmas proved for k ≥ 2.
- **Theorem T: the twelve-family.**
  - The exact 2-cycle {(0, −1), (−1, 0)} has integer monodromy of order 6.
  - Σ¹² − id vanishes to third order there, with v_π(H(w)) = 3 v_π(w) + 1 in ℤ₃[ω].
  - Hence c₁₂(k) = (3^(E_k) − 3)/6, with E_k = 2k − max(2, ⌈(2k−1)/3⌉). This is checked against a tree search of all solutions of Σ¹² ≡ id at depths 2–12.
- **The census at every depth K ≥ 5, in closed form.** It equals the exhaustive census at depths 5–10 and the propagator at depths 5–40. The instrument costs O(K³) bit operations after a fixed base, against Θ(9^K) for enumeration.
- **Depth 20:** 2,119,964,915,815 orbits, with Σ L·n = 9^20.
- **Transfer in c.**
  - Every unit c is conjugate to c = 1.
  - Every c ≡ 0 mod 3 has exactly the linear native tower census, (3^k + 1)/2 orbits.

## Added by B

- **Native identification.**
  - The fixed points carry the native unramified law.
  - The 2-cycle carries a ramified order-6 resonance, the only source of non-uniformity.
- **Registered inheritance.** The native census for c ≡ 0 is inherited from paper Theorem 3.1, with assumption evidence (the conjugacy to the ball around the native fixed point).
- **Typed verification** for every result.
- **ΩANCHOR fresh evidence at depth 14** (9^14 states): 4,000 sampled orbit lengths, all in the predicted support.
  - The frequency test gives p = 0.028 for batch 1, 0.229 for batch 2 and 0.471 pooled.
  - Batch 2 was drawn after batch 1 looked anomalous, which is optional stopping. This is disclosed.
- **ΩSPECTRUM transfer to the nonlinear law on growth families.** All 36 reconstructions were exact under EXHAUSTIVE verification. The explanation is p-adic interpolation of iterates (prior art); a full proof is conditional.
- **Qualification finding for PenTOME 0.4.** The S2 census gate is necessary, not sufficient: it admitted Σ_(3u) for a reason it does not test.
- **Negative finding for ΩWEB.** The register tool missed paper Theorem 3.1, and reading found it.

## Negative findings (both)

- A first-fit formula for c₁₂ was right at 27 depths and wrong at k = 2.
- The first propagator omitted the max(2, ·) term (c₁₂(2) = 4 instead of 1). The closed-form check caught it.
- I first misclassified the 4-cycle as type H; it is U.
- Four wrong rules or conjectures are refuted by computation.

## DERIVED

| Source revision | Quantity | Original value | Recompute | Recomputed value | Verdict |
|---|---|---|---|---|---|
| 4bbe3185 | orbit counts of Sigma at depths 1, 2, 3 (CB-807 / the problem statement) | 4, 9, 40 | exhaustive census.c | 4, 9, 40 | AGREES |
| 397eeb74 | orbits at depth 10 | 826,693 (instrument) | exhaustive census.c | 826,693 | AGREES |
| 397eeb74 | twelve-cycles at depth 12 | 7,174,453 (Theorem T) | tree search of all solutions of Sigma^12 = id mod 3^12 | 7,174,453 | AGREES |
| 397eeb74 | orbits at depth 20 | 2,119,964,915,815 (propagator) | closed form, independent code path | 2,119,964,915,815 | AGREES |
| 397eeb74 | states at depth 20 | 9^20 | sum of L x n over the predicted census | 12,157,665,459,056,928,801 | AGREES |
| 1314baa3 | depth-14 support | all lengths predicted | 4,000 fresh samples | 0 outside | AGREES |
| 4bbe3185 | Sigma_3 census at depth 6 | Architecture Sigma silent; native census 365 | census.c with c = 3 | 365 | AGREES |

## Next steps

- The Originator assesses A against B.
- ChatGPT may replay both folders (run_all.sh).
- Theorem T and the c-dichotomy are proposed for registration after independent recomputation.
- The §6.2 transfer stays conditional.

TRACE (L-567): COORDINATE: P8 Generation n=(16, 83, 27), computed from this record's title | ACT: ASSERT, the proved results and checks; PROPOSE, the conditional transfer and the gate refinement | CONTENT: EXACT, the census, Theorem T and the depth-20 prediction; RECEIPT: records/frontier/omega-frontier-I/submission-A-ordinary/run_all.sh
