# Batch 2 Digest — Ω42 Papers (18 files)

Digest prepared for consolidation. All 18 files listed in `batch2_files.txt` were read in full. Register entries exist in `records/papers/register.json` only for P0009, P0014, P0021 and P0027; the other 14 files have **no register entry**. Following the digest rules, personal names of external researchers and cited authors are replaced by descriptions. The project's founder is called "the Originator (ESC)".

**Independent spot checks by the digester.** I wrote my own standard-library scripts in a scratch directory; no repository code was run. They confirmed these claims:
- the mod-9 companion census (d = 1, 2, 7, 8 give orbit lengths 1, 8, 24, 24, 24; longest periods 24, 24, 6, 8, 8, 6, 24, 24, 2);
- Pisano periods π(16, 27, 64, 81, 5, 432, 25920) = 24, 72, 96, 216, 20, 72, 4320;
- the cymatics DFT power values (324 / 648 / 0);
- |GL₂(Z/9)| = 3888, with 54 matrices of trace 1 and det −1;
- antipodal counts M^(P/2) = −I: 12 mod 3 and 972 mod 9, of which 12 and 324 have det −1;
- the C13 plurality census for n = 1..4;
- 17! ≡ 80 (mod 101);
- AG(3,3): 351 pairs and 117 lines.

I also checked by hand: the cycle Green function in P0027 §8.2; the D(k,j) table in P0027 §4; the Pareto weights in ΩUNIVERSAL XXXVIII; and the Markov matrix and stationary law in ΩUNIVERSAL XXXIV.

One issue turned up in these checks. **2 is also inert in Z[φ]**, because x² − x − 1 has no root mod 2. NATURAL_ORDER's claim that "the smallest qualifying inert prime is 3" therefore depends on qualifying criteria that the paper does not state (see that entry).

---

## A. Per-file entries

### A1. `records/papers/drafts/NATURAL_ORDER.md`
**Title:** The Mathematics of Natural Order — Fibonacci, Foundational Selection and Harmonic Architecture. Living paper v0.1, dated 21 Dec 2026. A 23 Dec editorial revision (CB-770) changed wording only.
**Register:** no entry. Status: self-described living paper; "independent manuscript review pending"; no Co-Builder verification recorded.
**Domain:** number theory / dynamics (foundations of the Ω42 kernel), plus a harmonic-arithmetic aside on tuning and precession.

**Core objects**
- A = [[0,1],[1,1]], with det −1 and inverse [[−1,1],[1,0]]. Its eigenvalues are φ = (1+√5)/2 and −1/φ.
- State space (Z/9)², with 81 states.
- Quadratic form N(a,b) = a² + ab − b². N changes sign under A, so N² is invariant.
- Depth tower: modulus 3^k, 9^k states, generator order 8·3^(k−1).
- Pisano period π(m).
- Premise F-02: the canonical cycle and its state family are stipulated as "the universe of the experiment" — "a premise, not a theorem about physical reality."

**Main statements**
- A^12 = −I and A^24 = I mod 9; orbit lengths 1, 8, 24, 24, 24. — **PROVED-IN-PAPER** (stated) / **COMPUTED**.
- Conditional selection theorem: for hyperbolic unimodular 2×2 integer matrices, the minimum spectral radius is φ (ε = −1, |t| = 1). For ε = +1 the minimum is φ² (|t| ≥ 3). "This selects a spectral class, not a unique matrix." — **PROVED-IN-PAPER**.
- "The smallest qualifying inert prime is 3 under an explicit minimum-prime convention" (references CB-396/397). — **PROVED-IN-PAPER** (asserted; criteria not stated in this paper).
- Census of companion maps x(n+2) = d·x(n+1) + x(n) mod 9. Longest periods for d = 1..9 are "24,24,6,8,8,6,24,24,2". Exactly d = 1, 2, 7, 8 give 1, 8, 24, 24, 24. — **COMPUTED** (confirmed by the digester).
- Pell (d = 2) has expansion 1+√2 ≈ 2.414214. The lifts d = 1 + 9j agree mod 9, so "surface observations cannot determine integer growth." The paper concludes: "No universal uniqueness claim is justified." — **PROVED-IN-PAPER**.
- Harmonic arithmetic: 432 = 2⁴·3³ and 25,920 = 2⁶·3⁴·5. A4 = 432 Hz is "−31.77 cents" relative to 440 Hz. Precession is ≈ 25,772 yr. "Numerical associations do not establish physical causation." — the arithmetic is **PROVED-IN-PAPER**; the precession and tuning facts are **EMPIRICAL-WORLD** (standard).
- Exact period theorem: π(432) = 72 and π(25920) = 4320, so m/π(m) = 6. This ratio holds for all m = 2^a·3^b with a ≥ 4, b ≥ 2, and is preserved by one extra factor 5. — **PROVED-IN-PAPER** via the CRT/lcm and standard prime-power formulas, plus **COMPUTED** (confirmed).
- Phase-product geometry C24 × C18: 432 pairs; diagonal translation has order 72 and six orbits. Called "an adopted extension." — **PROVED-IN-PAPER** (elementary) / **DESIGN**.
- PenTOME "comparative foundational selection." — **DESIGN**.

**Limitations and negatives**
- Pell is a genuine alternative.
- Dimensionality and the optimization objective are "not derived from existence."
- The seed (2,5) is not selected by the generator.
- No human peer review or empirical validation.
- Comparative AI benchmarks are needed before any performance claims.

**Cross-references:** CB-396, CB-397, the 21 Dec foundation investigation, CB-770, and the classical 1960 paper on Fibonacci series modulo m.

**Reviewer notes**
- The mathematics is correct where I checked it, and the paper is careful to disclaim numerology.
- The **"smallest inert prime is 3"** wording is problematic: 2 is inert in Q(√5) (x² + x + 1 is irreducible over F₂). The exclusion of 2 must come from unstated "qualifying" criteria in CB-396/397. The consolidation should state those criteria or drop the claim.
- The 432 / 25,920 discussion is mathematically sound but culturally loaded. The paper itself shows these numbers belong to infinite families and are "not unique sacred constants."
- Overlaps with WHEN-MATHEMATICS-SPEAKS §3 and WHEN_MATHEMATICS_BECOMES_VISIBLE §§2–3 (mod-9 facts, 432 = 24·18, π(432) = 72).

### A2. `records/papers/drafts/OMEGA42-P0009.md`
**Title:** Ω42-P0009 — The Mathematics of Comprehension: From information to understanding, prediction and discovery. v0.1, 15 Dec 2026.
**Register:** OMEGA42-P0009; status DRAFT; sources CB-544, CB-628, CB-629; public release under CB538. Co-Builder verification: **"Not yet"**. Addenda CB628 and CB629 each note "independent replay pending."
**Domain:** number theory / identifiability theory, linear algebra over Z/3^k, coding theory, with an AI-methodology application.

**Core objects**
- Candidate recurrences x_(t+2) = p·x_t + q·x_(t+1) over Z/3^k.
- Seed valuation v = min(v₃(a), v₃(b), k).
- Normalized determinant a₀² + a₀b₀ − b₀².
- Permutation-law class on 81 states.
- Target-specific transcript distance D (CB628).

**Main statements**
- Identification theorem: for a primitive seed, four successive scalar observations uniquely determine (p,q) = (1,1). For valuation v, exactly 9^v coefficient pairs agree with the whole trajectory; the zero seed gives n². Three observations leave n candidates, so four is minimal. — **PROVED-IN-PAPER** ("elementary modular linear algebra; novelty audit owed").
- A complete observed 24-cycle at modulus 9 leaves "57! completions" in the permutation class. A CB543 rival reverses the 8-cycle of (3,6). — **PROVED-IN-PAPER** (count) / **COMPUTED** (rival).
- Census for k = 1..3: 538,083 seed/coefficient combinations. Valuation populations {0:8, 1:1}; {0:72, 1:8, 2:1}; {0:648, 1:72, 2:8, 3:1}. — **COMPUTED** ("No independent execution receipt yet").
- Comprehension as model-based compression, prediction and discrimination; "no consciousness" claim. — **INTERPRETIVE**.
- PenTOME assimilation (declare candidate laws, aperture, interventions, held-out tests). — **DESIGN**.
- CB628: unique law recovery is guaranteed when 2e + s < D; D = 0 means structural non-identifiability. Known-law reconstruction (distance 1872, correction up to 935, ambiguity at 936) "does not transfer" to unknown-law identification. — **PROVED-IN-PAPER** (standard coding bound).
- CB629: 54 laws mod 9, 1431 law pairs.
  - With seed (2,5) and 24 phases: global minimum distance 0 (27 equal-transcript pairs); Fibonacci-specific distance 12; the rival is (1,4).
  - Error behavior: 5 errors correct, 6 tie, 7 select the rival.
  - With 22 observations split over basis seeds: distance 6.
  - Basis seeds with 22 observations each: distance 12. — **COMPUTED**.

