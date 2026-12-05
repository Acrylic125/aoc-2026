import re

with open("./input.txt", "r+") as f:
    input = list(f.readline().replace("\n", "").split(" "))

multPattern = r'\[\*(\d+)\]'
divPattern = r'\[/(\d+)\]'
appendPattern = r'\[(\d+)\]$'  
replacePattern = r'\[(\d+)->(\d+)\]'





q = [0]
checked = set([0])

while q:
    val = q.pop(0)
    for op in input:
        multNumbers = re.findall(multPattern, op)
        divNumbers = re.findall(divPattern, op)
        appendNumbers = re.findall(appendPattern, op)
        replaceNumbers = re.findall(replacePattern, op)
        v = 0
        if op == "[oct]":
            v = int(f"{val:o}")
        elif op == "[bksp]":
            v = int(val // 10)
        elif len(multNumbers) > 0:
            v = val * int(multNumbers[0])
        elif len(divNumbers) > 0:
            v = int(val // int(divNumbers[0]))
        elif len(appendNumbers) > 0:
            v = val * 10 + int(appendNumbers[0])
        elif len(replaceNumbers) > 0:
            replaced_str = str(val).replace(f"{replaceNumbers[0][0]}", f"{replaceNumbers[0][1]}")
            v = int(replaced_str)
        else:
            print(f"FAIL AT {op}")
        if v not in checked and v <= 9999:
            q.append(v)
            checked.add(v)

print(sum(checked))
