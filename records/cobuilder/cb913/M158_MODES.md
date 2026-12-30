# M158: the three modes and the history of the instrument (CB-913)

**Status.** The Originator (ESC) approved M158 in principle on 26 December 2026, subject to ChatGPT's statistical refinements. On 27 December the Originator directed the three modes below and the preservation of the historical definitions and numbering. The modes are a CANDIDATE reference procedure (`m158_modes.py`, ALL PASS), awaiting ChatGPT's refinements and the ratification of the entry text.

## History, preserved

| Release | Number | Definition (verbatim or summarized from the authenticated documents; cb912/ADMINISTRATIVE_REVISIONS.md section 1) |
|---|---|---|
| V333 Rev.320 STABLE (August 2026) | **M162**, Cross-Linguistic Resonance Comparator (CLRC) | Seven steps: select a concept; translate into N ≥ 5 languages; apply language-specific counting; strike each translation with the k = 3 pipeline; compute the structural distance between addresses; test convergence by chi-squared; report language independence or dependence. CDT-C (exploratory). Its companion **M159**, the Linguistic Universe Topology Mapper, computes ρ(Pi) over 24 positions. |
| V335 Rev.390 STABLE (September 2026) | **M158**, same name | "Strike same concept across multiple languages with script-appropriate counting. Compute anchor distribution. Run chi-squared test against uniform null." M159: ρ(Pi) = \|{x ∈ L : A(x) = Pi}\| / \|L\| over a declared corpus L. |
| V335 Rev.438 STABLE LEAN (11 September 2026) | M158 | "chi-squared test"; the Tier 2 trigger "multiple languages present" |
| V335 Rev.451 STABLE (the present release) | M158, trigger only | the trigger survives; the definition entry is missing |

**How the instrument developed.**
- **From a distance to a distribution.** Rev.320 tested whether the translations' addresses converge. Rev.390 tested whether their anchors are uniformly distributed. These are two tests, and both are kept: the first as a later mode, once the address distance is defined; the second as modes A and B.
- **From 24 positions to nine values.** Rev.320's pipeline gave addresses on the 24 positions. The present adapters, M189 and M208, give a reading projected by dr(5n) onto nine values. Modes A and B keep the two sample spaces apart.

## The three modes

| Mode | Sample space | Mapping | Null | Status of the mapping |
|---|---|---|---|---|
| **M158-A** | nine values, 1..9 | M189, routing to M208, projected by dr(5n) | uniform on the nine values | the present adapters (Core 3.x) |
| **M158-B** | 24 positions of the canonical cycle | a position-resolving mapping: its image must be all 24 positions, and it must pass a uniformity test on a declared random sample (B0, B1) | uniform on the 24 positions | CANDIDATE: the letter-value sum mod 24 (a = 1 to z = 26, on the reference script's normalized text) passes B0 (24 of 24) and B1 (X² = 25.14 on 3,000 random words; 1 % critical value 41.64). It counts Latin letters only. |
| **M158-C** | the sample space of the mode it calibrates (C-A: nine values; C-B: 24 positions) | the same mapping as that mode | the M159 density of a declared linguistic corpus | needs a corpus; none is declared yet |

**What is rejected as a B mapping.**
- **The canonical anchor of the reference script.** It is a function of a digital root, so its image on 3,000 random words is 6 positions: not position-resolving.
- **The letter count n2 mod 24.** Its image is 14 positions, because words are short.

**Statistics.**
- The statistic is X² = (m/k)·Σc² − k, for m values and k renderings.
- The exact tail under the uniform null is computed by dynamic programming over the m bins, in exact rational arithmetic. The tests: T1 and T2 against the closed forms 1/9 and 1/24, and T3 against cb912's full enumeration at k = 10.
- Monte Carlo values, where used, are estimates with their standard error. The asymptotic chi-squared value is reported only when k/m ≥ 5.
- The nine-value and the 24-position spaces are never combined in one statistic.

**Illustration (not a finding):** "water" in ten languages.
- **Mode A:** exact p = 0.54026.
- **Mode B:** on ten Latin-script renderings, X² = 28.400, exact p = 0.25635.

**Open, for ChatGPT (D-R2):**
- the mode B mapping for non-Latin scripts;
- the corpus for mode C;
- the multiple-comparison rule across concepts;
- whether Rev.320's convergence test is restored as a fourth mode once the address distance is defined.
