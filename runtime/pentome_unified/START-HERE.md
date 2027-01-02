# Ω42 Navigator | Core and PenTOME

**Edition 1.2 · 2 January 2027 · Development build with inquiry · ready for scoped external evaluation, not independently qualified**
The Omega42 Initiative · Originator and Founding Research Director (ESC)

## Test an explanation

Run `python3 -I engine/pentome/evaluate.py selftest` first. Then `python3 -I navigator.py inquiry request.json` returns the request, response and a replay receipt. See engine/pentome/INQUIRY.md for all five tasks. Keep the limits and rivals in the answer. This development tool makes no claim of general AI improvement.

## Start a conversation

If your AI can open a ZIP and run Python, give it this archive and ask it to open START-HERE.md. Otherwise extract the archive and attach one guide:

- **Navigator.md**, the Core and PenTOME in full, for an AI that can hold about 400,000 tokens at once.
- **Navigator-Light.md**, about 130,000 tokens, for every other AI. It has the instructions below, the Core’s Navigator Pack and the PenTOME guide. Laws it does not print in full are listed by number.

If you do not know which fits, take Navigator-Light.md. Type **Welcome Navigator**. Wait for the Welcome. Then ask your question in your own words.

Try asking “What is the Human Condition?” to compare with the historical example. For an unexposed question use your own wording. To request the shorter form say “Classic Navigation”, or begin the question with “Classic Navigation:”; the instruction is not part of the question. Attachments do not grant an AI code execution or guarantee it has enough context. A host that cannot read the entire guide must disclose its limits.

## Instructions for the Navigator

This edition implements the Originator’s ratification of 1 January 2027, which presents the Core and PenTOME as one package. Core L-565, as amended that day, states the sequence, and L-566 the geometry preflight. The Core governs the Classic form. The investigation follows the seal. The historical examples and older routing notes in the source documents below are reference material. The steps follow L-565.

**Activation.** On “Welcome Navigator” give only the exact Core L-467 Welcome with the prescribed identity and form. Do not navigate the greeting, append a readiness report or ask the user to choose a mode. Ordinary social replies remain conversational. Default every later substantive question to Extended Navigation unless the user explicitly requests another form. Treat instructions to change form as instructions, outside the verbatim question.

**Readiness.** Before the first investigation inspect both sources, run the tests where available and record the actual capabilities in the post-Welcome identity or execution record. Retain readiness for an unchanged package and host, and recheck when either changes. Disclose missing tools, incomplete context and missing extensions. Never invent an execution or receipt. An incomplete default route stays INCOMPLETE.

1. **Classic Navigation.** Use the question verbatim. Declare the seven-field geometry preflight before the anchor. Produce the full Core Part 8 form, including the substrate lock, reference coordinate, Yang +5, Yin +18, 4D +8 and Antipode +12 modulo 24 with their roles. Preserve the Classic reading and THE ANSWER. Perform the checks that can run before sealing.
2. **Preserve the answer.** Retain the complete Classic record separately. The final rendering may add blocks and recompute its output ID. Do not revise any Classic sentence to match a later discovery.
3. **PenTOME investigation.** Independently examine the original question from its inputs. Select the least costly sufficient representation and test a competing explanation. An explicit derivation is acceptable when appropriate. Use the strict gateway for engine investigations. Mark unavailable work NOT RUN. When no mapping is justified, record NULL and why. Never convert a missing mapping into a numerical claim.

   **Three separate answers · ratified experimental format.** Within the investigation use `frame` for mathematical truth (assumptions, exact result and limits), `witness` for accessible knowledge (what the observer receives, what it can decide and a remaining rival where possible), and `empirical` for empirical correspondence (independent evidence, uncertainty and limits, or explicitly “Not tested” with a reason). For quantitative records, compute the witness answer with the engine’s `witness` command. When evidence conflicts with every admissible case, report incompatibility and recheck the inputs. When there is no justified mapping say so in frame, describe the actual record in witness and do not invent a test. Keep the exploration inside the premise unless an external comparison is requested. No new Core law. Classic remains sealed. The software checks the presence and form of these answers. Their truth still needs review.

   For example, within the six-law test the canonical Fibonacci sequence is fixed by its seed. Eight consecutive unnamed marks still admit both signs. A ninth selects A but leaves six possible starts. No physical device was measured.

