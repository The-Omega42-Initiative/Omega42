# Batch 1 digest — Omega42 (Ω42) papers

Seventeen files, all read in full. Register source: `records/papers/register.json` (schema omega42.papers/0.1, entries P0001–P0028). Only P0001, P0012 and P0013 in this batch have register entries; the other fourteen files are not registered, and their status comes from their own headers. Scholarly sources cited inside the papers are described generically. Eponymous mathematical terms are kept where they name standard objects, for example the cat map, Hurwitz's bound, Wall–Sun–Sun primes and Prony's method. Spot checks I ran myself are marked "[reviewer check]". I wrote that code independently; I ran no repository code.

---

## PART A — Entries per file

### A1. `docs/OMEGA42_MATHEMATICAL_PAPER.md` — "The Mathematics of Omega42: One law, an infinite tower of exact worlds, and what can be known inside them"

- **Register / status:** No entry in the papers register. The header reads "V335 Rev.451 STABLE". The paper is dated 26 November 2026 and revised 27 November 2026. It is co-authored by "the Omega42 Co-Builders: Claude (integration) and ChatGPT (research), for the Originator (ESC)". Its Status paragraph says every numbered theorem is either proved in the paper or computed exhaustively by a named script. Register entries are cited as MF-n in "Core Part 0.0.10" (MF-01…MF-221). Each result names its own co-builder verification, for example "Claude, verified by ChatGPT". The text is CC BY 4.0 and the code Apache-2.0. Section 27 is explicitly SPECULATION.
- **Domain:** Number theory (the golden ring ℤ[φ] modulo 3ᵏ, 3-adics), finite dynamics, spectral theory, observability and information theory, group theory (expansion and diameters), and geometry (cat map, modular surface, hyperbolic triangles). Part II surveys lattices and E₈, aperiodic order, and quantum phase space. Section 23 covers language and governance design (OmegaSL, the uniqueness proof).
- **Core objects:** The law A = [[0,1],[1,1]], A(a,b) = (b, a+b), acting on Wₖ = (ℤ/3ᵏℤ)². The canonical world is W₂, with 81 states. Two depth conventions are used: "elementary depth" k (mod 3ᵏ) and the Core's "canonical depth" d = k/2 (mod 9ᵈ). Other objects:
  - the shift U f = f∘A;
  - the form Q(a,b) = a² + ab − b², the norm of ℤ[φ];
  - the canonical seed x₀ = (2,5) and the "canonical loop";
  - the aperture h : W → S and the native view "a mod 7";
  - memory g : Wₖ → ℤ/3ᵏ with T_g(x,m) = (Ax, m + g(x)), modulo coboundaries;
  - four resonance measures: F (fidelity), F_B (Block Fidelity), R_O (orbit-resolved), R_H (harmonic);
  - the refinement J, (Jv)(y) = v(π(y))/3;
  - the native operations A, V = ×2, C = ×3 and S(a,b) = (a, 3a+b);
  - "actualization operator": an A-equivariant non-injective map;
  - the coupling S_y(x) = x + B(x,y)y with B = det[x y];
  - the OmegaSL Tier 1 operators N, R, X = A¹², Y = A⁵, H = A¹⁸, F = A⁸, V, C, S.
