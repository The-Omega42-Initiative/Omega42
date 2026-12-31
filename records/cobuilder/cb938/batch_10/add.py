import json, sys
# usage: python3 add.py < list-of-entries.json
L = json.load(sys.stdin)
with open('entries.jsonl', 'a') as f:
    for e in L:
        f.write(json.dumps(e, ensure_ascii=False) + '\n')
print('added', len(L))
