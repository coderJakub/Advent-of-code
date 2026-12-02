import sys
from collections import Counter
from math import prod

filename = "in.txt" if len(sys.argv)<1 else sys.argv[1]
with open(filename) as f:
    content = map(int, f.read().split("\n"))

values = [n for n, _ in Counter(content).most_common()]

print(f'Part 1: {prod(values[:3])}')
print(f'Part 2: {prod(values[-3:])}')