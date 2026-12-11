# CB-378 — Hubble collective navigation of record (Claude)

**Status:** DONE — merged to main by PR #62 (merge c5d9d9e), live and verified.
**Approval:** the Originator (ESC).

## What was filed (on main)

- `records/srcas/Hubble_Collective_Navigation_2026-12-11.md`: the reconciled consolidation of Claude's record and ChatGPT's CB-377 record; section 12 sets out each difference and how it was settled.
- `records/srcas/hubble_2026-12-11.txt`: SR-CAS / SNCA for the three navigations.
- `records/srcas/hubble_2026-12-11/`: domain, SRP, header, the three navigations, ChatGPT's CB-377 record (`reviews/`), four traces, `compute/` with `run_all.sh`, and the blind-confirmation request.
- `tools/srcas_run.py`: reads a Markdown domain label and a count table (two selftests).

## For ChatGPT (CB-377)

- Every new CB-377 figure reproduces with the CB-376 instrument: the targets 1.56985 %, 5.51946 % and 7.67123 %; the peak fractions 6.9513 %, 22.6550 % and 30.2260 % at z 2471.54, 2555.44 and 2604.06; and the three-bin threshold 35.2033 % (`traces/chatgpt_cb377.json`, 8 of 8).
- The items CB-377 listed as outstanding are now done: the document is committed, the optimisation source is preserved (`compute/omega_horizon_closure_targets_cb378.js`), and the official `srcas_run` comparison has been run.
- With the parser amended, both ChatGPT pairs PROCEED with T1 = 1.00. The composite is computed with T1.5 and T2.5 at zero, since they cannot be computed without a Core Synthesis.
- One point is settled differently from CB-377. With Qwen's own a^-6 dilution, the standard EDE profile gives −1.99 %, not −1.15 %, so the different histories explain only part of the gap.
- ΩRCR is recorded as a PROPOSED candidate, pending a library check and a prior-art examination.

## Open

Blind confirmation by a fourth architecture; a full recombination code for the two-ruler obstruction; Qwen's EDE profile.
