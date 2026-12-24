#!/bin/bash
# replays each screened backlog instrument in the git-free copy; records exit code, time and last output line
S="$1"; cd "$S"
while read f; do
  [ -z "$f" ] && continue
  case "$f" in *.py) cmd="python3 $f";; *) cmd="node $f";; esac
  start=$(date +%s.%N)
  out=$(env -u GH_TOKEN -u GITHUB_TOKEN HTTPS_PROXY=http://127.0.0.1:9 HTTP_PROXY=http://127.0.0.1:9 timeout ${TMO:-60} $cmd 2>&1 < /dev/null); rc=$?
  t=$(echo "$(date +%s.%N) - $start" | bc)
  printf '%s\t%s\t%.1f\t%s\n' "$f" "$rc" "$t" "$(echo "$out" | tail -n 1 | tr '\t' ' ' | cut -c1-160)"
done
