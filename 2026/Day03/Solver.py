import sys
from itertools import combinations

filename = "in.txt" if len(sys.argv)<1 else sys.argv[1]
with open(filename) as f:
    grid = f.read().split('\n')

p1 = 0
p2 = 0
    
astation = {(i,j) for i in range(len(grid)) for j in range(len(grid[0])) if grid[i][j] == '#'}
found = set()
for a1, a2 in combinations(astation, 2):
    dx = a2[0] - a1[0]
    dy = a2[1] - a1[1]

    for sx in [-1, 1]:
        a3 = (a1[0] + (-dy * sx), a1[1] + (dx * sx))
        a4 = (a2[0] + (-dy * sx), a2[1] + (dx * sx))

        if (a3 in astation and a4 in astation and
            frozenset([a1, a2, a3, a4]) not in found):
            
            found.add(frozenset([a1, a2, a3, a4]))
            p1 += dx == 0 or dy == 0
            p2 += 1

print(f'Part 1: {p1}')
print(f'Part 2: {p2}')