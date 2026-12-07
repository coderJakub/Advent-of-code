import sys

filename = "in.txt" if len(sys.argv)<1 else sys.argv[1]
with open(filename) as f:
    content = {k.split(' is ')[0]: k.split(' is ')[1] for k in f.read().split('\n')}
    
def getLocation(loc):
    if type(content[loc]) == list:
        pass  
    elif content[loc].startswith('at'):
        content[loc] = list(map(int, content[loc][3:].split(',')))
    elif content[loc].startswith('between'):
        loc1, loc2 = content[loc][len('between '):].split(' and ')
        x1, y1 = getLocation(loc1)
        x2, y2 = getLocation(loc2)
        xx = abs(x1-x2)//2
        yy = abs(y1-y2)//2
        content[loc] = [min(x1,x2)+xx, min(y1,y2)+yy]
    else:
        instr, locF = content[loc].split(' from ')
        x, y = getLocation(locF)
        xx, yy = map(int, instr.split(','))
        content[loc] = [x+xx, y+yy]
    return content[loc]        
            
print(getLocation('SHOVEL'))
print(getLocation('X'))