#!/usr/bin/env bash
# CB-378: rerun every computation of the Hubble collective record. Outputs go to outputs/ (compare with the filed copies).
set -euo pipefail
cd "$(dirname "$0")"
python3 hubble.py > /dev/null                       # Claude's navigation: writes hubble.json
python3 verify_hubble_reviews.py > /dev/null        # recomputes Qwen's and ChatGPT's values
node omega_horizon_closure_cb376.js > outputs/cb376_instrument_output.json          # ChatGPT CB-376 instrument (8 assertions)
node omega_horizon_closure_targets_cb378.js > outputs/omega_horizon_closure_targets_cb378.json   # CB-377 targets
for t in ../traces/*.json; do python3 ../../../../tools/trace.py --check "$t" | tail -1; done
