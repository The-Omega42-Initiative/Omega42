# PenTOME in five layers, L0 to L4: measured design and qualification plan (CB-906, 26 December 2026)

**Status: DEVELOPMENT OBJECTIVE (approved by the Originator for investigation); not adopted.** The tested three-layer design of CB-905 stays as the fallback.

**Receipts:**
- `layers_l0_l4.py` and its `.txt` (F1–F4, ALL PASS);
- `atlas_build.py`, its `.txt` and `atlas_prototype.json` (A1, A1b and A2, ALL PASS);
- `L0_BOOTSTRAP_DRAFT.md`.
All were measured on the Navigator Pack of the Rev.452 release (PR #100, 119,176 tokens).

## 1. Measured layers

| Layer | What it holds | Size (estimated tokens) | Loaded |
|---|---|---|---|
| L0 bootstrap | activation, capability declaration, the layer manifest with SHA-256, the rule for an unavailable module | ~777 | always, first |
| L1 kernel | Introduction to IN-00.4, register and frame, Parts 1, 2 and 7, Part 8.0 to 8.4 | ~83,392 | on activation |
| L2 MATH | Part 0.0.8 and the register 0.0.10 | ~15,682 | when a step recomputes or cites a mathematical result |
| L2 FORMAT | the Part 8.5 sample navigation | ~7,125 | when a full navigation is written |
| L2 BUILD | Part 0.0.5, rules for protocol builders | ~6,230 | when the protocol is changed |
| L3 atlas | 452 identifiers (name, section, statement, edges, tools) and the 10 headline discoveries | ~52,307 as JSON (looked up, not read whole); ~6,968 as a compact index | on lookup |
| L4 library | the full Core (~342,655) and Companion (~545,671) editions, the repository and the research library | — | on demand |

**The initial context burden** is L0 + L1 = **~84,169 tokens, 29.9 % headroom** against the 120,000 budget. The three-layer kernel of CB-905 gave 24.8 % on the same pack. The gain comes from moving the one-line index (~6,748 tokens) into L3, where every identifier resolves. Checks:
- F1, nothing lost: every line of the current pack is in L1, an L2 module or the index;
- F2: every identifier the kernel cites resolves in the kernel or the atlas.

## 2. The 21 outstanding identifier references: resolved

They were never missing. Each is defined in the Core inside a paragraph that states several entries at once, and the pack's index reads only paragraphs that open with an identifier. The atlas resolves all 21 with the form of each definition:
- INLINE in the law list of Core 5.2: L-221, L-222, L-345, L-347, L-348, L-351, L-356, L-362, L-392;
- LISTED in the instrument table 3.9, Part 2 and Part 3.32: M160, M161, M206, M213, M219, M225, M269, M271, M272, M273;
- INLINE in Part 10 or the sample navigation: M168, M184.

Two definitions are weak:
- M168 is named only in a combined abbreviation entry;
- M184 is named only through its sample-navigation label.
Both need a one-line definition in the Core at the next protocol text revision.

Across the whole Core, 460 identifiers are cited and 459 resolve. **M158** is cited and defined nowhere: it is a gap for the Originator to decide, either to define it or to retire the citation.

## 3. Context capacities: a finding

| Context (75 % for the package) | What fits |
|---|---|
| 32,000 and 64,000 | **the kernel does not fit**: L0 + L1 is ~84,169 |
| 128,000 | L0, L1 and FORMAT |
| 200,000 | L0, L1, every module and the compact atlas index |

**A reduced kernel (L1-lite) is needed** for small-context systems. The candidates, by size, are listed below. Each is to be moved only after a navigation run shows the format check (M301), the audit (M224-A) and the resonance profile unchanged:
- Part 2 (~21,100), the largest section;
- 1.14, the Mathematical Constitution and MATH-GATE (~9,000), a candidate for the MATH module;
- the Introduction (~7,900);
- the Foundational Register (~6,600);
- 8.0, the output skeleton (~6,100);
- 1.8.9 (~5,000) and 1.8.6 (~4,400), recorded properties and candidates for MATH.

Moving 1.14, 1.8.9 and 1.8.6 into MATH would bring L0 + L1 to about 65,800 tokens. That fits a 96,000-token package room but not 48,000. Below that the protocol needs a summary kernel, which would change what a navigation can compute without loading MATH. That is a decision about capability, not about size.

## 4. Proposed amendment texts (approved in principle; not yet entered)

**Rule 19 (Part 0.0.5).** "Every qualified result is reproducible from the distributed package and its declared dependencies. A Navigator states, before any result, which layers and tools it holds. For every step that needs a module, instrument or execution capability it does not hold, it states UNAVAILABLE with what was therefore not done, and it does not state that result as computed."

**L-493 (self-containment).** "The release is self-contained as a distributed mathematical environment. Every operational dependency (the scripts, tools, registers and data a navigation or a check runs) is embedded in the two documents. Every research file is listed in the release manifest with its path, its immutable version reference (commit), its SHA-256 and its dependencies, and is retrievable from the research library. The library is also released as one offline package whose hash the manifest records."

## 5. Qualification before adoption (the Originator's conditions)
1. **Fidelity.** The F1 and F2 tests run on every release build (in CI).
2. **Capability.** One navigation per AI system is run with L0 + L1 only, with L0 + L1 + MATH, and with the full pack, in three context sizes. Comparison: the format check, the audit, the resonance profile and the exact values. Systems to cover: Claude, ChatGPT, Gemini, DeepSeek and Qwen, to be run by the Co-Builders and by external Navigators as available. A receipt records, for each run, the system, the context capacity and the layers held.
3. **Declared unavailability.** A test navigation with MATH withheld must state UNAVAILABLE and must not state a mathematical result as computed.
4. **The atlas.** Generated at each release by the build, from the Core edition. The weak definitions (M168, M184) and the undefined M158 are reported until they are resolved.

## 6. The Mathematical Atlas for people (the website)
The atlas JSON is the shared source:
- the website's atlas page reads it, together with the gallery;
- PenTOME's L3 is the same file.

The present `mathematical-atlas.html`, a dictionary and metrology page, stays. The dependency atlas is a new view, designed with ChatGPT's website work, once the generator runs in the release build.
