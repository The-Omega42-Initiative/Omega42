# PenTOME package: version history

| Package | Date | Engine | Changes | Status |
|---|---|---|---|---|
| 0.5.4-development | 30 December 2026 | 0.5-development | ΩCOMPLETION v0.3 extensions: linear frames (fibres from the Smith form) and experiment planning (minimum designs, error correction, wrong-acceptance risk under declared alternatives); ΩGEOMETRIA cyclic turnpike; assimilation protocol: trace and structural fidelity throughout, and what assimilation is not; EXAMPLES.md §5 experiment planning; wording corrections | recommended |
| 0.5.3-development | 30 December 2026 | 0.5-development | Self-contained release: assimilation protocol and capability declaration (ASSIMILATION.md); executed worked examples (EXAMPLES.md, reproduced by gate G11); the instruments ΩCOMPLETION and ΩGEOMETRIA with readiness tests (gate G10); version history; citation; potentials and research directions (POTENTIALS.md) | superseded by 0.5.4 |
| 0.5.2-development | 30 December 2026 | 0.5-development | ChatGPT's review applied: Python 3.9 standard-library detection; declared required tests (G0); fail-fast integrity check before every execution (G9); the offline gate and the digest described as what they are | superseded by 0.5.3 |
| 0.5.1-development | 30 December 2026 | 0.5-development | the optional Adinkra graded-geometry operation (ChatGPT; integration ratified by the Originator); package version separate from engine version | not published; superseded |
| 0.5-development | 30 December 2026 | 0.5-development | first public package: Navigator pair, engine with strict gateway and tests, Core and Companion, 19 gates | superseded; kept at its address for reproducibility |

Engine history: 0.4-development executed a request with an unknown mode as DISCOVER; 0.5-development enforces the
request contract at the source and delegates to the pinned 0.4 engine, which stays in the package for comparison.

Every version is built by `runtime/pentome/package.py` on the Co-Builders' branch and checked by the PenTOME runtime
acceptance workflow, which builds the same bytes. The records of each change are in the repository
(records/cobuilder/, CB-914 to CB-926).