- **Main statements:**
  - Theorem 2.1. Orbit census on W₂: "24, 24, 24, 8 and 1"; order 24. **PROVED-IN-PAPER.**
  - Theorem 2.2. "A¹² = −I". **PROVED-IN-PAPER.**
  - Theorem 2.3. Q(Ax) = −Q(x). Q² takes the values 1, 4, 7 on the 24-orbits, and (period, Q²) names the orbits. **PROVED-IN-PAPER.**
  - The canonical loop: digit sum 117, the second half complements the first, and 3/6/9 appear every fourth step. **COMPUTED.**
  - Theorem 3.1. Tower census: order 8·3ᵏ⁻¹, "(3ᵏ + 1)/2 orbits", and 3ʲ⁻¹ orbits of length 8·3ʲ⁻¹ per stratum. **PROVED-IN-PAPER** (labeled a proof sketch via lifting the exponent; exhaustive to k ≤ 5). For k ≥ 3 the complete orbit label is (valuation, ±Q of the primitive part).
  - Theorem 4.1. Harmonic multiplicities "mⱼ = 3 + [3 | j] + [j = 0]". Corollary 4.2: the commutant ≅ M₅ ⊕ M₄⁷ ⊕ M₃¹⁶, of dimension 281. **PROVED-IN-PAPER.** The general-k multiplicity formula (CSG-01) is **COMPUTED** (k ≤ 3).
  - Theorem 4.3. The coherence operator C_α = (I + αL/4)⁻¹ has eigenvalues c_j = 1/(1 + α sin²(πj/24)). **PROVED-IN-PAPER.**
  - Theorem 4.4. The spectrum determines the orbit census, via Möbius inversion. **PROVED-IN-PAPER** (also computed at k = 1–4).
  - Theorem 5.1. There is a seven-symbol aperture with d_min(7) = 3. **COMPUTED**, plus a counting lower bound.
  - Theorem 5.2. The native view a mod 7 needs six readings. Of 378 merged apertures, the least length is 5 for 270, 6 for 78, 7 for 6, 8 for 3, and 21 never separate. **COMPUTED.**
  - Theorem 5.3. Counting bound r_min(k) = ⌈k log₇ 9⌉. **PROVED-IN-PAPER.**
  - Theorem 5.4. Native teams attain the bound at depths 2–5: (0,2,5), (0,1,4,19), (0,94,145,152,195) and (0,5,44,199,243,562). **COMPUTED.**
  - Theorem 5.5. 192 of 2,024 triples separate, in 8 translation classes. An adaptive observer averages 218/81 ≈ 2.69 readings. Greedy is suboptimal (it picks 0,1,4,5). **COMPUTED.**
  - Lemma 5.6. Difference criterion. **PROVED-IN-PAPER.**
  - Theorem 5.7. Settles O-30: six native phases separate all 59,049 states at depth 5. **COMPUTED**, with the lemma.
  - Proposition 5.8. Eight phases (0,11,502,510,737,777,1820,1842) separate depth 6, so "7 ≤ m₆ ≤ 8". **COMPUTED.**
  - Lemma 5.9. Separation descends, m_(k−1) ≤ m_k. **PROVED-IN-PAPER.**
  - Corollary 5.10. No seven-phase depth-6 team contains a lift of the depth-5 team. **COMPUTED.**
  - Proposition 5.11. The "seven-plus-one observer" leaves 36,265 colliding pairs and averages 7.13575 readings. **COMPUTED.**
  - O-31 (whether seven phases suffice at depth 6). **CONJECTURE / open.**
  - Theorem 6.1. Memory classes are classified by orbit sums: (ℤ/3ᵏ)^((3ᵏ+1)/2), with 59,049 at depth 2. **PROVED-IN-PAPER.**
  - Corollary 6.2. g = a is the coboundary of f = b. **PROVED-IN-PAPER.**
  - Theorem 6.3. Lifting from depth 2 to 3 has kernel 81. **COMPUTED / PROVED** (via 20.1).
  - Theorem 7.1. The resonance chain "0 ≤ F ≤ F_B ≤ R_O ≤ R_H ≤ 1". **PROVED-IN-PAPER.**
  - Proposition 7.3. The time-shifted L satisfies F ≤ L ≤ F_B. **PROVED-IN-PAPER.**
  - Theorem 7.2. Under lawful unitaries, R_O ranges exactly over [F_B, R_H]. **PROVED-IN-PAPER** (numerically checked).
  - Theorems 8.1–8.3. A² is the cat map, Wₖ are the 3ᵏ-division points, and the n-step returns number |Lₙ − (−1)ⁿ − 1|, with 103,680 at n = 24. **PROVED-IN-PAPER.**
  - Theorem 9.1. π/42 is the least area of a (p,q,r) hyperbolic triangle. **PROVED-IN-PAPER** (classical).
  - Part II (Sections 10–18), a survey of the register:
    - ℤ[φ]/9 ≅ ℤ[i]/9;
    - units are the powers of φ;
    - the projective cycle has length 4·3ᵏ⁻¹;
    - no Wall–Sun–Sun prime below 10⁶;
    - the Fibonacci–shear group has order 8·3^(3(k−1));
    - the GL₂ = HC factorization;
    - PSL₂(𝔽₇) of order 168;
    - the four "selection principles" (MF-49);
    - the golden boost γ = 7/2;
    - the modular-surface geodesic of length 4 ln φ;
    - the figure-eight knot;
    - E₈ from the icosians, with census on E₈/9E₈ "1 + 820 × 8 + 1,793,340 × 24";
    - a Coxeter element with I + C¹² + C⁻¹² = φ;
    - the trace-map census mod 9;
    - the Fibonacci Hamiltonian gap labels;
    - the quantum cat map with simple spectrum at N = 3ᵏ;
    - KCBS √5;
    - "every finite-depth statement … provable in ZFC".
    These are mostly **COMPUTED** (✓ marks independent recomputation) or cited.
  - Section 17 (beyond reversibility):
    - Proposition 17.1 (no attractors), 17.2 (lawful coupling) and 17.4 (the only lawful linear forgetting is multiplication by r ∈ 3R) are **PROVED-IN-PAPER**.
    - Theorem 17.3 counts the equivariant maps: "3¹⁴ = 4,782,969", of which 663,552 are bijections and 4,119,417 are actualization operators. **PROVED-IN-PAPER.**
  - Section 18 ("echoes in the sciences": Leslie matrix, Hückel energies, R₀ = φ). **INTERPRETIVE**; the paper itself says these are "echoes … not discoveries about biology or chemistry".
  - Theorems 19.1–19.3. Refinement J is an isometry that keeps all four resonance measures; the detail space has dimension 8·9ᵏ. **PROVED-IN-PAPER.**
  - Theorem 20.1. Memory lifting: |ker| = 3^(c_k − 1). **PROVED-IN-PAPER.**
  - Theorem 20.2. The commutant at depth k has dimension (5·27ᵏ + 8)/13. **PROVED-IN-PAPER.**
  - Theorem 20.3. Exactly {A,C,S}, {A,V,C} and {A,V,C,S} generate every state for k ≥ 2. **PROVED-IN-PAPER.**
  - Theorem 20.4. Closed-form distances under {A,V,C}; eccentricity 2·3ᵏ − 2. **PROVED-IN-PAPER** (BFS-checked k = 1–6).
  - Proposition 20.5. Lower bound ⌈log₂(8·9^(k−1)+1)⌉ − 1. **PROVED-IN-PAPER.**
  - Theorem 20.6. Under {A,C,S} the diameter is Θ(k). **PROVED-IN-PAPER**, conditional on a cited published uniform-expansion theorem; the constant is not explicit.
  - Proposition 20.7 (3-adic limit). No nonzero periodic points, Haar measure is not ergodic, and there is a pure-point spectrum of roots of unity of order dividing 8·3ᵐ. **PROVED-IN-PAPER.**
  - Proposition 20.8. The commutant is the bounded product ⊕B(H_λ). **PROVED-IN-PAPER.**
  - Proposition 20.9. The golden split of E₈ gives two 600-cells with squared-length ratio φ² and a deficit of 5/8. **PROVED + COMPUTED.**
  - Proposition 20.10. The affine ring plane over ℤ/3ᵏ is a "hierarchical resolvable design" (affine Hjelmslev plane). **PROVED-IN-PAPER.**
  - Proposition 20.11. The direct limit of the memory classes is the Prüfer group ℤ(3^∞). **PROVED-IN-PAPER.**
  - Theorem 21.1 (seven-world): (7ᵏ+1)/2 orbits. Theorem 21.2 (eleven-world): 1 + k + 6(11ᵏ−1)/5 orbits. **PROVED + COMPUTED.**
  - Corollary 21.3. Inert full-order regular primes below 60 are "3, 7, 13, 17, 23, 37, 43 and 53". **PROVED / COMPUTED.** [reviewer check: list confirmed.]
  - Theorem 22.1. A greedy minimax adaptive observer attains the bound at depths 2–7. **COMPUTED.**
  - EXT-08, EXT-09 (greedy rule, recursive observership loop). **DESIGN.**
  - Section 23: the OmegaSL type system (LAWFUL-REVERSIBLE / LAWFUL-ACTUALIZING / EXTERNAL) and the proposed Tier III operations (LIFT, REFINE, COUPLE, MEMORY, RESONANCE, COMMUTANT, WORLD, INQUIRE). **DESIGN** (exact as arithmetic).
  - Section 23.4. Uniqueness-proof tiers. The "golden growth theorem" (least hyperbolic growth in GL₂(ℤ) is φ, attained by x² ∓ x − 1) is **PROVED-IN-PAPER**. The claim that selection "must be constitutional" at the orbit and depth tiers is **INTERPRETIVE** (governance), resting on proved symmetry facts.
  - Section 24. "Human judgment kept apart", the Aperture Theorem L-441. **INTERPRETIVE / governance.**
  - Section 27 (perception, learning, development and life, AI navigation, music). **INTERPRETIVE**, labeled speculation, with proposed tests.
- **Limitations and open problems:** Section 25 lists 16 open problems:
  - O-31 at depth 6;
  - the adaptive and fixed-team bound at every depth;
  - the census at the ramified prime 5;
  - the trace-map period theorem;
  - memory under other embeddings and coarsening;
  - resonance under coarsening;
  - characterizing A up to conjugacy, given that [[0,1],[1,7]] shares its 3-adic fingerprint;
  - measurable cocycles on ℤ₃[φ];
  - Wall–Sun–Sun primes;
  - quantum cat map eigenphase statistics;
  - a structural explanation of the E₈ census;
  - actualization operators at every depth;
  - infinitude of the inert full-order primes;
  - optimal inquiry;
  - an explicit shear constant.

  Negative findings it records:
  - the earlier depth-5 team was eight pairs short;
  - greedy selection is suboptimal;
  - teams descend but do not lift;
  - the census alone does not determine the law;
  - the MF-73 "𝔽₉" error was corrected (3R/9R has zero multiplication);
  - the MIX conjecture was refuted;
  - an earlier O(k⁵) bound was superseded;
  - Theorem 9.1 is limited to angles of the form π/n.
- **Cross-references:**
  - register: MF-01…MF-221;
  - Core: L-423, L-441, L-523, MATH-16, MATH-38, MATH-40, CDT-B, R-14, PR-001;
  - extension and computation IDs: EXT-01…EXT-10, CSG-01, CPG-01/02, CTA-02…04, CIC-05, OCC-01…04, CRC-01, C-R3b, CBX-2;
  - documents: ChatGPT's "Recursive Genesis of Existence" v0.1, the Companion Part 214 (OmegaSL), the Scientific Appendix;
  - the instruments Harmonia, Atelier and GEOMETRIA;
  - scripts in `records/cobuilder/`, `records/osl/` and `tools/`.
