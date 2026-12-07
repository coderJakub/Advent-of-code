import sys
from collections import defaultdict
from functools import cache

filename = "in.txt" if len(sys.argv)<1 else sys.argv[1]
with open(filename) as f:
    content = f.read().split('\n')

grid = defaultdict(set)
for line in content:
    n, ng = line.split('-')
    for k in ng.split(','):
        grid[k].add(n)
        grid[n].add(k)


keys = grid.keys()

while len(keys) > 1:
    rand = {
        k for k in keys
        if len(grid[k] & keys) < 4
    }
    keys -= rand
            
print(keys)