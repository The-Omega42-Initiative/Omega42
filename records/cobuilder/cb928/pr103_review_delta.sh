#!/usr/bin/env bash
# pr103_review_delta.sh -- does the PR #103 head differ from the reviewed head only in generated files? (CB-928)
# Compares the PR's own source changes against main at the reviewed point (main bafdcfca, head 0d9a6dbe) and at the
# final point (main 4fc5adbc, head 1e84606c): the same files, and the same added and removed lines, outside the
# generated documents.  Run in a clone of the repository.
set -eo pipefail
GEN='^(SHA256SUMS|ai/|docs/.*\.docx|records/release_documents_SHA256\.txt|llms\.txt)'
diff <(git diff --name-only bafdcfca 0d9a6dbe | grep -Ev "$GEN" | sort) <(git diff --name-only 4fc5adbc 1e84606c | grep -Ev "$GEN" | sort)
n=0
for f in $(git diff --name-only bafdcfca 0d9a6dbe | grep -Ev "$GEN"); do
  a=$(git diff bafdcfca 0d9a6dbe -- "$f" | grep '^[+-]' | grep -v '^+++\|^---' | sha256sum)
  b=$(git diff 4fc5adbc 1e84606c -- "$f" | grep '^[+-]' | grep -v '^+++\|^---' | sha256sum)
  [ "$a" = "$b" ] || { echo "DIFFERS $f"; n=$((n+1)); }
done
echo "source files: $(git diff --name-only bafdcfca 0d9a6dbe | grep -Ev "$GEN" | wc -l); patches differing: $n"
