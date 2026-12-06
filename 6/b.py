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
    depth = 0
    visited = set()
    q = [id]
    firstD = id
    depthMap = {}
    while q:
        cur = q.pop(0)
        if cur in visited: 
            continue 
        visited.add(cur)
        for n in adjList[cur]:
            if n not in visited:
                if cur == firstD:
                    depth += 1
                    firstD = n
                depthMap[n] = depth
                q.append(n)
    return depthMap


dMap1 = floodFillDepthMap("1")
dMap2 = floodFillDepthMap("2")
dMap3 = floodFillDepthMap("3")

dist1 = dMap1["2026"]
dist2 = dMap2["2026"]
dist3 = dMap3["2026"]
print(f"{dist1} {dist2} {dist3}")

def zabs(e):
    return If(e >= 0, e, -e)

def solve(circles):
    x, y = Int("x"), Int("y")
    s = Solver()
    for (cx, cy), r in circles:
        s.add(zabs(x - cx) + zabs(y - cy) == r)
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
print(solve([(A, rA), (B, rB), (C, rC)])) 
