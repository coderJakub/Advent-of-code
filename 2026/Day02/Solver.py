import sys
from collections import Counter

filename = "in.txt" if len(sys.argv)<1 else sys.argv[1]
with open(filename) as f:
    content = f.read()

p1 = 0
p2 = 0
cp = "roygbv"
n = len(cp)

# Part 1
curr = 0
for c in content:
    nextIdx = cp.index(c)
    p1 += (nextIdx - curr-1) % n + 1
    curr = nextIdx

# Part 2
counts = Counter(content)
curr = 6
for c in cp[0]+cp[1:][::-1]:
    if c in counts:
        p2 += curr+n*(counts[c]-1)
        curr = 5
    else:
        curr -= 1

print(f'Part 1: {p1}')
print(f'Part 2: {p2}')