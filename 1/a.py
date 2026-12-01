with open("./input.txt", "r+") as f:
    ids = map(lambda s: int(s.replace("\n", "")), f.readlines())

idCounts = {}
for id in ids:
    c = idCounts.get(id)
    if c == None:
        c = 0
    idCounts[id] = c + 1

s = sorted(idCounts.items(), key=lambda item: item[1], reverse=True)
print(s[0][0] * s[1][0] * s[2][0])
