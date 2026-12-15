from collections import deque

regions = [[]]
with open("input.txt", "r") as f:
    for line in f.readlines():
        line = line.strip()
        if line:
            regions[-1].append(line)
        else:
            regions.append([])

dirs = [(-1,0), (1,0), (0,-1), (0,1)]
target = (0,0)
result = 1
for region in regions:
    # build graph
    robots = []
    shelters = []
    graph = {}
    for y, row in enumerate(region):
        for x, c in enumerate(row):
            pos = (x, y)
            if c == "@":
                robots.append(pos)
            elif c == "S":
                shelters.append(pos)
            if c != "#":
                if pos not in graph:
                    graph[pos] = []
                for dx, dy in dirs:
                    next_pos = (x+dx, y+dy)
                    if region[y+dy][x+dx] != "#":
                        graph[pos].append(next_pos)
                        if next_pos not in graph:
                            graph[next_pos] = [pos]
                        else:
                            graph[next_pos].append(pos)
    graph[target] = []
    for pos in shelters:
        graph[pos].append(target)

    # find shortest paths with BFS
    dists = []
    #prevs = []
    for s in robots:
        dist = {}
        #prev = {}
        queue = deque([s])
        dist[s] = 0
        #prev[s] = None
        while queue:
            i = queue.popleft()
            for j in graph[i]:
                if j not in dist:
                    dist[j] = dist[i] + 1
                    #prev[j] = i
                    queue.append(j)
        dists.append(dist)
        #prevs.append(prev)

    res = sum(dist[target]-1 for dist in dists)
    result *= res

print(result)
