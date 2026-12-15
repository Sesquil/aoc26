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
    # build start and target nodes
    num = sum(row.count("@") for row in region)
    robots = []
    shelters = []
    for y, row in enumerate(region):
        for x, c in enumerate(row):
            if c == "@":
                robots.append((x, y))
            elif c == "S":
                shelters.append((x, y))
    start = tuple(robots)
    target = tuple(shelters)

    # find shortest path with BFS
    dist = {}
    queue = deque([start])
    dist[start] = 0
    while queue:
        state = queue.popleft()
        for dx, dy in dirs:
            next_state = tuple((x+dx, y+dy) if region[y+dy][x+dx] != "#" else (x, y) for x, y in state)
            if next_state not in dist:
                dist[next_state] = dist[state] + 1
                if next_state == target:
                    queue.clear()
                    break
                else:
                    queue.append(next_state)

    result *= dist[target]

print(result)