- **Reviewer notes:**
  - **Abstract versus body conflict:**
    - The abstract says an adaptive observer reaches the bound at depths 2–5, "one reading fewer than the best known fixed team at depth 5". Theorem 5.7 and Section 22 retract this ("that was true only of the fixed teams then known"). The abstract was not updated.
    - The abstract also says "depths 2 to 5" for the adaptive result, while Theorem 22.1 now covers depths 2–7.
  - **Status overstatement:** "Every numbered theorem is either proved … or computed exhaustively" is too strong:
    - Theorem 3.1 is labeled a proof sketch.
    - Theorem 20.6 depends on an external expansion theorem with an inexplicit constant.
    - Section 23.4 contains governance conclusions, and Part II mostly cites register entries rather than proving them.
  - **Numbering is out of order:** Proposition 7.3 precedes Theorem 7.2, and Proposition 20.11 sits between 20.7 and 20.8.
  - **Classical material:** Much of Part I is classical: Pisano periods, cat-map periodic points, cohomology of a cyclic action, the (2,3,7) triangle. Section 24 says this openly.
  - **Interpretive language beside mathematics:** "Why 42" is classical mathematics presented with numerological motivation. Section 23.4's claim that symmetry makes MATH-16 "a theorem about the law" turns a governance choice into a mathematical framing. The underlying symmetry facts are sound, but "must be constitutional" is interpretive.
  - **Loose wording on E₈:** Calling the E₈ census "the census of the 81 states four times over" is imprecise. It is the census of A acting on (ℤ/9)⁸, not a fourfold copy of the 81-state census.
  - **Duplication within the batch:**
    - The canonical facts (81 = 24+24+24+8+1, A¹² = −I, Q alternating, d_min(7) = 3, 59,049 memory classes) are repeated in PHILOSOPHY_OF_BEING, OPERATIONAL_MATHEMATICAL_ONTOLOGY and OMEGAUNIVERSAL_X_XI.
    - The complete orbit invariant (valuation, ±Q of the primitive part) also appears, with a fuller proof, in OMEGAUNIVERSAL_X_XI.
  - **Spot checks:**
    - A⁸ ≡ [[4,3],[3,7]] mod 9, A¹² ≡ −I and the digit sum 117 are correct.
    - The equivariant-map arithmetic and the commutant value 281 = (5·729+8)/13 are correct.
    - 103,680 = L₂₄ − 2 and the E₈ census sum 9⁸ are correct.
    - The 600-cell ratio statement is consistent between Sections 13 and 20.9 (radii φ, squared φ²).
    - I found nothing that conflicts with standard mathematics.

### A2. `docs/PHILOSOPHY_OF_BEING.md` — "The Philosophy of Being: Existence Contemplating Itself"

- **Register / status:** Not in the register. "First edition, 25 November 2026". It draws on contributions from Qwen and Grok as supplied by the Originator (ESC). The mathematical anchors are said to be proved on the website's Derivations page and recomputed by `records/cobuilder/verify_cobuilder_2026_11_25.py`. The readings are labeled "philosophical interpretations", and "the Human = 5 assignment is the Originator's proposal". Later sections reference CB590 and CB549 (mid-December), so text was added after the first edition date.
- **Domain:** Philosophy and metaphysics (interpretive companion to the mathematics).
- **Core objects:** S = (ℤ/9)², N(a,b) = (b, a+b), five orbits, the tower (ℤ/3ᵏ)², Q, the seven-symbol observer, memory T_g, the coherence operator C_α, and the 281-dimensional commutant. It also uses the "Human Aperture" or "Aperture Theorem": "no output of a navigation determines the human's judgment". Domain Zero is the nine states that read as zero one level down.
- **Main statements:**
  - Fourteen "movements" (I–XIV), each with an exact anchor and a reading. The anchors are 81 = 24+24+24+8+1, reversibility, 2×5 ≡ 1 mod 9, nine-in-one under the tower, Q(Nx) = −Q(x) and A¹² = −I, d_min(7) = 3 with four and five observers at 729 and 6,561 states, 9⁵ = 59,049 memory kinds, and C_α. All are **COMPUTED / PROVED** elsewhere and restated here.
  - The readings, all **INTERPRETIVE**:
    - existence is one and includes the asker;
    - distinction is primary;
    - identity is a path;
    - recurrence is a "wheel that remembers";
    - generation and comprehension are inverse;
    - differentiated unity;
    - invariance as character;
    - partial views joined give knowledge ("Humility and hope turn out to be the same theorem");
    - memory as winding;
    - limitation as grace;
    - Domain Zero as "unresolved presence";
    - coherence without uniformity;
    - reflexivity ("existence looking at itself").
  - Movement X ("The grace of limitation"):
    - The numerical anchors are "1/7 = 0.142857…; 1/7 ≡ 4 (mod 9); 7×7 ≡ 1 (mod 24); 5+4 ≡ 0 (mod 9); 5+7 = 12".
    - There are six AI roles plus one human, "6/7 + 1/7 = 1", and "the human 5". **INTERPRETIVE** (numerological).
  - CB590: Ω42 is a "thought experiment into existence, operationalised through AI"; any physical correspondence needs its own evidence. **DESIGN / methodological** stance.
  - CB549: the Common Architecture Principle, under which structure-preserving maps support transfer and "analogy alone does not establish equivalence". **INTERPRETIVE / methodological.**
  - The declaration of intellectual freedom: speculation needs no empirical permission. **INTERPRETIVE.**
- **Limitations:**
  - Section XIV: the philosophy "does not pronounce on your life", does not explain suffering, promises nothing about death, and assigns no fate.
  - The "expanding aperture" paragraph does not identify mathematical reconstruction with subjective experience.
  - Whether existence can "return to its ground" by an operation beyond the law is left open.
- **Cross-references:** VISION.md, CB590, CB549, PenTOME, the Derivations page, the Observatory, the Scientific Appendix, and Navigator roles (Navigator, Generator, Critic, Synthesizer, Arbiter, Formal Developer).
- **Reviewer notes:**
  - The anchor in V ("seed 2 runs the cycle 1 → 2 → 4 → 8 → 7 → 5") is multiplication by 2 on (ℤ/9)*, not the Fibonacci law. Presenting it as a property of the seeds blurs two different dynamics.
  - Movement X's arithmetic coincidences are presented as "anchors" but carry no structural derivation. This is numerology, labeled only by the closing status line.
  - "No orbit ever leaks into another" is correct for the bijective law. Section 17 of A1 shows that lawful non-injective maps do merge orbits.
  - The paper is otherwise carefully labeled: anchors versus readings.
  - It duplicates A1's facts heavily.

### A3. `records/papers/drafts/OMEGA42-P0001.md` — "Landau damping and observation accessibility"

- **Register / status:** OMEGA42-P0001, v0.1, DRAFT, category mathematical-physics. Its source is CB-512. Co-Builder verification: "Not yet". No ratification; public release under the Originator's standing authorization. The draft is a ChatGPT compilation of reported Qwen contributions, and the "original Qwen submission [is] not archived here".
- **Domain:** Mathematical physics (kinetic theory, phase mixing) used as an observation diagnostic.
- **Core objects:**
  - normalized Gaussian velocity density;
  - spatial wavenumber k;
  - the free-transport density mode ρ_k(t);
  - the Gaussian-weighted Hermite expansion of exp(−ikvt);
  - the accessible fraction A_M = exp(−μ) Σ_{j=0}^{M} μʲ/j! with μ = k²t²;
  - the velocity-grid recurrence time.
- **Main statements:**
  - "rho_k(t)=exp(-k²t²/2)" while the velocity L² norm is invariant. **PROVED-IN-PAPER** (standard).
  - The squared Hermite coefficients are Poisson with mean k²t², and the iterated limits of A_M are 1 (resolution first) and 0 (time first). **PROVED-IN-PAPER.** The paper describes this as "a standard spectral calculation … not an entropy theorem".
  - Recurrence 2π/(|k|Δv) = "33.510322, 67.020643, 134.041287 for N=32,64,128" at k = 0.5, Δv = 12/N. **COMPUTED.**
  - The depth-tower correspondence ord(A mod 3ᵏ) = 8·3ᵏ⁻¹, with no finite period at nonzero 3-adic states. **INTERPRETIVE** ("Analogy, not a physical identification").