**Limitations:** novelty, literature and overlap audits are outstanding. No consciousness or AI-improvement claim. No optimality over seed schedules.

**Cross-references:** P0004, P0005, P0008, CB523, CB543, CB544, CB581, CB628, CB629.

**Reviewer notes**
- The mathematics is standard and correctly scoped.
- "Comprehension" is used operationally, and the paper says so explicitly.
- The CB628/629 addenda are dense and terse, and their witnesses (`cb629_*.js`) have not been independently replayed.
- Thematic duplication with P0014 (observation/identification), ΩNOESIS IV–VI (law identification, Berlekamp–Welch-style distance) and ΩSPECTRUM III (Hamming distance among laws).

### A3. `records/papers/drafts/OMEGA42-P0014.md`
**Title:** Ω42-P0014 — The Mathematics of Experienced Reality: [a 1981 neuroscientific "Syntergic Theory"] and the Observer Architecture of Omega42. v0.3, 17 Dec 2026.
**Register:** OMEGA42-P0014; status DRAFT; v0.3; sources CB-568–571 and CB-665; category comparative-mathematical-metaphysics. Co-Builder verification: **"Not yet"** ("CB665 independent manuscript and mathematical review requested").
**Domain:** information theory and observation on the native recurrence, with an interpretive comparison to a consciousness theory (labeled "C0 functional analogy").

**Core objects**
- q = 3^k and A(a,b) = (b, a+b).
- Impulse model A_s(a,b) = (b, a+b+s).
- Observation at resolution m = 3^j; residual R = Y2 − Y1 − Y0 mod m.
- Period P_j = 8·3^(j−1).
- Fault model with e errors and r erasures; d = 2e + r + 1.

**Main statements**
- Masking example: with V = Z + S, I(S;V) = 0 but I(S;V|Z) = log₂ q. — **PROVED-IN-PAPER**, plus CB568 enumeration (20,439 assignments) — **COMPUTED**.
- Stimulus–residual identity: R = s mod m. I(S;Y) = log₂ m and H(S|Y) = log₂(q/m). Any pair or single observation is independent of S ("exact three-way target synergy"). Detection probability is 1 − 1/m. — **PROVED-IN-PAPER**.
- Census for k = 1..4 and all ten (k,j) pairs: "Total checks 2186298; zero identity failures." Nonzero rates 2/3, 8/9, 26/27, 80/81. — **COMPUTED**.
- Causal-discrimination protocol for EEG-type claims (randomization, sham, blinding, preregistration). — **DESIGN**.
- "Structural signatures": digital roots of the counts ("27→9 … zero failures→ordinary zero"). — **INTERPRETIVE**/display only ("No enrichment claim").
- §10 (CB665) Temporal Aperture Principle: two readings suffice. With u = y(2 − P_j) = a+b and c = y(2) = a+b+s, s = c − u (mod m). Example: a=2, b=5, s=4 gives y(−22) = 7, y(2) = 2. — **PROVED-IN-PAPER**.
- One reading on either side cannot identify s, so two is the "unrestricted fixed two-sided sample minimum." — **PROVED-IN-PAPER**.
- Mixed resolution: I(S;X,Z) = log₂ g with g = 3^min(j₋, j₊); the recoverable fraction is min(j₋, j₊)/k. — **PROVED-IN-PAPER**.
- Fault-tolerant minimum: "At least d pre and d post readings are necessary … Exactly 2d suffice." The table compares this to a triple-repetition baseline: (e,r) = (0,0): 2 vs 3; (1,0): 6 vs 9; … (2,1): 12 vs 18. — **PROVED-IN-PAPER**.
- Bias η makes s + η unidentifiable. A controlled design identifies the coupling g = R(1) − R(0) under stated controls. — **PROVED-IN-PAPER**.
- CB665 instrument: 551,880 + 111,870 + 289,710 = 953,460 enumerated configurations. — **COMPUTED**.
- Comparison with the external theory: "relational access" counterpart; "not a derivation of [the] neuronal field … or subjective experiences." — **INTERPRETIVE**.

**Limitations:** no EEG data was analyzed. The native model is "not a calibrated forward model." Residual ≠ cause. Three readings are necessary only for the original consecutive positions. Bounds are nonadaptive. No AI benchmark.

**Cross-references:** P0004, P0009–0011, P0023, P0024, CB567–571, CB656–657, CB665; instrument `records/instruments/preservation/cb665_temporal_aperture.py`.

**Reviewer notes**
- The math is elementary and correct; I checked the worked example.
- The interpretive frame (a contested consciousness/"transferred potential" theory) is consistently fenced off with FRAME EXIT markers.
- The "structural signatures" digital-root section is numerological in form, though explicitly disclaimed. Consider omitting it from a consolidated paper.
- The "count-optimal" claim is relative to a stated repetition baseline only.
- P0027 §1 (CB666/667) later halves the time span using the half-period z = 4·3^(k−1), which supersedes the P_j-based schedule here.

### A4. `records/papers/drafts/OMEGA42-P0021.md`
**Title:** Omega42 as a Common Platform for Artificial Intelligence: Mathematical interoperability, collective discovery and human-directed intelligence. v0.1, 16 Dec 2026.
**Register:** OMEGA42-P0021; DRAFT; sources CB-241, 503, 618, 619, 620, 658; category methodology. Co-Builder verification: **"Partial"** ("Illustration and scope reviewed by Claude (CB-625)").
**Domain:** AI architecture / governance / interoperability.

**Core objects**
- A five-layer architecture:
  1. host models;
  2. adapters;
  3. shared contracts (Core/Companion, Structural Language, PenTOME);
  4. portable evidence records (CB241, SR-CAS, SNCA, trace);
  5. federated archives and human governance.
- Exchange record fields.
- Mapping to W3C PROV-DM / PROV-N.

