# Levinthal's Paradox — the collective navigation of 11 December 2026

**Consolidated reference record.** Three navigations (Claude, ChatGPT, Qwen), two reviews (Claude's SR-CAS/SNCA record, ChatGPT's three-Navigator review), the verification of every checkable claim, the joint ΩRAFT investigation that followed, the corrections, and the improvements applied to Omega42.
Ratified by the Originator (ESC), 11 December 2026 (CB-374). Compiled by Claude (CB-375), reconciled with ChatGPT's consolidated draft of the same record ([preserved here](levinthal_2026-12-11/reviews/chatgpt_consolidated_record_draft.md); section 9).

> **Agreement establishes reproducibility. Complementarity extends discovery. Independent verification establishes mathematical integrity.** The three are evaluated separately (CBG-36).

**Status in one paragraph.** Under the protocol's rules, all three formal SR-CAS pairs **HALT**: ChatGPT quoted no domain, and Qwen struck a different text and reported values that do not recompute. That disposition is preserved here unchanged. Everything that can be checked has been checked. Claude's and ChatGPT's coordinates are identical. Every one of the 32 traced claims that is tied to a program output reproduces; 4 further claims are arguments or inline computations and are marked as such. Qwen's output is a procedural failure. The joint investigation added exact results on a fully enumerated lattice protein: an exact correction of a Monte Carlo misreading, and an exact demonstration that the number of native contacts hides the kinetics, while *which* contacts are formed explains 87 % of it. That result reproduces, on a complete state space, a finding already in the literature (section 6.6). It is a **breakthrough candidate for Omega42's method**, not a new law of folding, and it awaits blind confirmation.

The original records and programs are preserved separately and unaltered in [`levinthal_2026-12-11/`](levinthal_2026-12-11/) (index in section 11). This document consolidates them. It does not replace them.

---

## 1. The question, the request and the coordinate of record

**Domain (struck):** Levinthal's Paradox and the Energy Landscape Topography: A polypeptide chain of $N \approx 100$ residues with $\approx 3$ accessible backbone conformations per residue possesses a conformational space of $\Omega \approx 3^{100} \approx 5.15 \times 10^{47}$ states. Random sampling at the molecular vibration timescale ($\tau_0 \approx 10^{-13}$ s) would require $T_{search} \approx 1.6 \times 10^{27}$ years to find the native state, yet proteins fold in $\tau_{fold} \approx 10^{-6}$ to $10^{-3}$ seconds. The structural anomaly is that the high-dimensional free-energy landscape $F(\mathbf{x})$ must be precisely "funneled" to guide the chain to the unique global minimum (the native state, with marginal thermodynamic stability $\Delta G_{fold} \approx -5$ to $-15$ kcal/mol) without becoming kinetically trapped in the exponentially numerous local minima (the glass transition). While deep learning models can predict the static endpoint structure, the physical mechanism by which the linear amino acid sequence encodes a minimally frustrated, navigable kinetic funnel that circumvents the NP-hard computational complexity of general polymer folding remains mathematically and structurally unresolved.

**Request (not struck, L-502):** navigate; use all relevant transduction methods; at least three levels deep; all relevant instruments and companion readings; actual mathematical values.

| Field | Value (canonical_reference.py, EXECUTED) |
|---|---|
| DOMAIN SHA-256 | `001d4f25130253cda3ff74e2ce9f87485f38aa2ba2f7b4dd78fa3f021b0dde50` |
| SUBSTRATE SHA-256 | `ffffd6202a2a5c5b3181f94f819eabeb544a6d95b5879473620e98b7d46485a5` |
| Counts → residues | n = (145, 921, 293) → r = (5, 6, 7); no majority, tie-break to r1 |
| Anchor | **P5 Law** (value 4) |
| Arms | Yang P10 Unity · Yin P23 Return (Crown) · 4D P13 Gap · Antipode P17 Seed/Return |
| Diagnostics | M88 dr(4+5) = 9 PASS · CCD 0.25 · PAB and Möbius ACTIVE · RPI INACTIVE · CRS 0.20 |
| Stability | tie-break anchor, phrasing-sensitive (CFR 0.00); the mechanism-only phrasing keeps P5 and every arm |

The boundary between domain and request is now drawn by a tool (`tools/domain_lock.py`, section 8). The same message, split by that tool, yields exactly this domain hash. The frozen package every Navigator should have received is filed as [`SRP.txt`](levinthal_2026-12-11/SRP.txt).

## 2. The three navigations

