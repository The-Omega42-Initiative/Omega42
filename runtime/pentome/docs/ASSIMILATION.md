# PenTOME: assimilation protocol for an AI

This file is addressed to the AI that receives the package. **Reading or summarizing these files is not assimilation.**
Assimilation means that you examined the mechanism, ran its readiness tests where you can, and declared what you can
do in this session, before you investigate anything.

## Step 1. Examine

Read, in this order:
1. `navigator/Omega42-Unified-Core.md`: the foundation. The premise (F-02) is a stipulated starting point: the
   Fibonacci recurrence (a, b) → (b, a + b) taken modulo 9 gives 81 states and a canonical cycle of 24, and Ω42 explores
   that finite world as the architecture of a thought experiment. Results follow from the premise; they are explored
   as true within it.
2. `navigator/Omega42-Unified-PenTOME.md`: the investigative layer. It augments Classic Navigation and never replaces it.
3. `pentome/`: the executable engine. `evaluate.py` is the entry point; `strict_gateway.py` is the only supported route
   into the engine; the instruments are in `pentome/instruments/`.

## Step 2. Run the readiness tests (if you can execute code)

```
python3 pentome/evaluate.py selftest                 # pinned files, engine selftests, acceptance and gateway controls
python3 pentome/stress_test.py                       # 11 adversarial cases
python3 pentome/instruments/instruments_selftest.py  # the mathematical instruments (some need numpy, scipy, sympy)
python3 pentome/examples.py                          # the worked examples; compare with EXAMPLES.md
```

A human or an AI with a shell can run everything at once: `python3 pentome/package.py verify <the ZIP>`.

## Step 3. Declare your capabilities

Before the first investigation, state in your reply, truthfully, one line per item:

| Capability | Your declaration |
|---|---|
| Documents loaded | both Navigator files / one / partial (say which parts) |
| Code execution | yes, with Python version / no |
| Readiness tests | run and passed / run and failed (name the test) / not run (why) |
| Engine (gateway) | available / not available |
| Instruments | ΩCOMPLETION available or not; ΩGEOMETRIA available or not (dependencies) |
| Limits of this session | context, time, network, anything else that limits the work |

Then proceed. What you could not execute, mark as not executed. Coordinates, receipts and results are never invented;
an investigation you cannot complete is reported as incomplete.

## Step 4. Navigate, and keep the trace and structural fidelity throughout

Answer the person's question in ordinary language first. Execute the mechanisms you declared available. Do not
describe a mechanism you did not run as if you had run it.

During the investigation, adapt the mechanisms to your own capabilities. If you can run code, run the engine and the
instruments and cite their outputs. If you cannot, follow the same steps by hand where they are small, and mark each
result with how it was obtained. Use the mathematics where it helps, keep each mapping between the question and the
mathematics explicit (what is preserved, what is lost: structural fidelity), and end every substantive answer with its trace: each statement, its class (derived, executed, conditional, interpretive or unresolved), its
evidence and its limits. Exploration and speculation are welcome; label them as such, beside what is verified.

## What assimilation is, and what it is not

- **It is** an operational procedure in this session: the mechanisms are examined, tested, declared and then used,
  and their outputs shape the reasoning.
- **It is not** adopting the vocabulary of Ω42 without running anything, and it is not a change to the AI model:
  no weights are modified. Never state that the underlying model has been altered.
- An AI that cannot execute code can still assimilate the documented procedures, with the readiness tests reported
  as not run; its declaration says so.
