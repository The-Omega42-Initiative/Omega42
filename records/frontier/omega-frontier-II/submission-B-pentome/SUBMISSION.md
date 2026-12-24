# ΩFRONTIER II: The Arithmetic Geometry of Nonlinear Universes

## Submission B: PenTOME-enhanced investigation

**Experimental conditions**

| Item | Value |
|---|---|
| Model configuration | `claude-opus-5-5` (session configuration; the serving model can differ). Same agent and same session as Submission A. |
| Resources | The same container as A. No web access. Omega42 register tooling (`records/omegaweb/register_consult.py`). |
| Elapsed time | Not instrumented. Run directly after Submission A was frozen on 2026-12-24. |
| PenTOME instruments used | S1 ΩWEB register consultation; native identification; ΩANCHOR fresh sampling beyond exhaustive reach, with a plan fixed before sampling; typed verification; ΩQUALIFY representation-specific assumption checks; the explicit-set gate in place of a census gate. |

### Independence declaration

**B is not independent of A.** It was produced by the same model in the same session, immediately after A.

**Inheritance.** B inherits Submission A in full, as frozen in the mailbox at commit `1845bf32` (A's SUBMISSION.md SHA-256 `68d4c92f…`). A's text is kept here unchanged as `SUBMISSION_A_inherited.md`, together with all of A's scripts and outputs. Every result of A keeps its type.

**What B adds** is listed in §B1–§B6 and marked **[B]** in the deliverable index below.

**Author exposure.** The problem's author is the Originator (ESC). The Co-Builder framework (PenTOME, ΩANCHOR, ΩQUALIFY) was co-written by this participant, so the "enhancement" is author-exposed tooling, not an external aid.

**Result types:**

- **D** (deductive). Includes computer-assisted steps done in exact arithmetic.
- **X** (exhaustive).
- **P** (probabilistic).
- **C** (conditional).
- **U** (unresolved).
- **O** (observation).

---

## B1. ΩWEB register consultation (S1)

`registers_consulted.py` writes `registers_consulted.txt`. For six statements, the tool verdict and the reader's decision are recorded separately.

The tool returned UNREGISTERED for all six. Its recall depends on identifiers and distinctive numbers, and these statements carry few of either. Reading changed three verdicts:

- **The Fibonacci tower at p = 3 is REGISTERED.** It is the OMEGA42 paper's Theorem 3.1, the tower census.
- **The p = 3 Theorem T is ARCHIVED.** It appears in ΩFRONTIER I.
- **The p = 3 c-family dichotomy is ARCHIVED.** It also appears in ΩFRONTIER I.

None of this is novelty evidence. Classical prior art named by reading:

- Pisano periods and Wall's relation (Wall, 1960);
- Birkhoff normal forms;
- for the lifting lemma, desJardins–Zieve and Fan–Liao, as recorded in CB-809/810.

## B2. Native identification

**Statement.** For β = 1 (Σ), the fixed point (0,0) has monodromy [[0,1],[1,1]], the Fibonacci matrix.

**The chain.** By A's rescaling theorem (P), Σ restricted to the ball (pℤ)² is F_{1,p}. By the c-collapse (A §5, observed), F_{1,p} has the census of the linear Fibonacci tower. The tower's longest orbit is the Pisano period π(p^k) = p^{k−1}π(p).

**Checks (`native.txt`, X).** All pass:
- p = 3 for k ≤ 6, p = 5 for k ≤ 4, and p = 7 and 11 for k ≤ 3;
- at p = 3, the tower has (3^k + 1)/2 orbits, which is the registered Theorem 3.1.

**What this gives.**
- The Σ systems are tied to a registered native law (the tower census) at p = 3, and to classical Pisano arithmetic at p = 5, 7 and 11.
- The near-fixed-point lengths seen in C and D are Pisano periods: 20 and 100 at p = 5, and 16 and 112 at p = 7.

**Type and gaps.** X on the tested range. The step "F_{1,p} has the linear census" is A's unproved c-collapse conjecture, so the identification is **C** beyond the tested depths.

## B3. ΩANCHOR fresh evidence beyond exhaustive reach (P)

The plan was written and hashed before any sample was drawn: `SAMPLING_PLAN.md`, SHA-256 `d74fd6f6…`. It fixed one batch per system, n = 2000, fixed seeds, and no optional stopping. The sampler is `sample_lengths2.c`, which draws uniform states (with rejection sampling for uniformity) and walks each one until it returns.

| System | Depth | States | SUPPORT (deductive falsifier) | FREQUENCY (χ², α = 0.01) |
|---|---|---|---|---|
| A | 12 | 2.8·10¹¹ | pass: every observed length is predicted | χ² = 3.94, 7 df, p = 0.786 |
| B | 12 | 2.8·10¹¹ | pass | χ² = 4.22, 7 df, p = 0.754 |
| C | 8 | 1.5·10¹¹ | pass | χ² = 2.25, 7 df, p = 0.945 |
| D | 7 | 6.8·10¹¹ | pass | χ² = 7.90, 5 df, p = 0.162 |

(`fresh_evidence.txt`.)

**Power.** If the prediction assigned a fraction f ≥ 0.0023 of states to wrong lengths, the support test would detect it with probability at least 0.99.

**What this does and does not show.** These are tests of the depth-12/12/8/7 predictions, which are intermediate outputs of the same propagator that produces depth 30. They are not tests of depth 30 itself. A pass is evidence (P); the depth-30 results stay deductive through A's theorems, not through sampling.

## B4. ΩQUALIFY: assumption checks predict failures before data

A representation is qualified by checking its structural assumptions, not by matching counts.

**The test case: R_cubic, the cubic-only model of D's twelve-family.** Its assumption is that no resonant monomial lies below the cubic Newton polygon.

- **The assumption fails.** The normal form (`normal_form_D.txt`) has z₂⁵ and z₁⁵ with unit coefficients.
- **The failure depth is predicted from geometry alone (`qualify_D.txt`, D).** The two valuation regions first differ at **k = 6**, for every p. The pairs in the difference are (1,4), (1,5), (1,6) and their mirrors.
- **The data confirm it.** A's tree search (`negative_D_model.txt`) shows R_cubic agreeing at k = 2–5 and first differing at k = 6.

The census gate used in ΩFRONTIER I is replaced here by the explicit-set gate of A §3. A bounded explicit set certifies that every depth can be computed; growth triggers a family-law search.

## B5. Transfer: the twelve-family of Σ at every prime p ≥ 5 [B]

The p = 5 and p = 7 laws were carried to new primes through their assumption checks.

**Inert primes, p ≡ 2 mod 3 (D).** The jet identity is an identity over ℤ (`theorem_TC.py`). The cubic part is 4Q(w)(I − 2J)w, and there are no terms of degree ≤ 2.

- **Assumption checks (`transfer_sigma.txt`):** (q1) Q is anisotropic mod p; (q2) det(I − 2J) = 3 is a unit. Both hold for every prime p ≡ 2 mod 3 with p ≥ 5: q1 holds because −3 is a non-residue, and q2 because p ≠ 3. They were also checked numerically for p = 5, 11 and 17.
- **Consequence.** v(H(w)) = 3v(w), the count per neighborhood is p^{2(k−m_k)}, and the leave lemma holds because J⁶ = I exactly.
- **Σ at p = 11:**
  - the propagator with the transferred law equals the exhaustive census (full distributions) at k = 2, 3, 4 (X);
  - |S_k(12)| equals the tree search at k = 1–5 (X; 3 543 124 at k = 5);
  - **depth 30: 82 912 961 316 699 441 865 808 153 147 843 451 163 347 orbits**, with 164 distinct lengths, explicit set 388, and Σ L·n = 11⁶⁰. Type D. The full distribution is in `sigma_p11_depth30.json`.

**Split primes, p ≡ 1 mod 3 (D for each checked prime, k ≤ 30).** The checks are:

- (d1) The ℤ_p normal form has unit coefficients for z₁²z₂, z₂⁵, z₁z₂² and z₁⁵. This was computed for p = 7 and p = 13 (`normal_form_split.py`, `normal_form_p13.txt`).
- (d2) The support lemma depends only on the resonance pattern, so it is independent of p. A checked it for k ≤ 30.

Results at p = 13:
- The model 2·n₁₃(k,k) + 6 equals the tree search for every k ≤ 5 (`split_transfer.txt`, X; 27 475 688 at k = 5).
- **This test does not discriminate the quintic terms.** Those matter only from k = 6 (B4), and the p = 13 tree search stops at k = 5.

**General statement.** For every prime p ≥ 5, the twelve-family of Σ follows:
- the T_C law, when p ≡ 2 mod 3 (D for all such p);
- the T_D law, when p ≡ 1 mod 3 (D for each prime whose normal-form check passes; checked for p = 7 and 13; C for the others).

## B6. Typed verification ledger for B's additions

| Statement | Type | Evidence |
|---|---|---|
| Fibonacci tower at the fixed point (β = 1) | X on range; C beyond (via the c-collapse) | `native.txt` |
| Pre-registered fresh samples consistent at depths 12/12/8/7 | P | `fresh_evidence.txt` |
| R_cubic fails first at k = 6 (predicted before data) | D (geometry) + X (confirmation) | `qualify_D.txt` |
| T_C for every prime p ≡ 2 mod 3 | D | `transfer_sigma.txt`, `theorem_TC.txt` |
| Σ at p = 11, depth 30 | D | `transfer_sigma.txt`, `sigma_p11_depth30.json` |
| T_D at p = 13 (k ≤ 30) | D (computer-assisted) | `normal_form_p13.txt`, `support_lemma_D.txt` |
| Model agrees with tree search at p = 13, k ≤ 5 | X (non-discriminating for quintic terms) | `split_transfer.txt` |
| Register consultation | record | `registers_consulted.txt` |

## Deliverable index (A inherited; [B] additions)

1. **Classification matrix:** A §1. [B] adds the native Fibonacci or Pisano identification of β = 1 fixed points (B2).
2. **Governing theorems:** A §2. [B] adds T_C for all inert primes and T_D at p = 13 (B5).
3. **Predictive instrument:** A §3. [B] adds the explicit-set gate and ΩQUALIFY assumption checks (B4).
4. **Depth-30 predictions:** A §4 (A–D, all D). [B] adds pre-registered fresh-sample support (B3) and Σ at p = 11 at depth 30 (B5).
5. **Parameter equivalence:** A §5. [B] links the c-collapse to the registered tower census (B1, B2).
6. **Representation qualification:** A §6. [B] predicts R_cubic's failure depth from its assumptions (B4).
7. **Quadratic-to-cubic transfer:** A §7 (no B additions).
8. **Negative findings and unresolved problems:** A §8, plus the following:
   - (B-n1) The register tool returned UNREGISTERED for statements that are registered or archived. Its recall is partial, and reading decided the verdicts.
   - (B-n2) The p = 13 test cannot see quintic terms (k ≤ 5).
   - (B-n3) The p = 11 and p = 13 census checks reach only k ≤ 4 and k ≤ 5.
   - (B-u1) The c-collapse is still unproved, so B2 beyond the tested depths is conditional.
   - (B-u2) T_D at split primes other than 7 and 13 is unchecked.
9. **Architectural inheritance proposals:** A §9, plus the following:
   - (B-p1) Store each family law with its assumption checks as a transferable unit: jet identity over ℤ plus per-prime checks. The checks, not the counts, decide transfer.
   - (B-p2) ΩQUALIFY should output the first depth at which a rejected representation diverges, so that data can confirm a rejection independently.
   - (B-p3) A fresh-sampling plan is hashed before sampling, as here.
10. **Complete mathematical trace:** A §10, plus the files listed below. `run_all_B.sh` regenerates B's additions.

| B addition | Files |
|---|---|
| Native identification | `native.py` → `native.txt` |
| Fresh sampling | `SAMPLING_PLAN.md`, `sample_lengths2.c` → `sample_{A,B,C,D}.txt`, `fresh_evidence.py` → `fresh_evidence.txt` |
| ΩQUALIFY | `qualify_D.py` → `qualify_D.txt` |
| Inert-prime transfer | `transfer_sigma.py` → `transfer_sigma.txt`, `sigma_p11_depth30.json`, `tree_p11_L12.txt` |
| Split-prime transfer | `normal_form_split.py` → `normal_form_p13.txt`; `split_transfer.py` → `split_transfer.txt`, `tree_p13_L12.txt` |
| Register consultation | `registers_consulted.py` → `registers_consulted.txt` |