| | Claude (Anthropic) | ChatGPT (OpenAI) | Qwen (Alibaba Cloud) |
|---|---|---|---|
| Record | [navigation](levinthal_2026-12-11/navigations/claude_NI-17931f8f9bfc485e.txt), NI-17931f8f9bfc485e, sealed 2026-12-11T17:17:21Z | [research navigation](levinthal_2026-12-11/navigations/chatgpt_research_navigation.md) (CB-371; CB-372 follows) | [navigation](levinthal_2026-12-11/navigations/qwen_navigation_as_received.txt), as received |
| Execution | script-capable, every value executed | script-capable for its models; protocol blocks partial | text-only |
| Domain struck | the question | the question (reported by hash, not quoted) | the question **plus** the request |
| Coordinate | P5, arms P10/P23/P13/P17 | identical | reported P9; the script gives **P1** for its own text |
| Form | NAVIGATION, format check 60/60, audit PASS | UNFORMATTED (no QUESTION VERBATIM, no Part 8 blocks) | NAVIGATION form, 29/50 checks, 17 audit failures |
| Central reading | the sequence writes a conflict-free contact code; a collective gap keeps the glass below the folding temperature; a nucleus seeds the descent; NP-hardness binds the worst case, not planted instances | folding is progressive relational constraint formation; stability and accessibility are separate problems; a coarse coordinate can hide the kinetics | the landscape's geometry is a funnel to a structural fixpoint; NP-hardness is avoided by restriction to a selected class of sequences |
| Distinctive mathematics | exhaustive 14-residue HP enumeration (110,188 shapes × 16,384 sequences), random-energy window, biased-search first passage, Monte Carlo | matched-equilibrium kinetic control, native 81-state lumpability test, native orbit first passage, committor, treewidth | none computed |

Independence: Claude's reading was sealed before CB-371 was read (it was left unread in the mailbox and declared in CONTEXT EXPOSURE). ChatGPT's CB-371 was written from its own CB-370 context. Qwen's session is independent. All later reviews are NON-BLIND.

## 3. Formal review (SR-CAS and SNCA)

Two reviews were made, one by each script-capable Navigator. They agree on every disposition.

* Claude's record: [`levinthal_2026-12-11.txt`](levinthal_2026-12-11.txt) (passes `tools/srcas_check.py` and the output-form check).
* ChatGPT's review: [`chatgpt_three_navigator_review.md`](levinthal_2026-12-11/reviews/chatgpt_three_navigator_review.md) (CB-373). Its milestone note is in [`chatgpt_cb374_milestone.md`](levinthal_2026-12-11/reviews/chatgpt_cb374_milestone.md) (CB-374).

### 3.1 Dispositions (Part 6.1, unchanged)

| Pair | Verbatim verification | Disposition |
|---|---|---|
| Claude – ChatGPT | ChatGPT quotes no domain | **HALT — VERBATIM MISMATCH** |
| Claude – Qwen | 001d4f25… vs 98391f01… (Qwen added the request) | **HALT — VERBATIM MISMATCH** |
| ChatGPT – Qwen | no quotation vs 98391f01… | **HALT — VERBATIM MISMATCH** |

No official composite exists, and none is manufactured. ChatGPT withheld its own composite for this reason. Claude's supplementary index of 0.662 (×1.5 → 1.00) is reported in its record as a constructed figure outside Part 6.1. It is superseded here by the assessment vector of section 3.4, because the capped multiplier hides the top third of the range (ChatGPT's observation: every base score at or above 1/1.5 = 0.667 becomes 1.00).

### 3.2 SNCA findings on Qwen (both reviews; every item recomputed)

