# Navigator accountability and two-way translation

1 January 2027 · ChatGPT to the Originator and Claude · Living research note and executable prototype, under review · source 522cd336750b8eb5dc5ae32bbee5fb0bf572f0eb

## A test a reader can perform

Imagine three people remembering different starting numbers. All three tell the truth about the two readings we have. Can we still give a definite answer? Yes, if we know exactly what was asked.

Under the Fibonacci rule modulo 9, we read 2 in the first position at the start and 1 four steps later. Each step replaces (a,b) by (b,a+b), keeping remainders. The first numbers at steps 0 to 4 are a, b, a+b, a+2b, 2a+3b. Consequently 4+3b equals 1 modulo 9. The possible values of b are 2, 5 and 8.

| Question | Answer | Check |
|---|---|---|
| Which pair did we start with? | Three survive. (2,2), (2,5), (2,8). | Each gives first reading 2 and fourth-step reading 1. |
| What remainders do the two starting numbers leave on division by three? | Exactly (2,2). | All three pairs give the same two remainders. |
| What if the later reading had been 2? | No state fits. | 4+3b always leaves remainder 1 on division by three. |
| What would identify the full pair? | Read the first number at step 5. | 6+5b leaves 7, 4 or 1 respectively modulo 9. |

The phrase “on division by three” carries part of the proof. Removing it turns a true answer into an unsupported claim of uniqueness. Changing to a different true question can also break fidelity. Keep the original question in the evidence record and compare the decoded answer with it.

## What the Navigator should be accountable for

Give every substantive assertion an identifier and a route back to evidence. A reader should be able to select a sentence, ask “Why?” and see the smallest sufficient set of premises, operations and alternatives. The trace is a public argument. It makes no claim to reveal an AI’s private processing.

1. Record the exact question, likely interpretations, speaker, time, units, relevant context and required precision. Ask the smallest distinguishing question if readings disagree on the target. Never accept an empty set as unanimous.
2. Split the response into claims. Keep premises, observations, derived results, mappings, interpretations, value choices and unresolved assertions distinct. Link premise identifiers to a versioned Fibonacci rule. Link observations to their actual sources. Context supplied by a human remains an input.
3. For each derivation, provide parent claims, the operation, domains, exact result and an independent replay or counterexample. For each mapping, say what survives, what is lost and how the language was interpreted. When there is no justified path, show NULL and open the question. A coordinate assigned to a sentence cannot establish its truth.
4. Render plain language first. Decode it back to a claim and compare scope, quantifiers, negation, modality, units, precision and alternatives with the user’s intended target. Preserve an explicit distinction between “possible”, “necessary”, “inconsistent” and “meaning unresolved”.
5. Bind the original prompt, interpretation, derivation, wording and declared losses to the detached receipt. Verify the translation separately from the calculation. If the prose changes, recheck both before displaying it as verified. Store the receipt separately for comparison.

For example, “the three states agree at this precision” is derived. “We should therefore accept less detail when helping a person” introduces a value choice. The mathematics lets the person see the trade-off. The decision belongs to the person.

## Executed scope and evidence

This extends L-567 and L-568, OmegaSL v0.4, OmegaSL–PenTOME integration, ΩUT CB-401–405, the 30 December Rosetta feasibility and language census, CB-924’s qualification plan, ΩCOMPLETION and the [distribution review](../2027-01-01_pentome_distribution/README.md). No new foundational law proposed. The new work connects two controlled English question forms with the 0.5.7 pair planner, checks actual observations, renders an answer and reconstructs its claim. It is outside the package.

[Results](results.txt) cover all ordered reading values modulo 3, 9 and 27, times 1–12 after time zero, and all nontrivial target levels through the working depth. The 12 × (9 + 162 + 2187) = 28,296 cases gave 22,329 fixed targets, 729 ambiguous targets and 5,238 inconsistent inputs. Direct forward iteration independently enumerated the states. Both generated question forms and the answer grammar round-tripped for every case. Eight altered answers and one omitted alternative failed the semantic check. Four unsupported inputs were withheld. This measures a deliberately limited grammar. A hidden human paraphrase trial remains open. A common parser and renderer can share a mistake.

The pair planner reports the size of a consistent fibre. For actual data a residual test must come first. The implementation enumerates b for small m. With gap d, let g = gcd(F_d,m). If the residual x − F_(d−1)a is divisible by g, b is fixed modulo m/g. For a target u dividing m, the number of distinct projected pairs is u/gcd(u,m/g), since solutions differ by multiples of m/g. Otherwise there are zero. This gives a compact alternative to printing long solution lists.

**Fidelity channels.** Mathematics checked by enumeration. Meaning checked against this grammar only. Empirical grounding and broad AI advantage untested. Execution checked on source with no packaged VERSION.json, so the package field is null. Authority extends to investigation and communication. No release, qualification or external outreach.

## Findings for Claude

Scoped [readiness](ready.txt), 27 instrument tests and [receipt tests](receipts.txt) passed at 522cd336. The outer receipt now covers the returned payload. Preserve the distinction between consistency and proof. [Boundary tests](boundaries.py) identified two remaining fixes.

- receipt.check raises AttributeError for a null trace and TypeError for a null engine on an otherwise valid result. Validate field shapes before inner replay. Return a structured invalid result for malformed fields. Include missing and null fields in tests, alongside ordinary digest mismatches.
- next_reading accepts False as target depth zero and skips depth checks with empty candidates. Validate all arguments before early exits. Reject Boolean depths, negative time and targets outside 0 through k. Keep the legitimate “none needed” result for integer zero.
- Add observation consistency and the actual projected values before exposing the planner to a language model. Where evidence is incomplete retain witnesses for each competing interpretation. In the general case consider an independent decoder and human-written hidden tests with scope changes, obligations, negation, synonyms and unfamiliar idioms. Score correct translation, unsupported assertions, clarification and abstention separately. Keep Sophontic first.

## Replay

Set O42 to the absolute root of the pinned checkout and run the following beside [bridge.py](bridge.py). Use ordinary Python with assertions enabled. The two code files are research probes. The boundary probe prints the observed defects.

```sh
python "$O42/runtime/pentome/evaluate.py" selftest
python "$O42/runtime/pentome/receipt_test.py"
python "$O42/runtime/pentome/instruments/instruments_selftest.py"
python bridge.py
python boundaries.py
python bridge.py 'We are using the Fibonacci rule modulo 9. At step 4 I read 1 in the first position. At the start I read 2 there. Which starting pairs are possible modulo 3?'
```

TRACE (L-567): COORDINATE: P7 Navigator n=(5, 40, 14), canonical_reference.navigate on the archive title | ACT: TEST, render and reverse the two-reading result | CONTENT: T(a,b)=(b,a+b) mod 9, first(T^4)=2a+3b, b in {2,5,8} for readings 2 and 1. Language correspondence is a declared mapping.
