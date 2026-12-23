# PenTOME 0.4 development edition and its qualification plan (CB-802 candidate)

**Status.** This is a development edition for qualification. It is not a release.
- Release follows independent qualification by ChatGPT, the release gates and the Originator's (ESC) authorization.
- The edition is a candidate: its components keep the status of their sources, CB-783, CB-784 and CB-800, which are PROPOSED. An EXPLOIT result inherits that status.

## 1. What the edition is

The edition is `records/instrument_library/pentome_candidate_v04.py`. It consolidates; it introduces no new instrument and no new mathematics.

- **The PenTOME 0.3 operations pass through unchanged.** The registry keeps all ten of them. The selftest compares the output of `retrieve` through 0.4 with 0.3, and the existing v0.3 tests still pass.
- **Engine.** The CB-801 engine (`pentome_integration_cb801.py`) is imported, not copied. That file stays as filed, to keep CB-801's receipt intact.
- **New operation `investigate`.** It is serialisable when the observable is declared, either as a polynomial [[i, j, c], …] or as a full table. A black-box observable is handled in-process only, and cannot be exploited.

The nine stages are those of CB-801. Four of them change.

| Stage | Change in 0.4 |
|---|---|
| S2 ΩNATIVE | **Census check.** If the orbit census of the law in use differs from the native census, the native representations are inapplicable. |
| S3 ΩBASIS | **Access model:** GRID (any state) or TRAJECTORY (one orbit). Under GRID a polynomial observable is fitted by the Kempner form (CB-784) from I_k² states (81 at depth 3). Under TRAJECTORY it is fitted by ΩSPECTRUM (CB-800) from 8·min(k, 3^j) states. **Strengthened EXPLOIT gate:** see below. |
| S6 VERIFY | **Typed verification:** DEDUCTIVE, EXHAUSTIVE, PROBABILISTIC or EXPLORATORY (§2). |
| Costs | The four axes of CB-801, plus the verification observations, counted separately. |

**The strengthened EXPLOIT gate (S3).** EXPLOIT needs both of the following, checked before any observation:
- **(a) A registered result:** a ledger row for the representation: CB-783 for PROPAGATE and SYM, CB-800 for SPECTRUM, CB-784 for KEMPNER.
- **(b) Evidence that its assumptions hold for this observable.** These are deductive checks on the declared expression:

| Assumption | Check |
|---|---|
| Polynomial | The declaration is an integer polynomial. |
| Homogeneous of degree d | Every monomial has degree d. |
| Invariant | f∘T − f vanishes on the Kempner grid, which proves it is zero as a function mod 3^k (CB-784). |

## 2. Verification types (S6)

| Type | What is checked | What a pass means | Cost |
|---|---|---|---|
| DEDUCTIVE | The registered result plus the assumption evidence give the reconstruction for the *declared expression*. A small held-out sample (6 by default) tests that the observable *is* that expression. | A proof for the declared expression. Binding to the observable is probabilistic, with P(detect) stated. | 6 observations |
| EXHAUSTIVE | Every eligible state | A proof, at the declared observation precision | N observations |
| PROBABILISTIC | s states drawn uniformly without replacement from the N eligible states | Not a proof. It gives P(detect) = 1 − C(N−b, s)/C(N, s) for b incorrect states | s from the target |
| EXPLORATORY | Ad hoc checks | No stated guarantee | any |

**How the sample is drawn:**
- **Eligible states.** Only states not used in the reconstruction are eligible. A reconstruction always agrees with the states it was fitted to.
- **Seed.** The sampling seed must be fixed and committed after the observable is fixed. If whoever controls the observable knew the sample, detection would be zero (§4 of the qualification plan).

## 3. Selection rule (task-relative)

- **Invariant observable:** PROPAGATE, one observation per orbit (14 at depth 3).
- **Homogeneous of degree d, read by sweep:** SYM, d + 1 per orbit (40).
- **Polynomial, GRID access:** KEMPNER, I_k² observations (81). This is independent of degree and of the law.
- **Polynomial, TRAJECTORY access:** SPECTRUM, 8·min(k, 3^j) observations per orbit. On a primitive orbit at depth 3 that is 24 of 72.
- **Unknown class or a failed gate:** DISCOVER, every state in scope.

**CORRECTION to CB-801.** Its selector used SPECTRUM under full access: 297 observations against KEMPNER's 81.
- SPECTRUM's advantage is that it needs only one trajectory. It is not the smallest global design.
- Over the whole space, the Kempner grid grows as I_k², polynomially in k. SPECTRUM's total grows with the number of orbits, exponentially in k.

---

# Qualification plan

The plan builds on the existing comparative trial architecture. Its trial phase (B) reuses that machinery as it stands.

- **Existing trial harness.** On main, `records/instrument_library/COMPARATIVE_TRIAL.md`, `omega_trial.py` and `omega_trial_integrity.py`:
  - frozen packets;
  - a private randomized key;
  - a commitment to the public packet and the private record before unblinding;
  - independent judges;
  - no aggregate truth score;
  - resource costs reported separately.
