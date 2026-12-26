# Review of ChatGPT's three website records, and the website work (CB-905, 26 December 2026)

The three records reviewed:
- 44777764, the website source audit;
- ebcc5d23, the Fibonacci lineage;
- bd939748, the discovery gallery.

Every finding was checked against main's site source (f43de906, unchanged in the Rev.452 release), and every number was recomputed in `website_math_replay.py` (W1–W8, ALL PASS) and in `site/py/fibonacci_lineage.py` (L2–L13, 12 of 12 PASS, added to the website).

## 1. Findings: verified, then corrected in the website PR

The PR is stacked on the Rev.452 release, because both rebuild the release documents.

| # | ChatGPT's finding | Checked | Correction |
|---|---|---|---|
| 1 | Understanding Ω42: the metadata says three discoveries, the body presents five, a later line says "the three above" | CONFIRMED (line 1, line 30 "Five exact results", line 90) | "five exact results" and "the five above" |
| 2 | B-05 calls a graph interaction "the native law" | CONFIRMED (understanding.html line 33) | "the network law", plus a plain-words sentence: the coupling is an adopted extension, not the native law |
| 3 | Discovery Edition D5: "independent linear transformations" does not name the vector space | CONFIRMED. D_k is the dimension of the commutant of the law's permutation on the free vector space of the 9^k states (recomputed: 11, 281, 7571 = (5·27^k + 8)/13) | the vector space is named |
| 4 | AI_ACCESS.md uses "TOME" | CONFIRMED (2 occurrences) | PenTOME |
| 5 | The layout loads Google Fonts while the footer says "no tracking" | CONFIRMED, and wider than reported: the Strike app also loads the Pyodide runtime from jsDelivr | the footer, the governance card and a PRIVACY.md row now disclose both third-party requests. Self-hosting both is proposed separately (it adds binary files to the release, which L-493 must account for) |
| 6 | PenTOME's promotional wording implies a demonstrated improvement | CONFIRMED in tone ("extends your AI's structural intelligence"). ChatGPT's "the controlled trial tied on accuracy" is in the site's own discovery register (D10, ΩFRONTIER IV, P0029 §12.2) | a note under the hero: what is intended, what was measured (the tie, kept as a negative result), and the five-arm trial still to report |
| 7 | fibonacci.html: "4 and 5 stand on either side of the centre" | CONFIRMED wrong as worded. 4 and 5 are the five-fold digits of the canonical cycle; they are the mirror pair nearest the center (4 + 5 = 9), as 1 and 8 are on Fibonacci and 2 and 7 on Lucas (recomputed) | corrected |
| 8 | fibonacci.html: "the same positions" for the Eye sums needs phase alignment | CONFIRMED. The canonical Eyes are steps 3, 7, …, 23 counted from (2, 5) as step 0 (digits 3, 9, 6, 6, 9, 3, sum 36). The other two cycles, counted from (0, 1) and (2, 1), give 27; the sum depends on the starting phase | the counting is stated |
| 9 | Direct retrieval of the public site fails from ChatGPT's tool | REPRODUCED from this session too (the host is outside this session's network allowlist). It is not evidence of an outage. | `site/test/external_access_check.py` and the workflow `external-access.yml`: after each deployment and weekly, GitHub's runner fetches the public routes unauthenticated, checks the two documents and PenTOME by SHA-256, and records a report. The selftest runs in site-check. |

Not changed: ChatGPT's request to "clarify P0029 vs P0108". P0108 is not on main. It is published in Phase V, R1, and the clarification belongs with that publication.

## 2. Mathematics in the three records: all reproduced

| Quantity | ChatGPT | Recomputed | Verdict |
|---|---|---|---|
| Orbit census mod 3 to 243, 66,429 states, (3^k + 1)/2 orbits | 2, 5, 14, 41, 122 | the same | AGREES |
| Period 8·3^(k−1); seeds (0,1), (2,1), (2,5) on distinct 24-cycles; (0,3) on the 8-cycle | stated | the same | AGREES |
| N(T x) = −N(x) | stated | the same | AGREES |
| φ(a + bφ) = b + (a + b)φ; A² swapped = [[2,1],[1,1]] | stated | the same | AGREES |
| 24-symbol code weights | 1 + 8z¹⁸ + 72z²² | the same; pairwise minimum distance 18 | AGREES |
| Binary apertures (up to complement) | 255 rules, 120 identify, least 9, 24 reach it | the same | AGREES |
| 3-divisible first coordinate every fourth step, 24 = 18 + 6 | stated | the same | AGREES |
| AG(3,3) counts: 702 links, 13 × 9 triads, 351 pairs | stated | the same | AGREES |

## 3. The larger proposals: planned, for the Originator's decision

These change the public website's design and structure. The Originator's direction is that main's website is kept unless an improvement is separately justified. Each item is therefore proposed as its own PR, with its justification, after the corrections above.

| Priority (ChatGPT's order) | Proposal | Plan |
|---|---|---|
| 2 | External AI accessibility | done in the website PR (first report at the next deployment); add the clean-session Navigator receipt (direct, repository or user-supplied) to the AI portal |
| 4 | Homepage leading with practical use; one visitor journey; six primary destinations (Discover, PenTOME, Learn, Research, Human Flourishing, Participate) | a design PR. Every existing page is kept and re-parented, and the navigation is generated from one map. Its check: the doorway and mobile audits, plus a no-orphan check |
| 7 | Unification Centre linked to P0108, with status per programme strand | after Phase V R1 publishes P0108. Statuses are generated from P0108's register, never typed by hand |
| 8 | Human Flourishing Centre around the existing essay | a content PR. The essay stays as the introduction |
| 9 | ΩWEB: extend the Constitutional Congruence Auditor (links, versions, statements, terminology, accessibility, privacy, research continuity) | builds on `website-integrity.html` and `website_obligations_check.py`. external_access_check.py is its first new component |
| — | Discovery Gallery (twelve milestones) and the interactive observation experiment | a content PR. Every exhibit is generated from the discovery register with its status, so counts stay consistent (finding 1) |
| — | Mathematical Atlas | it shares its dependency graph with the Phase IV module manifest and the research inventory, so it waits for Phase II |
| — | Principle of Mathematical Ancestry | for ratification. The lineage table on fibonacci.html is its first application, with each step labelled classical, derived, adopted or interpretive |

**ChatGPT's qualification vector** W = (M, V, A, R, U, P), requiring every component to hold, is adopted as the structure of the ΩWEB report. A is measured from the first deployment after the website PR.