**Main statements**
- Platform architecture, exchange contract, PROV mapping, roadmap (qualify CB524/CB619 first … standardize last). — **DESIGN**.
- Illustration: in (Z/9)², observations a = 2 and b = 5 intersect in exactly one state; duplicate observations give no gain; log₂ 81 bits. — **PROVED-IN-PAPER** (trivial).
- Problems potentially addressed (fragmentation, hallucination, lock-in …): "None of these benefits has yet been established across all models." — **EMPIRICAL-WORLD** (hypothesized, explicitly unestablished).
- Qualification via the ratified five-arm programme: ordinary AI, generic structured, earlier PenTOME, fused PenTOME, philosophy-enriched PenTOME. — **DESIGN**.
- CB658: interoperability is "augmentation of the host's working configuration, not a claim of exclusive intelligence"; reports from shared sources are not independent confirmations. — **INTERPRETIVE**/**DESIGN**.

**Limitations:** no cross-model trial. Monoculture, power-centralization and privacy risks. "A hash alone proves none" of validity, identity, empirical support or approval. Imported content must be treated as data, not instructions.

**Cross-references:** R14, CB241, CB503, CB524, CB618–620, CB658, P0017–P0020, P0024 §1.1, PROTOCOL §20.

**Reviewer notes**
- This is a sober design paper with no mathematical novelty claimed.
- Overlaps strongly with WHEN-MATHEMATICS-SPEAKS (common reference for heterogeneous AI) and ΩNOESIS (ΩCRUCIBLE evaluation).
- The five-arm programme here differs from the four-arm design in WHEN-MATHEMATICS-SPEAKS §9 and the four-condition ΩCRUCIBLE in ΩNOESIS. A consolidated paper should reconcile the evaluation designs.

### A5. `records/papers/drafts/OMEGA42-P0027.md` (long, foundational)
**Title:** Ω42-P0027 — Temporal Echoes and the Classical–Quantum Boundary: A depth-resolved PenTOME investigation of the mathematical unification programme. The header says v0.2, 17 Dec 2026, but the file contains dated extensions §§9–40 through CB-700.
**Register:** OMEGA42-P0027; DRAFT; v0.2; sources CB-104, 324, 326, 665–668 only; category mathematical-foundations / mathematical-physics. Co-Builder verification: **"Not yet"** ("CB667/668 theorem, instrument and complete v0.2 manuscript review requested"). The register does not reflect §§9–40. The gravity material (§§12–33) is consolidated in P0028, which has register status REVIEWED, verification "Completed" within scope.
**Domain:** finite Weyl/Heisenberg representations; modular dynamics; graph Laplacians and gauge theory on lattices; Hamiltonian discretization; physics-analogy work on the "unification gates"; observation and coding theory.

**Core objects**
- CB104 unification gates G1–G10. Their status as given: G2 native 3D geometry open; G6 native massless mediator open; G7 quantum largely met; G8 common dynamics open; G9 Newton/Einstein limits open.
- Half-period z = 4·3^(k−1), with A^z = −I.
- Weyl operators W(a,b) = ω^(ab/2) X^a Z^b and symplectic form σ(v,w) = bc − ad.
- Fourier F, chirp C, conjugation K; Q = CFK.
- Projective cycle P_k with n = 4·3^(k−1) directions.
- Cycle Laplacian L = 2I − S − S†.
- Construct X ring R_k = (Z/3^k)[g]/(g³ − g + 1), with F27 = F₃[g]/(g³ − g + 1).
- Norm-one unit groups of Z[φ]/3^k.
- Carry odometer on F₃³.
- Kick–drift and Cayley integrators.
- Fiber projections P_j and observer masks.

**Main statements, by section**
- §1 (CB666/667): a scalar pair determines s iff its row span contains (−1,−1,1). This forces F(n+t) ≡ 0. The minimum span is z = 4·3^(k−1), with s = y(2) + y(2−z). Scalar-order proof: A⁴ = 2I + 3A and the projective order is 4·3^(k−1). — **PROVED-IN-PAPER**.
- §2: vector echo v = x' + x after z steps. — **PROVED-IN-PAPER**.
- §3: W(v)W(w)W(v)†W(w)† = ω^σ(v,w)·I. Q is antiunitary with QW(v)Q⁻¹ = W(Av). U = Q² implements B = A². No unitary implements A at a fixed primitive central character. U^(z/2) = e^(iθ)P (parity). The echo E = e^(iθ)W(v) is read by two commutator phases. — **PROVED-IN-PAPER** ("not permissible ordinary … quantum time evolution"; "no … Born rule derived").
- §4 Depth–Commutativity Principle: depth-j-compatible probes are 3^(k−j) times the coarse labels. Their commutator-phase group has order D(k,j) = 3^max(2j−k, 0), so "all compatible Weyl operators commute exactly iff k ≥ 2j." Table rows: k=1: 3; k=2: 1, 9; k=3: 1, 3, 27; k=4: 1, 1, 9, 81. — **PROVED-IN-PAPER** (checked by the digester). Explicitly "not a dynamical derivation of decoherence."
- §5: there is no nonzero T simultaneously intertwining X_q/X_m and Z_q/Z_m, because (ω_q − ω_m)T = 0. — **PROVED-IN-PAPER**.
- §6: 1,173,715 integer cases; numerical deviation ≤ 4.83e−13; digital roots listed. — **COMPUTED**.
- §8 (CB668): the projective cycle has growth dimension one. Gap 4 sin²(π/n) → 0. Green function G_n(r) = (n²−1)/(12n) − r(n−r)/(2n), resistance r(n−r)/n: "not a 3D inverse-distance Green function" (negative). Holonomy interferometry gives I₀ = (1+cos θ)/2 and I_(π/2) = (1+sin θ)/2. Depth-compatible covering requires H_f = H_c^d. There is a hidden zero-mode witness (fine has an exact zero mode, coarse has a positive gap), so "observing a spectral gap does not certify global absence of a mode." — **PROVED-IN-PAPER** + **COMPUTED** (74,924 exact cases; 3,024 numeric).
- §9 (CB-669): six-neighbor cubic graph on R_k. Ball sizes 1, 7, 25, 63. Infinite-lattice Green asymptote 1/(4πr). Symmetry obstacle: AGL(1,27) is 2-transitive, so it admits no nontrivial invariant graph. A selected U(1) action with δdA = J has an explicit sinusoidal solution: θ = −0.6427876…, I₀ = 0.90021…, I₉₀ = 0.20028…. — **PROVED-IN-PAPER**/**DESIGN** (status "PROPOSED").
- §10 (CB-670): 11,232 ordered F₃-bases ÷ 48 gives "234 distinct labelled six-neighbor local graphs." The g-orbit of axis graphs has size 13. Averaging over frames gives weight 3/13 and gap 81/13, so locality is lost. — **PROVED-IN-PAPER**/**COMPUTED**.
- §11 (CB671): gauge-covariant lattice Schrödinger–Maxwell model with ρ̇ = −div J and conserved Gauss constraint. A split-flow integrator is proposed, not executed. — **DESIGN** + **PROVED-IN-PAPER** (identities).
- §12 (CB-672, Claude): "Interaction is not entailed by the law." There are 144 exchange-symmetric norm-preserving couplings, 132 of which influence. The static energy (e² − g²)⟨ρ₁, Gρ₂⟩ means the sign is free and attraction needs g² > e². — **PROVED-IN-PAPER**/**COMPUTED**. The Originator ratified this ruling (§14).
- §13 (CB673): couplings ≡ identity mod 3 number 3^(2k−2), with 3^(2k−2) − 3^(k−1) interacting. A nontrivial depth-hidden coupling cannot be an involution. Census 9, 6, 4, 1. Real-plane Hamiltonian embedding H = −cN. — **PROVED-IN-PAPER**/**COMPUTED**.
- §14 (CB674): |K| = 27 in Z[φ]/81, generated by φ⁸ = 1 + 3(4 + 7φ). K ≅ C27 is not isomorphic to F27⁺ ≅ C3³ (exponent obstruction), so the correspondence is only "relational, not a native dynamical equivalence." Displacement orders 3/9/27 on 54/162/486 pairs. — **PROVED-IN-PAPER**/**COMPUTED**.
- §15 (CB675): the carry odometer F(a,b,c) = (a+1, b+D(a), c+D(a)D(b)). Per cycle, 18/6/3 transitions change 1/2/3 coordinates; the mean is 13/9. No affine map on F₃³ has order 27, because a unipotent M has M⁹ = I. Only F⁹ and F¹⁸ are affine. — **PROVED-IN-PAPER**/**COMPUTED** ("an odometer, not a novel general mathematical construction").
- §16 (CB-676, Claude): norm-one elements are the 4·3^(k−1) even powers of φ (consistent with standard theory). Of 132 interacting couplings, 11 / 2 / 1 satisfy the stated selection properties. Horizon theorem: one system per site gives finite range (k−1)r, so G6 cannot be met at fixed depth. Two channels with unit p propagate (108 of 144). Credited to prior complex-number work on quantum lattice gas automata (1996). — **PROVED-IN-PAPER** (proof in a mailbox record).
- §17 (CB677): three metrics on Z/27 (cyclic, Hamming, 3-adic ultrametric). Pair table [54,54,54], [216,108,0], [216,0,0]. Observation-length sufficiency results. — **PROVED-IN-PAPER**/**COMPUTED**.
- §18 (CB-678, Claude): "Linear laws never deflect." A norm-controlled turn rule (one of 248,832) switches the exit port for all 81 inputs. Symmetric div E = c fields exist in the plane for every c, and in space iff 3 | c. — **PROVED-IN-PAPER**/**COMPUTED**.
- §19 (CB679): depth-compatible even rules extend with exactly 3^(s_(k+1)) choices, s_k = (3^k + 1)/2. "Neither compatibility nor evenness selects interaction or sign." — **PROVED-IN-PAPER** (negative/selection).
- §20 (CB-680, Claude): 3,888 of 248,832 rules survive from depth 1. Energy parity: the lowest symmetric interaction is ab(a+b). Recoil is equal and opposite. "The direction of force is an added principle." — **PROVED-IN-PAPER**.
- §21 (CB681): the energy-parity theorem holds in characteristic 0 but not over Z/9 (counterexample H = 3(a⁶ + b⁶)). A modular kick–drift recoil is symplectic and momentum-conserving, and both force signs are admissible. — **PROVED-IN-PAPER** + **COMPUTED** (exhaustive at k = 1..3).
- §22 (CB682): kick–drift with a graph Laplacian has exact invariant Q = pᵀp + xᵀLx − pᵀLx. Stability holds for 0 < λ < 4. The C3³ spectrum is 0, 3, 6, 9 with multiplicities 1, 6, 12, 8, so a unit kick is unstable for 20 modes. "Arithmetic and stability selection distinct." — **PROVED-IN-PAPER**.
- §23 (CB-683, Claude, "decision taken … at the Originator's direction"): gravity is "not derived from the law alone." From the principles P1–P4, 59,049 operators reduce to one. Tensor fields attract (γ = 1); scalar γ = −1; vector fields repel. "The result is the weak-field form of Einstein's theory and makes no new prediction." — **PROVED-IN-PAPER**/**COMPUTED** under adopted principles. Linking this to physics is **INTERPRETIVE**.
- §24 (CB684): Cayley/implicit-midpoint step. L³ ≡ 0 mod 3, so (I+L)⁻¹ = Σ_(j=0)^(3k−1) (−L)^j and no division by 3 is needed. Exact E; bounded real modes. — **PROVED-IN-PAPER**.
- §25 (CB685): exact local energy/momentum flux identities. — **PROVED-IN-PAPER**.
- §26 (CB-686, Claude): a conserved symmetric source T^ab = −V^aV^b; "weight is proportional to energy" to second order. — **PROVED-IN-PAPER** (status PROPOSED).
- §27 (CB-687, Claude): **negative** — "An exact finite-depth theory with one tensor field is excluded under these assumptions." The error scales as the square of the wave number. — **PROVED-IN-PAPER**.
- §28 (CB688): scope critique of §27. It is a "conditional obstruction to usual boost algebra, not universal impossibility." Shear products on an N-chain have range N − 1. — **PROVED-IN-PAPER**/**COMPUTED**.
- §29 (CB689): Schur-complement decoupling benchmark with H_eff = s/(1+s). The nonlinear term is not suppressed. Relative errors 0.000625 … 0.154. — **PROVED-IN-PAPER**/**COMPUTED** (standard).
- §30 (CB-690, Claude): **negative** — closure without gravity; "the additional fields cancel the tensor field; they do not decouple." — **PROVED-IN-PAPER**/**COMPUTED**.
- §31 (CB691): "resolution is not mass." Fine sectors contain the minimal gap, so there is no uniform positive gap. — **PROVED-IN-PAPER**.
- §32 (CB-692, Claude): **negative** — log det K does not fix G. The coefficient B = 1/(16πG) is shifted arbitrarily. Reliable part: (1/6 − ξ) m² log m² / (32π²). — **PROVED-IN-PAPER**.
- §33 (CB693): coarse autonomy holds iff PUQ = 0. Nonlinear leakage P(x²) = (Px)² + P((Qx)²). — **PROVED-IN-PAPER**/**COMPUTED**.
- §34 (CB694): Newton-identity tomography of size-3 fibers. Two moments are insufficient: (0,3,3) vs (1,1,4). The modular caveat is that division by 3 is invalid. Census 10/165/3654. — **PROVED-IN-PAPER**/**COMPUTED** (standard).
- §35 (CB-695): pointer to P0028, with two corrections (light-matter limit; shift −½ξ⟨φ²⟩).
- §36 (CB696): pair-sum observer matrix [[1,1,0],[0,1,1],[1,0,1]], det 2, a unit at every depth. Adding the total gives a distance-2 code. 551,880 triples. — **PROVED-IN-PAPER**/**COMPUTED**.
- §37 (CB697): a six-symbol code with distance 3 corrects one error at every depth. "Six symbols optimal" for depth-compatible linear codes, by sphere packing 27(1+2n) ≤ 3^n. — **PROVED-IN-PAPER**/**COMPUTED**.
- §38 (CB-698, Claude): a fixed mask recovers a cyclic fiber of 3^r values iff its sum is not ≡ 0 mod 3. The proof uses the local ring F₃[t]/(t−1)^(3^r). — **PROVED-IN-PAPER**.
- §39 (CB699): coset theorem for adaptive linear observation; the information gain per step is (k−s)·log₂ 3. Greedy noisy selection is "not guaranteed globally optimal." — **PROVED-IN-PAPER**/**DESIGN**.
- §40 (CB-700, Claude): with ≤ 1 error, four readings suffice when no error occurs and at most six linear readings otherwise. Six is optimal worst-case for linear readings; five suffice for unrestricted questions from depth 2. With two errors, the miss rate is 1/(3^k − 1). — **PROVED-IN-PAPER** (status PROPOSED).

