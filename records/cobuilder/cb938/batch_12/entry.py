"""Helper: write one entry. Usage from python: from entry import put; put(name, **fields)."""
import json, os
root = os.path.dirname(os.path.abspath(__file__))
def put(name, verdict, recomputed=(), not_recomputed=(), scripts=(), prior="", contribution="", superseded_by="", significance="", destination="", note=""):
    rec = dict(verdict=verdict,
               recomputed=[dict(statement=a, stated=b, recomputed=c) for a, b, c in recomputed],
               not_recomputed=[dict(statement=a, reason=b) for a, b in not_recomputed],
               scripts=list(scripts), prior=prior, contribution=contribution, superseded_by=superseded_by,
               significance=significance, destination=destination, note=note)
    json.dump(rec, open(os.path.join(root, 'entries', name + '.json'), 'w'), indent=1, ensure_ascii=False)