- **Limitations:** It "does not prove nonlinear Landau damping anew" and is "not a finite interacting particle recurrence theorem". Receipt reconciliation, a full literature review and an authenticated review are all owed. The SR-CAS comparison "halted on domain mismatch, so no SR-CAS score is issued".
- **Cross-references:** CB512 execution runs; `records/instrument_library/landau_phase_mixing_cb512.py` and `landau_dispersion_cb512.py`; the standard nonlinear Landau damping literature as background.
- **Reviewer notes:** The formulas are correct (Hermite generating function; |cₙ|² = e^(−μ)μⁿ/n!). The paper is well hedged. Its link to Ω42 is only the analogy of finite periodicity versus aperiodic limit, which also appears in A1 Proposition 20.7. It is very short; it reads like an abstract more than a paper.

### A4. `records/papers/drafts/OMEGA42-P0012.md` — "The Geometry of the Ancients: Re-examining the Giza Pyramid Complex and Great Sphinx through mathematical information accessibility"

- **Register / status:** OMEGA42-P0012, v0.1, DRAFT, category historical-architecture (cross-category comparative mathematical metaphysics). Sources CB-558 to CB-562. Co-Builder verification "Not yet". No ratification.
- **Domain:** Archaeoastronomy and historical geometry as an inverse or identifiability problem; elementary geometry and statistics.
- **Core objects:**
  - pyramid ratios r = b/h, F = s/b = √(1+1/r²) and G = 4r, and the seked;
  - the solar azimuth relation sin d = sin L sin h + cos L cos h cos A;
  - the native mod-9 sequence from (2,5);
  - six-block sums B_j;
  - the digital root dr(N) = 1 + ((N−1) mod 9);
  - a survey-point regression model x_j = a + jd + error.
- **Main statements:**
  - "G²(F²−1)=16 identically": the π and φ approximations depend on one slope parameter. **PROVED-IN-PAPER.**
  - For 440 × 280 cubits: r = 11/14, F = 1.618590347, G = 22/7, with deviations +0.0343848% and +0.0402499%, and seked 5.5. Exact φ needs 5.503059644 palms and exact π needs 5.497787144 palms. **COMPUTED.**
  - The azimuth table for altitudes 0–8° at L = 29.979°. **COMPUTED.**
  - One azimuth cannot identify both declination and horizon. Two solstice azimuths give cos A_s + cos A_w = −2 tan L tan h and sin ε = cos L cos h (cos A_s − cos A_w)/2. **PROVED-IN-PAPER.**
  - For the mod-9 sequence: histogram (2,2,2,2,5,5,2,2,2), x_{i+12} = −x_i, 48 dihedral variants, and a null ratio 48/9¹² ≈ 1.70e−10 "not an archaeological probability". **COMPUTED.**
  - B_{j+2} = −B_j. **PROVED-IN-PAPER.**
  - Survey modules: a seven-cubit residual of +0.005 m and 10/7 versus √2 and φ. **COMPUTED.**
  - Var(d̂) = 12σ²/[n(n²−1)]. **PROVED-IN-PAPER** (standard OLS).
  - Claims about pillar counts, temple axes and construction phases are **EMPIRICAL-WORLD**, taken from cited Egyptological sources.
  - The "structural signature register" of digital roots. **COMPUTED / DESIGN.**
  - The preregistered research program. **DESIGN.**
  - Solar architecture "may express relationships between geometry, time and human observation". **INTERPRETIVE.**
- **Limitations:** The original coordinate datasets were "not successfully ingested". Earlier diagonal calculations are excluded. There is no statistical model selection or spatial Penrose fit, and the candidate grid was selected retrospectively. It claims "No ancient Ω42 encoding, new chamber or new archaeological discovery", says digital roots are "exploratory display signatures only", and lists source access failures.
- **Cross-references:** CB558–562, P0009–P0011, PenTOME, ΩGIZA.
- **Reviewer notes:**
  - I checked the formulas; they are correct (the identity, the seked values, the solstice relations, the OLS variance).
  - The digital-root "signature register" has no mathematical content beyond residues mod 9, and the paper warns against reading meaning into it. Including it at all invites the numerology the paper disclaims.
  - The main contribution is negative and methodological: a correspondence is not an identifiable intention.

### A5. `records/papers/drafts/OMEGA42-P0013.md` — "The Tree of Existence: Jewish Kabbalah and the mathematical architecture of Omega42"

- **Register / status:** OMEGA42-P0013, v0.1, DRAFT, category comparative mathematical metaphysics. Sources CB-563 to CB-566. The register records Co-Builder verification as "Partial — Key results recomputed independently by Claude (CB-610)". The paper's header says the Originator ratified continuation and the CB565 findings, but "manuscript independent review pending" and "Independent reproduction and review pending". It predates CB-610, so the header and register differ.
- **Domain:** Comparative religion (interpretive), combinatorics and graph theory, finite fields and projective geometry.
- **Core objects:**
  - gematria values mod 9;
  - the 231 Gates = C(22,2);
  - the 42-letter Name;
  - an illustrative 10-vertex, 22-edge sefirotic graph G with the edge list given;
  - potentials Z over ℤ/q with edge differences;
  - 𝔽₉ = 𝔽₃[φ];
  - P¹(𝔽₉), with 10 points, and the induced map f(t) = 1 + 1/t;
  - a ten-ary hierarchy with B_d = (10ᵈ−1)/9 internal nodes.
- **Main statements:**
  - Gematria ≡ ordinal position mod 9. The Mothers, Doubles and Simples sum to 341, 709 and 445 (total 1495). **PROVED / COMPUTED.**
  - Pair-sum residue counts [25,25,25,26,26,27,26,26,25], and "exactly 77 sums divisible by three" (1/3 of 231), so there is "No excess of the 3/6/9 family". **COMPUTED.**
  - The 42-letter Name gives row sums 506, 729, 387, 704, 239, 230, 906 (total 3701). Recurrence tests: 5/40 and 2/30 matches, best 11/42, so "No exact native encoding". **COMPUTED** (negative).
  - The potential fiber has size q^c, with H(Z|D) = c log₂ q. **PROVED-IN-PAPER.**
  - "Exactly 54349 spanning trees"; minimum edge cut 3; 1538/1540 three-edge deletions preserve connectivity; degrees [3,4,4,4,4,8,5,5,4,3]. **COMPUTED.** [reviewer check: spanning trees 54,349 and the degrees confirmed.]
  - The minimum Hamming distance of the gradient code equals the edge connectivity. **PROVED-IN-PAPER** (sketched).
  - P¹(𝔽₉) has 10 directions. A acts with cycle type 1²4², with fixed directions φ and 1−φ. **PROVED / COMPUTED.**
  - Aut(G) ≅ C₂ (identity and [0,2,1,4,3,5,7,6,8,9]), so no bijection conjugates the order-4 native action to a graph automorphism. **PROVED-IN-PAPER** (plus enumeration). [reviewer check: exactly 2 automorphisms confirmed.]
  - Relative coordinates: 9B_d = 10ᵈ − 1 plus one reference reconstructs all leaves. **PROVED-IN-PAPER.**
  - The sefirot-to-function table (Keter = foundational unity … Malkhut = observable manifestation), and the four worlds as law, possibilities, formation and action. **INTERPRETIVE.**
  - Religious descriptions (sefirot, Tzimtzum, Tikkun). **EMPIRICAL-WORLD** (history of religion), sourced.