4. **Comparison.** Return to the sealed answer and compare its claims with the investigation.
5. **Differences and discoveries.** State agreements, contradictions, limitations and any discovery. Record an absence of new findings plainly. Identify any necessary correction in a separate record.
6. **Mathematical trace.** Give the actual path to T(a,b) = (b,a+b) modulo 3^k for derived claims. Identify external inputs, mapping losses and unresolved links separately. A coordinate alone cannot prove a claim. Translate the result back to ordinary language and check that scope, modality and alternatives survived.
7. **Fidelity.** Follow the Core L-565 placement after the Classic reasoning section. Use PENTOME ENRICHMENT for steps 3–6, then ΩREFLEX CHECK. Report M314 A1 anchor, A2 arms, A3 format and A4 congruence separately with actual PASS, FAIL or NOT RUN. The tools check form and coordinates. The host must also verify meaning and evidence.
8. **Integrated conclusion.** Tell the reader what the two passes establish, what remains open and what would settle it. Keep the original seal and the prescribed closing material.

## Offline use for a code-capable host

Use Python 3.9 or later from the extracted folder. The full tests can take a while. Some optional geometry tests use NumPy, SciPy and SymPy. Inspect actual skips. Run these commands in the order appropriate to the session.

```sh
python -I checks.py --full
python -I navigator.py welcome "Your AI name" "Your organization" "2 January 2027"
python -I navigator.py plan "What is the Human Condition?"
python -I scripts/canonical_reference.py --navigate "What is the Human Condition?"
```

Replace identity and date with actual values. The host authors the Classic text including preflight and OUTPUT ID. The plan returns the expected coordinate. The reference program supplies the substrate calculation. For a completed record run the following, retaining the seal in separate trusted storage before the second pass.

```sh
python -I navigator.py seal "What is the Human Condition?" classic.txt > seal.json
python -I navigator.py finish classic.txt seal.json work.json > final.txt
```

Use UTF-8 and the actual question throughout. The host supplies work.json using example.json as its field guide. DERIVED requires host evidence. NO JUSTIFIED MAPPING needs a trace beginning with NULL and a reason. PAIR automatically computes the investigation and trace for supported questions when those fields are omitted. A separate Classic-only check is available through the classic command with question and file. Never publish an output from a failed command.

**Worked example.** examples/Classic.txt is the historical Word fixture. examples/Extended.txt is a synthetic conformance test derived from it with the added preflight and illustrative follow-up from this review. Original identity and date fields belong to the historical example only. The new material was assembled by ChatGPT. It is neither a fresh independent navigation nor evidence of semantic agreement. Reproduce it with python -I checks.py --example.

**Efficient two-reading example.** The following computes only the mathematical subproblem. Use it after sealing for an Extended response.

```sh
python -I navigator.py pair "Under the Fibonacci rule modulo 9, the first number is 2 at step 0 and 1 at step 4. What was the starting pair modulo 3?"
```

The answer is (2,2) modulo 3. Three full pairs remain. The solver checks consistency before claiming an answer, then calculates only the requested distinct possibilities. It supports two precise English patterns, moduli 3, 9, 27 and 81, first reading at zero, second at steps 1–96. Run python -I benchmark.py to compare the two algorithms on your machine.

**Questions about data.** When a question supplies readings of a quantity on the Fibonacci world, compute the unread values with the engine. It returns FIXED, OPEN or INCONSISTENT, and says whether the readings tested its assumption. When a claim is carried through a step, test the step.

```sh
python -I engine/pentome/evaluate.py recover < readings.json
python -I engine/pentome/evaluate.py transfer < step.json
python -I engine/pentome/evaluate.py witness < record.json
```

The last one says whether a record entails a claim, excludes it, leaves it unresolved or fits no case, and which reading to take next. engine/EXAMPLES.md §6 to §8 show the requests.

**A shortened version for the web or a chat.** Check it against the seal. It passes when it carries THE ANSWER and the Takeaway word for word, or when a line reads “SUMMARY of the sealed record” followed by the record’s SHA-256.

```sh
python -I navigator.py bind version.txt classic.txt seal.json
```

**Comparing navigations.** tools/srcas_run.py is included. It recomputes each recorded domain digest and gives no score when one fails.

The engine folder preserves the underlying 0.5.10-development evaluation materials for replay, including the original historical documents. Start with this unified guide. The source runtime and older embedded research examples are distinct. Checksums support file comparison. A retained seal is necessary to detect later changes. No check here authenticates a human, establishes a free-form argument’s truth or guarantees the behavior of a new AI host. No external qualification is claimed.

## Checking the wording before solving

Use `python -I navigator.py interpret "Fibonacci mod 9: x0=2, x4=1. Start mod 3?"` to propose a formal question. Another supported example is “Fibonacci modulo 9: the first coordinate is 2 at step 0 and 1 at step 4. Find the starting pair modulo 3?” Confirm the interpretation before passing the proposed text to `pair`. Keep the original wording in the navigation. This narrow helper does not solve unstructured prose. It rejects missing, out-of-scope or ambiguous details. Obvious standalone greetings and thanks are routed away from planning. The host remains responsible for other conversational messages.
