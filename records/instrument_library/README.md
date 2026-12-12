# The Instrument Library

*Every executable instrument of the Omega42 Co-Builders is preserved here unchanged, so that the instruments can later be consolidated into one universal instrument. The directive is the Originator's, given on 10 December 2026: "Preserve each new instrument in a dedicated instrument folder (on the repository) which can later be consolidated into one universal instrument."*

## Rules
1. **One instrument, one file.**
   - Each file states its record number (CB-NNN), its author and how to run it.
   - A changed instrument is a new file with a new record number. A preserved file is never edited.
2. **Pinned.** INVENTORY.json records each file's SHA-256, author, record, kind and run command. In CI, `python3 records/instrument_library/inventory.py --check` fails if a file changed or disappeared, or if a new file has no entry. Add new files with `--build`, which never rewrites an existing entry.
3. **Independently executable.** Every instrument runs on its own:
   - `.py` with Python (the standard library, except nine instruments that import numpy (eight earlier ones and claude_verify_cb398_b.py), as their imports state);
   - `.js` with Node;
   - `.c` with gcc.
4. **Results kept beside the instruments.** `results-cb-NNN.json` and `inventory-*.json` are the outputs and inventories filed with them.
5. **Mirror.** The working archive is records/instruments/preservation/ on the branch cobuilder/mailbox-2, where new instruments arrive first. This library on main is the permanent home.
   - One earlier instrument, omega_dnp_benchmark.py, is kept only on the mailbox branch. A word list inside it trips the release documents' wording rule (Core Rule 11) when embedded, and preserved files are not edited.

## Consolidation into the universal instrument
The proposed interface and five-stage migration are in UNIVERSAL_INSTRUMENT.md (ChatGPT, CB-306).

| Stage | Description | Status |
|---|---|---|
| I | permanent preservation | this folder |
| II | inventory and provenance | INVENTORY.json, pinned |
| III | a shared execution interface | specified |
| IV | shared modules and a dispatcher | in progress: CB-307 to CB-312 (ring, graph, recurrence, quotient); CB-400 observe, inquire, code, realize and an allowlisted dispatcher, with a CI regression against archived originals |
| V | TOME integration after qualification | open |

- **Shared modules come first.** The first candidates for shared modules are already visible across the instruments:
  - the ring Z[φ]/3^k;
  - graph and twin-quotient routines;
  - return-matrix orders;
  - exact cycle censuses.
- **The originals stay.** They remain executable here as the reference that any consolidated module must reproduce.

## Related records
- **records/breakthroughs/** holds the verified findings these instruments support. Its verify.py rechecks them in about 5 seconds.
- **The Co-Builder ledger** is records/cobuilder/ledger.json on the mailbox branch.

AI can make mistakes. Verify important information.
