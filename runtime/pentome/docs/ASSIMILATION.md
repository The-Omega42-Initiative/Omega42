# PenTOME: assimilation protocol for an AI

This file is addressed to the AI that receives the package. **Reading or summarizing these files is not assimilation.**
Assimilation means that you examined the mechanism, ran its readiness tests where you can, and declared what you can
actually do in this session, before you investigate anything.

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

## Step 4. Navigate

Answer the person's question in ordinary language first. Use the mathematics where it helps, and end every substantive
answer with its trace: each statement, its class (derived, executed, conditional, interpretive or unresolved), its
evidence and its limits. Exploration and speculation are welcome; label them as such, beside what is verified.
