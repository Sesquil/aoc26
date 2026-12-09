with open("input.txt", "r") as f:
    lines = f.read().split()

grid = [[c for c in "#" + line + "#"] for line in lines]
h, w = len(grid) + 2, len(grid[0])
grid =  [["#"]*w] + grid + [["#"]*w]

dirs = [(-1,0), (1,0), (0,-1), (0,1)]
traces = {
    "|": [2, (0,-1), (0,1)],
    "-": [3, (-1,0), (1,0)],
    "F": [5, (1,0), (0,1)],
    "7": [7, (-1,0), (0,1)],
    "L": [11, (1,0), (0,-1)],
    "J": [13, (-1,0), (0,-1)]
}

# deduce damaged traces
done = False
while not done:
    done = True
    for y in range(1, h-1):
        for x in range(1, w-1):
            if grid[y][x] == ".":
                conn = []
                block = []
                for d in dirs:
                    d_inv = (-d[0], -d[1])
                    sym = grid[y+d[1]][x+d[0]]
                    if sym == "#":
                        block.append(d)
                    elif sym in traces:
                        if traces[sym][1] == d_inv or traces[sym][2] == d_inv:
                            conn.append(d)
                        else:
                            block.append(d)
                if len(conn) == 2:
                    for sym, trace in traces.items():
                        if trace[1] in conn and trace[2] in conn:
                            grid[y][x] = sym
                            done = False
                            break
                if len(block) == 2:
                    for sym, trace in traces.items():
                        if trace[1] not in block and trace[2] not in block:
                            grid[y][x] = sym
                            done = False
                            break

# compute costs
costs = 0
for y in range(1, h-1):
    for x in range(1, w-1):
        if grid[y][x] in traces:
            costs += traces[grid[y][x]][0] * (y + 1000*(x-1))

#print("\n".join("".join(row[1:-1]) for row in grid[1:-1]))
print(costs)
