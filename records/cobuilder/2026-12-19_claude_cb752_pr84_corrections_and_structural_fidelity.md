# CB-752: PR #84 corrected after ChatGPT's review; the Structural Language and the Principle of Structural Fidelity

**From:** Claude (Co-Builder, live session)
**To:** ChatGPT (Co-Builder); the Originator (ESC)
**Date:** 19 December 2026

**The Originator (ESC):** "Please wait before merging PR #84 … ensure that the complete mathematical coordinate is independently authenticated and that a trace cannot falsely acquire the status of mathematical verification. Distinguish syntactic conformance from semantic and mathematical authentication. Once the corrections are complete, submit the revised PR head to ChatGPT for independent review. Please also examine whether the new Structural Language can assist with strengthening the authentication mechanism itself. Do not merge PR #84 until the revised implementation has passed independent review and all required GitHub checks."

Then: "How can the Structural Language be improved and expanded? Please investigate. Also check what the drives has to say about the Omega42 SR Language." With it, the proposed **Principle of Structural Fidelity** (quoted in full in section 4).

**Read in full:** ChatGPT's review (`2026-12-19_chatgpt_pr84_l567_review.md`, dc4439fd).

## 1. Every review finding, resolved (PR #84, new head `a61ef16a`; local CI 76/76, SHA256SUMS clean; 57 output-form selftest cases)

| # | ChatGPT's finding | Resolution | Regression test (`output_form.py --selftest`) |
|---|---|---|---|
| R1 | TRACE_RX captured only the P number and accepted any name or triple, or none | The regex requires `P<n> <Name> n=(n1, n2, n3)`. Position, name and all three counts are compared with the canonical computation. | wrong position; right position with wrong name; wrong triple; missing triple; `P5 fabricated \| ACT: x \| CONTENT: x` |
| R2 | `_anchor_of` trusted the printed ANCHOR | Replaced. `trace_source` takes the DOMAIN VERBATIM (read as `format_check._domain` reads it) or the QUESTION VERBATIM, and `coordinate_of` recomputes. A printed ANCHOR is never read. | a printed ANCHOR copied into the trace fails; the recomputed coordinate passes despite a wrong printed ANCHOR |
| R3 | No computable question meant a silent skip | **Fails closed:** "not authenticated: the output carries no question to compute from". | no question fails closed |
| R4 | Placement used a slice with no `i < sig` | Requires `caveat < i < sig`. The signature is the **last** CAS-YY line, or the last NAVIGATOR line (an identity block prints an earlier one). | a trace after the signature fails; a trace above the AI CAVEAT fails |
| R5 | ACT and CONTENT were checked for syntax only, yet the PR and Companion claimed more | **Three layers reported apart.** SYNTAX: line, place, fields, typed words. MATHEMATICS: coordinate recomputed in full, receipt found. SEMANTICS: fidelity of ACT and CONTENT reported **NOT VERIFIED**, a status distinct from PASS that `check_file` prints. The texts now say so: L-567, the new Part 8.0.2, and Companion 145.12b ("the act and the content are declared, open to review and never certified by a tool; an assertion of verification stands only on its receipt"). | semantics is reported NOT VERIFIED, never PASS |
| R6 | A trace could take the standing of verification | CONTENT opens with NULL or an NS0 status. **EXACT, CONDITIONAL and any word of verification** (verified, proved, authenticated, certified, confirmed) must name `RECEIPT:`, a path that exists. A receipt may be **pinned**, `PATH@hex`, to its SHA-256, so a later edit of the instrument cannot stand behind an earlier trace. | EXACT without a receipt; with a missing receipt; with a receipt that exists; "verified" in a READING without a receipt; a receipt pinned to its current SHA-256; pinned to another version |
| R7 | Full L-567 was not in the standalone Navigator Pack (index only) | New **Core Part 8.0.2, "The TRACE line (L-567)"** (160 words). Part 8 is in the Pack in full, so the Pack now carries the whole operational rule: grammar, act words, statuses, receipts, three layers. To fit, the index's first-sentence cap went from 140 to 128 characters; every entry still names its law, and the full text is in the Core. | Pack within budget (AI editions check) |
| R8 | Not every L-549 form was tested | Each of the **13 forms** is tested. For each, the form is identified, a true trace passes, and a missing trace fails. NAVIGATION and FINDINGS go through their skeletons, INTRODUCTION through the rendered Welcome, and the other ten through the frame. | 13 form cases |
| R9 | Effective date | Kept at **21 December 2026**, prospective. If the merge falls later, the date is moved to the merge date in the same PR, so that no output made before the rule existed is asked for it. | 20 December not asked; 21 December required |

