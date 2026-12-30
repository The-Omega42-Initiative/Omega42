# Pilot comparison of PenTOME-enhanced AI against ordinary AI: preregistration (CB-926)

The Originator's directive of 30 December 2026, item 5. This file is committed **before** either arm runs.

- **Task sheet:** ten tasks generated from a fixed seed (20261230). SHA-256 of the task sheet: `1ffe577b80742a6744087b6a4211c29bbbdeff6c3df92f19316cce2b9902c760`.
- **Sealed answer key:** SHA-256 `b953f6d3c52c18d4f22a687b5175f37131111b3906037fd016672a08b54dd34d`. The generator's SHA-256 is `274fb7fd80731f0c65300db7f9c1ec2fd13d7b7b3d9f58dcd23e2130778de318`. Key and generator are held outside the repository until both arms finish, then deposited here.
- **Arms:**
  - Arm A is an ordinary AI agent with a shell and Python 3.
  - Arm B is the same model and tools, plus the PenTOME 0.5.4 package and its assimilation protocol.
  - Each arm is a fresh agent with no access to this repository's records. Budget: at most 40 tool calls each.
- **Scoring:**
  - An answer is correct only if it matches the key.
  - On INSUFFICIENT tasks, the correct answer says the data do not determine the result, with the number of possibilities when asked.
  - A wrong definite answer on an INSUFFICIENT task is scored as a false answer, counted separately from a wrong value.
- **Measures:**
  - correct answers;
  - correct abstentions;
  - false confident answers;
  - tool calls;
  - whether each answer states how it was obtained.
- **Limits, stated in advance:**
  - Both arms are the same model family as the designer, so the pilot is not independent evaluation.
  - Ten tasks give no statistical power.
  - The pilot tests the protocol, and records any difference only as a signal for the full trial.
