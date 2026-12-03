import sys
from itertools import combinations

filename = "in.txt" if len(sys.argv)<1 else sys.argv[1]
with open(filename) as f:
    grid = f.read().split('\n')

p1 = 0
p2 = 0
    
hashes = {(i,j) for i in range(len(grid)) for j in range(len(grid[0])) if grid[i][j] == '#'}
found = set()
for h1, h2 in combinations(hashes, 2):
    dx = h2[0] - h1[0]
    dy = h2[1] - h1[1]

    for sx in [-1, 1]:
        h3 = (h1[0] + (-dy * sx), h1[1] + (dx * sx))
        h4 = (h2[0] + (-dy * sx), h2[1] + (dx * sx))

        if (h3 in hashes and h4 in hashes and
            frozenset([h1, h2, h3, h4]) not in found):
            
            found.add(frozenset([h1, h2, h3, h4]))
            p1 += dx == 0 or dy == 0
            p2 += 1

print(f'Part 1: {p1}')
print(f'Part 2: {p2}')