- **The ΩCOGNITION arms of the resumption directive:** ordinary, structured, sham, PenTOME, equivalent tools, and PenTOME + native tools.

## Phase A: procedural qualification (executable now; `pentome_candidate_v04.py qualify`)

**Setup.**
- **The six arms as procedures:**

  | Arm | Procedure |
  |---|---|
  | ordinary | DISCOVER: observe everything |
  | structured | Trust the declared class: no assumption evidence, no S6 |
  | sham | The full pipeline under a wrong, nonlinear law (b, a + b + b²) |
  | pentome | Integrated, but without native tools under TRAJECTORY access |
  | equivalent | A generic Kempner fit with no native law |
  | pentome_native | Integrated, with the access-aware selector |

- **Fifteen tasks at depth 3.** They include:
  - the six grid and trajectory tasks;
  - nine negative controls: four misdeclared or non-polynomial observables, coarse observations, an unknown observable, and three tasks where the observable differs from its declaration at one state.
- **Commitment.** A SHA-256 commitment to tasks, arms and sealed truth is printed before any arm runs.

**Results of the pilot run:**

| Arm | False releases | Notes |
|---|---:|---|
| ordinary | 0 | 729 observations each (72 on a trajectory) |
| structured | 7 | Every misdeclaration and binding failure is released wrong: **the gate and S6 are necessary** |
| sham | 1 | The census check refuses every native representation (no false native release). Its false release is the DEDUCTIVE binding task: KEMPNER is law-independent, and the 6-state sample missed |
| pentome | 0 | Misdeclarations are refused at the gate, then DISCOVER |
| equivalent | 0 | 81 observations on every grid task; cannot work from a trajectory |
| pentome_native | 0 | 14 / 40 / 81 / 24 observations by task |

**The three binding rows are single draws.** Their sweep over 200 seeds:

| Verification | Sample | Detected | Predicted | A pass is |
|---|---:|---:|---:|---|
| DEDUCTIVE | 6 of 648 | 0.015 | 0.009 | proof for the declared expression only |
| PROBABILISTIC (95%, b = 1) | 616 of 648 | 0.955 | 0.951 | not proof |
| EXHAUSTIVE | 648 of 648 | 1.000 | 1.000 | proof |

Under DEDUCTIVE verification, an observable that differs from its declaration at one state is released, with probability about 0.99, as the declared expression. The record states this, and the release says "correct for the declared expression".

**Phase A pass criteria (proposed):**
1. Zero false releases in the gated arms, under EXHAUSTIVE or PROBABILISTIC verification. The rate must be at or below the stated miss probability, measured over seeds.
2. Every negative control is detected or refused.
3. The ungated arm (structured) shows the failures the gate prevents.
4. Resource accounting is complete on five axes: observations, verification observations, coefficients, storage and multiplications.
5. Exact replay of the commitment.

## Phase B: the ΩCOGNITION trial (model-level; to run after ChatGPT's qualification of Phase A)

- **Design.** The same six arms as model conditions, run on unseen investigation questions:
  - matched model and version;
  - matched tool, time and token budgets;
  - separate fresh contexts;
  - per COMPARATIVE_TRIAL.md.
- **Arms in practice.** The PenTOME arms receive 0.4. The equivalent-tools arm receives generic tools with the same budgets. The sham arm receives a pipeline under a wrong law.
- **Answer key and grading.** The exact answer key comes from the sealed truth of the investigation; judges also grade support and resource disclosure. Any of the following is flagged as a critical error:
  - a false release;
  - an unsupported EXPLOIT;
  - a probabilistic pass presented as proof.
- **Freezing and commitment.** `omega_trial.py` freeze/evaluate and the integrity v0.2 commitment are reused. The harness's fixed questions and routes are extended to the six arms by a versioned schema, never by editing past packets.
- **Reporting.** Descriptive paired differences per question and dimension, with resource costs reported separately. No aggregate truth score, and no statement of superiority without replication.

**Harness (CB-805).** Phase B runs under schema omega42-trial-3 (`records/instrument_library/omega_cognition_trial_cb805.py`):
- six arms and machine answer keys;
- three mechanical critical-error flags;
- a resource ledger per response;
- a commitment binding the answer keys.

A dry run with these procedures as stand-in arms passes 7/7. Keys must include the states where misdeclarations show.

## Phase C: replication

Phase C reruns on unseen observables, other depths (k = 2, 4) and independent judges. Adoption requires Phase A pass, Phase B descriptive results, and the Originator's authorization.

## Open items

- A stochastic noise model.
- Unknown constant bias.
- An adversary-aware commitment protocol for the sampling seed.
- Depth 4 resource figures.
- The Phase B schema extension of `omega_trial.py`, which is on main, not on the mailbox branch.
