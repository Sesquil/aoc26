from collections import deque

with open("input.txt", "r") as f:
    lines = f.read().split()

# build graph
graph = {}
for line in lines:
    i, adj = line.split("-")
    i = int(i)
    adj = set(map(int, adj.split(",")))
    if i in graph:
        graph[i] |= adj
    else:
        graph[i] = adj
    for j in adj:
        if j in graph:
            graph[j].add(i)
        else:
            graph[j] = set([i])

# add source connected to corners
graph[0] = set()
for i in graph:
    if len(graph[i]) == 2:
        graph[0].add(i)

# compute distances with BFS
queue = deque([0])
dist = {0: 0}
while queue:
    i = queue.popleft()
    for j in graph[i]:
        if not j in dist:
            dist[j] = dist[i] + 1
            queue.append(j)

# find node with max distance to source
_, i = max((d, i) for i, d in dist.items())
print(i)