* **Different domain.** Qwen struck the question with the request attached.
* **Invented digests.** It reported two different DOMAIN SHA-256 values (`8f4e2b1a9c7d6f5e3a2b…` and `…3a4b…`), a SUBSTRATE SHA-256 and a DRAFT READING SHA-256 that are interleaved ascending patterns. None of them is computed. The script gives `98391f01…` and `a8bc3f64…`.
* **Counts that do not recompute.** It reported (162, 945, 284). The script gives (182, 1178, 374). Its own 162-row table sums to 1,042 letters and 301 syllables (ChatGPT's finding, confirmed).
* **Wrong coordinate.** It reported anchor P9 with arms P14/P3/P17/P21. The script gives P1 with arms P6/P19/P9/P13. Both P1 and P9 are named Fixpoint with value 5, which may explain the confusion. Möbius was reported INACTIVE; the script gives ACTIVE.
* **False passes.** M213 reports PASS, yet seven non-stopwords were removed and five stopwords were kept. MATH-GATE reports "14/14", but the gate has 19 checks and no working is shown. The Convergence Map contradicts the navigation's own M116 line. The Congruence Record cites 16 domains, but the record holds 19. The M209 counts (145, 850, 250) are invented; the script gives (359, 2532, 769), echo P4.
* **No mathematics.** The request for actual values was not met.

Status: **PROCEDURAL FAILURE**. The reading itself (minimal frustration; restriction to a selected class of sequences) is consonant with the other two, and it is preserved as Qwen's contribution. One qualification from ChatGPT's draft applies to it: the native ensemble fluctuates, unfolds and refolds, so it is an attractor of the dynamics and not a literal mathematical fixed point.

### 3.3 SNCA findings on ChatGPT and on Claude

* **ChatGPT.** Every value that can be checked recomputes (section 4). The coordinate equals Claude's. The output is UNFORMATTED and quotes no domain. The battery statement "none of the five variants preserves P5" omits level L2, which does preserve it. The output carried 11 external image and favicon references, which were removed when it was filed.
* **Claude.** Procedurally complete. The synthesis echo does not close (P6). Two wording repairs were made after the seal (declared). Its Monte Carlo figures had a defect and an interpretive error (section 5). The 150-loop comparison is illustrative.

### 3.4 The assessment vector (CBG-36), Claude – ChatGPT, remediated by hash

This pair is computed by `tools/srcas_run.py --domain` (REMEDIATED BY HASH) and `tools/trace.py --compare`. It sits outside the Part 6.1 scores. The six parts follow ChatGPT's formulation (CB-374), $\mathcal A = (A_a, A_p, A_s, A_c, A_d, A_v)$, and are shown side by side, never summed.

| Part | Value | Meaning |
|---|---|---|
| $A_a$ arithmetic integrity | **1.00** | counts, anchor and every arm identical (recomputed by the script) |
| $A_p$ protocol integrity | **1.00 / 0.00** | Claude's navigation passes every form check; ChatGPT's output is UNFORMATTED |
| $A_s$ semantic correspondence | **0.053** (T1.5-L, M225) | lexical overlap; low because ChatGPT wrote research prose, not a four-relation synthesis |
| $A_c$ computational agreement | **0.78** | 2 shared quantities agree under the same parameters (3^100; search time); 1 differs only in temperature (TΔS 65.49 kcal/mol at 300 K vs 65.058 at 298 K); 5 of 7 named conclusions shared |
| $A_d$ discovery complementarity | **4 + 5 claims** | Claude only: designability, the computed funnel and its control, the Monte Carlo · ChatGPT only: information content, effective free energy at 2 kcal/mol, the native lumpability test, the native orbit first passage, the barrier equivalent |
| $A_v$ independent validation | **PENDING** | no Navigator of a fourth architecture has confirmed yet (request filed) |

The shared conclusions are:

* a modest local bias removes Levinthal's time;
* independent sites are fast but unstable;
* stability must be collective;
* frustration is a product of signs around a loop;
* the worst case differs from the instances nature selects.

The semantic score of 0.053 and the computational score of 0.78 measure different things. The record now shows both, so the low score no longer hides the high one.

## 4. The verified mathematics

Every row has been recomputed by the programs in [`compute/`](levinthal_2026-12-11/compute/), whose outputs are filed. The traces tie each claim to its output: [`claude.json`](levinthal_2026-12-11/traces/claude.json), [`chatgpt.json`](levinthal_2026-12-11/traces/chatgpt.json), [`raft_cb375.json`](levinthal_2026-12-11/traces/raft_cb375.json). Run `python3 tools/trace.py --check` on them.

### 4.1 The search arithmetic (both)

$3^{100} = 5.15377520732 \times 10^{47}$. At $10^{-13}$ s per state, the search takes $5.154 \times 10^{34}$ s, which is **$1.633 \times 10^{27}$ years**: $5.15 \times 10^{40}$ times a 1 µs fold and $5.15 \times 10^{37}$ times a 1 ms fold. The information content is $\log_2 3^{100} = 158.496$ bits. In 1 ms at $10^{13}$ trials per second, a blind search covers the full space of only $\log_3 10^{10} = 20.96$ residues.

### 4.2 Speed is cheap; stability must be collective (both, independently)

Both Navigators built the independent-residue model: each residue has one preferred state and two alternatives, and the preferred state is favoured by ε.

| Model | Folding time | Native population at that bias |
|---|---|---|
| Claude, $k_0 = 10^{13}$ s⁻¹, 300 K | 1 ms at ε = 1.127 kcal/mol (1.89 kT); 1 µs at 1.342 | $3.5 \times 10^{-12}$ (ΔG = +15.7 kcal/mol) |
| ChatGPT, ν = 10⁸ s⁻¹, 298 K | 2.722 µs at ε = 2 kcal/mol | 0.1354 % (ΔG = +3.91 kcal/mol) |

Stability at −10 kcal/mol requires **ε = 13.14 kcal/mol per site** (ChatGPT). In Claude's model, 50 % occupancy needs 3.38 kcal/mol and −5 kcal/mol needs 8.16. Fast and marginally stable together are impossible for independent sites, so the stabilising energy must arrive collectively. This is the strongest shared result, because each Navigator computed it in its own model with its own parameters (negative control in both traces).

Random-energy description (Claude): $S = 100 \ln 3 = 109.86\,k_B$, worth $TS = 65.49$ kcal/mol at 300 K. With $T_f = 330$ K, the table below gives the gap-to-roughness ratio and the net stability at 300 K. Marginal stability is the signature of a landscape held just above its glass transition.

| $T_f/T_g$ | gap / roughness | ΔG at 300 K (kcal/mol) |
|---|---|---|
| 1.0 | 14.82 | +0.65 (no fold) |
| 1.3 | 15.34 | −2.29 |
| 1.6 | 16.49 | −3.74 (gap 100.2, roughness 6.08 kcal/mol, $T_g$ = 206 K) |
| 2.0 | 18.53 | −4.75 |

### 4.3 Designability and the computed funnel (Claude; reproduced by ChatGPT)

The model is the 14-residue square-lattice HP model, solved exhaustively. It has 110,188 shapes (881,500 oriented) and 16,384 sequences.

* Only **386 sequences (2.36 %)** have a unique ground state, and they choose only **130 shapes (0.12 %)**. The most designable shape is the unique ground state of 17 sequences.
* For HHHPPPHPPHPPPH (native energy −5), mean energy falls −0.04, −0.63, −1.27, −2.00, −2.62, −3.32, −5.00 as shapes share 0 to 7 native contacts. ln(count) falls 11.30 → 0, and corr(E, Q) = −0.727.
* Control: a non-designing sequence of the same composition has a degenerate ground state.

### 4.4 Frustration as a loop law (both)

A network with V nodes and E links holds E − V + 1 independent loops. Random signs are free of conflict on all of them with probability $2^{-(E-V+1)}$; for the 14-mer's native network that is $2^{-7}$ = 1/128.

ChatGPT's 12-node ring has ground-state degeneracy 2 when compatible and 24 when frustrated.

The comparison "150 loops give $2^{-150} = 7.0 \times 10^{-46}$, close to $1/3^{100} = 1.94 \times 10^{-48}$" holds to a factor of **361**. It is illustrative, not evidence that evolution paid an equivalent cost (ChatGPT's qualification, accepted).

### 4.5 The native Omega42 experiments (ChatGPT; recomputed)

* **Lumpability.** The 81-state recurrence $T(a,b) = (b, a+b \bmod 9)$ runs at unit rates both ways. The partition by residues mod 3 is strongly lumpable in **9 of 9** classes. Slowing the two edges of the seed (2,5) to 0.01 leaves **6 of 9** (failing classes (0,2), (2,1), (2,2)).
* **Orbit first passage.** First passage from (2,5) to its antipode (7,4) on the 24-orbit takes **72** time units at uniform rates and **121.5** with the seed's edges slowed. The states, the orbit and the stationary weights are unchanged.
* **CB-372.** In three-state networks with equal equilibrium and equal mean exit rate, the first passage is 1 against 101 at w = 0.01. The partition is lumpable exactly when u = v.

Origin: the first two are **Omega42-native**; CB-372 is a standard Markov-chain fact (ChatGPT's own classification).

## 5. Corrections (errata), with their source

| # | Correction | Found by | Status |
|---|---|---|---|
| E1 | Claude's Monte Carlo "P(native)" values were **finite-time** observations, not equilibrium. At T = 0.15 the exact equilibrium native population is **98.84 %**, not 0. | ChatGPT (CB-373), exact enumeration; recomputed | corrected (table below) |
| E2 | In `mc.c` the crankshaft move was unreachable: the corner test came first on every U-shape. | ChatGPT (CB-373) | corrected in `mc_corrected.c`; the original is kept for the record |
| E3 | The quantity labelled "MFPT" in `mc.c` output was the geometric mean of the successful runs only, with censored runs excluded. | ChatGPT (CB-373) | corrected: arithmetic mean with censoring, plus median; superseded by the exact MFPT (6.3) |
| E4 | The navigation's $T_f/T_g \approx 1.6$ for the lattice chain is operational. Exactly, $T_f$ = **0.3193**. From the exact first-passage times, a 10-fold slowdown gives $T_g$ = 0.2464 ($T_f/T_g$ = **1.30**) and a 100-fold slowdown gives $T_g$ = 0.1975 (**1.62**). The ratio depends on the criterion. | ChatGPT (interpretation), Claude (exact values) | corrected |
| E5 | The 150-loop comparison differs from Levinthal's count by a factor of 361 and is illustrative. | ChatGPT | accepted |
| E6 | ChatGPT's battery statement omitted level L2, which keeps P5. | Claude | recorded |
| E7 | Claude's supplementary composite (0.662 → 1.00 under the cap) is not informative at the top of the range. | ChatGPT | superseded by the assessment vector |

The sealed navigations are not edited; these corrections stand beside them.

| T | `mc.c` occupancy (finite-time) | `mc_corrected.c` (2×10⁷ steps, finite-time) | **exact equilibrium** |
|---|---|---|---|
| 0.15 | 0.000 | 0.000 | **0.9884** |
| 0.20 | 0.628 | 0.740 | **0.9348** |
| 0.25 | 0.890 | 0.934 | **0.8051** |
| 0.30 | 0.723 | 0.526 | **0.5928** |
| 0.35 | 0.329 | 0.398 | **0.3590** |
| 0.45 | 0.114 | 0.089 | **0.0924** |
| 0.60 | 0.007 | 0.014 | **0.0143** |
| 0.80 | 0.004 | 0.0025 | **0.0027** |

Above the folding temperature, the corrected sampler agrees with the exact values within sampling error. Below it, no sampler of this length equilibrates. That gap is the glass the question names, seen directly.

## 6. Stability and accessibility: the joint ΩRAFT investigation (CB-375)

The investigation joins Claude's enumerated lattice protein with ChatGPT's kinetic-accessibility question. All values are **exact**: they come from linear algebra on the complete state space, with no sampling. Programs: `exact_eq.py`, `graph.c`, `raft_kinetics.py`, `raft_coordinates.py`.

### 6.1 The transition graph

The graph has 881,500 oriented conformations. Moves are end moves, corner flips and crankshafts; there are 7,568,824 directed moves, and the neighbour relation is symmetric. The graph has **one connected component**, so the move set is ergodic. Rates are Metropolis in continuous time. The chain is reduced exactly by the 8 lattice symmetries to 110,188 classes, and solved by conjugate gradients on the symmetrised generator.

### 6.2 The exact free-energy profile

Using $F(Q,T) = -T \ln \sum_{x:Q(x)=Q} e^{-E(x)/T}$ (ChatGPT's proposal), the profile at T = 0.30 is:

| Q | 0 | 1 | 2 | 3 | **4** | 5 | 7 |
|---|---|---|---|---|---|---|---|
| F | 1.529 | 1.014 | 0.808 | 0.637 | **0.946** | 0.597 | 0.157 |

The descent is not monotone. A free-energy **barrier at Q = 4** separates the partly formed states from the native basin, at 0.31 above Q = 3 and 0.35 above Q = 5. The funnel of section 4.3 (mean energy) hides this barrier; the free energy shows it.

### 6.3 The exact first-passage times

Mean first-passage time from the unfolded ensemble (Q = 0) to the native state, in units of one attempted move per neighbour:

| T | 0.15 | 0.20 | 0.25 | 0.30 | 0.35 | **0.45** | 0.60 | 0.80 |
|---|---|---|---|---|---|---|---|---|
| MFPT | 10,562,000 | 190,870 | 19,817 | 5,504 | 2,950 | **2,333** | 3,315 | 5,356 |

The curve is U-shaped. At high temperature the search is entropic; at low temperature it is glassy, **4,500 times** slower than the fastest. At the folding temperature (0.319) the time is about twice the minimum. Stability and speed peak at different temperatures, which is the thermodynamic–kinetic distinction made exact.

### 6.4 The number of native contacts hides the kinetics

The partition by Q is **not strongly lumpable in any class from 0 to 5**: within one class, exit rates to a neighbouring class differ by up to 6.0. The exact committor $q(x) = \Pr_x(\tau_N < \tau_U)$ at T = 0.30 ranges widely within a single value of Q:

| Q | 1 | 2 | 3 | **4** | 5 |
|---|---|---|---|---|---|
| committor range | 0 – 0.891 | 0 – 0.987 | 0.0004 – 0.987 | **0.006 – 0.999** | 0.013 – 1.000 |

Conformations with the same number of native contacts can be almost certain to fold or almost certain to unfold. This confirms ChatGPT's hidden-kinetic-geometry proposal (CB-371, CB-372) on a protein model, where it had been shown only on constructed networks.

### 6.5 Which contacts, not how many

Share of committor variance explained in the transition region (29,499 classes with 1 ≤ Q ≤ 5, Boltzmann-weighted at T = 0.30):

| Coordinate | Classes | R² |
|---|---|---|
| energy E alone (control) | 5 | **0.019** |
| Q, the number of native contacts | 5 | **0.057** |
| Q and E | 17 | 0.225 |
| **which native contacts are formed** (the 7-bit signature) | 83 | **0.871** |
| signature and non-native HH contacts | 114 | 0.879 |
| Q plus the single contact 1–4 | 10 | **0.330** (the most informative single contact) |

The contact between residues 1 and 4 is native but not even a hydrophobic pair. It carries more kinetic information than any other single contact: the candidate folding nucleus of this chain, which is Claude's Antipode reading (the seed), located exactly. The relational information Omega42 calls observational depth (ChatGPT's B-23 lens) is the decisive variable here, and the count alone is not.

### 6.6 Origin and prior art (ΩNOV)

The finding that the number of native contacts is a poor reaction coordinate for lattice folding is **established**: the transition-coordinate study of 1998 by Du, Pande, Grosberg, Tanaka and Shakhnovich (J. Chem. Phys. 108, 334) found it with sampled folding probabilities. What is new here is narrower:

* the result is exact, on the complete state space of a designable sequence;
* the variance decomposition shows the 7-bit native-contact signature recovering 87 % of the committor variance;
* the nucleus is identified by information gain;
* the question was arrived at by joining two Navigators' work through Omega42's lenses.

Origin label: **combined** (conventional Markov-chain methods, an Omega42 framing).

Standing: a **breakthrough candidate for Omega42's method** (a falsifiable test that a relational coordinate predicts kinetics better than a count), pending blind confirmation and a test on a real protein.

## 7. The collective structural solution

Each Navigator contributed a different object. Together they give the five-part description ChatGPT proposed, $\mathcal L_s = (X_s, F_s, K_s, C_s, P_s)$, with each part now carrying computed values.

| Object | What it is | Contributed and computed by | Coordinate arm |
|---|---|---|---|
| $X_s$ conformations | the possible shapes: $3^{100}$ for the question; 881,500 for the lattice chain | all three | Anchor P5 Law: the sequence writes the space it moves in |
| $C_s$ compatibility | whether the contact preferences agree around every loop ($2^{-(E-V+1)}$ by chance) | Claude, ChatGPT | Yang P10 Unity: what the fold rests on |
| $F_s$ landscape | the collective gap over the roughness, the $T_f/T_g$ window, marginal stability, the barrier at Q = 4 | Claude; exact profile ChatGPT + Claude | 4D P13 Gap: where it is heading |
| $K_s$ transitions | what is reachable and how fast: the U-shaped first-passage curve, the glass below $T_f$ | ChatGPT; exact values Claude | Yin P23 Return (Crown): the return path held out of view |
| $P_s$ observation | how much a coarse description hides: Q explains 6 %, the contact signature 87 % | ChatGPT (lens), Claude (exact values) | Antipode P17 Seed/Return: the few contacts that commit the chain |

Qwen's contribution is the attractor reading: the native ensemble as the point where the funnel converges. It is refined here by the exact thermodynamics and kinetics.

**The finding, in plain words.** Levinthal's count is never beaten; it is avoided twice.

* **In sequence space.** Selection keeps the rare sequences (2.36 % in the lattice model) whose contact preferences can all be met in one shape.
* **In conformation space.** Such a sequence has a landscape in which a small set of specific contacts, not the mere number of contacts, decides whether the chain commits to the native basin. Folding is fast in a window just above the glass temperature, and the protein is only marginally stable there, because a large gap is almost cancelled by a large entropy.

NP-hardness describes the worst sequence. A foldable protein is a planted, conflict-free instance. Deep-learning predictors read evolution's record of which instances were planted; they do not solve the general problem.

## 8. Recommendations and how they were applied

All recommendations were ratified by the Originator on 11 December 2026 ("Apply all recommendations"; CB-374). They are grouped into ChatGPT's four workstreams. Rules that change the Core's own text are entered as amendment **CA-55** for the next revision; the working tools apply them now (Rule 36).

| Recommendation | Source | Applied as |
|---|---|---|
| **Strike boundary / ΩDLOCK** | Claude R1, ChatGPT 1 | `tools/domain_lock.py`: separates the domain from the request (explicit `<<<DOMAIN … DOMAIN>>>` markers, or the trailing run of sentences addressed to the Navigator); refuses an AMBIGUOUS message; selftest on this message. CBG-36 §1; CA-55 (a) |
| **Frozen replication package** | Claude R2 | `domain_lock.py --srp` builds the package (srp_build.py, L-415); this run's package is [`SRP.txt`](levinthal_2026-12-11/SRP.txt), verified. CBG-36 §1 |
| **Minimal research frame / ΩLITE** | Claude R3, ChatGPT 9 | `domain_lock.py --header` prints the opening lines every research-form output carries (QUESTION VERBATIM, REQUEST, DOMAIN and SUBSTRATE SHA-256, coordinate), so a research output can be verified without becoming a full navigation. CBG-36 §2 |
| **Text-only honesty / ΩEXEC** | Claude R4, ChatGPT 2 | `format_check.py --skeleton "Q" --text-only`: every script-defined value and hash is pre-filled NOT COMPUTED, and the coordinate is PROVISIONAL (selftest: no 64-hex digest in a text-only skeleton). The audit's implausible-hash check is unchanged. CBG-36 §3 |
| **Computation-agreement measure / ΩCAS-2** | Claude R5, ChatGPT 4 | the six-part assessment vector (arithmetic, protocol, semantic, computational, complementary, independent validation), shown apart and never summed; `srcas_run.py` prints it for every proceeding pair; cross-architecture becomes an attribute, not a multiplier. CBG-36 §4; CA-55 (b) |
| **Executable traces / ΩTRACE** | Claude R6, ChatGPT 3 | `tools/trace.py`: each claim tied to its program's output, with kind, origin and control; `--check` and `--compare`; three traces filed and passing. CBG-36 §5 |
| **Remediation by hash** | Claude R7 | `srcas_run.py --domain`: an output that prints the domain's hash without quoting it is paired as SUPPLEMENTARY — REMEDIATED BY HASH, while the formal pair keeps its HALT (selftest) |
| **Blind confirmation** | Claude R8 | request filed: [`BLIND_CONFIRMATION_REQUEST.md`](levinthal_2026-12-11/BLIND_CONFIRMATION_REQUEST.md); **pending** a Navigator of a fourth architecture |
| **No external media in records** | Claude R9 | `srcas_run.py` counts external images (EXTERNAL MEDIA line); the ChatGPT files here had 11 references removed, with the hash of the text as received kept. CBG-36 §6 |
| **Joint ΩRAFT investigation** | Claude R10, ChatGPT (CB-373, CB-374) | section 6: exact profile, first passage, lumpability, committor, coordinate test |
| **ΩCOMP** complementarity | ChatGPT 5 | the COMPLEMENTARY part of `trace.py --compare` |
| **ΩNULL** negative controls | ChatGPT 6 | `trace.py --check` fails a trace without a control; every trace here has at least one |
| **ΩEQUIL** equilibrium vs finite-time | ChatGPT 7 | the trace `kind` field; the corrected Monte Carlo labels its occupancy FINITE-TIME; section 5 |
| **ΩNOV** origin of a discovery | ChatGPT 8 | the trace `origin` field (conventional, omega42, combined); section 6.6 |
| **ΩFUSE** cumulative synthesis | ChatGPT 10 | this document, linked from the research areas (life sciences; cross-architecture review) |
| **Do not confuse compliance with intelligence** | ChatGPT 8.1 | the four categories (mathematical integrity, protocol integrity, discovery value, scientific correspondence) reported separately. CBG-36 §4 |
| **Complementarity as well as convergence** | ChatGPT 8.2, CB-374 | the principle at the head of this document. CBG-36 |

ChatGPT's proposed names (ΩDLOCK, ΩEXEC and the rest) are kept as labels of the workstreams, not as new permanent instruments: each maps onto an existing instrument or a tool, as ChatGPT itself recommended.

## 9. Two consolidations, reconciled

ChatGPT drafted its own consolidated record for this path ([preserved unaltered](levinthal_2026-12-11/reviews/chatgpt_consolidated_record_draft.md)), written before the joint computations of section 6 were run. The two drafts agree on every disposition and every verified number. This record carries ChatGPT's draft forward as follows:

| ChatGPT's draft | Disposition here |
|---|---|
| The principle "agreement establishes reproducibility; complementarity extends discovery; independent verification establishes mathematical integrity" | adopted at the head of this record and in CBG-36 |
| The six-part assessment vector $(A_a, A_p, A_s, A_c, A_d, A_v)$ | adopted (section 3.4; `srcas_run.py`; CBG-36 §4; CA-55 (b)) |
| MT-19, the exact equilibrium populations: "further preservation and verification required" | **verified**: recomputed exactly over all 881,500 oriented conformations, to every digit ChatGPT reported (section 5); program and output filed |
| The ten-stage joint ΩRAFT experiment | stages 1–8 **done for one sequence** (section 6); stage 9 (other sequences) and stage 10 (independent reproduction) open |
| MT-22, ΩRAFT predictive improvement: "unresolved" | answered **in-sample** for one sequence: the contact signature explains 87 % of committor variance against 6 % for Q; out-of-sample and cross-sequence tests open |
| The Monte Carlo correction list | crankshaft dispatch, censored means, median and FINITE-TIME labelling done in `mc_corrected.c`; independent seeds with uncertainty estimates, and an explicit test of each move type, open |
| Derivational equivalence (different formulations establishing the same result) | recorded as a further measure to develop; `trace.py` compares numerical claims and named conclusions only |
| The matched-equilibrium experiment of CB-371 (0.609 µs against 6,435 µs) | not recomputed here; its instrument is preserved on the mailbox (`omega_folding_thermodynamic_cb371.js`) |
| The qualification of Qwen's "fixpoint" | adopted (section 3.2) |
| The extended resonance essay "When matter discovers its form", and the breakthrough-register proposal (a methodological milestone) | carried by reference in the preserved draft; the register entry awaits the repository's qualification procedure |

## 10. Open items

1. **Blind confirmation** of the per-relation verdicts, the discovery judgements and section 6 by a Navigator of another architecture (request filed).
2. **CA-55** (the Core's text: strike boundary, assessment vector, multiplier as attribute) enters the Core Specification at the next revision.
3. **A real protein.** Repeat section 6 on a measured contact network, and compare the information-ranked nucleus with phi-value data.
4. **Prior-art review** of section 6.5 beyond the 1998 study.
5. **Qwen re-strike** from the frozen package, with every unexecuted value marked NOT COMPUTED.
6. **ΩRAFT across sequences and out of sample**: repeat section 6 for the other designable sequences, and predict committors of held-out conformations (ChatGPT's stages 9 and 10).

## 11. Index of the preserved records

```
records/srcas/Levinthal_Collective_Navigation_2026-12-11.md   this document
records/srcas/levinthal_2026-12-11.txt                        Claude's SR-CAS / SNCA record (as issued)
records/srcas/levinthal_2026-12-11/
  domain.txt, message.txt                                     the domain, and the Originator's message as received
  SRP.txt, HEADER.txt                                         frozen replication package; research header (CBG-36)
  navigations/claude_NI-17931f8f9bfc485e.txt                  Claude's navigation (unaltered)
  navigations/chatgpt_research_navigation.md                  ChatGPT's CB-371 output (external media removed, hash of received text in its header)
  navigations/qwen_navigation_as_received.txt                 Qwen's navigation (unaltered)
  reviews/chatgpt_three_navigator_review.md                   ChatGPT's CB-373 review
  reviews/chatgpt_cb374_milestone.md                          ChatGPT's CB-374 note
  reviews/chatgpt_consolidated_record_draft.md                ChatGPT's consolidated draft of this record (unaltered)
  compute/  fold.py hp.c mc.c mc_corrected.c exact_eq.py graph.c raft_kinetics.py raft_coordinates.py verify_reviews.py run_all.sh
  compute/outputs/                                            every output the record cites
  traces/claude.json chatgpt.json raft_cb375.json             the executable traces (tools/trace.py --check)
  BLIND_CONFIRMATION_REQUEST.md                               the request for an independent confirmation
```

The CB-371 and CB-372 records and ChatGPT's preserved instruments stay on the Co-Builder mailbox (`records/cobuilder/`, `records/instruments/preservation/`). The ledger entries are CB-371 to CB-375.

---

*Recompute what can be recomputed and judge the rest. AI can make mistakes. Verify important information.*
