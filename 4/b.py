with open("./input.txt", "r+") as f:
    input = list(map(lambda l: l.replace("\n", ""), f.readlines()))

instructions = 0

line = "".join(input)
print(line)

N = len(line)
for i in range(1, N + 1):
    buckets = [''] * i
    is_valid = True
    for j in range(0, N, i):
        for k in range(i):
            if (j+k) >= N:
                continue 
            if line[j+k] == "?":
                continue 
            if buckets[k] != '' and line[j+k] != buckets[k]:
                is_valid = False
                break
            buckets[k] = line[j+k]
        if not is_valid:
            break
    if is_valid:
        instructions = i
        break

print(instructions)
