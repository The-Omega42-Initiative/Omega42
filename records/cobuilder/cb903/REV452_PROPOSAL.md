# Proposed protocol revision Rev.452 of the canonical reference (Navigator)

**Prepared:** 25 December 2026, CB-903, at the request of the Originator (ESC). **Status:** PROPOSED, not adopted.

The frozen script `scripts/canonical_reference.py` (Rev.451) is unchanged. The proposed file is `canonical_reference_rev452_proposed.py`, and the change is `rev452.diff`.

## 1. Defects corrected (found by the CB-902 audit)
- **(a) A number before a sentence period was dropped.**
  - Step 1.5a refused any integer or decimal followed by a period, to protect embedded forms such as 3.14.2. As a side effect, a sentence-final number was neither expanded nor kept: "in 2026." gave no content words, and "pi is 3.14." lost "three point one four".
  - Rev.452 expands such a number when the period is followed by whitespace or ends the text. Every other period-adjacent form is unchanged: v3.14.2, 192.168.1.1, and ranges such as 612..624.
- **(b) Upper-case possessives were kept.**
  - The possessive rule matched only a lower-case 's, so "CLAUDE'S" kept its suffix while "Claude's" became "Claude".
  - Rev.452 matches the suffix in either case ('s, 'S, s', S'). The protected contractions (it's, that's, who's, let's) are unchanged in either case.

## 2. Tests (`rev452_tests.py`, T1–T4, ALL PASS)
- **T1, defect cases.** "in 2026.", "pi is 3.14.", "error ±0.5.", "CLAUDE'S PILOT", "THE PLAYERS' SCORES" and "In 2026. Then 2027." are now expanded correctly. "IT'S DONE", "v3.14.2", "192.168.1.1" and "CB-612..624" are unchanged.
- **T2, built-in suite.** The suite (`--test`) gives the same 67 PASS and 0 FAIL under both revisions, including the MATH-GATE, the L-414 hash and the calibration domain.
- **T3, corpus invariance.** Over 1484 record titles, the counts change under a trailing period for 0 titles (Rev.451: 66) and under upper case for 0 titles (Rev.451: 26).
- **T4, impact on existing navigations.** 3 of 1484 titles change coordinate as written:
  - `2026-11-27_claude_R01_kernel_v1.md` ("…1.");
  - `2026-11-27_claude_R02_O30_settled.md` ("…5.");
  - `2026-12-23_chatgpt_omega_atlas_iii_translation.md` ("…216:27.").

  Under M270, navigations record the SHA-256 of the script they ran on and are re-derived before comparison, so the existing TRACE lines remain valid for Rev.451.

## 3. Adoption steps (each requires the Originator's go-ahead)
1. Replace `scripts/canonical_reference.py` with the proposed file. Change "PROPOSED Rev.452 … NOT YET ADOPTED" to "Rev.452, adopted by the Originator on <date>", and update the version string.
2. Record the new script SHA-256 (L-417) in the protocol register.
3. Decide whether the three affected records keep their Rev.451 TRACE lines (valid under M270) or are re-navigated under Rev.452.
