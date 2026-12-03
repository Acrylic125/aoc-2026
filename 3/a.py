with open("./input.txt", "r+") as f:
    input = list(map(lambda l: l.replace("\n", ""), f.readlines()))

W, H = len(input), len(input[0])
searchSize = min(W, H)
squares = 0
for i in range(W):
    for j in range(H):
        if input[i][j] != "#":
            continue
        for s in range(1, searchSize+1):
            ni, nj = i+s, j+s 
            if ni >= W or nj >= H:
                break 
            if input[i][nj] == "#" and input[ni][j] == "#" and input[ni][nj] == "#":
                squares += 1
print(squares)
