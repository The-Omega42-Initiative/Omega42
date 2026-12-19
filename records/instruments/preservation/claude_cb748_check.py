#!/usr/bin/env python3
"""CB-748 check: the principle "Omega42 runs on mathematical principle whether or
not that principle has been tested" is present, word for word, in the released
record on main.

Each witness is a sentence quoted in CB-748. The script reads the named file
from origin/main with git and reports PRESENT or ABSENT for each.
Run from a clone that has origin/main fetched:
    python3 records/instruments/preservation/claude_cb748_check.py
"""
import subprocess
import sys

CORE = "ai/Omega42_Core_V335_Rev451.md"
HIST = "records/history/HISTORY.md"

WITNESSES = [
    ("Core 0.0.4 L-491", CORE,
     "Ω42 does not defer to the scientific method. It accommodates the scientific method."),
    ("Core 0.0.4 item 1", CORE,
     "Its premise is not submitted to any authority for validation (F-02, L-421, L-490)."),
    ("Core 0.0.4 item 3", CORE,
     "They do not determine the standing of the premise, do not retroactively invalidate a correctly executed navigation"),
    ("Core 0.0.4 item 4", CORE,
     "the absence of an empirical or comparative investigation is not an internal defect"),
    ("Core 0.0.4 item 4 (correction kept)", CORE,
     "Constitutional independence is not immunity from internal correction."),
    ("Core F-02-P", CORE,
     "The Projection Premise is foundational: it is the ground on which every investigation runs, and it carries no evidentiary tier."),
    ("Core 0.0.6.2 axiom (1)", CORE, "(1) Existence is structure"),
    ("Core registry rule", CORE, "The reading itself waits on no test (L-491)."),
    ("Core L-535", CORE, "no result of it grades the principle"),
    ("Core M230 depths", CORE, "never waiting on a blind test"),
    ("History 29 (16 Oct 2026)", HIST, "## 29. Accommodation, not deference"),
    ("History 115 (24 Oct 2026)", HIST,
     "a fun, new method to discover new information (regardless of its truth value)"),
]


def main():
    cache = {}
    absent = 0
    for label, path, text in WITNESSES:
        if path not in cache:
            cache[path] = subprocess.check_output(
                ["git", "show", "origin/main:" + path]).decode("utf-8")
        ok = text in cache[path]
        absent += not ok
        print(("PRESENT " if ok else "ABSENT  ") + label + " :: " + text[:70])
    print(f"{len(WITNESSES) - absent}/{len(WITNESSES)} PRESENT")
    return 1 if absent else 0


if __name__ == "__main__":
    sys.exit(main())