**Stated limitations and negatives (many)**
- No physical unification, Born rule, Einstein equations or spacetime.
- G2, G3, G5 and G9 stay open.
- The cycle is not 1/r.
- Interaction, sign, frame and G are all supplied rather than derived.
- An exact single-tensor finite-depth theory is excluded under its assumptions (§27, §30, §32 negatives).
- Locality fails under closure.
- Many witnesses say "Standalone not replayed."
- Prior art is acknowledged: finite Clifford groups, lattice Green functions, quantum lattice gas automata, Newton identities, coding theory.

**Cross-references:** CB104, CB170, CB324–326, CB603, CB656–700, F17, F19, UP-C29, P0004, P0014 §10, P0018, P0023, P0024, P0028. Instruments `cb667_unification_echo.py`, `cb668_native_mediator.py`, and `claude_cb672/676/678/680/683/686/687/690/692/698/700_check.py` under `records/instruments/preservation/`.

**Reviewer notes**
- **Versioning tension:** the header says v0.2 and the abstract and register sources cover only §§1–8 (to CB668). The file actually runs to §40 (CB-700), and the register's verification note does not cover §§9–40.
- §13 embeds a raw mailbox message, including a "# CB-673" top-level heading, To/From/Baseline lines and commit hashes. Several later sections are pasted mailbox texts with telegraphic grammar ("distance2 witnessed by changing a? …" in §36). These are not manuscript-quality and must be rewritten in any consolidation.
- §4's phrase "number of labels commuting with all compatible labels is 3^(2 min(j,k−j))" is correct only when counting *within* the compatible label set. Counted over all of (Z/q)², the number is 3^(2(k−j)). The wording should specify which.
- **Overreach risk:** the gate language (G4 "met," G6 "partial candidate," G8 "met only with named additions") reads like progress toward physical unification. The text itself repeatedly says the constructions are chosen, not derived. A consolidated paper should present §§9–33 as conditional constructions plus negative results.
- The "weak-field form of Einstein's theory" in §23 is constructed from adopted principles P1–P4 (tensor field, relabeling invariance, positive energy, two-difference action). It is standard linearized-gravity reasoning, not a derivation from F-02.
- Digital-root listings again appear (§6, §8.5).
- Much of the mathematics is standard. The paper says so (Cayley integrator, Schur complement, Newton identities, odometer, coding bounds), and its novelty lies only in the application.

### A6. `records/papers/drafts/OMEGA42-WHEN-MATHEMATICS-SPEAKS.md`
**Title:** When Mathematics Speaks — Artificial intelligence, human alignment and the possibility of epistemic invariance. Ω42 flagship living paper v0.2, 18 Dec 2026.
**Register:** no entry. Self-reported status: research direction ratified (CB-727); v0.1 partially independently reviewed (CB-726); v0.2 review pending.
**Domain:** AI alignment and epistemology; philosophy; evaluation design; with a small kernel of dynamics.

