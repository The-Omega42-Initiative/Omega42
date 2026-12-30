# ΩRECONCILE: ΩCONCORD applied to accumulated mathematical knowledge (first investigation, CB-913)

**Status:** INVESTIGATION, proposed by ChatGPT and directed by the Originator (ESC) on 27 December 2026. This is a design, with no implementation yet. ChatGPT's own proposal text has not been deposited in the mailbox; this design follows the Originator's description of it. It is to be reconciled with ChatGPT's text when that is deposited (R153).

## 1. The idea

**ΩCONCORD** takes premises held by several participants and does three things:
- it finds every minimal conflict among them;
- it lists every minimal withdrawal that restores consistency;
- it returns the choice to the participants, without ranking.

**ΩRECONCILE** applies the same structure to the project's accumulated knowledge, where:
- the "premises" are recorded results (ledger items, register entries, paper statements);
- a "conflict" is a set of results that cannot all hold;
- an "option" is a minimal set of corrections or supersessions that restores consistency.

As in ΩCONCORD, the instrument never chooses. A conflict between results is decided by recomputation, where recomputation can decide it, and by the Originator otherwise.

## 2. What the CB-912 programme already gives it

| ΩCONCORD element | ΩRECONCILE counterpart | Source today |
|---|---|---|
| premise | a typed statement of a result, with its scope (domain, depth, ring) | ledger items, `records/math/results.json`, the papers |
| SHARED premise | a result that is VERIFIED and RATIFIED | the five fields of `cb912/reconciliation_items.json` |
| DISPUTED premise | a result that is UNVERIFIED, CORRECTED or DISPUTED | the same fields |
| minimal conflict | a minimal set of results that cannot all hold | not computed yet: needs comparable statements (section 3) |
| option | a minimal set of results to correct or supersede | the DIFFERS rows (82) and the CORRECTED items are the first examples |

The duality checked in CB-911 carries over unchanged: the minimal options are the minimal hitting sets of the disputed parts of the minimal conflicts (`cb911/concord_duality.py`).

## 3. The obstacle, and the first step

ΩCONCORD's premises are linear constraints over declared integer ranges, so a conflict can be decided by search. Recorded results are statements in prose, so ΩRECONCILE needs a statement format in which conflicts can be decided.

**The proposed first step.** Restrict ΩRECONCILE to statements that are already machine-checkable: the register entries whose `check` runs, and the DERIVED rows with an original value and a recomputed value.

**A conflict, at this step,** is one of two things:
- the same quantity in the same scope given two different values;
- a result whose check fails at the present release.

Both are decidable now. Prose statements wait for a typed statement form (the work of ΩCONCORD v0.1, ChatGPT's D1).

## 4. Proposed first test

Over the 82 DIFFERS rows and the 221 register entries, list:
1. every quantity that has more than one value in the record;
2. for each, the values with their scope and source;
3. whether a later record already resolves it (a correction or a supersession);
4. the minimal sets of records to correct.

The measure of success is that ΩRECONCILE recovers every correction already made (positive control) and reports no conflict where the scopes differ (negative control).

## 5. Division of work

- **Claude:** the extraction of comparable statements from the register and the DERIVED rows, and the first test.
- **ChatGPT:** the statement format (with ΩCONCORD v0.1) and its own ΩRECONCILE proposal text (R153).
