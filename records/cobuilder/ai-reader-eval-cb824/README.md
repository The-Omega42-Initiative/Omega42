# Unfamiliar-AI evaluation of the Omega42 website, before and after the modernization (CB-824, CB-825)

This folder holds the complete record:

- `RUBRIC.md` is the rubric, committed before any run (SHA-256 2f6a592c749cbe639ecaf70bc884cfd936d57f860b3e6df72a0566fed4c5b9fb, computed when it was written).
- `raw/` holds the full transcript of every run: the prompt, every WebFetch call with its result, and the final report, all verbatim. Each was extracted from the session's subagent transcripts by CB-825. E-mail addresses, had any appeared, would be replaced; none did.
- `baseline_scores.json` and `after_scores.json` give the item scores. `SCORING.md` gives the reason for each scoring decision.

## Design
| | Before | After |
|---|---|---|
| Site revision | main 103892f5 (Discovery Edition live, before the modernization) | main 60ef9009 (PR #96) |
| Runs | B1, B2, B3 | A1, A2, A3 (index.html); A4 (bare root URL, as a control) |
| Address given | `https://the-omega42-initiative.github.io/Omega42/` | `.../Omega42/index.html` (A1–A3), `.../Omega42/` (A4) |
| Agents | fresh general-purpose subagents (Claude, the same model as the scorer), at most 8 WebFetch calls on the site, no search, no code, no local files | same |
| Scorer | Claude (Co-Builder) | same |

The prompts are identical apart from the address, and A4 was additionally asked to report stored copies. The before prompt is in `raw/before_B1.md` and the after prompt in `raw/after_A1.md`.

## Results
| Phase | Report (of 12) | Quiz (of 8) | Misconceptions |
|---|---|---|---|
| Before, mean of 3 | 8.5 | 7.0 | 2 (both: "the PenTOME comparison has not been run") |
| After, index.html, mean of 3 | 11.5 | 8.0 | 0 |
| After, root control | 12 | 8 | 0 |

## Limitations
1. **The evaluators were not fully unfamiliar.**
   - They ran inside this session's environment. Their system context includes the user's general preferences, which name the Omega42 protocol, and they had read access to the user's memory tools. None called the memory tools: see the raw transcripts.
   - Their final notes to the coordinator show context leakage. B1 refers to "directive 7" and "directive 8", which appear nowhere on the website. This does not change the site-derived answers, but it means "unfamiliar" is not established.
   - Both phases share this condition, so the comparison is fair in that respect. The absolute scores may be inflated.
2. **One model family.** All runs used the same model as the scorer. There are no other providers.
3. **Small sample.** Seven runs, with no confidence intervals.
4. **The scorer is a Co-Builder** with an interest in the result, and scoring was not blinded to phase.
5. **Changed address.** The after runs were given index.html because the fetch tool serves the bare root from a stored copy of 20 November 2026. The A4 control used the bare root and still scored 12/8 by following links to fresh pages. Its homepage was the stale copy.
6. **Page selection differs between runs**, so some of the difference comes from which pages each agent chose to fetch.
7. **What is measured.** This measures comprehension of the website. It says nothing about whether PenTOME improves an AI's investigative capability. That remains untested beyond ΩFRONTIER IV, which found no accuracy advantage.

The larger independent evaluation designed in CB-825 (`../ai-reader-eval-protocol-v1/`) addresses limitations 1 to 4.
