with open("./input.txt", "r+") as f:
    input = f.read().replace("\n", "")

print(input)

pattern = "roygbv"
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