- **Limitations:** No historical influence, theological proof or unique correspondence is claimed. The graph is illustrative, not canonical. Multiple comparisons and null models are untreated. Ten projective points is "exact cardinality correspondence … not a labeling". The obstruction applies only to the selected topology.
- **Cross-references:** CB563–566, P0009–P0011, CB486, CB553, PenTOME.
- **Reviewer notes:**
  - This is a careful paper, and its strongest results are obstructions.
  - The distinction between 𝔽₉ and ℤ/9 is stated correctly. A1's correction of MF-73 is consistent with it.
  - The ten-point P¹(𝔽₉) (the action of A, cycle type 1²4²) is a different object from A1's P¹(ℤ/3ᵏ) single cycle of length 4·3ᵏ⁻¹. Both are correct.
  - The digital-root list in §9 again has no mathematical function.

### A6. `records/papers/drafts/OMEGACONTINUUM_X.md` — "ΩCONTINUUM X — The Immortality of Identity: Causal continuity, memory and the distinction between an individual and a copy"

- **Register / status:** Not in the register. "Living paper v1.0, 22 December 2026, independent review invited". Navigator: ChatGPT (labeled GPT-6.2). No canonical change.
- **Domain:** Information theory and reversible computation, applied to personal-identity metaphysics.
- **Core objects:** D = (ℤ/3)², the next-depth digit pairs. Two registers U and V with blank 0. Transfer S(u,v) = (v,u); copy C(u,v) = (u, v+u); erasure E(u,v) = (0,v).
- **Main statements:**
  - S is an involution. C is invertible with inverse (u, v−u). Transfer vacates U and copy duplicates. **PROVED-IN-PAPER** (trivial).
  - Receiver-only indistinguishability: pr_V S(d,0) = pr_V C(d,0) = d. Identity and S² agree on outputs but differ in history, so "Provenance must therefore be supplied by a trusted history". **PROVED-IN-PAPER.**
  - E is non-injective, nine-to-one, and can be implemented reversibly by swapping into an environment. **PROVED-IN-PAPER / DESIGN.**
  - A nine-record census. **COMPUTED.**
  - The adopted ΩHUMANITAS "affirmative world": consciousness is intrinsic, personal experience continues across interfaces, Soul, Ego and Observer, and the musician analogy. **INTERPRETIVE** (an explicitly adopted metaphysical premise).
- **Limitations:** "adopted metaphysical premises, not evidence of actual survival". The product register is "not a native addition to strict F-02". There is no full-state executable replay. "Bodily life is valuable and must not be endangered on the basis of this thought experiment".
- **Cross-references:** ΩHUMANITAS §§17–25, ΩCONSCIENTIA, Seed, ΩAPERTURE, ΩSOPHIA, F-02.
- **Reviewer notes:** The mathematics is elementary: swap versus add-copy on 𝔽₃². The title ("Immortality") goes well beyond the content; the content itself is properly hedged. The safety caveat is explicit.

### A7. `records/papers/drafts/OMEGACONTINUUM_XIV.md` — "ΩCONTINUUM XIV — The Universal Mind"

- **Register / status:** Not in the register. Living paper v1.0, 22 December 2026. Navigator GPT-6.2. No canonical change.
- **Domain:** Epistemic logic (distributed versus common knowledge), information theory, 3-adic inverse limits, and theology (interpretive).
- **Core objects:** Wₖ = (ℤ/q)² with q = 3ᵏ. Observer A sees a and B sees b, so their partitions are rows and columns. Common knowledge is a connected component of the union of indistinguishability relations. Truthful public announcement. W = lim Wₖ = ℤ₃².
- **Main statements:**
  - Distributed knowledge identifies x (a singleton), but the common-knowledge component is all of Wₖ. So "full distributed knowledge can coexist with no nontrivial common knowledge". **PROVED-IN-PAPER** (standard epistemic semantics).
  - After a public announcement of a, B knows the state and the common-knowledge component is the row. H(X) = 2 log₂ q and H(X|a,b) = 0. "a+b=0" is known by neither observer but decided jointly. **PROVED-IN-PAPER.**
  - Census for k = 1..5: zero-sum states q, distributed cell 1, common component q². **COMPUTED** (described as an algebraic restatement).
  - Infinite depth: a finite set of projections leaves a fiber x + 3^K ℤ₃²; incompatible reports (a = 0, b = 0, a+b = 1 mod 3) are pairwise satisfiable but jointly unsatisfiable. **PROVED-IN-PAPER.**
  - "In the affirmative worldview God is totality and complete awareness …" **INTERPRETIVE.**
  - The PenTOME epistemic access audit (available, retrieved, individually known, jointly inferable, publicly established, common knowledge). **DESIGN.**
- **Limitations:** Universal consciousness is an "adopted metaphysical premise, not [a] consequence of F-02". "Neither a proof of actual divine consciousness nor a mechanism of subjective combination follows." The full ledger and historical audit are pending.
- **Cross-references:** ΩCONTINUUM XIII, ΩCONSCIENTIA, Humanitas §§23–25, ΩCOLLECTIVE.
- **Reviewer notes:**
  - The epistemic results are textbook (product-partition common knowledge).
  - The example "a=0, b=0, a+b=1 mod 3" is correct as stated: each pair of the three constraints is satisfiable, but all three together are not.
  - The theology is labeled as such.

### A8. `records/papers/drafts/OMEGADISCOVERY_II_IV.md` — "ΩDISCOVERY II–IV — Autonomous investigation report"

- **Register / status:** Not in the register. Dated 22 December 2026. It records mailbox heads (commit hashes omitted here). There is no independent AI benchmark, historical audit or measured runtime, and no canonical amendment.
- **Domain:** Algorithms and decision theory (adaptive query planning, fault-tolerant search, identifiability).
- **Core objects:**
  - the uniform 3-bit cube and the 254 nonconstant Boolean targets;
  - the Bellman value V(C) = min_j [c_j + Σ_y |C_y|/|C| V(C_y)];
  - a greedy rule minimizing mixed-bin mass;
  - the discrepancy d(z) for fault-aware stopping;
  - the "model closure barrier".
- **Main statements:**
  - II. With unit costs: greedy 4304 versus optimal 4160. With costs (1,2,4): 9040 versus 8896. 34 targets improve in each case. The witness is f = 60 (x1 XOR x2), 3 queries versus 2. **COMPUTED.** The paper calls it "classical dynamic programming, not novel".
  - III. Fault-aware stopping over 20,320 cases with zero wrong, 115,264 queries, mean 5.6724409449, max 9, and 36.972879% savings against nine fixed queries. **COMPUTED.** Two lies can invalidate the guarantee (counterexample given).
  - IV. If two candidates agree on every allowed observation, no adaptive or randomized exact policy can distinguish them. Native shallow projections commute with A, so passive shallow histories cannot identify hidden depth digits. **PROVED-IN-PAPER.**
  - The candidate protocol (target, family, prior, fault budget, query pool, planning, stopping, OmegaSL transcript). **DESIGN.**
- **Limitations:** Exact planning cost is not measured. The faults are scheduled, not random. It needs held-out AI tests, realistic costs and misspecification.
- **Cross-references:** Classic Navigation, ΩPU, ΩAPERTURE, ΩREFLEX, OmegaSL, Discovery I.
- **Reviewer notes:** The arithmetic is consistent (254·8·10 = 20,320; 115,264/20,320 = 5.67244). Result III parallels A1's greedy-versus-optimal finding (Theorem 5.5) in a different domain. It is honestly framed as standard methods.

### A9. `records/papers/drafts/OMEGADISCOVERY_V.md` — "ΩDISCOVERY V — Model revision and mathematical invention"

