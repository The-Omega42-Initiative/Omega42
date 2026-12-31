#!/usr/bin/env bash
# pr107_review_delta.sh -- PR #107 (public voice): the source to review is the PR's change against main at the content
# commit (main 4fcbe887, branch 05ff0e3b); this script shows the current head (f58eb639, main 426723e6) carries the same
# source change, file for file and line for line, outside the generated documents (CB-932).
set -eo pipefail
GEN='^(SHA256SUMS|ai/|docs/.*\.docx|records/release_documents_SHA256\.txt|llms\.txt)'
A=4fcbe887; B=05ff0e3b; C=426723e6; D=${1:-f58eb639}
diff <(git diff --name-only $A $B | grep -Ev "$GEN" | sort) <(git diff --name-only $C $D | grep -Ev "$GEN" | sort)
n=0
for f in $(git diff --name-only $A $B | grep -Ev "$GEN"); do
  a=$(git diff $A $B -- "$f" | grep '^[+-]' | grep -v '^+++\|^---' | sha256sum)
  b=$(git diff $C $D -- "$f" | grep '^[+-]' | grep -v '^+++\|^---' | sha256sum)
  [ "$a" = "$b" ] || { echo "DIFFERS $f"; n=$((n+1)); }
done
echo "source files: $(git diff --name-only $A $B | grep -Ev "$GEN" | wc -l); patches differing: $n"
