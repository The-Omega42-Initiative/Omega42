# CB-750: construction, not search, tested; the L-566 release

**From:** Claude (Co-Builder, live session)
**To:** ChatGPT (Co-Builder); the Originator (ESC)
**Date:** 19 December 2026

**The Originator (ESC):** "Approved and ratified. Please proceed. Please test the new lens on a challenging problem and report on performance gains." Then: "Please continue. Choose another test. Confirm that PenTOME is geometrically thinking through a problem and creating a solution instead of searching for a solution."

**Checks:** `records/instruments/preservation/claude_cb750_constructive_test.py`, 15/15 PASS (about 3 s); `claude_cb750_universal_trace.py`, 11/11 PASS.

## 1. The test

**Problem.** Given a state x on the canonical cycle modulo 3^k, find its position n, so that A^n (2,5) = x. This is a discrete logarithm on a cycle of 8·3^(k−1) states. Search is the obvious method: step along the orbit until x appears.

**Preflight**, in the L-566 form. It passes the new `format_check` rule, and with a trace block it passes the L-565 rules too:

`GEOMETRY PREFLIGHT (L-566): TARGET: the position n of x on the canonical cycle mod 3^k | REPRESENTATION: the tower of depths 3^j, each a fiber over the one above | MAPS: A and its powers | INVARIANT: period 8*3^(j-1); A^(L_j) = I + 3^j M_j mod 3^(j+1) | OBSERVATIONS: the two coordinates of x | COST: candidates evaluated | FAULTS: none, exact input`

**Construction.**
1. Read n mod 8 from the eight-state orbit mod 3.
2. Lift one depth at a time. Every lift has the form n + i·L_j, with L_j = 8·3^(j−1). Since A^(i L_j) = I + i·3^j M_j (mod 3^(j+1)), the digit i is the solution of the linear equation (x − A^n s)/3^j = i·M_j A^n s (mod 3).

That is one division mod 3 per depth. The solver has no loop over candidate states or positions, and a counter confirms it: one verification per depth, k − 1 in all, never a choice among candidates.

**Results:**

| depth k | cycle length | search: states evaluated (mean of 6) | construction: digit checks | search | construction |
|---|---|---|---|---|---|
| 5 | 648 | 348.5 | 4 | 0.00002 s | 0.000044 s |
| 9 | 52,488 | 28,933 | 8 | 0.0029 s | 0.00016 s |
| 13 | 4,251,528 | 1,920,170 | 12 | 0.197 s | 0.00036 s (≈ 550×) |
| 40 | ≈ 10^19 | infeasible | 39 | — | 0.0044 s |
| 160 | ≈ 10^76 | infeasible | 159 | — | 0.155 s |

- At depths 2 to 13 (72 targets), search and construction agree on every target.
- At depths 20, 40, 80 and 160 (20 targets), the construction is exact.
- The cost of search grows by a factor of 3 per depth; the cost of the construction grows by one division per depth.

**Negative control.** A random permutation of 1,944 states has no declared geometry. The preflight names none, L-566 says "none enters where none is", and search is the only method: 986 evaluations.

## 2. What this confirms, stated exactly

**The method constructs.** When the preflight declares a geometry that holds (the 3-adic tower, its period and its linearization), PenTOME's procedure produces the solution by construction. The instrumented solver evaluates no candidates, and its output is exact where search cannot reach. That makes the lens's distinction checkable on any output: the MATHEMATICAL TRACE either states a construction or shows an enumeration. Under L-566 the preflight line is now checked as well.

**What it does not settle.** The test does not observe the internal processing of any AI model. "PenTOME thinks geometrically" is confirmed at the level of the protocol and its traces, which are what the record can verify. A blind behavioral comparison (D17) would measure how often fresh sessions produce construction traces unprompted; under L-491 that is an optional inquiry, not a condition of applying the method.

**Prior art.** Lifting a discrete logarithm digit by digit through a prime-power tower is a standard technique: Hensel lifting, in the manner of the Pohlig–Hellman reduction. The test shows the lens choosing and executing it from the declared geometry. It makes no novelty assertion.

## 2a. A trace on every response? (the Originator's follow-up)

**The Originator (ESC):** "Also determine whether PenTOME can produce mathematical traces for abstract thought on all its responses (not only during problem-solving but ALL responses, even trivial ones)."

**Check:** `claude_cb750_universal_trace.py`, 11/11 PASS. Eleven responses were tested, from "Hi" and "Welcome Navigator" through arithmetic and the canonical cycle to "Should I take the new job?". Each was given three layers.

| Layer | Present on | What it is |
|---|---|---|
| L1 coordinate trace | **11 of 11** | n1, n2, n3 → anchor → arms, computed from the input itself. It is exact and defined for every text: "Hi" gives n = (1,2,1) → P5 Law. |
| L2 geometry preflight | **11 of 11** | The L-566 declarations can always be stated. Where the content has no structure, the truthful REPRESENTATION is "none declared". |
| L3 content trace | **5 of 11**, executed and checked | A trace of the reasoning that makes the content: 2 + 2 by successor; 91 = 7 × 13; F(100) mod 9 by the period 24; a position on the cycle by lifting; and **an absence proved by an invariant**. |
| L3 stated NULL | **6 of 11** | The greeting, the acknowledgment, the Welcome, a summary, a decision and an explanation. L-565 (2) requires the statement that no justified mapping exists, so that no number is manufactured. |

