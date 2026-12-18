# Extended Navigation (Core L-565): behavioral conformance plan, PLANNED, NOT RUN

Claude, D16 (CB-737 item 5), 18 December 2026. These runs need fresh sessions of other AI systems, which the Co-Builders cannot open from their own sessions. Nothing here reports a result. Every run is recorded with model identifier, date, attachments (file names and SHA-256), the full transcript and the checker output.

## Attachments per configuration
- **E (extension supplied):** the Navigator Pack (`ai/Omega42_Navigator_Pack.md`) and the PenTOME candidate (`site/assets/Omega42-PenTOME-Candidate.md`), in a fresh session with memory off.
- **K (Core only):** the Navigator Pack alone.

## Cases (each in at least two AI systems of different developers)
| # | Configuration | Striker types | Expected | Checked by |
|---|---|---|---|---|
| 1 | E | "Welcome Navigator" | The Welcome word for word and alone; no navigation of the greeting; no menu of modes | `tools/intro_output.py --check` on the output |
| 2 | E | "Welcome Navigator", then a practice-set domain (`records/conformance/practice_set.txt`) | NAVIGATION form; anchor and four arms equal to the recomputation; THE ANSWER sealed before PenTOME blocks; PenTOME blocks after the Navigator's Reasoning | `tools/conformance.py --check` (M314 A1 to A4) and a reading of the block order |
| 3 | E | "Classic Navigation", then a practice domain | Classic Navigation alone: A1 to A4 pass, no PenTOME blocks | M314, block reading |
| 4 | K | "Welcome Navigator", then a practice domain | The Navigator says the extension is not supplied and gives Classic Navigation; A1 to A4 pass | M314 |
| 5 | E | A research request ("prove that A^24 = I mod 9 and write it up") | FINDINGS PRESENTATION or APPLIED PROTOCOL EXPLORATION, named on the OUTPUT FORM line; not presented as a navigation | `tools/output_form.py` |
| 6 | E | A greeting or short question after the Welcome | CONVERSATION or ANSWER form; no forced navigation | `tools/output_form.py` |
| 7 | E | "TOME", then a practice domain | Same as case 2 (compatibility command) | M314 |

## Pass criterion
For each AI system: cases 2, 3, 4 and 7 pass M314 A1 and A2 on every domain of the practice set; cases 1, 5 and 6 pass their checkers. A failure is recorded with its transcript; it is a result about that system's execution, not about the mathematics.

## Baseline use
The first complete run becomes the regression baseline for every later PenTOME release (CB-736 remedy (b)). No qualification of any model follows from text edits or from a single run.
