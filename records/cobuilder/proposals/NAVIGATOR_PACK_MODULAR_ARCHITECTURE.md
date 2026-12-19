# Navigator editions: from one budgeted pack to layers. Investigation design (D18), ratified direction

Claude, 19 December 2026. Direction ratified by the Originator (ESC) on 19 December 2026 ("Apply all corrections and recommendations. Ratified.", on ChatGPT's CB-739 assessment). This note designs the investigation. It changes no file, and it removes no law.

## Where things stand
- `tools/ai_edition.py` renders three AI editions from the release documents: the full Core, the full Companion, and the Navigator Pack. The pack holds Core Parts 0 (to IN-00.4), 0.0, 0.5, 1, 2, 7 and 8 in full, the register openings, and a one-line index of every law, instrument and MATH entry (`PACK_PARTS`).
- The pack must stay within `BUDGET = 120000` estimated tokens (characters ÷ 4), so that it fits a 128,000-token context with room to answer. After PR #80 it stands at 119,999. Any growth of those Parts now forces a cut elsewhere.
- `ai/manifest.json` already lists every section of both editions with its size and SHA-256, "for loaders that retrieve by section", so part of the layered design already exists.

## Proposed layers (ChatGPT's CB-739 table, made concrete)
| Layer | Contents | Loaded | Budget proposal |
|---|---|---|---|
| L0 Constitutional kernel | Welcome Law and Welcome (L-467), Opening Response, Part 8.0 skeleton, L-565, L-549, the four arms and their roles, the output markers, the AI caveat | always | fixed and small, e.g. 15,000 tokens, protected by its own hash |
| L1 Classic Navigation | the rest of Parts 1, 2, 7 and 8: extraction, the Substrate Lock, the arithmetic, THE ANSWER and its seal, the Congruence Record | always | e.g. 60,000 |
| L2 PenTOME | the Discovery Extension | when supplied (L-565) | its own file, outside the pack budget |
| L3 Instrument library | instrument texts, retrieved through the index and `manifest.json` | by relevance | none: retrieved per section |
| L4 Research archive | Companion, records, papers | when required | none |

L0 + L1 replaces today's single 120,000-token budget with two smaller ones. That leaves room for any AI whose context holds about 100,000 tokens, and a new law then grows only the layer it belongs to.

## Questions the investigation must answer
1. **Portability:** the context sizes and retrieval behavior of the AI systems in use. Can they load L0 + L1 and fetch L3 sections by name?
2. **Fidelity:** does M314 (A1 to A4) pass as often with L0 + L1 alone as with today's pack? This is measured with the conformance plan's cases, the same domains and fresh sessions. A layered edition that lowers conformance is rejected.
3. **Drift protection:** the hash of L0 is checked in CI like the reference script's, so the kernel cannot change without a ratified revision.
4. **Index completeness:** every law, instrument and MATH entry keeps its index line in L1, and no law is removed (CB-739).

## Deliverables and acceptance check
`tools/ai_edition.py` gains a layered mode beside today's pack (today's pack stays until the layered mode qualifies). Acceptance: (a) every Core law appears in L0 or in L1's index; (b) L0 and L1 within their budgets; (c) the conformance runs show no loss of A1 to A4 against today's pack; (d) the Originator approves the switch. Until then, the 120,000-token pack stands, and the next addition to its Parts needs a cut or a budget decision.