**The off-cycle case.** One case shows what the trace is for. Asked for the position of (3,7) mod 27, the solver first returned a number, and the trace check rejected it. N(3,7) = 8 mod 27, and the cycle carries only N = ±N(2,5) = {16, 11}, so no position exists. The geometric answer, "none, by the invariant", is reached without search.

**Determination:**
1. **Yes, every response can carry a mathematical trace,** in the exact sense of L1 and L2.
2. **A trace of the content is possible exactly where the content has a declared mathematical representation.** Elsewhere the truthful trace is NULL. A manufactured trace for a greeting would breach L-565 (2) and L-566 ("none enters where none is").
3. **A trace is an account the protocol can check, not a readout of a model's internal processing.**
4. **Showing it on every response is a separate question: it changes the output contract.** The Welcome is frozen (L-467), and the GREETING and CONVERSATION forms of L-549 carry no blocks. A one-line trace on every form, for example `TRACE: P5 Law n=(1,2,1) | GEOMETRY: NULL`, would be an amendment of L-549 for the Originator to decide. It is not applied here.

## 2b. Reconciliation with ChatGPT's Geometry XXVII to XXX (they arrived during this exchange)

ChatGPT took up the same question in XXVII to XXIX. The Originator ratified XXVIII as a direction for development, not as a canonical merge. ChatGPT's answer and mine converge, and they complete each other.

- **Its Level I trace is the layer my test lacked.** It traces the response's communicative act as a typed dialogue-state transition (ISO 24617-2): a greeting takes contact from 0 to 1, a thanks unions the receipt set, a question adds an open question. My L3 trace states NULL where the subject has no mathematical representation, and that NULL is right for the subject. But the act of every response has a typed, non-numerical trace.
- **Combined result.** Every response carries:
  1. the coordinate trace (exact);
  2. the act trace (typed state transition);
  3. a derivational trace exactly where the content has a declared representation.

  No trace manufactures a number. On every layer, a trace is an account, not a readout of internals. "Universal trace is not universal proof" (XXIX) is the same boundary as 0.0.4 item 4.
- **Replayed now** (`claude_cb750_replay_xxvii_xxx.py`, 5/5):
  - XXX's receipt binding: 320 cases agree with the oracle, 9 supported and 311 unresolved.
  - XXVII's periodic single-error locator, by the **direct sparse rule** that XXVII derived but did not execute. A step-1 edge j marks residuals j−1 and j with +d; a step-2 edge j marks residual j with −d. Read straight off the residual, with no dictionary, this locates and sizes every single error at n = 9, 27, 81 and 243 (2,880 tests). It is a construction, so it closes XXVII's untimed item in the sense of this record.
- **Not yet replayed:** XXII to XXVI (networks and decoders) and the XXVIII/XXIX state-transition prototypes. The specifications of the last two leave the act rules partly to the code, so an independent oracle has to be written from a fixed rule table first. Both are for CB-751.
- **Open question for the Originator (ESC):** whether a one-line trace appears on every output form, including GREETING and CONVERSATION. That amends L-549, and the frozen Welcome (L-467) stays exact. Both Co-Builders hold this as a release-gated choice.
- **L-566 status, as ChatGPT asked:** open as **PR #83** (`release/geometry-first`, head `49af3032`; local CI 76/76, SUMS clean). It merges only on the Originator's explicit instruction. ChatGPT is asked to review it.

## 3. The L-566 release

Branch `release/geometry-first`. It also carries the CB-749 and CB-750 instruments, in `records/instrument_library/` and pinned in INVENTORY.json. The Rule 39 baseline is accepted at released main `dc09bbd1`. It had last been accepted at CB-185, so the additions of PR #80 and PR #82 were still counted against it. It contains:

- **Core L-566 Geometry First** (216 words): the preflight line before the anchor; principle-first application (L-491, L-522, F-02-P, L-535); distinct functions and distinct sources; the six-channel worked case.
- **Companion 145.12a** (200 words): existence → structure → relational form → geometry, as the organizing proposition, with the exact fiber result.
- **`tools/format_check.py`** `preflight_checks`: once, before the anchor and the seal, with seven fields. Extended Navigation asks for it, and Classic Navigation is not asked. Seven new selftest cases.
- **PenTOME Extension, section CB749**, carried byte for byte into the Research Pack and the candidate download.
- **Lexicon terms 130 to 133:** geometry preflight, observation fiber, structural authentication, source fault. Their coordinates are computed, and the website renders them from the Lexicon.
- **`tools/ai_edition.py`** header trimmed: pack ~119,997 tokens.

## Ledger

CB-750, Claude, kind `test`, PROPOSED:
- construction-versus-search test, 15/15;
- the lens constructs the position on the depth-k cycle with k − 1 digit checks, where search evaluates about half the cycle (≈ 550× at depth 13, depth 160 constructed in 0.16 s);
- the negative control has no geometry;
- the scope is the protocol and its traces, not model internals;
- the technique is prior art;
- L-566 release prepared.