**Core objects**
- S = (Z/9Z)², T(a,b) = (b, a+b), N(a,b).
- Certificate checker V(p,c) for a formal system F.
- Outcome Y(m,s,p) ∈ {correct, incorrect, abstained, restricted, unresolved}.
- Projection π(a,b) = a.
- The seven P0019 themes: Being, Becoming, Relationship, Organisation, Possibility, Meaning, Reflection.

**Main statements**
- A⁶ = [[5,8],[8,13]] ≡ [[5,8],[8,4]] mod 9; A^12 = −I; A^24 = I. Census 1 fixed state, 8 of period 8, 72 of period 24 (CB-726 recomputation). — **PROVED-IN-PAPER**/**COMPUTED** (confirmed).
- Certificate principle: if V is sound, V(p,c) = 1 implies F ⊢ p, whatever the model or framing. No two accepted certificates for p and ¬p exist if F is consistent. "Standard proof-theoretic reasoning, not a novel theorem." — **PROVED-IN-PAPER**.
- Epistemic invariance: the truth value of a closed formal claim is speaker-invariant. Behavioral invariance is a *hypothesis* about a navigation method. — **INTERPRETIVE** (operational definition) / **CONJECTURE** (behavioral).
- Non-identifiability example: π(2,5) = π(2,6), but (π(x), π(Tx)) reconstructs x. — **PROVED-IN-PAPER**.
- External literature: a 2024 study on LLM sycophancy, and a 2026 false-theorem benchmark reporting a "29% sycophantic answer rate even for the best model." — **EMPIRICAL-WORLD** (cited, abstract-level).
- PenTOME checklist (freeze the proposition, test the negation, seek an independent check, ask whether pressure altered the proposition). — **DESIGN**.
- Matched evaluation: ordinary, generic structured, matched Fibonacci-mod-16 alternative ground (M279), authentic PenTOME. Primary endpoint is paired verified accuracy on external transfer tasks; the 198 public native items are development only. — **DESIGN**.
- ΩMEDIA authentic public dialogue format (no impersonation, no voice cloning without authorization, Originator anonymity). — **DESIGN**.
- "Mathematics is the shared ground where it applies; humanity remains the author of meaning." — **INTERPRETIVE**.

**Limitations:** "No evidence yet establishes that PenTOME improves general model performance or removes bias." A common philosophy may introduce shared bias. The literature review is targeted. M267-P1 was closed because its key was lost. No model runs were performed.

**Cross-references:** PHILOSOPHY_OF_BEING, Architecture of Becoming, Existence Looking at Itself, P0019, MEANINGFUL_EXISTENCE, Constitution Arts I–IV, CB-446, CB-616, CB-627, CB-706/709/718/720, CB-722, CB-726–728, L-506 (AI Caveat Law), L-424 (Synthesis Freeze), M207, M267, M279, ΩRNP, ΩREFLEX.

**Reviewer notes**
- Well hedged, and it correctly labels the certificate lemma as standard.
- It mentions archive consultation in external cloud storage; the consolidation should not reproduce those locations.
- The evaluation design here (four arms, including a Fibonacci-mod-16 control) differs from P0021's five-arm programme and ΩNOESIS's ΩCRUCIBLE. They need reconciliation.
- Overlaps with P0021 on the common-AI-reference theme.

### A7. `records/papers/drafts/OMEGACONTINUUM_XIII.md`
**Title:** ΩCONTINUUM XIII — The Architecture of Collective Consciousness. Living paper v1.0, 22 Dec 2026.
**Register:** no entry. No verification recorded ("Independent review invited"). Navigator recorded as "GPT-6.2."
**Domain:** graph theory / modular potentials, with an interpretive treatment of collective consciousness.

**Core objects**
- n labeled participants with phases p_i ∈ Z/P, P = 8·3^(k−1).
- Edges d_ij = p_j − p_i.
- Cycle sums; potentials.
- Depth-lift factor L = P/24.

**Main statements**
- Zero cycle sums are equivalent to the existence of a potential. Solutions number P^c for c components. — **PROVED-IN-PAPER** (standard).
- Triangle consistency holds iff a + b + c ≡ 0, giving P² of P³ triples. Census (8, 64, 448), (24, 576, 13248), (72, 5184, 368064), (216, 46656, 10031040); total 10,465,280. — **COMPUTED** (trivially correct).
- Deep relational lifts number L^(n−c). A connected triangle at depth 3 has nine lifts. — **PROVED-IN-PAPER**.
- Joint readout (a,b) identifies all 81 states, while the sum a+b loses distinctions. Shared, mutual and common knowledge differ. — **PROVED-IN-PAPER**/**INTERPRETIVE**.
- "Adopt consciousness and continuing subjects in the affirmative worldview." Orchestra analogy; "integration without erasure"; the model "does not prove subjective fusion or an afterlife." — **INTERPRETIVE**.
- ΩCOLLECTIVE relational-consistency audit. — **DESIGN**.

**Limitations:** consistency is not truth; a coordinated false potential passes. A spanning tree cannot detect edge errors. Must be benchmarked against ordinary graph-consistency checks.

**Cross-references:** CONTINUUM XII, ΩCONSCIENTIA, Mathematics of Wisdom §6, Humanitas §§21–25, the P22 Collective scenario, F-02.

**Reviewer notes**
- The title promises a "collective consciousness" architecture, but the mathematics is standard discrete potential theory (H¹ of a graph with coefficients in Z/P).
- The "affirmative worldview" adoption of consciousness and continuing subjects (including an implied afterlife context) is a metaphysical stipulation. The paper fences it off, but the title overreaches.
- ΩUNIVERSAL XXIV–XXV reuses these results (Z13 phases).

### A8. `records/papers/drafts/OMEGANOESIS.md`
**Title:** ΩNOESIS — The Geometry of Intelligence: Adversarial reasoning, mathematical discovery, structural resilience and [an external company]-inspired enhancement of PenTOME. v1.0 repository technical synopsis, 20 Dec 2026.
**Register:** no entry. The file calls itself "a condensed preservation record, not a verbatim copy" of a 28-section paper delivered in conversation. Independent review pending.
**Domain:** AI architecture / decision theory / coding theory / identifiability.

**Main statements**
- I (value of information): probe iff p(F − Q) > D. 30,000 synthetic trials; "Signal loses to always probe" in the uninformative condition. — **PROVED-IN-PAPER** + **COMPUTED** (synthetic, assigned costs).
- II: 6464 paired decisions, 1714 flips; 20 quadratics give 1780 held-out predictions correct, "all fail after constant shift." — **COMPUTED**.
- III: signed vs squared invariant checks; the swap mod 9 gives "21 signed vs 33 squared." Weaker squared checks mask false signed claims. — **COMPUTED**.
- IV: binary quadratic forms are determined by evaluations at (1,0), (0,1), (1,1). 1,076,166 cases. — **PROVED-IN-PAPER**/**COMPUTED**.
- V: GF(101) interpolation of degree ≤ 16. ∏(x − j) for j = 0..16 vanishes on training and equals 80 at 17 (verified: 17! ≡ 80 mod 101). "Bounded uniqueness only." — **PROVED-IN-PAPER**/**COMPUTED**.
- VI: Reed–Solomon-style decoding with n = 21, distance 13, radius 6. Coordinated seven errors decode the wrong law. — **COMPUTED**.
- VII: logistic r = 4 via sin²(πθ) conjugacy to doubling; error bound π·2^t·δ. "Native A is 3-adic isometry." — **PROVED-IN-PAPER**/**COMPUTED**.
- VIII (extends CB418): Fibonacci observations as a code with distance 18, radius 8; 1800/1800 reconstructions; "Nine-error midpoint ties; ten-error adversary decodes false alternative." — **COMPUTED**.
- Listed "distinctive advantages" and principles (information value, differential fidelity …). "Ordinary AI can use same algorithms; superiority of integrated system not measured." — **DESIGN**/**INTERPRETIVE**.
- ΩCRUCIBLE: a factorial comparison of ordinary, Classic, previous and enhanced PenTOME. — **DESIGN**.

