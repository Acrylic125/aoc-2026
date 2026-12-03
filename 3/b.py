with open("./input.txt", "r+") as f:
    input = list(map(lambda l: l.replace("\n", ""), f.readlines()))

W, H = len(input), len(input[0])
searchSize = min(W, H)
squares = 0
for i in range(W):
    for j in range(H):
        if input[i][j] != "#":
            continue
        for di in range(1, searchSize+1):
            for dj in range(0, searchSize+1):
                ni, nj = i+di, j+dj 
                if ni < 0 or nj < 0 or ni >= W or nj >= H:
                    continue 
                if input[ni][nj] != "#":
                    continue
                nni, nnj = ni-dj, nj+di
                if nni < 0 or nnj < 0 or nni >= W or nnj >= H:
                    continue 
                if input[nni][nnj] != "#":
                    continue
                nnni, nnnj = nni-di, nnj-dj
                if nnni < 0 or nnnj < 0 or nnni >= W or nnnj >= H:
                    continue 
                if input[nnni][nnnj] != "#":
                    continue
                squares += 1
print(squares)
