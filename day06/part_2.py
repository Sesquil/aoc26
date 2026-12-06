from collections import deque
import math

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

# compute size
num = len(graph)
length = round(num ** 0.5)

# find corner to start
deg = {i: len(graph[i]) for i in graph}
d, i = min((deg[i], i) for i in graph)
assert d == 2
start_i = i

# run around border in spirals towards the center
x, y, dx, dy = 0, 0, 1, 0
coords = {i: (x, y)}
border = []
steps = {i: math.inf for i in graph}  # steps to discover nodes
steps[i] = 0
for step in range(num-1):
    for j in graph[i]:
        steps[j] = min(steps[j], step)  # discover adjacent nodes
    border.append(i)
    deg[i] = math.inf  # invalidate current node
    if len(border) == 1:
        # two candidates at corner after turn-around, use the one
        # that was discovered earlier
        d, _, j = min((deg[j], steps[j], j) for j in graph[i])
    else:
        d, j = min((deg[j], j) for j in graph[i])
    if d == 4:
        # finished turn-around, remove border points
        for k in border:
            for l in graph[k]:
                deg[l] -= 1
        border.clear()
        dx, dy = -dy, dx  # turn
    x += dx
    y += dy
    i = j
    assert x >= 0 and x < length and y >= 0 and y < length
    coords[i] = (x, y)
    if deg[i] == 2 and border:  # turn at corner
        dx, dy = -dy, dx

# helper functions for 2d point and transformations
def dist2d(p1, p2):
    return math.hypot(p2[0] - p1[0], p2[1] - p1[1])

def diff2d(p1, p2):
    return (p2[0] - p1[0], p2[1] - p1[1])

def add2d(p1, p2):
    return (p1[0] + p2[0], p1[1] + p2[1])

def transform2d(T, p):
    return (T[0]*p[0] + T[1]*p[1], T[2]*p[0] + T[3]*p[1])

# set source and target points
s1 = coords[1]
s2 = coords[2]
s3 = coords[3]
"""
t1 = (11, 20)
t2 = (10, 22)
t3 = (12, 20)
p = coords[7]
"""
t1 = (47, 30)
t2 = (29, 59)
t3 = (56, 35)
p = coords[2026]

# check all possible transformations
result = None
transforms = [(1, 0, 0, 1), (-1, 0, 0, 1), (1, 0, 0, -1), (-1, 0, 0, -1),
              (0, 1, 1, 0), (0, -1, 1, 0), (0, 1, -1, 0), (0, -1, -1, 0)]
for T in transforms:
    Ts1 = transform2d(T, s1)
    Ts2 = transform2d(T, s2)
    Ts3 = transform2d(T, s3)
    t = diff2d(Ts1, t1)
    if dist2d(add2d(Ts2, t), t2) < 1e-3 and dist2d(add2d(Ts3, t), t3) < 1e-3:
        # found transformation, transform requested point
        result = add2d(transform2d(T, p), t)
        break

print(result)
