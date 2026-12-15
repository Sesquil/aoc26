import sys
import random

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

# reconstruct circuit via backtracking
def solve(pos, prev_pos, num_left):
    # check if cycle is closed
    if pos == (1, 1) and prev_pos is not None:
        return num_left == 0
    #print("\n".join("".join(row[1:-1]) for row in grid[1:-1]))
    #print(prev_pos, "->", pos)
    sym = grid[pos[1]][pos[0]]
    # current field is blocked
    if sym == "#":
        return False
    # current fields is trace
    if sym != ".":
        trace = traces[sym]
        pos1 = (pos[0] + trace[1][0], pos[1] + trace[1][1])
        pos2 = (pos[0] + trace[2][0], pos[1] + trace[2][1])
        next_pos = None
        if prev_pos is None or pos1 == prev_pos:
            next_pos = pos2
        elif pos2 == prev_pos:
            next_pos = pos1
        return next_pos and solve(next_pos, pos, num_left)
    # current field is damaged, try all fitting traces
    assert sym == "."
    for sym in traces:
        trace = traces[sym]
        pos1 = (pos[0] + trace[1][0], pos[1] + trace[1][1])
        pos2 = (pos[0] + trace[2][0], pos[1] + trace[2][1])
        if pos1 == prev_pos or pos2 == prev_pos:
            next_pos = None
            grid[pos[1]][pos[0]] = sym
            if pos1 == prev_pos:
                next_pos = pos2
            else:
                next_pos = pos1
            if next_pos and solve(next_pos, pos, num_left-1):
                return True
    # no solution found, reset damaged field
    grid[pos[1]][pos[0]] = "."
    return False

# call backtracking
num_steps = w * h - sum(row.count("#") for row in grid)
sys.setrecursionlimit(num_steps+2)
num_left = sum(row.count(".") for row in grid)
found_cycle = solve((1,1), None, num_left)
assert found_cycle

# compute costs
costs = 0
for y in range(1, h-1):
    for x in range(1, w-1):
        if grid[y][x] in traces:
            costs += traces[grid[y][x]][0] * (y + 1000*(x-1))

#print("\n".join("".join(row[1:-1]) for row in grid[1:-1]))
print(costs)