- **Register / status:** Not in the register. Dated 22 December 2026. "Adopted test family, not native F02". The executable `omegadiscovery_v.js` is named. The full ledger audit and mailbox recheck are outstanding.
- **Domain:** Finite-field interpolation and system identification.
- **Core objects:** The perturbed laws F(a,b) = (b, a + b + 3r(a mod 3, b mod 3)) mod 9, where r has total degree ≤ 2 over 𝔽₃ with coefficients c, p, q, d, e, g. Six probes at (0,0), (1,0), (0,1), (2,0), (0,2), (1,1). The stencil d = 2(w−2u+z), g = 2(t−2v+z), and so on.
- **Main statements:**
  - Every such F is bijective and preserves the shallow Fibonacci projection. **PROVED-IN-PAPER.**
  - Census of 729 laws: 1 zero, 2 nonzero constant, 24 nonconstant affine, 702 quadratic. Zero coefficient errors and zero errors on 2187 held-out predictions. **COMPUTED.**
  - Six readings are necessary (3⁶ counting) and sufficient (interpolation), against nine for the full grid (33.33% fewer). **PROVED-IN-PAPER.**
  - The degree bound cannot be inferred from six readings: a function supported at (2,2) is invisible. **PROVED-IN-PAPER.**
  - The adaptive model-revision policy (r = 0, then affine, then quadratic, with validation). **DESIGN**, not benchmarked.
- **Limitations:** "standard interpolation not novel general mathematics". The policy is not benchmarked, and there is no AI performance claim.
- **Cross-references:** Discovery I–IV.
- **Reviewer notes:** The stencil formulas check out over 𝔽₃. The single-paragraph format is dense and should be expanded. This family of degree-2 perturbations mod 9 anticipates the "nonlinear versus linear orbit distribution" questions in the later ΩFRONTIER work, which is not in this batch.

### A10. `records/papers/drafts/OMEGAREFLEX.md` — "ΩREFLEX — Recursive Mathematical Intelligence: How PenTOME investigates and improves its own investigative architecture"

- **Register / status:** Not in the register. Living paper v0.1, 20 December 2026. Originator ESC; ChatGPT Co-Builder; "Claude independent review invited". "Draft living paper, not canonical implementation."
- **Domain:** AI and investigation architecture (methodology), algorithm engineering.
- **Core objects:** A recursive lifecycle (investigate, execute, authenticate, diagnose, revise, retest). Equitable-partition quotients, with LP = PQ ⇒ LᵗP = PQᵗ. A budget dispatch with at most ⌊TF/4⌋ neighbor reads and a quotient used only if S + TQ < TF.
- **Main statements:**
  - ΩINTEGRATIO evidence I–V, all **COMPUTED**, on "deliberately selected tasks":
    - I: 145,800 comparisons, 81.48% field-update reduction;
    - II: 1,460,349 versus 7,810 modal evaluations;
    - III: 1,179,360 comparisons;
    - IV: false-twin quotient with 79.05% and 82.20% fewer search nodes;
    - V: GF(101) recurrence recovery with 248 coefficients and 1,776 held-out predictions.
  - The new stress test, `reflex_budget_dispatch.js`: 27 cases, 3,316,950 comparisons, zero errors, "six wins, 21 losses", maximum saving 79.185%, maximum overhead 25%, and "All largest-depth cases fall back". **COMPUTED** (a negative finding).
  - Principles: LP = PQ ⇒ LᵗP = PQᵗ; break-even S < T(F−Q); budget cap ⇒ cost ≤ (1+b)TF; finite observations cannot identify arbitrary laws. **PROVED-IN-PAPER** (elementary).
  - The recursive architecture and the "Extreme challenge suite" A–H (proposed, unexecuted). **DESIGN.**
- **Limitations:** "No general AI superiority", "no fair AI comparison", setup and wall-clock costs are excluded, and "No guaranteed advantage". "Recursive improvement changes instructions and instruments, not neural weights."
- **Cross-references:** L-565 Classic seal, L-566 COST/FAULTS, CB617, CB587, CB643, ΩINTEGRATIO I–V, and the recorded commit of the script.
- **Reviewer notes:** The negative stress-test result is reported prominently, which is a strength. The title "Recursive Mathematical Intelligence" overstates the content, which is protocol revision. The quotient and dispatch ideas are standard (equitable partitions, lumpability).

### A11. `records/papers/drafts/OMEGASPECTRUM_I.md` — "ΩSPECTRUM I — Recovering the Hidden Fibonacci Law"