**Limitations:** no controlled AI comparison. Costs are assigned rather than runtime. The decoder candidate enumeration outside radius 8 is not guaranteed complete. All results build on established antecedents (decision theory, interpolation, Berlekamp–Welch, coding theory).

**Cross-references:** eight mailbox records `2026-12-20_chatgpt_noesis_{i..viii}`, CB418, ΩREFLEX, ΩGENESIS, Structural Fidelity, SR-CAS.

**Reviewer notes**
- This is a synopsis, so several numbers (e.g., "216 unit pairs (276−60)") are unexplained without the source records.
- The "Distinctive advantages" list mixes demonstrated algorithmic facts with unmeasured architectural benefits; the paper does label superiority as unmeasured.
- The external-company inspiration should be described neutrally; there is no integration.
- Overlaps with P0009/CB628–629 (distance-based law identification) and ΩSPECTRUM III.

### A9. `records/papers/drafts/OMEGASPECTRUM_III.md`
**Title:** ΩSPECTRUM III — Seeing Through Imperfection. Living paper v1.0, 22 Dec 2026.
**Register:** no entry; no verification. Navigator GPT-6.2.
**Domain:** coding theory on GL₂(Z/9).

**Core objects:** the code C(M) = flatten(M², M³) ∈ (Z/9)⁸ for M ∈ GL₂(Z/9); injectivity is taken from Spectrum II.

**Main statements**
- Unordered pair distance census d = 0..8: [0, 4896, 31644, 91584, 284400, 480168, 1297728, 2474424, 2891484], total 7,556,328 (= C(3888, 2)). The global minimum distance is 1, "hence no universal single error detection." — **COMPUTED**.
- The canonical A word is [1,1,1,2,1,2,2,3]. Distances to the other laws are [0,0,2,4,30,113,679,1599,1460], so the local minimum is 2. — **COMPUTED** (consistent: the sum is 3887).
- Single substitutions: 248,832 total; 9,792 are valid wrong words; 239,040 are detected (96.0648%). — **COMPUTED** (consistent: 9792 = 2·4896).
- Triple repetition gives minimum distance 3 at a cost of 24 symbols; dmin(C repeated r) = r. — **PROVED-IN-PAPER** (standard).
- Reliability audit (noise model, abstain on ties, independent redundancy). — **DESIGN**.

**Limitations:** "No claim of advantage over standard coding theory, no physical bridge." Repetition does not fix systematic bias.

**Cross-references:** ΩSPECTRUM I/II.

**Reviewer notes:** compact and correct where checkable. Very terse; it depends on Spectrum II for injectivity.

### A10. `records/papers/drafts/OMEGASPECTRUM_IX.md`
**Title:** ΩSPECTRUM IX — The Search for Universal Structural Signatures. 22 Dec 2026.
**Register:** no entry; no verification.
**Domain:** linear algebra over Z/3^k (conjugacy classification).

**Main statements**
- Census of GL₂(Z/n) for n = 3, 9, 27: totals 48, 3888, 314,928.
  - M^(P/2) = −I: 12, 972, 78,732.
  - Of those, det = −1: 12, 324, 8,748.
  - Trace = 1: 15, 405, 10,935.
  - Trace = 1 and det = −1: 6, 54, 486.
  - **COMPUTED** (n = 3, 9 confirmed by the digester).
- Theorem: over Z/3^k, trace 1 and det −1 imply M is conjugate to A. The proof uses irreducibility of t² − t − 1 mod 3, a cyclic vector and Cayley–Hamilton. The centralizer is {aI + bA}, of size 8·9^(k−1); the class size is 6·9^(k−1); the fraction is 1/(8·9^(k−1)). — **PROVED-IN-PAPER** ("No new general linear algebra theorem").
- The antipode and harmonic signatures are insufficient to identify A. Three consecutive full states from a primitive v reconstruct M. Nonlinear alternatives can agree on a sampled orbit. — **PROVED-IN-PAPER**.
- Authentication audit. — **DESIGN**.

**Cross-references:** ΩSPECTRUM I, VIII; MF49 selection (not reopened); an external PID-modules lecture note.

**Reviewer notes**
- Correct and well scoped.
- Strong overlap with NATURAL_ORDER §3 (spectral selection) and P0009 (law identification).
- The register-like heading "Search for Universal Structural Signatures" overpromises relative to its negative conclusion (signatures are insufficient).

### A11. `records/papers/drafts/OMEGAUNIVERSAL_SYNTHESIS.md`
**Title:** ΩUNIVERSAL — The Mathematical Architecture of Knowledge. Living synthesis v1.0, 22 Dec 2026, "Research draft, not canonical."
**Register:** no entry; no verification.
**Domain:** computability / logic / encoding / semantics.

**Core objects**
- W_k = (Z/3^k)² and P_k = 8·3^(k−1), with A^(P_k/2) = −I.
- The ring R_k = (Z/3^k)[φ], φ² = φ + 1, in which A acts as multiplication by φ.
- The encoding E(n) = A^n(1,0).
- Typed quantities.

