import sys
import math

filename = "in.txt" if len(sys.argv)<1 else sys.argv[1]
with open(filename) as f:
    content = f.read().split('\n')
    
seed = content[0].split(" ")[1]
start = int(content[1].split(" ")[2])
length = int(content[2].split(" ")[2])

def getIndex(idx: int) -> int:
    if idx < len(seed):
        return idx
    
    # (n*(n+1))/2 umstellen nach nach n
    # länge des letzten strings der addiert wurde
    n = (-1+math.isqrt(1+8*(idx-len(seed))))//2 + 1

    # ende des gesamtstring nachdem n addiert wurde
    lastIndex = (len(seed)-1) + ((n)*(n+1))//2

    # index von hinten innerhalb des strings + startindex ab welchem kopiert wurde
    idx = lastIndex-idx+(n-1)
    
    return getIndex(idx)

for p, start in [(1,start), (2,start+100000000000000)]:
    res = ""
    for k in range(start, start+length):
        res += seed[getIndex(k-1)]
    print(f'Part {p}: {res}')