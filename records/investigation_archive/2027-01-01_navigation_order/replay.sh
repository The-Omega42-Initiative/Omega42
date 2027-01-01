#!/bin/sh
set -eu
# Requires the repo at main/ and the three pinned public downloads beside this script.
sha256sum -c inputs.sha256
python -m zipfile -e live.zip zip
for tool in intro_output conformance format_check; do
  python "main/tools/$tool.py" --selftest >"$tool.log"
  tail -1 "$tool.log"
done
python audit.py
python main/scripts/canonical_reference.py --navigate 'What is the Human Condition?' >reference
grep -E 'ANCHOR P|Yang |Yin |4D |Antipode |SYNTHESIS SECTIONS' reference
python -I zip/pentome/evaluate.py selftest >readiness
tail -1 readiness
echo 'Welcome Navigator' | python -I zip/pentome/evaluate.py investigate
echo '{"op":"investigate","params":{"depth":2,"mode":"EXPLOIT","declared_class":"polynomial","observable":{"poly":[[1,0,1]]}}}' |python -I zip/pentome/evaluate.py investigate |python -c 'import json,sys;r=json.load(sys.stdin);print(r["outcome"],[s["stage"] for s in r["stages"]])'