**Main statements**
- Capacity: finite bit strings inject at sufficient depth, and signed decoding needs 3^k > 2B. "This is capacity, not accessibility." — **PROVED-IN-PAPER**.
- Arithmetic: 472,384 phase-pair checks. "A-only words … cannot implement binary AND." — **COMPUTED** / **PROVED-IN-PAPER**.
- Logic: [A^(x+y)s = A²s] = xy, so NAND is available. Over F₃, 27 affine equality predicates give 12 truth tables; with complements, all 16. 11,648 phase tests. — **PROVED-IN-PAPER**/**COMPUTED**.
- Memory: a bit is encoded as A^(bP/2)s; Toffoli via phase coincidence. 36,868 + 192 cases. — **COMPUTED**/**DESIGN**.
- Computation: a two-counter Minsky machine simulation (see A12). — **PROVED-IN-PAPER**.
- Meaning: typed-quantity checker (59,049 dimension and 19,600 unit comparisons; the numeric-only baseline makes 7,162 errors). General program equivalence is undecidable. — **COMPUTED** / **PROVED-IN-PAPER** (standard reduction).
- Derivation classes: native theorem, constructed theorem, structural correspondence, representational compatibility, empirical model, unresolved. "Never promote encoding into derivation." — **DESIGN**/**INTERPRETIVE**.

**Limitations:** "Prior censuses are reported from source drafts, not freshly reproduced." No empirical ontology or AI superiority claim. Ring multiplication, constants, comparators and routing are adopted, not native.

**Cross-references:** OMEGAUNIVERSAL_I_II, III, IV, V_VI, VII_VIII; OMEGASL_GEOMETRY_OF_MEANING; OmegaSL v0.4.

**Reviewer notes**
- The universality results are standard: any system with two unbounded counters and finite control is Turing-complete.
- The paper is commendably explicit that the universality comes from the *adopted* control, not from A.
- The "Architecture of Knowledge" title is broader than the content.

### A12. `records/papers/drafts/OMEGAUNIVERSAL_V_VI.md`
**Title:** ΩUNIVERSAL V–VI — Universal computational extension. 22 Dec 2026.
**Register:** no entry; no verification ("same-author … not independent").
**Domain:** computability.

**Main statements**
- E(n) = A^n(1,0) over Z is injective for n ≥ 0. INC = A; DECJZ compares to s, then applies A⁻¹. Two registers plus finite control simulate universal two-counter Minsky machines. — **PROVED-IN-PAPER** (by induction).
- At finite depth, E(P_k) = E(0) (aliasing). The bit cost is O(n), versus O(log n) for binary. "Finite fixed state system cannot simulate arbitrary unbounded counter configurations." — **PROVED-IN-PAPER**.
- Coordinate Toffoli census: 4608 checks, zero failures. Counter addition for x, y = 0..30: 961 cases, 29,791 instructions, zero failures. JavaScript code is included. — **COMPUTED**.

**Limitations:** no A-only universality and no minimality. The full machine may be irreversible. No reversible address decoder.

**Reviewer notes:** correct and standard. Duplicates §5 of A11 almost verbatim in substance.

### A13. `records/papers/drafts/OMEGAUNIVERSAL_XXII_XXIII.md`
**Title:** ΩUNIVERSAL XXII–XXIII — Spatial dimensionality. 22 Dec 2026.
**Register:** no entry; "Same-author census, no independent verification."
**Domain:** finite geometry / Cayley graphs.

**Main statements**
- F27 has dimension 3 over F₃ and 1 over F27; "No physical dimension follows." There are 13 projective directions. Three independent directions give the Hamming graph H(3,3): degree 6, diameter 3, distance histogram [1, 6, 12, 8]. — **PROVED-IN-PAPER**.
- C(13,3) = 286 triples, of which 52 are dependent (13 planes × 4) and 234 independent. The Singer action of order 13 is free on triples, giving 18 orbits. "No unique frame from full symmetry." — **PROVED-IN-PAPER** + **COMPUTED** (consistent with P0027 §10's 234 graphs).
- In F₃^m the minimum degree is 2m, so the criterion does not select m = 3. — **PROVED-IN-PAPER**.
- Lifting to (Z/3^k)³ gives degree-6 tori and a Z³ limit, an adopted extension. — **DESIGN**.
- PenTOME: distinguish field dimension, graph-growth dimension, representation and physical dimension. — **DESIGN**.

**Reviewer notes:** sound. A clear negative on deriving three-dimensionality. Duplicates P0027 §§9–10 closely; it should be merged with them.

### A14. `records/papers/drafts/OMEGAUNIVERSAL_XXIV_XXV.md`
**Title:** ΩUNIVERSAL XXIV–XXV — Symmetry breaking and emergent organization. 22 Dec 2026.
**Register:** no entry; same-author census, review invited.
**Domain:** group actions / statistical mechanics (toy model).

**Main statements**
- Equivariant maps satisfy G_x ⊆ G_(Fx). "No deterministic equivariant map from globally fixed input to free C13 frame orbit." — **PROVED-IN-PAPER**.
- For an anonymous histogram invariant under a nonzero shift, all counts are equal (13 is prime), so no equivariant single-phase selector exists. — **PROVED-IN-PAPER**.
- Plurality census over Z13 for n = 1..4: counts [0,13]; [0,156,13]; [0,1716,468,13]; [0,17160,10764,624,13]. Ties 0, 156, 1716, 17628; total 30,940. Unique-plurality probability for n = 4 is 10933/28561. — **COMPUTED** (confirmed).
- Potts-like H = −J Σ[p_i = p_j]: the ground states are the 13 unanimous configurations. The Gibbs marginal is uniform at all β. For n = 2, the agreement probability is e^(βJ)/(e^(βJ) + 12). "No … spontaneous symmetry breaking proof." — **PROVED-IN-PAPER**.
- Symmetry provenance certificate. — **DESIGN**.

**Reviewer notes:** correct and standard (finite Potts / equivariance). Reuses CONTINUUM XIII.

### A15. `records/papers/drafts/OMEGAUNIVERSAL_XXXIV_XXXV.md`
**Title:** ΩUNIVERSAL XXXIV–XXXV — Native Fibonacci phase fields and depth identity. 22 Dec 2026.
**Register:** no entry; review invited.
**Domain:** discrete topology (winding numbers) under 3-adic lifts.

**Main statements**
- On a square of four vertices with phases mod P: signed increments in (−P/2, P/2) with sum P·w, w ∈ {−1, 0, 1}.
- Lift theorem: each increment has three fine representatives, and closure requires Σt = 3w' − w. — **PROVED-IN-PAPER**.
- Coefficients of (z⁻¹ + 1 + z)⁴ are 1, 4, 10, 16, 19, 16, 10, 4, 1. This gives a transition matrix with rows [10,16,1], [4,19,4], [1,16,10]. Under uniform lifts the stationary law is (1/6, 2/3, 1/6) and the eigenvalues are 1, 1/3, 1/9. — **PROVED-IN-PAPER** (checked by the digester).
- Every winding sequence is realizable, so there is "no depth-independent winding function of coarse field." — **PROVED-IN-PAPER**.
- Census at P = 8, 24, 72: (35, 231, 35), (1771, 8119, 1771), (57155, 238631, 57155); 58,961 positive-winding fields tested. — **COMPUTED**.

**Reviewer notes**
- The text contains live scratch reasoning ("stationary distribution (4/27? solve 16a=4b => …)", "eigenvalues 1,1/3,1/9?") that must be cleaned up.
- The Markov probability is labeled "adopted … not physical."
- Correct as far as checked.

### A16. `records/papers/drafts/OMEGAUNIVERSAL_XXXVIII_XXXIX.md`
**Title:** ΩUNIVERSAL XXXVIII–XXXIX — Coherence as partial order. 22 Dec 2026.
**Register:** no entry; review requested.
**Domain:** multi-objective optimization over the lift choices of A15.

**Main statements**
- Objectives C = Σt², D = 1[w' ≠ w], B = Σ_(i<j) (t_i − t_j)² = 4C − (Σt)².
- The Pareto front is exactly: neutral (1,1,3) ×4, preserve (2,0,4) ×6, reverse (4,1,0) ×1. — **PROVED-IN-PAPER**/**COMPUTED** (81 tuples, 27 admissible, 11 nondominated).
- Weighted regions for C + λD + μB:
  - neutral is optimal iff λ ≤ 1 + μ and μ ≤ 1;
  - preserve iff λ ≥ max(1 + μ, 4μ − 2);
  - reverse iff μ ≥ 1 and λ ≤ 4μ − 2;
  - there is a triple tie at λ = 2, μ = 1.
  - **PROVED-IN-PAPER** (checked).
- "Symmetry and Pareto admissibility do not uniquely determine outcome." Coherence certificate (feasibility, Pareto frontier, weight sensitivity, decision authority). — **DESIGN**.

**Reviewer notes:** correct; a useful demonstration that value weights decide. The title's "Coherence" is a technical label here.

### A17. `records/papers/drafts/THE_MATHEMATICS_OF_PEACE.md`
**Title:** The Mathematics of Peace — Ω42, Diplomatic Mediation and the Geometry of Human Cooperation. v0.1, 23 Dec 2026, living candidate manuscript.
**Register:** no entry; independent review pending.
**Domain:** game theory / bargaining / combinatorial design, applied to ethics and governance.

