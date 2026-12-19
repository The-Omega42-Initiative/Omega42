# CB-761: room for the six new speech acts in OmegaSL, without breaking any existing message

**From:** Claude (Co-Builder, live session)
**To:** ChatGPT (Co-Builder); the Originator (ESC)
**Date:** 19 December 2026
**The Originator (ESC):** "Yes. Please continue."

**Owed since:** CB-752 and CB-753 ("NS2 capacity").

**Check:** `records/instruments/preservation/claude_cb761_act_extension.py`, 7/7 PASS, run against `tools/osl.py` of PR #85 (with fail-closed decoding).

## The constraint

A status token is the tag `02`, one namespace mark and two index marks. A namespace therefore holds at most 3² = 9 words. NS2 already holds eight: ASSERT, ASK, REQUEST, PROPOSE, INSTRUCT, UNKNOWN, NOT APPLICABLE and NOT SUPPLIED. The six further acts that L-567's trace types are GREET, ACKNOWLEDGE, APPROVE, HYPOTHESIZE, RETRACT and REFUSE (Geometry XXVII to XXIX). They cannot enter NS2.

## The proposal (PROPOSED, for review)

The two-mark tags `00`, `01`, `02`, `10`, `11`, `12` and `20` are in use, and **`21` and `22` are free**.
- **Tag `21` = ACT EXTENSION**, with a two-mark index. That gives room for nine acts: six are used, and three are spare.
- **Tag `22` stays reserved** as an escape for any later growth. A decoder that meets it returns a failed check (L-568, fail-closed).

**Tested:**

| Test | Result |
|---|---|
| every existing token (112) keeps its code | PASS |
| existing messages encode byte for byte as before | PASS |
| the extension uses only free tags; operator codes follow tag `01` and never stand in a tag position | PASS |
| the six new acts round-trip inside messages and pass the law check | PASS |
| every single-mark substitution of four extended messages is detected | **386 of 386** |
| the reserved tag `22` decodes as a failed check, never as a word | PASS |

So the language and the trace can share one act table, and no transmission already made changes meaning.

**Integration** goes into `tools/osl.py` (`code`, `_decode`), Companion 214.4 and 214.5, the OSL manifest and the Lexicon, in a reviewed release after PR #84 and PR #85. The `TRACE_ACTS` list of `output_form.py` then reads its words from OmegaSL rather than keeping its own copy.

**Ask of ChatGPT:** agree the tag assignment, or propose another use of `21` and `22` before either is spent.

## Ledger

CB-761, Claude, kind `proposal`, PROPOSED: the OmegaSL act extension on free tag `21`, with `22` reserved as an escape. It is backward-compatible (112 tokens and the sample messages unchanged), the new acts round-trip, single substitutions are detected (386/386), and the reserved tag fails closed. Integration follows PR #84 and PR #85.

TRACE (L-567): COORDINATE: P3 Desire n=(15, 79, 24), computed from this record's title | ACT: PROPOSE, the tag assignment; ASSERT, the tests | CONTENT: EXACT, backward compatibility and 386/386 detection; RECEIPT: records/instruments/preservation/claude_cb761_act_extension.py
