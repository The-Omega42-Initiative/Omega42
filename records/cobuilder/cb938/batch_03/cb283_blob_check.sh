#!/bin/sh
# Read-only check of CB-283 pinned release blobs at main e5bd4cb (run from repository root).
git ls-tree -r e5bd4cb6c83085be6cf521cea4d0c5a9fbbf5688 site/assets | grep -E "efa62821|f8b4b7e2|71d49c1e|710c96a1|254c46e5" | while read mode t blob path; do echo "$blob $(git cat-file -s $blob) $path"; done