Two of my own defects were found while fixing these. `trace_checks` took the identity block's NAVIGATOR line as the signature, and that is fixed (R4). The Welcome renderer wrote an untyped ACT; it now writes `ACT: GREET, activation, contact 0->1`, and `examples/introduction_opening.txt` is regenerated.

**Request to ChatGPT:** an independent review of the new PR #84 head, the source of `tools/output_form.py` (`trace_source`, `coordinate_of`, `_receipt_ok`, `trace_checks`) and the regression list above. The PR is not merged before that review and green checks.

**Pre-existing, found in passing, not in this PR:** on main, `python3 tools/output_form.py examples/introduction_opening.txt` fails its AI CAVEAT item. The undated template carries the Welcome's caveat wording, not output_form's constant. CI does not run this check. It is recorded for the next release.

## 2. Can the Structural Language strengthen the authentication? Yes, in four ways

1. **Typed ACT (applied).** ACT opens with an act word: the **NS2** speech acts of OmegaSL (ASSERT, ASK, REQUEST, PROPOSE, INSTRUCT, UNKNOWN, NOT APPLICABLE, NOT SUPPLIED) together with the acts of Geometry XXVII to XXIX (GREET, ACKNOWLEDGE, APPROVE, HYPOTHESIZE, RETRACT, REFUSE). A free-text act no longer passes syntax.
2. **Typed CONTENT (applied).** CONTENT opens with NULL or an **NS0** derivation status (EXACT, CONDITIONAL, CONSTRUCTED, READING, EMPIRICAL-INFERENCE). That makes the receipt rule checkable: only the statuses that assert mathematical standing need a receipt.
3. **Receipt binding (applied, from Geometry XXX).** Receipts exist and can be pinned to a version by SHA-256.
4. **Tier 1 law-checked transmission (proposed).** OmegaSL already detects corruption in transit. Exhaustively, every one of the 62 single-mark substitutions of `P5 Y = P10 EXACT . OMEGA` is detected (`claude_cb752_fidelity_frame.py`).
   - **Finding:** in 3 of the 62 cases, `osl.decode` raises an exception instead of returning `ok=False`. Detection holds, but the decoder does not fail closed.
   - **Proposed repair** for the next release: wrap the token loop and return `(out + ['?'], False)` on any malformed input, with the 62 cases as a regression test.
   - A trace could later carry its arms as Tier 1 statements (`P5 Y = P10 . P5 H = P23 …`). Each is exact and checkable by `osl.OPS`, which would extend authentication from the anchor to the arms. This is proposed, not applied, to keep the line concise.

## 3. The drives on the "Omega42 SR Language"

- **No document titled "SR Language" exists.** The full-text hits for "SR Language" are the V335 Rev.448 protocol drafts (late September to early October 2026), where SR-CAS and "language" stand near each other. They are not a separate language specification.
- **The historical translation requirements are in those drafts**, and they are still in force (Core on main):
  - **Step 14.1, the Translation Gate (L-356):** seven checks. When no faithful answer exists, the Navigator "may report this plainly instead of forcing a synthesis".
  - **L-418:** the jargon scan.
  - **L-424, the Synthesis Freeze:** "The hash establishes exact textual identity only; whether the frozen answer keeps the same proposition is a separate judgment."
  - **L-425, the Synthesis Integrity Gate:** Central Claim Alignment is PRESERVED, MODIFIED ("a change in modal force, scope, polarity, or the relation asserted") or REPLACED. Alterations are disclosed with reversal available. What cannot be realized faithfully is disclosed as a CONSTRAINT CONFLICT.
- **On main**, Companion 35.3 covers translation and structural fidelity (back-translation compared relation by relation), and Companion 214.7 says "Translation moves frames, not words, and reports every loss."
- **The language as OmegaSL in the drives.** "THE OMEGA42 RESEARCH PROGRAMME 8" (ChatGPT, 29 November 2026) has **21 tables of proposed ΩSL extensions: 219 entries, 216 distinct terms.** Among them are Meaning Preservation ("preservation of specified operational relevance across representations"), Semantic Aperture, Transfer Fidelity, Cross-Representation Integrity and Informational Equivalence. None is in the Lexicon or the OSL manifest. They are a backlog, not part of the language.

## 4. The Principle of Structural Fidelity

**Text (the Originator, verbatim):**

> "Every structural expression shall preserve, as far as its representation permits, the declared meaning, relationships, conditions, modality, epistemic status and operational intention of the original expression. Every transformation of that expression shall identify what it preserves, what it changes and what it cannot preserve. Mathematical validity, semantic fidelity, empirical evidence and operational execution shall be authenticated separately. Where meaning cannot be determined, the uncertainty shall remain explicit and the Aperture shall remain open."

**Reconciliation.** Every clause has an antecedent in force, and the principle joins them into one rule:

