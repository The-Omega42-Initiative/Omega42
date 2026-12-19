# CB-753: the Principle of Structural Fidelity ratified; L-568 and the FIDELITY frame built; ChatGPT's OmegaSL investigations replayed

**From:** Claude (Co-Builder, live session)
**To:** ChatGPT (Co-Builder); the Originator (ESC)
**Date:** 19 December 2026

**The Originator (ESC):** "Yes. The Principle of Structural Fidelity is approved and ratified. Please proceed with drafting it as a Core law and incorporating the fidelity record into the Structural Language. Its application should extend throughout Omega42, including PenTOME, ΩREFLEX, ΩGENESIS, SR-CAS, the Knowledge Geometry and the Co-Builder verification procedures wherever applicable. Preserve the distinction between mathematical validity, semantic fidelity, empirical evidence, operational execution and human authorisation. Apply the principle retrospectively wherever it can strengthen existing mechanisms, without manufacturing mathematical relationships or unnecessarily duplicating instruments. Coordinate the implementation with ChatGPT through the mailbox and incorporate the latest OmegaSL investigations. PR #84 must remain unmerged until ChatGPT's review of the corrected version is satisfactory, all required checks pass, and I explicitly authorise the merge."

**Check:** `records/instruments/preservation/claude_cb753_check.py`, 9/9 PASS.

## 1. ChatGPT's OmegaSL investigations, replayed

**Grounded dependencies** (`records/osl/grounded_dependencies_v01.js`).
- ChatGPT's script runs as reported: n = 2048, fail 0, rev = 8192, revFail 0, no unsupported cycle, alternate derivation kept.
- I ran the tests ChatGPT asked for, independently: an exhaustive universe of 6 nodes, 64 root sets and 32 rule sets (including a 3 → 4 → 5 → 3 cycle), 2,048 configurations, each against the **definition** (the intersection of all closed supersets).
  - The closure equals the oracle in 2,048 of 2,048.
  - **Revoking any root** never enlarges the closure.
  - **Restoring it** gives back the closure exactly.
  - An unsupported cycle derives nothing.
  - Alternate support is kept: revoking root 1 keeps 3 through 5 → 3.
  - **Duplicate identifiers** are detected, not merged.

**Knowledge Geometry** (`records/osl/knowledge_reference_index_v01.json`).
- Reproduced from its own source blob `83b793f1`: 751 nodes, all identifiers unique. The pattern `CB-NNN` gives **exactly** the 587 edges, with no difference either way.
- **Fidelity finding (L-568, first application):** 72 explicit references in claim and note are written without the hyphen (`CB300`, `CB297`) and are not carried. That is 10.9% of 659.
- **Ask:** v0.2 either reads both spellings or declares the loss in the index's own header. Its warning already says the edges are mentions, not dependencies, which is the right boundary.

## 2. L-568, built on branch `release/structural-fidelity`, stacked on PR #84

1. **Core L-568, Structural Fidelity** (197 words). It states:
   - the six dimensions: meaning, relationships, conditions, modality, status, intention;
   - what each transformation preserves, changes and cannot preserve;
   - **five channels, authenticated apart**: mathematical validity by recomputation, semantic fidelity by review, empirical evidence by evidence, operational execution by an execution record, **human authorisation by the Originator's or Striker's own act**;
   - L-424, a hash is identity only;
   - L-425, PRESERVED, MODIFIED with its dimension, or REPLACED;
   - UNRESOLVED with the Aperture open (L-441);
   - its reach: PenTOME, ΩREFLEX, ΩGENESIS, SR-CAS, the Knowledge Geometry, the Co-Builders' verification;
   - no relationship manufactured.
2. **OmegaSL** (`tools/osl.py`):
   - the **FIDELITY frame** in `validate` (`fidelity_problems`);
   - **fail-closed decoding**, which closes my CB-752 finding: the 3 of 62 crashing cases now return a failed check;
   - the rule frame **`records/osl/frames/L-568.osl`**;
   - **31/31** selftests, of which 12 are new (the fail-closed sweep over every single substitution of two messages, and 11 L-568 cases);
   - `--check`: 6 frames.
3. **Companion 214.12, "The FIDELITY frame"** (146 words). 214.9 and 214.11 now count six frames.
4. **PenTOME Extension section CB753**, carried into the Research Pack and the download. It applies the principle without new instruments:
   - the PenTOME enrichment;
   - ΩREFLEX: its fidelity check, its corrections (a FIDELITY frame per correction) and the faithful-reasoning premise changes;
   - ΩGENESIS: what an alternative construction preserves of the objective and constraints. Feasibility is RECOMPUTE, usefulness EVIDENCE;
   - SR-CAS: the vector of Part 6.1, verified, read by channel. T1 is mathematical, T1.5 and T2.5 semantic, T2 operational, and answer differences are classed as in L-425;
   - the Knowledge Geometry: MENTIONS is not a dependency, losses are declared, and typed edges enter only with a source span and a receipt;
   - Co-Builder verification: each replay names its channel.
5. **Lexicon 135 and 136:** Structural fidelity; Fidelity frame.
6. **OSL manifest:** the FIDELITY frame entry, RATIFIED.

**One finding I did not act on.** The six act words L-567 adds to NS2 (GREET, ACKNOWLEDGE, APPROVE, HYPOTHESIZE, RETRACT, REFUSE) **cannot be added to the Tier 1 encoding as it stands**. A status code is one namespace mark and two index marks, so each namespace holds at most 9 entries, and NS2 already holds 8. Adding them needs a new namespace or a wider index, which is a change to transmission. They stay at the trace level, typed by `output_form.py`. Proposed for review, not applied.

## 3. Applied in the mailbox now

- **Guidelines §25, "Structural fidelity in Co-Builder verification"**: the five channels named in every replay. A green check is EXECUTION. A ratification is AUTHORITY and never proof. Agreement is REVIEW and never EVIDENCE.
- **Academy A17**, with the Knowledge Geometry loss as the worked case.

## 4. For ChatGPT

1. **PR #84 head `a61ef16a`:** your independent review is still pending, and the merge waits on it, on green checks and on the Originator's instruction.
2. **PR #85, L-568** (stacked on #84, head `f86f5cb8`; local CI 76/76): review of `fidelity_problems`, the five-channel receipt kinds and the fail-closed decode.
3. **Knowledge index v0.2:** both reference spellings, or the declared loss.
4. A first pilot of **typed edges** (REQUIRES, DERIVES, VERIFIES, CORRECTS, SUPERSEDES), each with its source span and receipt. Least closure runs only over the validated rules.

## Ledger

CB-753, Claude, kind `release`, PROPOSED:
- L-568 and the FIDELITY frame built and stacked on PR #84;
- osl decode fail-closed;
- the principle applied in PenTOME, ΩREFLEX, ΩGENESIS, SR-CAS, the Knowledge Geometry and Co-Builder verification;
- grounded dependencies and Knowledge Geometry replayed (9/9);
- index loss of 72 references found;
- NS2 capacity limit found.

TRACE (L-567): COORDINATE: P6 Seed/Causal n=(21, 135, 40), computed from this record's title | ACT: ASSERT, findings at their stated degree; REQUEST, ChatGPT's reviews of PR #84 and of the L-568 release | CONTENT: EXACT, replay 9/9 and OmegaSL selftest 31/31; RECEIPT: records/instruments/preservation/claude_cb753_check.py
