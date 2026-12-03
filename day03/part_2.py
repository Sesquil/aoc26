with open("input.txt", "r") as f:
    lines = f.read().split()

num = 0
h, w = len(lines), len(lines[0])
for y in range(h-1):
    for x in range(w-1):
        if lines[y][x] == "#":
            # check squares
            for s in range(1, min(h-y, w-x)):
                if lines[y+s][x] == "#" and lines[y][x+s] == "#" and lines[y+s][x+s] == "#":
                    num += 1
            # check rotated squares
            for s in range(2, min(h-y, w)):
                for dx in range(1, s):
                    dy = s - dx
                    if x+dx < w and x-dy >= 0 and lines[y+dy][x+dx] == "#" and \
                       lines[y+dx][x-dy] == "#" and lines[y+dx+dy][x+dx-dy] == "#":
                        num += 1

print(num)
