from z3 import Int, Solver, If, Or, sat

with open("./input.txt", "r+") as f:
    input = list(map(lambda v: v.replace("\n", ""), f.readlines()))

adjList = {}
for row in input:
    id, neighbours = row.split("-")
    neighbours = neighbours.split(",")

    cur = adjList.get(id)
    if cur == None:
        cur = []
    for n in neighbours:
        cur.append(n)
        curN = adjList.get(n)
        if curN == None:
            curN = []
        curN.append(id)
        adjList[n] = curN
    adjList[id] = cur

# print(adjList)
corners = []
for k in adjList:
    if len(adjList[k]) == 2:
        corners.append(k)
print(corners)

def floodFillDepthMap(id):
    q = [id]
    depthMap = {id: 0}
    while q:
        cur = q.pop(0)
        for n in adjList[cur]:
            if n not in depthMap:
                depthMap[n] = depthMap[cur] + 1
                q.append(n)
    return depthMap


known = {"1": (47, 30), "2": (29, 59), "3": (56, 35)}
dMaps = {k: floodFillDepthMap(k) for k in known}
dMap2026 = floodFillDepthMap("2026")

dist1 = dMaps["1"]["2026"]
dist2 = dMaps["2"]["2026"]
dist3 = dMaps["3"]["2026"]
print(f"{dist1} {dist2} {dist3}")

def zabs(e):
    return If(e >= 0, e, -e)

def manhattan(p, q):
    return zabs(p[0] - q[0]) + zabs(p[1] - q[1])

def solve(circles):
    x, y = Int("x"), Int("y")
    s = Solver()
    for (cx, cy), r in circles:
        s.add(zabs(x - cx) + zabs(y - cy) == r)

    # Each corner is an unknown point too, pinned by its distances to 1, 2, 3,
    # and linked back to 2026 by its distance to it.
    for c in corners:
        cpos = (Int(f"x{c}"), Int(f"y{c}"))
        for k, pos in known.items():
            s.add(manhattan(cpos, pos) == dMaps[k][c])
        s.add(manhattan(cpos, (x, y)) == dMap2026[c])

    sols = []
    while s.check() == sat:
        m = s.model()
        sx, sy = m[x].as_long(), m[y].as_long()
        sols.append((sx, sy))
        s.add(Or(x != sx, y != sy))  # exclude this one, look for more
    return sols

A, rA = (47, 30), dist1
B, rB = (29, 59), dist2
C, rC = (56, 35), dist3
possibilities = solve([(A, rA), (B, rB), (C, rC)])
print(possibilities) 


