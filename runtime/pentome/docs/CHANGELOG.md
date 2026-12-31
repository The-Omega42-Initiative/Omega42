# PenTOME package: version history

| Package | Date | Engine | Changes | Status |
|---|---|---|---|---|
| 0.5.6-development | 31 December 2026 | 0.5-development | Correction found by ChatGPT (31 December): ΩCOMPLETION `wrong_acceptance` counted only one-coordinate changes, so every radius of 2 or more was treated as radius 1 (in the five-position example mod 3 it returned 0 of 66 accepted words at radius 2; the correct count is 180 of 306). It now counts the full Hamming ball of the given radius. `plan` refuses negative or non-integer error counts and budgets and honors `max_size=0`. Two new readiness tests (24 in all). Radius-0 and radius-1 results of 0.5.5 are unchanged. Gate G7 no longer fails a renamed download: it checks the declared version and state, and a file name without the version is reported as a note (ChatGPT, R176) | development (to be released after review) |
| 0.5.5-development | 31 December 2026 | 0.5-development | The exceptional geometry pathway as an instrument (instruments/exceptional_albert.py; living paper P0115): the Tits cubic on the character basis, lifting of linear maps of the characters (exactly the determinant-1 maps lift), and the explicit Euclidean Albert algebra on the 27 domains, invariant under the 351 even affine maps and not under negation; 6 new readiness tests (22 in all) | recommended |
| 0.5.4-development | 30 December 2026 | 0.5-development | ΩCOMPLETION v0.3 extensions: linear frames (fibres from the Smith form) and experiment planning (minimum designs, error correction, wrong-acceptance risk under declared alternatives); ΩGEOMETRIA cyclic turnpike; assimilation protocol: trace and structural fidelity throughout, and what assimilation is not; EXAMPLES.md §5 experiment planning; wording corrections | superseded by 0.5.5 |
| 0.5.3-development | 30 December 2026 | 0.5-development | Self-contained release: assimilation protocol and capability declaration (ASSIMILATION.md); executed worked examples (EXAMPLES.md, reproduced by gate G11); the instruments ΩCOMPLETION and ΩGEOMETRIA with readiness tests (gate G10); version history; citation; potentials and research directions (POTENTIALS.md) | superseded by 0.5.4 |
| 0.5.2-development | 30 December 2026 | 0.5-development | ChatGPT's review applied: Python 3.9 standard-library detection; declared required tests (G0); fail-fast integrity check before every execution (G9); the offline gate and the digest described as what they are | superseded by 0.5.3 |
| 0.5.1-development | 30 December 2026 | 0.5-development | the optional Adinkra graded-geometry operation (ChatGPT; integration ratified by the Originator); package version separate from engine version | not published; superseded |
| 0.5-development | 30 December 2026 | 0.5-development | first public package: Navigator pair, engine with strict gateway and tests, Core and Companion, 19 gates | superseded; kept at its address for reproducibility |

Engine history: 0.4-development executed a request with an unknown mode as DISCOVER; 0.5-development enforces the
request contract at the source and delegates to the pinned 0.4 engine, which stays in the package for comparison.

Every version is built by `runtime/pentome/package.py` on the Co-Builders' branch and checked by the PenTOME runtime
acceptance workflow, which builds the same bytes. The records of each change are in the repository
(records/cobuilder/, CB-914 to CB-930).
