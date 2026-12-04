from itertools import product

colors = ["r", "o", "y", "g", "b", "v"]

with open("./input.txt", "r+") as f:
    input = list(map(lambda l: l.replace("\n", ""), f.readlines()))

instructions = 0

for line in input:
    N = len(line)
    for i in range(1, N + 1):
        # if N % i != 0:
        #    continue 
        perms = [''.join(p) for p in product(colors, repeat=i)]
        m = int(N / i) + 1
        is_perm_match = False
        for p in perms:
            s = p * m
            is_match = True
            for ichar, char in enumerate(line):
                if char != "?" and char != s[ichar]:
                    is_match = False
                    break
            if is_match:
                is_perm_match = True
                break
        if is_perm_match:
            print(f"{line} {i}")
            instructions += i
            break

print(instructions)
