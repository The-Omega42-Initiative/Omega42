# CB532 census replayed from git blobs (reading: long line = length >= 80 characters; duplicate characters = sum len*(count-1) over repeated long lines)
cd "$(git rev-parse --show-toplevel)"
for s in 605638db6c6f44af003736bbcc5c8be74669a450 194fb9d143e4e51e387fab5c206485ab9d674436 309658f9017e72aedc85b13d366fb7f80649a297; do
git cat-file -p $s | python3 -I -c "
import sys,collections;t=sys.stdin.read();L=t.split('\n');c=collections.Counter(l for l in L if len(l)>=80)
print('$s'[:8],len(t),sum(c.values()),sum(len(l)*(n-1) for l,n in c.items()))"; done
