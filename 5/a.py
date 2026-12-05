import re

with open("./input.txt", "r+") as f:
    input = list(f.readline().replace("\n", "").split(" "))

multPattern = r'\[\*(\d+)\]'
divPattern = r'\[/(\d+)\]'
appendPattern = r'\[(\d+)\]$'  
replacePattern = r'\[(\d+)->(\d+)\]'

def thing(val: int, n: int):
    if n >= 3:
        return [val]
    res = []
    for op in input:
        multNumbers = re.findall(multPattern, op)
        divNumbers = re.findall(divPattern, op)
        appendNumbers = re.findall(appendPattern, op)
        replaceNumbers = re.findall(replacePattern, op)
        v = []
        if op == "[oct]":
            v = thing(int(f"{val:o}"), n+1)
        elif op == "[bksp]":
            v = thing(int(val // 10), n+1)
        elif len(multNumbers) > 0:
            v = thing(val * int(multNumbers[0]), n+1)
        elif len(divNumbers) > 0:
            v = thing(int(val // int(divNumbers[0])), n+1)
        elif len(appendNumbers) > 0:
            v = thing(val * 10 + int(appendNumbers[0]), n+1)
        elif len(replaceNumbers) > 0:
            replaced_str = str(val).replace(f"{replaceNumbers[0][0]}", f"{replaceNumbers[0][1]}")
            v = thing(int(replaced_str), n+1)
        else:
            print(f"FAIL AT {op}")
        for rv in v:
            res.append(rv)
    return res
        
print(input)
print(sum(list(set(thing(0,0)))))

