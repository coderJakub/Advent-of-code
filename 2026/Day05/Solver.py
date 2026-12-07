import sys
from collections import deque

filename = "in.txt" if len(sys.argv)<1 else sys.argv[1]
with open(filename) as f:
    content = list(map(lambda x: x[1:-1], f.read().split(' ')))


def press(val: int, btn: str) -> int:
    old = val
    if len(btn) == 1:
        val = int(str(val)+btn)
    elif btn[0] == '*': 
        val *= int(btn[1])
    elif btn[0] == '/': 
        val = val//int(btn[1])         
    elif btn == 'bksp': 
        val = val//10
    elif btn == 'oct': 
        val = int(oct(val)[2:])
    else: 
        val = int(str(val).replace(btn[0], btn[3]))
    
    return val if val < 10000 else old

for part in [1,2]:
    queue = deque([(0, 0)])
    seen = set([0])
    while queue:
        k, operations = queue.popleft()

        for b in content:
            n = press(k, b)

            if (part == 2 and n not in seen) or (part == 1 and operations < 2):
                queue.append((n, operations+1))
            seen.add(n)

    print(f'Part {part}: {sum(seen)}')