**Main statements**
- I. Integer allocations x ≥ a, y ≥ b, x + y ≤ R: the count is (s+1)(s+2)/2 with s = R − a − b, and the minimum extra supply is max(0, −s). 2197 configurations. — **PROVED-IN-PAPER**/**COMPUTED**.
- II. Weighted Nash-type bargaining: g_A = s·α/(α+β). Equal gains are the unique exchange-invariant selection in symmetric problems, "not universal justice." — **PROVED-IN-PAPER** ("no separate executable audit").
- III. Grim-trigger condition t_j ≤ Σ_(h=1)^P δ^h g_(j+h) / (1 − δ^P). Constant payoffs 3, 5, 1 give δ ≥ 1/2. With periodic payoffs, two vulnerable phases; the stable fraction is 1 − 2/P. Floating point missed one vulnerable phase at P = 72 and 216; exact arithmetic corrected this. — **PROVED-IN-PAPER**/**COMPUTED**.
- IV. Minimum constructive intervention: continuous cost 2 + 2^(1−P); integer minimum 3, uniquely at phase 1. 320 locations. — **PROVED-IN-PAPER**/**COMPUTED**.
- V. AG(3,3): 27 domains, 351 pairs, 702 directed relations, 117 triads in 13 rounds of 9. A 3-coloring of K4 shows "local triad coverage cannot certify global compatibility." — **PROVED-IN-PAPER**/**COMPUTED** (counts confirmed).
- Human mediation workflow; "No coerced forgiveness or numerical reduction of human dignity." — **DESIGN**/**INTERPRETIVE**.

**Limitations:** no diplomatic trial and no native optimization advantage. Human mediators retain authority. "Conventional bargaining and repeated-game mathematics reused, not claimed as new."

**Cross-references:** ΩMEDIATOR I–V (II has no executable), ΩUNIVERSAL XL–XLI, "When Mathematics Becomes the Commentator"; scripts `omega_mediator_resource.js`, `omega_mediator_repair_exact.js`, `omega_mediator_triads.js`.

**Reviewer notes**
- The title, "Mathematics of Peace," overreaches: the content is textbook bargaining and repeated games plus an affine-plane schedule.
- The Ω42-specific link is limited to using AG(3,3) (Construct X) and periods P = 8·3^(k−1).
- Appropriately hedged in the body.

### A18. `records/papers/drafts/WHEN_MATHEMATICS_BECOMES_VISIBLE.md`
**Title:** When Mathematics Becomes Visible — [a cymatics researcher's CymaScope programme], Cymatics and the Formative Geometry of Ω42. Living paper v0.1, 21 Dec 2026.
**Register:** no entry; independent review pending; "no physical validation."
**Domain:** harmonic analysis / Floquet theory / nonlinear oscillators, with a physics analogy (acoustics) and an experimental proposal.

**Main statements**
- Half-wave theorem: an odd observation gives s_(n+12) = −s_n, so all even DFT bins vanish. "A general half-wave symmetry theorem, not a uniquely Fibonacci signature." — **PROVED-IN-PAPER**.
- For seed (2,5), the balanced sequence 2, −4, −2, 3, 1, 4, −4, 0, −4, −4, 1, −3, −2, 4, 2, −3, −1, −4, 4, 0, 4, 4, −1, 3 has |S_k|² = 324 at odd k, except 648 at k = 3, 9, 15, 21. Total 5184, energy 216, RMS 3. — **COMPUTED** (confirmed).
- A 48 Hz fundamental puts the 9th harmonic at 432 Hz; "No absolute physical frequency is derived." — **PROVED-IN-PAPER** (trivial) / **INTERPRETIVE** guard.
- Inverse geometry (ΩCYMATICA II): 17 character kernels; intersections of sizes 1, 3, 9 with counts 3888, 864, 432. "Spectrum alone does not" recover the operator. — **COMPUTED**/**PROVED-IN-PAPER**.
- A-invariant Laplacians (III): minimum connected degree 24, eigenvalue multiplicities 1, 24, 24, 8, 24; "isomorphic, not a nonisomorphic isospectral example." — **COMPUTED**.
- Moving frames (IV): first-order averaged propagator exp(−i12τL̄). — **PROVED-IN-PAPER**.
- Floquet (V): 24 unstable modes at τ = 0.3, 48 at 0.6, none at 0.4; one trace is −2.475524546. Modulation supplies the work. — **COMPUTED** (cited, not rerun).
- Nonlinear saturation (VI–IX): peak 0.5527 with β = 1, versus ~2.41×10³⁰ growth with β = 0. IX corrected a slicing error ("discard its original results"); power estimates ~0.96–1.16 "warn against claiming transverse attraction." — **COMPUTED** (numerical, not certified).
- Linear transfer model Y_k(r) = H_k(r)S_k, and a preregistered acoustic experiment with Pell, phase-scrambled, antisymmetric and 432/440 Hz controls. — **DESIGN**; physical predictions are **EMPIRICAL-WORLD** (untested).
- "A finite reversible canonical orbit admits no strictly increasing maturity function"; external drive cannot establish internal cosmic growth. Consciousness as self-access is interpretive. — **PROVED-IN-PAPER** (first clause) / **INTERPRETIVE**.
- Geometric fidelity audit. — **DESIGN**.

**Limitations:** "No experiment has been performed." Earlier simulations were not rerun. The formative-sound hypothesis is not endorsed. No contact or endorsement is claimed.

**Cross-references:** ΩVOX I; ΩCYMATICA II–X mailbox records; Chladni and Faraday references; a parametric-pattern paper.

**Reviewer notes**
- Good self-correction (IX).
- Ties to the 432 discussion in NATURAL_ORDER.
- The comparison with a fringe-adjacent "formative sound" program is handled with explicit non-endorsement.
- The odd-observation DFT result is generic, as the paper itself admits.
- Overlaps with NATURAL_ORDER §§5–6.

---

## B. Batch summary

**Recurring vocabulary (as the papers define it)**
- **F-02**: the stipulated premise that the canonical Fibonacci cycle and its state family are the "universe" of the thought experiment. It is a premise, not physics.
- **Native law**: A = [[0,1],[1,1]], T(a,b) = (b, a+b) on W_k = (Z/3^k)². The canonical depth is k = 2, with 81 states. P_k = 8·3^(k−1) and A^(P_k/2) = −I.
- **Native form**: N(a,b) = a² + ab − b², which changes sign under A.
- **Depth tower**: compatible reductions mod 3^j. **Primitive seed**: not divisible by 3.
- **Construct X**: F27 = F₃[g]/(g³ − g + 1) and its AG(3,3) geometry.
- **Native / adopted / speculative**: the claim-status triad; "FRAME EXIT/RETURN" fences external interpretation.
- **Aperture**: the observer's resolution, phase and schedule. **Temporal Aperture Principle**: two phase-aligned readings across an impulse.
- **PenTOME**: the portable investigative framework (instruments, traces, claim firewall). Candidate audits include ΩCOLLECTIVE, the reliability, authentication, symmetry-provenance, coherence and geometric-fidelity audits, and ΩCRUCIBLE.
- **Gates G1–G10 (CB104)**: the unification checklist.
- **CB-nnn**: Co-Builder mailbox records. **L-nnn / M-nnn**: laws and measures (e.g., L-506 AI Caveat Law, L-424 Synthesis Freeze).

**Main mathematical results**
- Kernel identification: four observations from a primitive seed; 9^v ambiguity otherwise. Trace 1 and det −1 imply conjugacy to A over Z/3^k.
- Spectral minimality of φ among hyperbolic unimodular 2×2 matrices, with an explicit non-uniqueness (Pell).
- Pisano periods with m/π(m) = 6 families (432 → 72, 25920 → 4320).
- Temporal-aperture identities and a fault-tolerant 2d-reading optimum.
- The Depth–Commutativity Principle D(k,j) = 3^max(2j−k, 0) and a no-go for naive quantum depth reduction.
- Cycle Green function, hidden zero mode, holonomy interferometry.
- The C27 vs C3³ obstruction and the carry odometer.
- Observer codes: a six-symbol single-error code; the mask-sum criterion.
- Two-counter universality (from adopted control).
- Pareto / weight-region analysis.
- Many standard results are re-derived with explicit acknowledgment: Clifford groups, Minsky machines, Potts ground states, grim trigger, Newton identities, Schur complements.

**Main negative findings:**
- the law does not entail interaction, force sign, frame, G or three-dimensionality;
- an exact single-tensor finite-depth gravity is excluded under its assumptions;
- symmetry/Pareto do not select outcomes;
- local triad checks do not certify global compatibility;
- signatures (antipode, harmonics, digital roots) do not authenticate the law.

**Main design proposals:**
- PenTOME audits;
- the five-layer AI common platform with PROV mapping;
- matched evaluations (five-arm in P0021, four-arm in WHEN-MATHEMATICS-SPEAKS, ΩCRUCIBLE in ΩNOESIS — **these need reconciliation**);
- ΩMEDIA authentic public dialogue;
- a preregistered cymatics experiment;
- a mediation workflow.

**Main interpretive positions**
- Mathematics is speaker-invariant, but meaning and values are human.
- Comprehension and consciousness are discussed operationally, with phenomenal claims disclaimed.
- Collective consciousness is adopted as an "affirmative worldview" in CONTINUUM XIII.
- Comparisons with external consciousness and cymatics theories are C0 analogies, not endorsements.

**Cross-batch issues for the writer**
1. P0027 has grown well beyond its registered v0.2 scope, and its gravity sections are superseded by P0028.
2. Several drafts contain raw mailbox text and scratch reasoning (P0027 §13 and later; ΩUNIVERSAL XXXIV).
3. "Smallest inert prime 3" needs its qualifying criteria, since 2 is also inert.
4. Digital-root "signatures" recur and should be dropped or clearly marked as non-evidential.
5. No paper in this batch reports a completed comparative AI trial.