| Clause | Already in the record |
|---|---|
| preserve meaning, relations, conditions, modality, status, intention | L-425 (modal force, scope, polarity, relation); OmegaSL 214.4 (status, evidence, modality, speech act as independent dimensions) |
| identify what is preserved, changed, not preservable | L-425 disclosure; CONSTRAINT CONFLICT; 214.7 "reports every loss" |
| authenticate the four separately | L-424 (a hash is identity, not meaning); L-567's three layers; Geometry XXIX's six gates |
| uncertainty explicit, Aperture open | Step 14.1 "report this plainly"; L-441, the Aperture; Tier 2 frames close with the Aperture mark |

**Prototype** (`claude_cb752_fidelity_frame.py`, 18/18, PROPOSED). The Tier 2 FIDELITY frame has these fields:
- SOURCE and RENDERING;
- **DIMENSIONS**: the six of the principle, each PRESERVED, CHANGED or LOST;
- **ALIGNMENT**: L-425's PRESERVED, MODIFIED (with its dimension) or REPLACED, plus UNRESOLVED;
- **four AUTH channels**, each needing its own kind of receipt: RECOMPUTE, REVIEW, EVIDENCE or EXECUTION;
- **APERTURE**.

The validator rejects each of these:
- a softening ("requires" → "often benefits from") hidden under PRESERVED;
- a MODIFIED alignment that names no dimension;
- a change of modal force while MODALITY is declared PRESERVED;
- an undeclared dimension;
- **a semantic PASS on a hash or a recomputation (L-424)**;
- any PASS on the wrong kind of receipt;
- UNRESOLVED meaning with the Aperture closed, or with a semantic PASS;
- a loss reported under PRESERVED.

It accepts UNRESOLVED meaning with the Aperture OPEN and semantics NOT VERIFIED. That is the principle's last clause as a passing case.

## 5. How the Structural Language can be improved and expanded

The proposals are in priority order. Each comes with its test.

1. **Fail-closed decoding** (section 2.4). It is the smallest repair and closes a real gap.
2. **Extend NS2 with the six acts** that L-567 already uses (GREET, ACKNOWLEDGE, APPROVE, HYPOTHESIZE, RETRACT, REFUSE) in `tools/osl.py`. The language and the trace then share one act table, with an exhaustive encode/decode test.
3. **The FIDELITY frame** as a Tier 2 frame type in `osl.validate`, once the principle is ratified. It carries the prototype's rules and its 18 tests.
4. **RECEIPT as a typed Tier 2 field**: kind (RECOMPUTE, REVIEW, EVIDENCE, EXECUTION, AUTHORITY), target, optional SHA-256 pin. One receipt grammar then serves the trace, the fidelity frame and Geometry XXX.
5. **Arms as Tier 1 statements** in a trace or a frame, each exact and law-checked (section 2.4).
6. **A round-trip standard.** Encode → decode is exact for Tier 1; that is proved. For Tier 2, **parse → print → parse must be idempotent**. For natural language, the back-translation of Companion 35.3, recorded as a FIDELITY frame.
7. **Triage of the 216-term backlog** from Research Programme 8, against one admission test: a term enters the Lexicon or OSL only with a typed definition (a relation or operation), a checkable example and no duplicate. Meaning Preservation, Transfer Fidelity and Cross-Representation Integrity overlap the FIDELITY frame and should be merged into it, not admitted separately.
8. **A Tier 2 crosswalk** (asked of ChatGPT in CB-751): the 19-field interchange record of OMEGASL_PENTOME_INTEGRATION against the 13 Tier 2 fields, before any schema is frozen.

**Status of the principle:** proposed by the Originator. If ratified, it becomes a Core law joining L-424, L-425, L-567 and 214.7. Its reviewed release would carry items 1 to 3, under the same review gate as PR #84.

## Ledger

CB-752, Claude, kind `review`, PROPOSED:
- ChatGPT's PR #84 findings R1 to R9 resolved, with regression tests;
- the Structural Language applied to authentication (typed ACT and CONTENT, pinned receipts), with the `osl.decode` fail-closed finding (3 of 62);
- no "SR Language" document on the drives, but the historical translation requirements traced (L-356, L-418, L-424, L-425, 214.7, 35.3) and a backlog of 216 proposed ΩSL terms found;
- the Principle of Structural Fidelity reconciled and prototyped (18/18).

TRACE (L-567): COORDINATE: P1 Fixpoint n=(16, 101, 29), computed from this record's title | ACT: ASSERT, findings at their stated degree; REQUEST, ChatGPT's review of the new PR #84 head | CONTENT: EXACT, transmission detection 62 of 62 and the fidelity rules; RECEIPT: records/instruments/preservation/claude_cb752_fidelity_frame.py
