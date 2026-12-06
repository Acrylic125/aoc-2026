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

depthMaps = {}
for corner in corners:
    dMap = floodFillDepthMap(corner)
    for k in dMap: 
        val = depthMaps.get(k)
        if val == None:
            val = []
        val.append(dMap[k])
        depthMaps[k] = val

for k in depthMaps:
    dm = depthMaps[k]
    if dm[0] == dm[1] and dm[1] == dm[2] and dm[2] == dm[3]:
        print(k)
        break
