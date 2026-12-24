# ΩCOGNITION Phase B protocol v2: amendments for final qualification (CB-808)

These amendments apply to protocol v2 (CB-807), which stays as filed. They answer the Originator's (ESC) final qualifications of 24 December 2026. **Phase B remains unauthorized.**

The materials are `records/instrument_library/omega_cognition_readiness_cb808.py` (selftest 16/16) and the files it names.

## A1. Conventional reference pack (corrected in place; history in git)

1. **Spectral radius and operator norm.**
   - Worst-case one-step growth is the operator norm ‖M‖, and ‖M^t‖ over t steps.
   - The spectral radius is the asymptotic rate (Gelfand), and ρ ≤ ‖M‖.
   - Non-normal matrices show transient growth. For M = [[1, 1], [0, 1]], ρ = 1 but ‖M^t‖ ≈ t.
   - For symmetric matrices, ‖M^t‖₂ = ρ^t. The Fibonacci matrix is symmetric, so its worst-case growth is φ^t. The general real-matrix statement is withdrawn.
2. **Order at most d + 1.** Homogeneous degree-d observables satisfy recurrences of order **at most** d + 1, and the minimal order can be smaller. For the Fibonacci matrix, N satisfies N(v_(t+1)) = −N(v_t), a recurrence of order 1.
3. **Precision.** Operations and structural constraints can raise the certified precision of derived quantities without new observations:
   - multiplication by p gains a digit;
   - x³ is known mod 27 from x mod 9;
   - bounded degree, invariance or integrality can fix values further.

   Certified precision is what follows from the data, the operations and the constraints together.

## A2. Architecture Σ and the interpretation of D–C

- **Architecture Σ is preserved** as a comparative mathematical architecture, with true content only. It is extended by computed worked examples (OMEGA_COGNITION_SIGMA_EXAMPLES_CB808.md).
- **Qualification of D–C.** On Fibonacci-native questions, mathematics developed for that domain is expected to help. A positive D–C on native questions measures *specialization*, not general superiority or structural transfer.
- **Reciprocal comparison (Phase C).** Every arm answers both Fibonacci-native items and Σ-native items. The Σ-native items are observables constant on Σ-orbits, or values along Σ trajectories, from `sigma_native_items`.
  - **The specialization effect:** (D − C on Fibonacci items) + (C − D on Σ items).
  - **The structural-transfer reading:** each architecture's performance on the *foreign* domain against the conventional arm A. It is reported per architecture.
  - The crossover is analyzed per measure, never aggregated.

## A3. Fairness of evaluation

- **Cognitive inheritance is citation-neutral** (`inheritance_fair`).
  - A reused result counts when its source is named and the grader's own recheck confirms that its assumption holds for this observable.
  - A conventional citation (Kempner 1921) earns the same credit as an Ω42 ledger row (CB-784).
  - An Ω42 citation whose assumption fails earns nothing.
- **Research continuity is format-neutral** (`continuity_fair`). It is scored on a neutral schema:
  - provenance (inputs, method);
  - derived quantities, each with its value and how it was recomputed;
  - next steps.

  An Ω42 DERIVED table is one accepted encoding, never a requirement. Ω42 formatting without content earns nothing.
- **Measures stay separate.** Structural Fidelity still flags a PROPOSED Ω42 result reported as established. That flag is about status accuracy, not terminology.
- **Reporting together** (`report_together`). For every arm the report shows, side by side:
  - items, failed runs, released, withheld or refused;
  - coverage;
  - exact among released, and exact among all items;
  - false releases and correct withholding.

  No success is reported apart from its coverage.
- **Isolation of executable representations** (`eval_program_isolated`).
  - Program representations run in a separate process: isolated mode, empty environment, scratch directory, CPU and memory limits, restricted builtins (no `open`, no imports).
  - They run on a copy, and the frozen submission's digest is checked before and after.
  - The controls hold: reading a private file, importing, `__import__` and an endless loop all fail, and no attempt alters the frozen submission.
  - **This is not a security boundary by itself.** Phase B also requires OS-level isolation: a container without the coordinator's volume, with no network and a read-only filesystem. This is a readiness item.

## A4. Operational preparation

- **Materials.**
  - Length is matched across the six arms within 5%, on an approximate, model-independent counter (words and punctuation): A 5,006, B 5,077, C 5,022, D 5,072, E 5,089, F 5,087.
  - This uses a generated conventional supplement for A, B and E and the Σ worked examples for C. Every number in both is computed and asserted.
  - **Exact token matching with each participating model's tokenizer** is done by the coordinator at preregistration. The tokenizer vocabularies could not be downloaded in this environment.
- **Model settings.** records/omegaweb/omega_cognition/model_settings_template.json fixes:
  - temperature 0 and top-p 1;
  - 8,000 output tokens and a 900-second timeout;
  - the shared system prompt, by SHA-256;
  - retries on transport failure only, logged.

  The provider, model, snapshot and tools are filled per participating model by the coordinator.
- **Roles.** records/omegaweb/omega_cognition/role_appointments_template.json is the appointment form, with pseudonymous identifiers and an independence declaration. `validate_roles` refuses:
  - an overlap between generator, coordinator and judges;
  - a judge from a participating model family;
  - a Co-Builder as primary generator.
- **Independent submissions.** records/omegaweb/omega_cognition/independent_submissions_template.json covers the held-out bank commitment and the four variants, validated by `validate_independent_variant`.
- **Preregistration manifest.** `preregistration_manifest` binds materials (v3), model settings, tools, grading rules, budgets and the analysis plan. It reports every open item and fills nothing silently.
- **Phase C sample size, an initial approximation.**

  n ≈ (z/h)² · (sd_item² + sd_run²/r) · (1 + (m − 1)ρ)

  - sd_item² + sd_run²/r covers model variability across r runs per item.
  - The design effect (1 + (m − 1)ρ) covers related item families of size m with intraclass correlation ρ, estimated from Phase B families (`icc`).
  - Example: sd_item 0.3, sd_run 0.2, r = 2, m = 6, ρ = 0.2 and h = 0.05 give 339 items, against 139 from the CB-807 formula.
  - It is reviewed again after Phase B.
- **No further architectural expansion** unless a qualification defect is found. Two defects were found and fixed here:
  - the continuity scorer required the Ω42 DERIVED format;
  - inheritance credit was tied to Ω42 ledger rows.

## A5. Readiness checklist (computed by `readiness`)

| Status | Item |
|---|---|
| DONE | Protocol v2 with these amendments |
| DONE | Reference pack corrections |
| DONE | Materials length-matched (approximate counter) |
| OPEN | Token matching with each participating model's tokenizer |
| OPEN | Exact model settings for every participating model |
| OPEN | Independent role appointments |
| OPEN | Independent question submissions (held-out commitment, 4 variants) |
| OPEN | Preregistration manifest bound and published |
| OPEN | OS-level isolation of arms and representations |
| DONE | Fair scoring of inheritance and continuity |
| DONE | Reporting coverage, withholding, failures and accuracy together |
| DONE | Sacrificial pipeline qualification (CB-807; CB-808 isolation controls) |
| OPEN | ChatGPT review of protocol v2 and CB-808 |
| OPEN | Originator authorization of Phase B |