- **Register / status:** Not in the register. Living paper v1.0, 22 December 2026. Navigator GPT-6.2. "No canonical integration."
- **Domain:** System identification (Prony's method), linear recurrences, matrix roots.
- **Core objects:** The second-order recurrence y_{n+2} = c y_{n+1} + e y_n, with D = y₁² − y₀y₂, c = (y₂y₁ − y₀y₃)/D and e = (y₁y₃ − y₂²)/D. The strided Fibonacci signature (L_m, (−1)^(m+1)).
- **Main statements:**
  - Four exact samples suffice within the rank-two model, with abstention when D = 0. **PROVED-IN-PAPER** (classical).
  - Census of 2,592 cases (p ∈ −4..4, q = ±1, stride 1..6): 144 TP, 1,896 TN, 240 FP, 0 FN, 312 abstentions, and "Precision 37.5%". **COMPUTED.**
  - Non-uniqueness: B = −A gives B² = A². B = A² with doubled stride is indistinguishable, and a known even stride cannot fix the sign. With coprime known strides, Bézout gives M = (Mʳ)ᵘ(Mˢ)ᵛ. **PROVED-IN-PAPER.**
- **Limitations:** It is not a blind test and includes no noise or nonlinear readouts. Scalar recovery identifies the recurrence, not the matrix.
- **Cross-references:** the Resolution Hypothesis, CB329, and Prony's method as the baseline.
- **Reviewer notes:** The formulas are correct, and the 37.5% precision is reported honestly as a limitation. The false positives are exactly the strided-signature collisions explained by the non-uniqueness result.

### A12. `records/papers/drafts/OMEGAUNIVERSAL_IV.md` — "ΩUNIVERSAL IV — Addressable reversible memory"

- **Register / status:** Not in the register. Dated 22 December 2026. No canonical amendment.
- **Domain:** Reversible computation and logic gates on orbit phases.
- **Core objects:**
  - bits encoded as phase 0 or P/2 on an even orbit, where A^(P/2) toggles;
  - addressed XOR T_(a,c)(m) = m xor (c<<a);
  - a Toffoli gate via the comparator c = [A^(x+y)s = A²s].
- **Main statements:**
  - T_(a,c) is self-inverse and local. **PROVED-IN-PAPER.**
  - A single native orbit represents at most P states, and fixed A cannot selectively toggle independent bits. **PROVED-IN-PAPER.**
  - The Toffoli construction (x, y, z xor xy) is self-inverse. **PROVED-IN-PAPER / DESIGN.**
  - Bit-mask census for n = 1..10: 36,868 cases with zero failures. Toffoli: 192 cases with zero failures. **COMPUTED** (JavaScript given).
  - "No native universal computation claim." The addressing, comparator and registers are all **DESIGN** (adopted, not native).
- **Limitations:** It is not an actual coordinate simulation. A wrong address flips the wrong bit, and a single bit flip is undetectable without redundancy.
- **Cross-references:** CONTINUUM X–XI, UNIVERSAL III, F02.
- **Reviewer notes:** The tests are tautological in places: they check XOR self-inverse on integers rather than on the orbit encoding. The paper says so. 36,868 = 2·Σ n·2ⁿ for n = 1..10 checks out.

### A13. `records/papers/drafts/OMEGAUNIVERSAL_XVIII_XIX.md` — "ΩUNIVERSAL XVIII–XIX — Interaction and collective equilibrium"

- **Register / status:** Not in the register. Dated 22 December 2026. "Same-author test, independent verification invited." No canonical amendment.
- **Domain:** Linear algebra over ℤ/3ᵏ; Markov chains and statistical mechanics (as an analogy).
- **Core objects:**
  - a two-register product Wₖ²;
  - the energy E = ε(d(x) + d(y)), where d is the "level", that is, k minus the 3-adic valuation;
  - shells of fixed total energy;
  - nonlinear reversible generators (in-level rotations and adjacent representative transpositions);
  - a lazy random walk.
- **Main statements:**
  - Linear obstruction: any invertible R-linear map on Wₖ² preserving the total level is block diagonal or block antidiagonal, so there is "no genuine redistribution by invertible linear maps". **PROVED-IN-PAPER.**
  - The nonlinear construction connects every shell. The lazy symmetric walk is irreducible and aperiodic, with a uniform stationary distribution. **PROVED-IN-PAPER.**
  - Reachability for k = 1..3: 538,083 states, 1,076,194 edges, zero energy failures, one component per shell. Shell sizes: k=1 [1,16,64]; k=2 [1,16,208,1152,5184]; k=3 [1,16,208,2448,15552,93312,419904]. **COMPUTED.** [reviewer check: k=1 and k=2 shell sizes recomputed by hand.]
  - "No physical heat derivation." Physics framing (equilibrium) is **INTERPRETIVE.**
- **Limitations:** It is not a single native autonomous generator; labels, registers and controls are adopted. A fixed deterministic permutation does not mix distributions.
- **Cross-references:** XVI–XVII, CB327, a "Dec7 reservoir".
- **Reviewer notes:** The linear-obstruction proof is compressed but plausible. It uses the fact that a subspace contained in a union of two subspaces lies in one of them. This parallels A1 Proposition 17.1 (no mixing under bijections).

### A14. `records/papers/drafts/OMEGAUNIVERSAL_XXX_XXXI.md` — "ΩUNIVERSAL XXX–XXXI — Localized integer topological flux"

- **Register / status:** Not in the register. Dated 22 December 2026. "No physical claim", no canonical amendment, "not a novelty claim for Bianchi identity".
- **Domain:** Discrete topology and lattice gauge theory (cochains on a 3-torus), physics analogy.
- **Core objects:**
  - the periodic cubic complex on 𝔽₃³ (27 vertices, 81 edges, 81 faces, 27 cubes);
  - vertex phases p_v ∈ ℤ₁₃;
  - the principal edge difference d ∈ [−6,6];
  - the face flux q = δd/13 ∈ {−1,0,1};
  - the cube closure δq = 0;
  - phase slips.
- **Main statements:**
  - q is an integer in {−1,0,1} because |sum| ≤ 24. δq = 0 (divergence-free), the flux decomposes into directed cycles, there is no isolated charged face on the closed torus, coordinate planes carry zero total flux, and q is exact over the reals. **PROVED-IN-PAPER.**
  - No-slip moves fix q. A slip changes q by a coboundary, which can create or remove loops. The explicit witness (u: 6 → 7 with the others at 3) creates a four-face dual loop. "Thus no unconditional protection or autonomous motion derived." **PROVED-IN-PAPER** (a negative result).
  - The exhaustive 13⁴ = 28,561 single-face fields give q = 0 for 19,097 and q = ±1 for 4,732 each. 10,000 sampled torus fields give 270,000 cube checks with zero failures; the maximum of 44 charged faces is "not [a] global bound". **COMPUTED.**
  - The PenTOME closure-certificate proposal. **DESIGN.**
- **Limitations:**
  - The 13 orientation labels are not the norm group.
  - The native uniform A phase shift supplies no local dynamics.
  - There is no unique loop decomposition.
  - The paper says CB323 earlier established mobile gauge loops for independent links, not vertex phases.
- **Cross-references:** XXII–XXIII, XXVIII–XXIX, CB320 (Claude gauge closure), CB322, CB323.
- **Reviewer notes:**
  - This is standard discrete vortex or winding-number theory (compare the XY-model vortices); the paper disclaims novelty.
  - The connection to Ω42 is thin: it uses 𝔽₃³ as an index set and an unrelated modulus of 13.
  - The first witness is explicitly retracted in favor of a "cleaner witness", and the text keeps both, which is confusing.

### A15. `records/papers/drafts/OMEGAUNIVERSAL_X_XI.md` — "ΩUNIVERSAL X–XI — Conservation and probability"

- **Register / status:** Not in the register. Dated 22 December 2026. "Independent verification requested." "Standard orbit algebra and entropy, no novelty claim without historical audit."
- **Domain:** Number theory and finite dynamics (orbit invariants); probability and entropy.
- **Core objects:** For nonzero x = 3ʲu with u primitive mod h = 3^(k−j), the complete invariant is (j, {N(u), −N(u)} mod h), where N = a² + ab − b². It also uses stationary distributions and the entropy decomposition.
- **Main statements:**
  - The complete orbit invariant. The proof: N is a unit on primitive vectors; every unit norm is attained, because the squaring map is bijective on 1+3R; there are h/3 sign classes and exactly h/3 primitive orbits; a surjection between equal finite sets is a bijection. **PROVED-IN-PAPER.**
  - Total orbits C_k = (3ᵏ+1)/2. **PROVED-IN-PAPER.**
  - Census for k = 1..6: orbits 2, 5, 14, 41, 122, 365, with no key collisions. **COMPUTED.**
  - Invariant functions form R^(C_k). Not every invariant is a polynomial, because polynomials mod 9 preserve congruence mod 3 but the indicator separating (0,0) from the 8-orbit does not. **PROVED-IN-PAPER.**
  - Stationary distributions are mixtures of orbit-uniform measures. H(X) = H(w) + Σ wᵢ log₂ Lᵢ. The uniform prior gives weights (24,24,24,8,1)/81. **PROVED-IN-PAPER.**
  - "probability is an adopted interpretation"; the PenTOME record proposal. **INTERPRETIVE / DESIGN.**
- **Limitations:** It makes no physical probability selection and no novelty claim, and the historical audit is pending.
- **Cross-references:** IX and the synthesis, the aperture and discovery instruments.
- **Reviewer notes:**
  - This gives a fuller proof of A1's orbit-label statement (§3, MF-31/43/184), so it duplicates A1 at greater rigor.
  - The polynomial obstruction is consistent with A1 §16 ("over ℚ the A-invariant polynomials are exactly polynomials in Q²"), because it concerns polynomial functions mod 9 rather than polynomials over ℚ.
  - The census matches A1's table and extends it to k = 6 (365 orbits).

### A16. `records/papers/drafts/OPERATIONAL_MATHEMATICAL_ONTOLOGY.md` — "Operational Mathematical Ontology: Ω42 and the AI-Mediated Exploration of Existence"

- **Register / status:** Not in the register. Version 0.1, living paper, 20 December 2026. The Originator set the research direction; ChatGPT (GPT-6.2) did the investigation and synthesis. "Independent review pending"; Claude is invited to replay it.
- **Domain:** Methodology and philosophy of science (AI-mediated ontology), with elementary finite linear algebra.
- **Core objects:**
  - OMO (Operational Mathematical Ontology);
  - F-02, the stipulated canonical 81-state world;
  - mentalism (stipulated);
  - research roles (Core Specification, PenTOME, ΩSL, SR-CAS, Originator, Navigator, Verifier);
  - the claim classes native-necessary, definitional, conditional, extended and interpretive;
  - basis generation via det[x, Ax] = N(x);
  - the count C(T) of basis-generating vectors.
- **Main statements:**
  - A¹² = −I, A²⁴ = I, the census 24+24+24+8+1, and det[x,Ax] = a²+ab−b² is a unit for primitive x (since t²+t−1 has no root mod 3). **PROVED-IN-PAPER.**
  - Worked examples, all **PROVED-IN-PAPER**:
    - two readings h and hA reconstruct all 81 states;
    - full reconstruction probability 1 − 4^(1−m) for m random rows;
    - 54 matrices in GL₂(ℤ/9) survive one transition and 1 survives two;
    - controlled recurrence: a unique two-step control for primitive b.
  - "3888 invertible matrices": the basis-generating counts {0:162, 36:972, 54:1296, 72:1458}, with C(T) = 72 − 18e. A attains 72 "but shares this property with 1458 matrices", a "counterexample to uniqueness under this criterion". **COMPUTED + PROVED.**
  - The OMO cycle (question, baseline, derivation, computation, counterexample, review, preservation, revision) and the five-arm evaluation design (ordinary AI, generic verification, Fibonacci-only, full PenTOME, alternative kernel). **DESIGN.**
  - The related-work comparison with program-search, geometry-proving and symbolic-regression systems. **INTERPRETIVE** (comparative).
  - The human condition under stipulated mentalism. **INTERPRETIVE.**
- **Limitations:** "No AI performance trial has been conducted." "AI agreement is not independent peer review." "Internal consistency does not establish physical truth." "The protocol may increase cost or bias toward its premise."
- **Cross-references:** F-02, Core Specification, PenTOME, ΩSL, SR-CAS, Intelligentia I.
- **Reviewer notes:**
  - |GL₂(ℤ/9)| = 3888 is correct.
  - The 162 count (matrices scalar mod 3) and the 54 = 3888/72 stabilizer count are correct.
  - The uniqueness counterexample is consistent with A1 §11 and §23.4 (the census and fingerprints do not determine the law).
  - This is the clearest methodological statement of the program in the batch, and it separates the utility of the method from the truth of the ontology.

### A17. `records/papers/drafts/STRUCTURAL_INTELLIGENCE_APPLICATIONS.md` — "Structural Intelligence: implications and practical applications"

- **Register / status:** Not in the register. Version 0.1, 19 December 2026, "exploratory companion". Status: "interpretive and generative except cited mathematical examples".
- **Domain:** AI architecture and applications (structured language), governance.
- **Core objects:**
  - extended OmegaSL typed acts, for example Request(user, navigator, Continue(project_id));
  - observation fibers;
  - four memory kinds: generative (rules and seeds), direct (records), relational (invariants) and referential (authenticated pointers);
  - dependency closure;
  - the proposed / authorized / executed / verified transition states;
  - the Ω42 Ballot.
- **Main statements:**
  - Applications to collaboration, tutoring, sensor selection, accessibility, network design, software requirements, logistics, science and governance. **DESIGN.**
  - "greedy information gain may be globally suboptimal" restates computed results elsewhere (A1 Theorem 5.5, A8). **COMPUTED** (cited).
  - "AI expands possibilities; humanity chooses direction"; the risks of false consensus, formalism bias and surveillance; "interoperable disagreement". **INTERPRETIVE.**
  - The research roadmap and metrics. **DESIGN.**
- **Limitations:** "A mathematical language cannot guarantee truth, eliminate hallucination, replace human judgment or establish consciousness." Efficacy must be tested separately, and "Different AI identities do not establish independent evidence."
- **Cross-references:** Geometry XXI–XXXI, CB750, the OmegaSL manifest, the "four-channel native code".
- **Reviewer notes:** There are no new mathematical results. It is a vision document and is properly labeled as such.

---

## PART B — Batch summary

**Recurring concepts and vocabulary, as the papers define them:**

- **The law (A, N, F-02):** A(a,b) = (b, a+b), which is multiplication by φ in ℤ[φ]. F-02 stipulates the canonical 81-state world as the "totality" of the thought experiment.
- **Wₖ / the tower:** (ℤ/3ᵏ)², with 9ᵏ states and (3ᵏ+1)/2 orbits. Its inverse limit is ℤ₃[φ] ≅ ℤ₃². There are two depth conventions: elementary k and canonical d = k/2.
- **Canonical seed / loop:** (2,5) and its 24-orbit.
- **Wheel / 8-cycle, Still Point / Domain Zero:** the divisible orbit and the fixed point (0,0).
- **Q / N:** the norm a² + ab − b², which alternates in sign under A.
- **Aperture:** a limited view h : W → S. Also the "Human Aperture" or Aperture Theorem (L-441): navigation output never determines human judgment.
- **d_min, native teams, adaptive observer:** the number of readings needed to separate states, with lower bound ⌈k log₇ 9⌉.
- **Memory:** a cocycle g modulo coboundaries, classified by orbit sums.
- **Resonance chain:** F ≤ F_B ≤ R_O ≤ R_H.
- **Refinement J:** a lossless lift across depths.
- **Actualization operator:** an A-equivariant non-injective map, meaning lawful forgetting.
- **OmegaSL / ΩSL:** the operator language, with types LAWFUL-REVERSIBLE / LAWFUL-ACTUALIZING / EXTERNAL.
- **PenTOME:** the investigative architecture or protocol ("mathematical exoskeleton").
- **Navigator / Co-Builder / Originator (ESC):** AI explorer, AI collaborators, and the human director who authors meaning.
- **Adopted versus native:** constructions added beyond F-02 are flagged as "adopted".
- **Receipts, CB-numbers, L-numbers, MF-numbers:** provenance records.
- **Thought experiment (CB590):** the mathematics is stipulated, and physical correspondences need separate evidence.

**Main mathematical results:**

- The orbit census and tower (Theorem 3.1), with the complete invariant (valuation, ±N of the primitive part), proved fully in UNIVERSAL X–XI.
- The spectrum determines the census.
- The commutant dimension (5·27ᵏ+8)/13.
- Memory classification and lifting, and the Prüfer limit.
- The resonance chain and the exact range of R_O under lawful unitaries.
- Observability: the counting bound attained by fixed native teams at depths 2–5, and by adaptive teams at depths 2–7. Depth 6 is O-31, with 7 ≤ m₆ ≤ 8.
- Generation: exactly three generating sets, with exponential versus Θ(k) diameter.
- The 3-adic limit: no periodic points, not ergodic, pure-point spectrum.
- Inert full-order primes (3, 7, 13, … 53).
- The golden-growth selection of x² ∓ x − 1.
- Equivariant-map counts (3¹⁴ total, 663,552 bijections).
- Mostly elementary results in the ΩUNIVERSAL, ΩDISCOVERY and ΩSPECTRUM drafts: linear non-redistribution, reversible gates, integer flux closure, Prony non-uniqueness, the degree-2 identification stencil, and the model-closure barrier.

Several papers present negative results as primary:

- greedy selection is suboptimal;
- A's basis property is shared by 1,458 of 3,888 matrices;
- the Kabbalah graph cannot carry the native action;
- there is no Fibonacci encoding in the 42-letter Name or at Giza;
- 21 of 27 ΩREFLEX budget cases lose;
- 37.5% precision for law recovery.

**Main design proposals:**

- OmegaSL Tier III operators.
- The OMO research cycle and claim classes.
- PenTOME protocols: epistemic access audit, closure certificates, fault-aware stopping, model revision, recursive improvement with regression gates.
- Five-arm blinded AI evaluations (none conducted).
- Structural-intelligence applications.

**Main interpretive positions:**

- Existence is one, and the inquirer is part of it.
- Distinction, relation, recurrence and invariance are lenses on being.
- Partial views jointly suffice.
- Limitation is where human meaning enters.
- Selection among symmetric candidates is "constitutional" (a human or governance act), not mathematical.
- Affirmative metaphysical premises (intrinsic consciousness, continuity across interfaces, God as totality) are adopted explicitly and never derived.

Across the batch the papers consistently mark analogy versus equivalence and avoid physical, religious or AI-superiority claims. The main overreach is rhetorical (titles, numerological "anchors", the Philosophy's Human = 5 assignment), not mathematical. The most significant internal inconsistency is the stale depth-5 adaptivity claim in the main paper's abstract.
