with open("./input.txt", "r+") as f:
    input = f.read().replace("\n", "")

print(input)

# roygbvroygbvroygbvroygbv

pattern = "roygbv"
distances = {}
for i, ic in enumerate(pattern):
    distances[ic] = []
    for j, jc in enumerate(pattern):
        dist = 6+j-i if (j-i) <= 0 else j-i
        distances[ic].append((jc, dist))
    distances[ic].sort(reverse=True, key=lambda v: v[1])
print(distances)

step_count = {}
for step in input:
    cur = step_count.get(step)
    if cur == None:
        cur = 0
    cur += 1
    step_count[step] = cur

focus = 'r'
steps = 0
input = ""
while True:
    cur = distances[focus]
    for c, d in cur:
        count = step_count.get(c)
        if count == None:
            continue
        input = f"{input}{c * count}"
        # steps += (count - 1) * 6 + d

        # print(c, count, d, steps)
        del step_count[c]
        break
    if len(step_count) == 0:
        break
print(input)

steps = 0
for step in input:
    # roygbvroygbvroygbvroygbv
    # ^
    #  ^
    while True:
        steps += 1
        # print(pattern[steps % len(pattern)], step)
        if pattern[steps % len(pattern)] == step:
            break 
print(steps)

