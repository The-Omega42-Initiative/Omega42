#!/bin/sh
# Recompute every value of the Levinthal record (CB-375). Needs python3 with numpy and scipy, and a C compiler.
# Builds in a scratch folder; writes the outputs next to the ones filed in outputs/ for comparison (diff them).
set -e
HERE=$(cd "$(dirname "$0")" && pwd); W=${1:-/tmp/levinthal_recompute}; mkdir -p "$W"; cd "$W"
cp "$HERE"/*.py "$HERE"/*.c .
python3 fold.py > fold_output.txt
gcc -O3 -o hp hp.c && ./hp > hp_output.txt 2>&1
gcc -O3 -o mc mc.c -lm && ./mc HHHPPPHPPHPPPH RURDDLDLULUUR -5 40 2000000 > mc_original_output.txt
gcc -O3 -o mc_corrected mc_corrected.c -lm && ./mc_corrected HHHPPPHPPHPPPH RURDDLDLULUUR 40 2000000 20000000 > mc_corrected.json
python3 exact_eq.py > exact_eq.json
gcc -O3 -o graph graph.c && ./graph
python3 raft_kinetics.py > raft_kinetics.json      # about four minutes, about 3 GB of memory
python3 raft_coordinates.py > raft_coordinates.json
python3 verify_reviews.py "$HERE/../navigations/qwen_navigation_as_received.txt"
echo "recomputed in $W; compare with $HERE/outputs/"
