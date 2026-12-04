import sys

filename = "in.txt" if len(sys.argv)<1 else sys.argv[1]
with open(filename) as f:
    content = f.read().split('\n')

p1 = 0
p2 = 0

def getMinInstr(line):
    n = len(line)
    for inst in range(1,n+1):
        valid = True
        for k in range(inst):
            char = None
            for l in range(k, n, inst):
                if char is not None and line[l] not in ['?', char]:
                    valid = False
                    break
                if char is None and line[l] != '?':
                    char = line[l]
            if not valid:
                break
        else:
            return inst

for line in content:
    p1 += getMinInstr(line)

p2 = getMinInstr("".join(content))

print(f'Part 1: {p1}')
print(f'Part 2: {p2}')